# PhuocICT/vietnamese-sqa-dl20261-checkpoints

## Resumen

`PhuocICT/vietnamese-sqa-dl20261-checkpoints` es un repositorio de checkpoints en PyTorch (`.pt`) desarrollado como proyecto de fin de asignatura de Introducción al Deep Learning (20261) en la School of Information and Communication Technology (SoICT) de la Hanoi University of Science and Technology (HUST). No es un modelo generativo, sino un conjunto de cabezales y adaptadores para evaluación de calidad de voz (Speech Quality Assessment, SQA) y localización temporal de fallos en audio en vietnamita.

El repositorio agrupa cinco checkpoints con arquitecturas distintas: un regresor de MOS a nivel de enunciado basado en WavLM-Large con LoRA y un cabezal BiLSTM-ASP, y cuatro decodificadores temporales (Conformer dual con WavLM-Large y XLS-R-300M, Conformer de backbone único, Conformer-Pro multiescala y un cabezal tri-rama desacoplado) que predicen fallos a resolución de 20 ms. El tamaño total del repositorio es de 0,1 GB, lo que indica que se distribuyen principalmente pesos de cabezales y adaptadores LoRA, no los backbones completos.

Su relevancia radica en que cubre una tarea poco representada en la literatura abierta: evaluación objetiva de calidad de voz y localización de fallos temporales específicamente para vietnamita, con licencia MIT y código fuente público asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-Large con LoRA (r=16, alpha=32) + BiLSTM-ASP; Conformer dual (WavLM-Large + XLS-R-300M); Conformer de backbone único; Conformer-Pro multiescala; cabezal tri-rama (Conv1D, Dilated-TCN, BiLSTM) |
| Parametros totales | no disponible (solo se distribuyen checkpoints de cabezales y adaptadores LoRA; el repo ocupa 0,1 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de audio; resolución temporal de 20 ms en los decodificadores de fallos) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `.pt` en punto flotante) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Los checkpoints se dividen en dos familias. La primera es un regresor de MOS a nivel de enunciado que parte de WavLM-Large adaptado con LoRA (rango 16, alpha 32) y añade un cabezal BiLSTM con attention statistics pooling (ASP). Se entrena con una combinación de pérdidas: error cuadrático medio (MSE), correlación de concordancia de Lin (CCC), correlación de Pearson (PCC) y ranking por pares, con salida escalar en el rango [1,0, 5,0].

La segunda familia son decodificadores temporales para localización de fallos con resolución de 20 ms. El checkpoint principal es un Conformer dual de 2048 dimensiones que fusiona representaciones de WavLM-Large (1024-d) y XLS-R-300M (1024-d). Existen variantes: un Conformer de backbone único (1024-d, kernel k=15), un Conformer-Pro con convoluciones depthwise paralelas de kernels k ∈ {5, 15, 31} (equivalentes a 100, 300 y 620 ms) entrenado con pérdida BCE de frontera, y un cabezal tri-rama desacoplado con ramas Conv1D (k=3), Dilated-TCN (k=7) y BiLSTM (2 × 64). No se especifican en la información disponible el número de tokens de audio de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (no aplica a este tipo de tarea).

## Capacidades

- Predicción de MOS (Mean Opinion Score) a nivel de enunciado en el rango [1,0, 5,0] para audio en vietnamita.
- Localización temporal de fallos de calidad con resolución de 20 ms mediante decodificadores Conformer.
- Fusión de representaciones de dos backbones auto-supervisados (WavLM-Large y XLS-R-300M) en el checkpoint dual.
- Detección de fronteras de segmentos defectuosos mediante pérdida BCE de frontera (Conformer-Pro).
- Especialización por tipo de fallo con ramas paralelas (Conv1D, Dilated-TCN, BiLSTM) en el cabezal tri-rama.
- Adaptación eficiente con LoRA sobre WavLM-Large, reduciendo el coste de almacenamiento de pesos.
- No dispone de generación de texto, tool calling, capacidades de agente ni visión.

## Casos de uso

- Monitorización de calidad en centralitas VoIP: el regresor de MOS permite puntuar automáticamente cada llamada en vietnamita y activar alertas cuando la calidad cae por debajo de un umbral configurable, usando el rango [1,0, 5,0] como escala de referencia.
- Diagnóstico de redes de telefonía: el Conformer dual localiza en ventanas de 20 ms los tramos degradados de una grabación, lo que permite correlacionar los fallos con eventos de red (pérdida de paquetes, jitter) en el eje temporal.
- Control de calidad en grabaciones de voz para datasets de ASR: el modelo filtra enunciados con MOS bajo antes de incorporarlos a un corpus de entrenamiento en vietnamita, reduciendo el ruido de etiquetas.
- Localización de fallos en audio de centros de atención al cliente: el Conformer-Pro multiescala (kernels de 100, 300 y 620 ms) detecta transiciones entre segmentos correctos y defectuosos para auditar conversaciones grabadas.
- Investigación en evaluación objetiva de voz: los checkpoints sirven como línea base reproducible (licencia MIT, código público) para comparar cabezales de regresión de MOS y decodificadores temporales sobre WavLM y XLS-R.
- Despliegue en un servicio web de demostración: el proyecto incluye un Space de Hugging Face que permite subir audio y obtener la puntuación MOS y la localización de fallos sin infraestructura local.
- Clasificación por tipo de degradación: el cabezal tri-rama desacoplado puede emplearse para distinguir patrones de fallo (cortes breves frente a degradaciones sostenidas) según la rama que active cada segmento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los checkpoints distribuidos ocupan 0,1 GB, pero la inferencia requiere cargar los backbones WavLM-Large y XLS-R-300M completos, cuyo peso no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el proyecto proporciona un Hugging Face Space interactivo y un repositorio con Docker en GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de audio de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Backbone | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhuocICT/vietnamese-sqa-dl20261-checkpoints | SQA y localización temporal de fallos | WavLM-Large, XLS-R-300M, Conformer | vi, en | MIT | Hugging Face y GitHub |
| UTMOS (modelo de referencia citado en el nombre del checkpoint) | Predicción de MOS | no disponible en la información | no disponible | no disponible | no disponible |
| NISQA (referencia citada en el nombre del checkpoint) | Evaluación de calidad de voz | no disponible en la información | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento para los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints están orientados a vietnamita; el soporte de inglés aparece en los metadatos, pero no se documenta su alcance real.
- No se publican métricas de evaluación (MSE, CCC, PCC, precisión de localización temporal), por lo que no es posible verificar el rendimiento antes de desplegar.
- El repositorio no incluye los backbones WavLM-Large ni XLS-R-300M; es necesario descargarlos por separado y respetar sus licencias respectivas.
- El proyecto tiene carácter académico (asignatura de Introducción al Deep Learning) y no se documenta validación en producción ni calibración frente a MOS humanos independientes.
- Riesgo de sesgo por dominio: el modelo puede degradarse en condiciones acústicas, códecs o idiomas distintos de los del conjunto de entrenamiento, que no se detalla.
- La resolución temporal de 20 ms fija el límite de detección de fallos muy breves.
- Aunque la licencia del repositorio es MIT, el uso comercial de los backbones subyacentes depende de las condiciones de WavLM y XLS-R.

## Enlaces

- Hugging Face: https://huggingface.co/PhuocICT/vietnamese-sqa-dl20261-checkpoints
- Demo interactiva (Hugging Face Space): https://huggingface.co/spaces/PhuocICT/vietnamese-sqa-dl20261
- Código fuente y Docker: https://github.com/PhuocICTHust/introdl20261-vietnamese-sqa
