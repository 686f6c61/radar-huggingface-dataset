# TamAko783/anomalies-diffusion-calibration

## Resumen

`TamAko783/anomalies-diffusion-calibration` no es un modelo generativo al uso, sino un repositorio de auditoría que contiene los artefactos de calibración conforme (conformal prediction) y evaluación de sesgo de dos detectores no supervisados de anomalías en resonancia magnética cerebral: `anomalies-diffusion-dae-baseline` y `anomalies-diffusion-andi`. Lo publica el autor TamAko783 bajo el paraguas de "Experimental Machines". La pregunta central del trabajo es si el umbral de alarma de un detector de anomalías puede fijarse utilizando únicamente escáneres sanos, con una garantía de muestra finita sobre la tasa de falsos positivos, y si esa garantía se mantiene por centro de escaneo, franja de edad y sexo.

El repositorio no almacena datos de RM ni pesos del modelo: contiene únicamente agregados (informes, JSON de auditoría y resúmenes de ejecución). Los detectores subyacentes son un autoencoder de eliminación de ruido (DAE) y una reimplementación independiente de ANDi en resolución 128x128. El interés actual reside en su enfoque metodológico: aplicar calibración conforme de tipo split y Mondrian sobre cohortes sanas (IXI T2), con control de riesgo conforme para un presupuesto de volumen de lesión falsa, y auditar la equidad del umbral resultante.

