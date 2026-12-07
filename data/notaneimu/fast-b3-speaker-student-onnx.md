# notaneimu/fast-b3-speaker-student-onnx

## Resumen

Fast B3 Speaker Student (ONNX) es un modelo de extracción de embeddings de hablante desarrollado por el usuario notaneimu. Se trata de un estudiante convolucional destilado para aproximar el espacio de embeddings de ReDimNet2-B3, lo que permite codificar consultas de audio cortas (de 1 a 5 segundos) y compararlas rápidamente contra inscripciones (enrollments) ya existentes en el espacio B3 mediante similitud de coseno.

El modelo parte del encoder convolucional 1D TitaNet-S de NVIDIA y aplica tres modificaciones: un promediado temporal que limita la entrada a 160 frames, ocho mapas de atención compartidos en lugar de pooling de atención por canal, y una proyección aprendida de 192 dimensiones entrenada conjuntamente con el encoder mediante destilación del espacio B3. El resultado se exporta a ONNX (opset 17, 22,3 MB en FP32) y se ejecuta con ONNX Runtime sin necesidad de PyTorch ni NeMo.

Su relevancia radica en el rendimiento en CPU: aproximadamente 4,6 ms para 3 segundos de audio en el hardware medido, unas 11 veces más rápido que el modelo B3 original en esa misma duración. La contrapartida es una pérdida de precisión, especialmente en audio corto, por lo que el autor lo orienta a voz de un solo hablante y a escenarios donde la latencia de codificación de consultas es crítica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN 1D convolucional (TitaNet-S modificado) con atención compartida |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada limitada a 160 frames (1–5 s de audio) |
| Tipos de cuantización | FP32 (ONNX); no se documentan otras |
| Idiomas soportados | no disponible (modelo acústico independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17); checkpoint PyTorch (`clip_only_best.pt`) |

## Arquitectura y entrenamiento

El modelo es un estudiante convolucional construido sobre el encoder TitaNet-S 1D depthwise de NVIDIA. Respecto al original introduce tres cambios: un promediado de área temporal que limita la entrada a 160 frames pero retiene contribuciones de todo el clip, ocho mapas de atención compartidos que sustituyen el pooling de atención por canal, y una proyección lineal aprendida de 192 dimensiones que reemplaza el mapeo de embedding nativo. La exportación a ONNX pliega la normalización, fusiona las convoluciones finales y reescribe algebraicamente los bloques squeeze-excitation para mantener equivalencia.

El entrenamiento se basa en destilación de embeddings hacia el espacio de ReDimNet2-B3 (variante `lm`, `vb2+vox2+cnc2_v0`), usando VoxCeleb, Common Voice y LibriSpeech. El checkpoint publicado corresponde a la actualización 4.000 e incluye pesos, configuración de entrenamiento y métricas de desarrollo, pero no estado del optimizador ni datos de entrenamiento. No se documentan detalles sobre número de tokens, composición exacta del dataset ni uso de RLHF/DPO (no aplicable a este tipo de modelo).

## Capacidades

- Extracción de embeddings de hablante: genera un vector de 192 dimensiones por clip de audio.
- Verificación de hablante: calcula similitud de coseno entre una consulta y una inscripción B3 existente.
- Compatibilidad con inscripciones ReDimNet2-B3 preexistentes, lo que permite reutilizar enrollments sin reindexar.
- Procesamiento de audio corto: diseñado para clips de 1 a 5 segundos.
- Inferencia ligera en CPU mediante ONNX Runtime, sin dependencias de PyTorch ni NeMo.
- Normalización L2 integrada en el wrapper de Python incluido.
- No soporta tool calling, agentes, generación de texto, visión ni audio más allá de embeddings de hablante.

## Casos de uso

- Verificación de hablante en dispositivos de borde: al ejecutarse en CPU con latencias de milisegundos, puede integrarse en sistemas embebidos o pasarelas sin GPU para autenticación por voz.
- Deduplicación de hablantes en pipelines de transcripción: codificar segmentos cortos y agrupar por similitud de coseno para etiquetar hablantes en reuniones o podcasts.
- Enrolamiento rápido en asistentes de voz: comparar la consulta contra inscripciones B3 ya existentes sin recalcular el lado del enrollment.
- Control de acceso telefónico: verificar la identidad del interlocutor en llamadas cortas donde la latencia importa más que la precisión máxima.
- Moderación y análisis de contenido: filtrar o agrupar clips de audio por hablante en plataformas con grandes volúmenes y recursos de CPU limitados.
- Preprocesado en pipelines de diarización: generar embeddings de consulta rápidos que alimenten un clustering posterior, reservando el modelo B3 completo para tareas de mayor exigencia.
- Prototipado e investigación: disponer de un extractor rápido y ligero para experimentar con umbrales y validaciones antes de desplegar modelos más pesados.

## Benchmarks y rendimiento

Rendimiento en CPU (milisegundos, mediana en caliente; Ryzen 9 5950X, WSL2, ONNX Runtime 1.31.1, 4 hilos intra-op / 1 inter-op, batch 1):

