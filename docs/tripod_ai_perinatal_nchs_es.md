# Etapa E11 — lista TRIPOD+AI: modelo de mortalidad perinatal NCHS (M5)

Versión en inglés: [`tripod_ai_perinatal_nchs.md`](tripod_ai_perinatal_nchs.md). Lista de TRIPOD+AI (Collins et al., BMJ 2024;385:e078378), ítem por ítem, con **dónde** se reporta cada ítem para el modelo M5 (muerte perinatal: muerte fetal de 22 semanas o más o muerte neonatal precoz, predicción prenatal, archivos del NCHS 2016–2023).

El estudio **desarrolla** el modelo (D: desarrollo 2016–2021, validación interna) y lo **evalúa** (E: prueba temporal 2022–2023, misma fuente). M5 recorrió la versión 1, el retorno R4 (28 semanas o más), la versión 2, algoritmos nuevos, la versión 2b y la verificación de la puerta P2 sobre la imputación, y se cerró como **señal insuficiente** (AUROC limpio 0,724, promedio de tres repeticiones de la validación cruzada). Los ítems sobre el uso del modelo se responden con eso en cuenta. Los textos de los ítems están resumidos; la redacción exacta está en la lista oficial.

**Estado:** ✅ reportado en el repositorio · 📝 por escribir en la monografía o el artículo (el contenido existe) · ⚠️ brecha: hay que agregar algo · — no aplica (con la razón).