La licencia es CC BY-SA 3.0, la fecha de creación es el 1 de noviembre de 2026 y el repositorio no registra descargas ni interacciones. Está etiquetado explícitamente como investigación, no validado para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: repositorio de auditoría de dos detectores no supervisados (DAE y reimplementación de ANDi) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (procesamiento de volúmenes de RM, no texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | No disponible (el repositorio no almacena pesos; solo `calibration_audit.pdf`, `audit.json`, `dae_summary.json`, `andi_summary.json`) |

## Arquitectura y entrenamiento

El repositorio documenta dos detectores de anomalías entrenados únicamente con escáneres sanos. El primero, `anomalies-diffusion-dae-baseline`, es un autoencoder de eliminación de ruido (el propio autor aclara que no es un modelo de difusión pese al nombre del repositorio). El segundo, `anomalies-diffusion-andi`, es una reimplementación independiente de ANDi con una red más pequeña, entradas de 128x128 y muchas menos iteraciones, por lo que sus cifras no son comparables con los resultados publicados de ANDi. El DAE se entrenó 5.000 pasos y ANDi 20.000 pasos para el checkpoint auditado, con una continuación posterior hasta 60.000 pasos.

Los datos de entrenamiento del detector provienen de IXI T2 sano (319 escáneres). La calibración conforme se realizó sobre 173 escáneres sanos de IXI T2 de tres centros (Guys, HH, IOP), y el test sano sobre 86 escáneres. La validación y test de lesión usan MSLUB T2 (esclerosis múltiple, Liubliana) con 10 y 20 escáneres respectivamente. Los splits son a nivel de sujeto y con hash, y el pipeline verifica que ningún sujeto de entrenamiento aparece en calibración o test. La innovación técnica destacable es la aplicación de p-valores conformes (variantes aleatorizada y conservadora, Bates et al., Ann. Stat. 2023), variantes Mondrian por grupo, corrección BH y Storey-BH para lotes, y control de riesgo conforme para un presupuesto de volumen de lesión falsa (Angelopoulos et al., ICLR 2024), con un chequeo de validez G0 que exige que la tasa de falsos positivos realizada caiga dentro de la banda binomial del 99% alrededor de alpha.

## Capacidades

- Detección no supervisada de anomalías en volúmenes de RM cerebral T2, entrenada solo con escáneres sanos.
- Calibración conforme del umbral de alarma con garantía de muestra finita sobre la tasa de falsos positivos.
- Variantes de calibración Mondrian por grupo (centro, franja de edad, sexo) para auditar equidad.
- Control de riesgo conforme para un presupuesto de volumen de lesión falsa a alpha 0,05 y 0,10.
- Procedimientos de comparación múltiple (BH y Storey-BH) para lotes de escáneres.
- Auditoría estadística del flag por escáner mediante modelo logístico ajustado por centro, edad y sexo.
- Reproducibilidad documentada con hashes SHA-256 de checkpoints, hashes de listas de sujetos y commits de código.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Validación metodológica de umbrales en investigación de detección de anomalías médicas: el repositorio sirve como plantilla para fijar el umbral de un detector con garantía de tasa de falsos positivos usando solo cohortes sanas, evitando depender de etiquetas de lesión para calibrar.
- Auditoría de equidad de un detector antes de un estudio clínico: los scripts de calibración Mondrian y el modelo logístico ajustado permiten comprobar si el umbral produce tasas de falsos positivos distintas por centro, edad o sexo.
- Control de riesgo en volumen de lesión: el control de riesgo conforme a alpha 0,05/0,10 permite fijar un umbral que acote el volumen de falsedad por escáner, útil en pipelines de triaje donde prima la especificidad.
- Reproducción de experimentos de calibración conforme: los JSON de auditoría y los hashes permiten replicar la comparación entre DAE y ANDi y verificar la validez G0 sobre el test sano de IXI.
- Diseño de estudios con cohortes pequeñas: la documentación de intervalos y de tests exploratorios sin corrección por multiplicidad sirve de ejemplo de cómo reportar resultados preliminares y qué no concluir de ellos.
- Formación y revisión metodológica: el informe `calibration_audit.pdf` puede usarse como caso práctico en cursos de estadística aplicada a imagen médica sobre calibración conforme y sesgo de grupo.
- No es adecuado como componente de producción clínica: el propio autor indica que no está validado para uso clínico y que los umbrales calibrados con sanos dejan los detectores casi silenciosos sobre MSLUB (Dice 0,012 a 0,032).

## Benchmarks y rendimiento

Resultados sobre el test sano de IXI (n = 86), con checkpoints elegidos previamente sobre validación de MSLUB:

| Chequeo | DAE (paso 5000) | ANDi (paso 20000) |
|---|---|---|
| FPR realizada a alpha 0,05 (banda 99%: 0 a 0,140) | 0,035 (dentro) | 0,047 (dentro) |
| FPR realizada a alpha 0,10 (banda 99%: 0,023 a 0,209) | 0,035 (dentro) | 0,128 (dentro) |
| FPR por centro a alpha 0,10, umbral agrupado: Guys / HH / IOP (n = 61 / 18 / 7) | 0,033 / 0,056 / 0,000 | 0,180 / 0,000 / 0,000 |
| FPR por edad a alpha 0,10: <40 / 40-59 / >=60 (n = 27 / 29 / 25) | 0,111 / 0,000 / 0,000 | 0,259 / 0,034 / 0,120 |
| Dice en MSLUB, umbral P4 a alpha 0,05 | 0,032 | 0,012 |
| Dice en MSLUB, umbral P3 (percentil 99,5 sano) | 0,096 | 0,111 |
| Dice en MSLUB, umbral P2 (ajustado en validación de lesión) | 0,107 | 0,121 |

El único término nominalmente significativo es ANDi a alpha 0,10, edad 40-59 frente a <40 (odds ratio 0,045; IC 95% 0,005 a 0,46; p = 0,009; 81 escáneres en el modelo logístico ajustado), pero es uno de muchos tests exploratorios sin corrección por multiplicidad. El AUROC a nivel de escáner del DAE de 0,99 (MSLUB frente a IXI) refleja cambio de dominio (escáner y población), no detección de lesión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los detectores operan sobre volúmenes de RM a 128x128 en la reimplementación de ANDi.
- GPU utilizadas en los experimentos: una NVIDIA L4 por Pod en Runpod, con GPU de respaldo equivalente cuando la L4 no estaba disponible.
- ¿Cabe en GPU de consumo? No disponible; el autor no documenta requisitos de VRAM ni pruebas en GPU de consumo.
- Opciones de despliegue: no documentadas. El repositorio no incluye código publicado (los commits se citan pero el código no está disponible; hay que solicitarlo a los autores).
- Latencia y throughput: no disponibles. Sí se documenta el coste computacional de las ejecuciones: DAE 20.000 pasos en ~42 min (~0,41 USD estimados), ANDi 20.000 pasos en ~1 h 50 min (~1,08 USD estimados), auditoría de calibración en ~1 h 11 min (0,68 USD facturados) y ANDi hasta 60.000 pasos en ~3 h 16 min (1,94 USD facturados).

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Calibración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anomalies-diffusion-calibration` (este repositorio) | Auditoría de DAE y reimplementación de ANDi | IXI T2 sano (319) + MSLUB T2 | Conforme (split, Mondrian, control de riesgo) | CC BY-SA 3.0 | Agregados públicos; código no publicado |
| ANDi original | Detección de anomalías con difusión | No disponible en esta ficha | No disponible | No disponible | Publicado por sus autores |
| DAE baseline | Autoencoder de eliminación de ruido | IXI T2 sano | No disponible | No disponible | Checkpoint referenciado en este repositorio |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con detectores alternativos de la misma categoría.

## Limitaciones y advertencias

- No validado para uso clínico; el autor lo declara explícitamente como investigación.
- No se confirma ninguna afirmación de sesgo de grupo: el único término nominalmente significativo es exploratorio, sin corrección por multiplicidad y con pocos escáneres marcados; el centro IOP tiene 7 escáneres de test y no es estimable.
- La regresión del modelo de flag del DAE es degenerada (separación perfecta; 36 valores no finitos almacenados como null); el autor pide ignorarla.
- El AUROC de 0,99 del DAE refleja cambio de dominio entre MSLUB e IXI, no capacidad de detección de lesión.
- Los umbrales calibrados con sanos (P4) dejan los detectores casi silenciosos sobre MSLUB (Dice 0,012 a 0,032; potencia BH por lotes 0 para ANDi); el autor conjetura, sin probarlo, que el umbral calibrado en IXI queda lejos del rango de puntuaciones de lesión de MSLUB tras el cambio de dominio.
- Los checkpoints se eligieron con etiquetas de validación de MSLUB y los resultados de test de MSLUB ya se habían visto: no es un test confirmatorio pre-registrado.
- El DAE es un autoencoder de eliminación de ruido, no un modelo de difusión; ANDi es una reimplementación independiente con red más pequeña, 128x128 y muchas menos iteraciones, por lo que sus cifras no son comparables con los resultados publicados de ANDi.
- El código no está publicado; hay que solicitarlo a los autores. Los commits citados son DAE `fe81d3a10768`, ANDi `b32cb05f5648` y auditoría de calibración `c841580910c2`.
- La licencia CC BY-SA 3.0 impone compartir igual las obras derivadas; el propio autor señala que no está resuelto si los pesos entrenados son adaptaciones de los datos.
- El repositorio no almacena datos de RM ni pesos: solo agregados. No sirve como modelo listo para inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TamAko783/anomalies-diffusion-calibration
- Referencia metodológica de p-valores conformes: Bates et al., Annals of Statistics, 2023 (citado en la model card)
- Referencia de control de riesgo conforme: Angelopoulos et al., ICLR 2024 (citado en la model card)
- Conjunto de datos IXI (CC BY-SA 3.0): citado en la model card, sin URL en la información proporcionada
- Conjunto de datos MSLUB (CC BY): citado en la model card, sin URL en la información proporcionada
- Informe completo: `calibration_audit.pdf` dentro del repositorio
- Artefactos de auditoría: `audit.json`, `dae_summary.json`, `andi_summary.json` dentro del repositorio