| Modelo | 1 s | 2 s | 3 s | 4 s | 5 s |
|---|---:|---:|---:|---:|---:|
| Este modelo | 2,82–3,17 | 4,32–4,35 | 4,59–4,61 | 4,84–4,87 | 5,11 |
| B0 original | 5,82–7,58 | 7,94–7,97 | 10,83–10,84 | 13,81–13,90 | 16,72–16,76 |
| B3 original | 18,08–18,18 | 33,85–33,90 | 50,60–50,83 | 69,41–70,00 | 92,26–92,52 |

Precisión (EER %, menor es mejor):

| Dataset | Modelo | 1 s | 2 s | 3 s | 4 s | 5 s |
|---|---|---:|---:|---:|---:|---:|
| VoxCeleb subset | Este modelo | 9,92 | 4,06 | 4,00 | 4,00 | 4,00 |
| VoxCeleb subset | B0 | 12,00 | 5,61 | 4,00 | 4,00 | 3,73 |
| VoxCeleb subset | B3 | 6,00 | 2,00 | 2,00 | 2,00 | 2,00 |
| Common Voice subset | Este modelo | 4,00 | 2,25 | 2,10 | 2,00 | 2,08 |
| Common Voice subset | B0 | 6,00 | 3,19 | 3,00 | 2,00 | 2,00 |
| Common Voice subset | B3 | 2,98 | 2,05 | 2,00 | 2,00 | 2,00 |
| LibriSpeech | Este modelo | 1,60 | 0,40 | 0,40 | 0,40 | 0,40 |
| LibriSpeech | B0 | 1,60 | 0,43 | 0,34 | 0,09 | 0,10 |
| LibriSpeech | B3 | 0,32 | 0,01 | 0,00 | 0,00 | 0,00 |
| YouTube meetings | Este modelo | 9,08 | 4,08 | 3,11 | 3,00 | 2,97 |
| YouTube meetings | B0 | 8,67 | 3,45 | 2,12 | 2,00 | 1,60 |
| YouTube meetings | B3 | 5,19 | 1,72 | 0,97 | 0,79 | 0,67 |

Los subconjuntos de evaluación son pequeños (50 consultas de VoxCeleb, 100 de Common Voice, 250 de LibriSpeech con 25 hablantes inscritos; reuniones con tres grabaciones y 35 hablantes). Las puntuaciones de reuniones se miden contra etiquetas automáticas.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU. En GPU el consumo es despreciable (22,3 MB de pesos).
- GPU recomendadas: no documentadas; cualquier GPU con soporte ONNX Runtime puede ejecutarlo, pero el caso de uso principal es CPU.
- CPU: Ryzen 9 5950X como referencia. Con 1 hilo, 3 s de audio tardan unos 13,0 ms; con 2 hilos, unos 7,4 ms.
- Cabe en cualquier hardware consumer: el tamaño del modelo (22,3 MB) es mínimo.
- Despliegue: ONNX Runtime (CPU o GPU); el repositorio incluye `inference.py` y `requirements.txt`.
- Latencia: aproximadamente 4,6 ms para 3 s de audio con 4 hilos intra-op en el hardware medido, incluyendo extracción de features y normalización.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Compatibilidad B3 | Latencia 3 s (CPU) | Licencia |
|---|---|---|---|---|---|
| Este modelo | CNN destilada | 192-D | Sí | 4,59–4,61 ms | Apache-2.0 |
| ReDimNet2-B3 original | Red completa | 192-D | Nativa | 50,60–50,83 ms | no disponible en la información |
| B0 original | Red completa | no disponible | No | 10,83–10,84 ms | no disponible en la información |
| TitaNet-S (NVIDIA) | CNN 1D | no disponible | No | no disponible | no disponible en la información |

## Limitaciones y advertencias

- El modelo sacrifica precisión por velocidad; el EER es notablemente peor que B3 en audio corto (por ejemplo, 9,92 % frente a 6,00 % en VoxCeleb a 1 s).
- Orientado a voz de un solo hablante; no se ha validado con hablantes solapados.
- No se ha establecido el reconocimiento a partir de una o dos palabras ni con salida natural de VAD.
- La compatibilidad con B3 exige inscripciones de ReDimNet2-B3 en la variante exacta (`lm`, `vb2+vox2+cnc2_v0`); la coincidencia de dimensión no garantiza compatibilidad.
- Los umbrales de decisión deben calibrarse con audio de validación propio para cada aplicación.
- Las evaluaciones se basan en subconjuntos pequeños y, en reuniones, en etiquetas automáticas; no son listas oficiales de benchmark.
- No se documentan sesgos demográficos ni de idioma; al ser un modelo acústico, el rendimiento puede variar según la lengua y las condiciones de grabación.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de atribución a NVIDIA TitaNet-S y ReDimNet2-B3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notaneimu/fast-b3-speaker-student-onnx
- TitaNet-S de NVIDIA: https://catalog.ngc.nvidia.com/orgs/nvidia/nemo/models/titanet_small/-
- ReDimNet2: https://github.com/PalabraAI/redimnet2
- Resultados de calidad completos: `evaluation.json` (en el repositorio)
- Comparativas CSV: `evaluation.csv` (en el repositorio)
- Detalles de tiempos en CPU: `benchmark_results.json` (en el repositorio)
- Checkpoint PyTorch: `pytorch/clip_only_best.pt` (en el repositorio)