Abreviaturas: **FD** = ficha del desenlace [`outcome_card_perinatal_nchs_es.md`](outcome_card_perinatal_nchs_es.md); **FU** = fuente de datos [`data_source_nchs_es.md`](data_source_nchs_es.md); **AC** = auditoría de conteos [`../count_audit_es.md`](../count_audit_es.md); **TP** = tabla de predictores [`../predictor_table_es.md`](../predictor_table_es.md); **E10** = [`e10_action_perinatal_es.md`](e10_action_perinatal_es.md); **NB0x** = `notebooks/0x_*_es.ipynb`; **OUT0x** = `data/outputs_0x_*.txt`; **FW** = framework ([StagedFramework_ClinicalPrediction](https://github.com/Tesis-Doctoral/StagedFramework_ClinicalPrediction/blob/main/README_es.md)).

## Título y resumen

| Ítem | D/E | Contenido | Dónde | Estado |
|---|---|---|---|---|
| 1 | D;E | Desarrollo y evaluación de un modelo multivariable, población, desenlace | Capítulo 9 de la monografía: "predicción prenatal de la mortalidad perinatal con estadísticas vitales" | 📝 |
| 2 | D;E | Resumen según TRIPOD+AI para resúmenes | Monografía | 📝 |

## Introducción

| Ítem | D/E | Contenido | Dónde | Estado |
|---|---|---|---|---|
| 3a | D;E | Contexto en salud y justificación; modelos existentes | FD §1 (definición de la OMS y la CIE-10, dos componentes); literatura en la monografía | 📝 |
| 3b | D;E | Población objetivo, lugar en la ruta de atención, usuarios | FD §1–§3 (embarazos de 22 semanas o más; punto de predicción prenatal, opción A, decisión D2); E10 §1 (sin uso individual) | ✅ |
| 3c | D;E | Desigualdades en salud conocidas entre grupos | Monografía (mortalidad perinatal por raza y origen); E10 §3 (factores de riesgo en la población) | 📝 |
| 4 | D;E | Objetivos: desarrollar, evaluar o ambos | README; FD §1 | ✅ |

## Métodos

| Ítem | D/E | Contenido | Dónde | Estado |
|---|---|---|---|---|
| 5a | D;E | Fuentes de datos de desarrollo y evaluación, representatividad | FU §1–§4; README (datos): archivos públicos del NCHS de nacimientos vinculados con muertes infantiles (versión cohorte) y de muertes fetales (decisión D1); todos los productos de 22 semanas o más de EE. UU.; misma fuente en los dos períodos | ✅ |
| 5b | D;E | Fechas de los datos | FD §2–§3: años de parto 2016–2021 (desarrollo) y 2022–2023 (prueba) | ✅ |
| 6a | D;E | Entorno, número y ubicación de los centros | Toda la población de EE. UU.; los archivos públicos no traen geografía ni hospital (FU §4–§5) | ✅ |
| 6b | D;E | Criterios de elegibilidad | FD §2 y §3b: madres residentes en EE. UU., 22–47 semanas; OUT01 (productos por año) | ✅ |
| 6c | D;E | Tratamientos recibidos y cómo se manejaron | Solo entra información prenatal (FD §3, opción A); nada registrado en el parto o después | ✅ |
| 7 | D;E | Preparación de los datos y control de calidad, similitud entre grupos | Adaptador de datos (NB01); AC y puerta P1 (NB02); % de desconocidos por componente (OUT01) | ✅ |
| 8a | D;E | Desenlace, horizonte, cómo y cuándo se evaluó | FD §1–§2: muerte fetal de 22 semanas o más según el reporte de muerte fetal, o muerte de un nacido vivo entre los días 0 y 6 según el archivo vinculado; edad gestacional obstétrica editada (D5) | ✅ |
| 8b | D;E | Evaluación subjetiva del desenlace | — Las muertes se registran en certificados legales | — |
| 8c | D;E | Cegamiento de la evaluación del desenlace | — Los certificados se llenan sin el modelo | — |
| 9a | D | Elección inicial de predictores y preselección | FD §3b–§4 (decisiones D3 a D5: el desconocido es faltante; sin variables que dependen de la duración del embarazo); FD §9 (R4) y §10 (versión 2, D4 revisada); NB09 (versión 2b); nunca por su asociación con el desenlace | ✅ |
| 9b | D;E | Definición de cada predictor, cómo y cuándo se midió | TP; FD §4 (24 parámetros de la versión 1); NB07 y NB09 (versiones 2 y 2b) | ✅ |
| 9c | D;E | Evaluación subjetiva de predictores | — Todos los predictores son hechos registrados en el certificado | — |
| 10 | D;E | Tamaño de muestra, desarrollo y evaluación | Puerta P3 del NB03 (Riley et al.; 37.147 productos requeridos frente a 22,7 millones; 6.211 eventos por parámetro) y su repetición en NB06, NB07 y NB09; OUT03 | ✅ |
| 11 | D;E | Datos faltantes | FD §3b (D3: desconocido como faltante, imputación dentro del entrenamiento, sin indicadores); NB03 (AUROC del número de desconocidos, 0,639); NB10 (puerta P2 sobre la imputación: la mediana deja ver el formulario; modelo final con sorteo aleatorio de los valores observados) | ✅ |
| 12a | D | Uso de los datos: particiones, sin fuga | NB04: partición 80/20 para la corrida preliminar; NB05: validación cruzada 3 × 5 y partición temporal por año; puerta P2 (NB03, NB10) | ✅ |
| 12b | D | Manejo de los predictores | Adaptador (NB01: niveles de referencia, categorías agrupadas); splines de edad e IMC en la regresión logística del NB08 | ✅ |
| 12c | D | Tipo de modelo, pasos de construcción, hiperparámetros, validación interna | NB04 (búsqueda aleatoria de 20 combinaciones por algoritmo, regla del algoritmo principal, ensamble apilado como comparación); NB05 (validación cruzada 3 × 5 con recalibración de Platt dentro del entrenamiento); NB08 (algoritmos nuevos: regresión logística con splines, EBM, MLP, CatBoost) | ✅ |
| 12d | D;E | Heterogeneidad entre grupos (clusters) | Los archivos no traen hospital ni geografía; heterogeneidad en el tiempo solo con la prueba temporal | ✅ |
| 12e | D;E | Medidas de desempeño y comparación de modelos | NB05 a NB10: AUROC, AUPRC, Brier, pendiente e intercepto de calibración, O/E, ECE, curva de decisión y matriz de confusión en el 10% y el 5% superiores (exactitud, sensibilidad, especificidad, VPP y VPN); diferencias pareadas con IC por bootstrap | ✅ |
| 12f | E | Actualización del modelo tras la evaluación | Sin actualización: cada versión se ajustó una vez con 2016–2021 | ✅ |
| 12g | E | Cómo se calcularon las predicciones en la evaluación | Código de NB05, NB06, NB07 y NB09 (validación temporal) | ✅ |
| 13 | D;E | Métodos para el desbalance de clases | Muestra caso-control (todos los eventos + 2% de los no eventos) con pesos y recalibración de Platt (NB04, NB05) | ✅ |
| 14 | D;E | Enfoque de equidad | No se analizó por subgrupos: el modelo no tiene uso recomendado (E10 §1). Declararlo | 📝 |
| 15 | D | Salida del modelo, umbrales y cómo se eligieron | Probabilidad de muerte perinatal; no se recomienda ningún umbral de operación (E10 §1); el punto de equilibrio de sensibilidad y especificidad (NB10) y los umbrales de la curva de decisión son solo descriptivos | ✅ |
| 16 | D;E | Diferencias entre los datos de desarrollo y de evaluación | Misma fuente, definiciones y predictores; solo cambian los años de parto. Comparación de las 35 variables de la versión 2b entre desarrollo y prueba temporal con la diferencia estandarizada: solo el tabaquismo difiere de forma relevante (antes del embarazo, durante el embarazo y cigarrillos en el primer trimestre, \|d\| ≥ 0,10); [`../scripts/tripod_flow_and_periods.py`](../scripts/tripod_flow_and_periods.py) → `data/outputs_tripod_flow_periods_es.txt` y `figures/tripod_flow_es.png` | ✅ |
| 17 | D;E | Aprobación ética y consentimiento | [`ethics_statement_perinatal_nchs_es.md`](ethics_statement_perinatal_nchs_es.md): datos públicos y anonimizados bajo las condiciones de uso del NCHS; no es investigación con sujetos humanos (45 CFR 46.102); investigación sin riesgo (Resolución 8430 de 1993, art. 11); consentimiento no aplica | ✅ |

## Ciencia abierta

| Ítem | D/E | Contenido | Dónde | Estado |
|---|---|---|---|---|
| 18a | D;E | Financiación | Monografía | 📝 |
| 18b | D;E | Conflictos de interés | Monografía | 📝 |
| 18c | D;E | Protocolo y desviaciones | FW + FD §3, §3b, §9 y §10 (decisiones D1 a D5, retorno R4, versión 2); NB09 y NB10 (versión 2b y regla de decisión de la imputación fijada antes de correr) | ✅ |
| 18d | D;E | Registro | No registrado; declararlo | 📝 |
| 18e | D;E | Disponibilidad de los datos | Archivos públicos del NCHS, no se redistribuyen (README, FD §7, FU §5) | ✅ |
| 18f | D;E | Disponibilidad del código, software y versiones | GitHub (Tesis-Doctoral/PerinatalMortality_NCHS); `requirements.txt` con las versiones exactas del entorno que corrió los notebooks (Python 3.11.9; numpy 2.4.6, pandas 3.1.1, scikit-learn 1.9.1, xgboost 3.2.0, catboost 1.2.10, interpret 0.7.8) | ✅ |
| 19 | D;E | Participación de pacientes y público | No hubo; declararlo | 📝 |

## Resultados

| Ítem | D/E | Contenido | Dónde | Estado |
|---|---|---|---|---|
| 20a | D;E | Flujo de participantes, con y sin el desenlace | Diagrama de flujo por período, de los registros de los archivos del NCHS a la población, los registros completos y la muestra del modelo (productos, muertes fetales y muertes neonatales precoces); [`../scripts/tripod_flow_and_periods.py`](../scripts/tripod_flow_and_periods.py) → `data/outputs_tripod_flow_periods_es.txt` y `figures/tripod_flow_es.png` | ✅ |
| 20b | D;E | Características de los datos, predictores, faltantes | Distribución del desenlace y de las 35 variables de la versión 2b por período, con el % de desconocidos de cada una (`data/outputs_tripod_flow_periods_es.txt`) | ✅ |
| 20c | E | Distribuciones de desarrollo frente a evaluación | Desarrollo frente a prueba temporal: medias o porcentajes y diferencia estandarizada de cada variable (`data/outputs_tripod_flow_periods_es.txt`) | ✅ |
| 21 | D;E | Participantes y eventos en cada análisis | OUT03 a OUT10: muestras, corrida preliminar, cada versión, cada análisis de sensibilidad con sus eventos | ✅ |
| 22 | D | Especificación completa del modelo | Código e hiperparámetros de cada algoritmo (OUT04, OUT07, OUT08, OUT09). El modelo ajustado no se publica: tiene señal insuficiente y ningún uso recomendado (E10 §1) | ✅ |
| 23a | D;E | Desempeño con IC, subgrupos, gráficas | OUT05 a OUT10 (IC de cada métrica); figuras `figures/0x_*_es.png` (ROC de cada algoritmo, versión y población; ROC, reporte de clasificación y matriz de confusión del modelo final en NB10); análisis de sensibilidad por componente en lugar de subgrupos | ✅ |
| 23b | D;E | Heterogeneidad entre grupos | Solo la prueba temporal; cada componente del desenlace por separado (NB05, NB10) | ✅ |
| 24 | E | Resultados de la actualización del modelo | — Sin actualización | — |

## Discusión y uso

| Ítem | D/E | Contenido | Dónde | Estado |
|---|---|---|---|---|
| 25 | D;E | Interpretación general | E10 §1–§2 (sin uso individual; la calidad del reporte de muerte fetal como hallazgo principal); capítulo 9 de la monografía | 📝 |
| 26 | D;E | Limitaciones | E10 §5 | ✅ |
| 27a | D | Datos de entrada de mala calidad o faltantes en el uso | — No se recomienda ningún uso; la diferencia en los desconocidos entre formularios es el hallazgo principal (E10 §2) | — |
| 27b | D | Interacción y experticia de los usuarios | — No se recomienda ningún uso | — |
| 27c | D;E | Investigación futura | E10 §4 (qué haría falta para llegar a predecir) | ✅ |

## Brechas

No quedan brechas del repositorio: las versiones fijas (18f) y el diagrama de flujo con la comparación de períodos (16, 20a–20c) quedaron agregados. Lo que falta son textos de la monografía (📝).


*Confidencial: uso interno del proyecto de investigación.*
