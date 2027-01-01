# tonythethompson/nemotron-3-diarization-onnx

## Resumen

Nemotron 3 Diarization (8-Speaker Streaming) — ONNX es un paquete de pesos en formato ONNX Runtime derivado del modelo `nvidia/Nemotron-3-Diarization`, exportado por el usuario `tonythethompson` mediante la herramienta `NVIDIA/din-deploy` (commit `6bd9a2a`, licencia Apache-2.0). El modelo resuelve el problema de la diarización de hablantes (*speaker diarization*) en flujo continuo, es decir, la segmentación de audio en turnos atribuidos a hasta ocho hablantes distintos, operando a 16 kHz mono con tramas de 10 ms.

La arquitectura subyacente es un *streaming SortFormer v3* de NVIDIA, un modelo cuya finalidad operativa es identificar hablantes y solapamientos en tiempo real, no la transcripción del contenido. El paquete incluye dos variantes: `default` (FP32, universal) y `windows-rtx` (FP16, para TensorRT-RTX en Windows), ambas con operaciones estándar (`opset-23 ai.onnx::Attention`, sin operaciones contribuidas de terceros).

Es relevante ahora porque permite desplegar diarización en tiempo real sobre CPU, DirectML y TensorRT-RTX 1.8.1 sin dependencias de operadores no estándar y con resultados consistentes entre proveedores. El tamaño del repositorio es de 0,6 GB y no se indican recuentos de parámetros ni longitud de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming SortFormer v3 (hasta 8 hablantes, tramas de 10 ms, 16 kHz mono) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesamiento en flujo con tramas de 10 ms) |
| Tipos de cuantizacion | FP32 (variante `default`), FP16 (variante `windows-rtx`) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | ONNX (`diarization.onnx` + `diarization.onnx.data`) |
| Modelo base | nvidia/Nemotron-3-Diarization (revisión `52a432672732425e4c19765b9fec9b5810e6f4ba`) |
| Exportador | NVIDIA/din-deploy @ `6bd9a2a` (Apache-2.0) |
| Biblioteca / runtime | onnxruntime |
| Opset | 23 (`ai.onnx::Attention`, sin operaciones contribuidas) |
| Tamaño del repositorio | 0,6 GB |
| Proveedores de ejecución | CPU, DirectML, TensorRT-RTX 1.8.1 |

## Arquitectura y entrenamiento

El modelo es un SortFormer v3 en modo *streaming*: procesa audio a 16 kHz en mono y emite decisiones de actividad y atribución de hablante en tramas de 10 ms, lo que corresponde a 100 tramas por segundo. Esta granularidad permite resolver turnos y solapamientos de hasta ocho hablantes concurrentes, con una salida estructurada de turnos de hablante (*speaker turns*). La arquitectura es propia del ecosistema de diarización de NVIDIA, y los pesos provienen del modelo base `nvidia/Nemotron-3-Diarization` en una revisión concreta fijada por el exportador.

El artefacto es una exportación ONNX mediante `NVIDIA/din-deploy` (ruta `asr/diarization/model_export`), por lo que no se añade entrenamiento adicional. Ambas variantes (`default` FP32 y `windows-rtx` FP16) se basan en `opset-23` y usan `ai.onnx::Attention` sin dependencias contribuidas; según la model card, producen turnos de hablante coincidentes en CPU, DirectML y TensorRT-RTX 1.8.1. No se indica en la información disponible el volumen de datos de entrenamiento, su composición, ni si hubo fases de ajuste (RLHF, DPO u otras). Tampoco se indica si se aplicó cuantización posterior a ONNX.

## Capacidades

- Diarización de hablantes en *streaming*: asignación de tramas de 10 ms a hablantes individuales.
- Soporte de hasta ocho hablantes simultáneos.
- Procesamiento de audio a 16 kHz mono con salida de turnos de hablante (*speaker turns*).
- Detección de actividad de voz (*voice activity detection*) en el pipeline `voice-activity-detection`.
- Ejecución homogénea entre proveedores: resultados consistentes entre CPU, DirectML y TensorRT-RTX 1.8.1.
- Dos variantes de precisión: FP32 universal y FP16 específica para TensorRT-RTX en Windows.
- Sin dependencia de operaciones contribuidas: el grafo usa exclusivamente operaciones estándar (`opset-23`).
- No se reportan capacidades de transcripción, traducción, razonamiento, generación de texto ni soporte multilingüe en la información disponible.

## Casos de uso

- **Analítica de reuniones**: ingestión de audio de sala en 16 kHz mono y extracción de turnos de hablante para acompañar la transcripción (no incluida en este paquete) con etiquetas de quién habla y cuándo; el flujo permite emitir segmentos en tiempo real conforme llega el audio.
- **Pipelines de transcripción ASR**: módulo previo o paralelo a un sistema de reconocimiento de voz que etiqueta cada segmento con un identificador de hablante, útil en subtitulado automático y en la elaboración de actas con atribución.
- **Atención al cliente y grabaciones de soporte**: separación de interlocutor y agente en llamadas grabadas, con hasta ocho hablantes, para auditar guiones, medir tiempos de habla y generar estadísticas de intervención.
- **Kioscos y centros de contacto en tiempo real**: ejecución sobre CPU o DirectML donde no hay GPU dedicada, con tramas de 10 ms para construir un flujo de eventos de cambio de hablante que dispare avisos o registros.
- **Despliegue en Windows con GPU RTX**: uso de la variante `windows-rtx` FP16 sobre TensorRT-RTX 1.8.1 para equipos con RTX que requieran menor huella de memoria y mayor rendimiento que FP32.
- **Detección de solapamientos en entornos multiusuario**: identificación de turnos concurrentes de varios hablantes en salas, cabinas o paneles de debate con hasta ocho participantes.
- **Análisis forense y compliance**: segmentación de grabaciones de investigación con atribución de hablante y generación de un índice temporal por hablante para su posterior revisión manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo aporta la afirmación de equivalencia de resultados entre los tres proveedores de ejecución (CPU, DirectML y TensorRT-RTX 1.8.1) y las precisiones FP32/FP16, sin cifras de DER (diarization error rate), tasa de colisión ni latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,6 GB en total, lo que incluye las dos variantes de pesos.
- Variante `default` (FP32): ejecutable en CPU, DirectML y TensorRT-RTX; el mayor consumo de memoria corresponde a FP32.
- Variante `windows-rtx` (FP16): orientada a TensorRT-RTX en Windows, con menor huella de memoria que la FP32.
- GPU recomendadas: no se documenta una lista de GPU recomendadas; por los proveedores indicados, la ejecución acelerada en Windows se dirige a GPU RTX compatibles con TensorRT-RTX 1.8.1, y en el resto de entornos se usan DirectML o CPU.
- Cabe en GPU de consumo: sí, al menos las GPU RTX en Windows mediante la variante FP16; no se especifican modelos concretos (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: ONNX Runtime (CPU, DirectML, TensorRT-RTX), con la librería declarada `onnxruntime`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput: no disponibles; el diseño procesa tramas de 10 ms en flujo, pero no hay cifras publicadas de tiempo real factor (*RTF*) ni throughput.

## Comparativa con modelos similares

| Modelo | Arquitectura | Hablantes | Contexto / flujo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tonythethompson/nemotron-3-diarization-onnx | Streaming SortFormer v3 (ONNX) | Hasta 8 | Flujo en tramas de 10 ms, 16 kHz mono | OpenMDW-1.1 | ONNX Runtime (CPU, DirectML, TensorRT-RTX) |
| nvidia/Nemotron-3-Diarization | SortFormer v3 (modelo original) | Hasta 8 | Misma arquitectura base, sin exportar | OpenMDW-1.1 | Pesos originales de NVIDIA |
| Alternativas de diarización en ONNX | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye mediciones comparativas de rendimiento entre este paquete ONNX y el modelo original ni frente a otras implementaciones de diarización. El único comparador respaldado por los datos es el propio modelo base de NVIDIA, del que este paquete es una exportación fijada a una revisión concreta.

## Limitaciones y advertencias

- No se dispone de datos sobre sesgos, idiomas soportados ni error de diarización medido; no hay garantía documentada de precisión por idioma o dominio.
- La licencia OpenMDW-1.1 no es una licencia permisiva estándar; cualquier uso comercial debe revisarse contra `LICENSE.OpenMDW-1.1` y `NOTICE.md`, incluidos los términos que se transmiten al derivado ONNX.
- El paquete no incluye transcripción de voz ni reconocimiento de contenido: solo asigna tramas de audio a hablantes. Cualquier tarea completa de transcripción con etiquetas requiere un modelo ASR independiente.
- La diarización streaming con tramas de 10 ms puede sufrir cortes o cambios de hablante en proximidad a solapamientos y silencios; no se documenta ningún mecanismo de suavizado temporal ni umbrales recomendados.
- La variante FP16 está limitada a TensorRT-RTX en Windows; en CPU o DirectML debe usarse la variante FP32, lo que puede implicar mayor consumo de memoria.
- No hay resultados publicados de benchmarks que permitan cuantificar el error ni compararlo con alternativas; cualquier decisión de producción debe pasar por una evaluación propia sobre el dominio objetivo.
- El número de descargas y likes del repositorio es 0, por lo que no constituye un indicador de validación comunitaria; la procedencia del artefacto queda atada al exportador indicado (commit `6bd9a2a`).

## Enlaces

- [Repositorio Hugging Face del paquete ONNX](https://huggingface.co/tonythethompson/nemotron-3-diarization-onnx)
- [Modelo base nvidia/Nemotron-3-Diarization](https://huggingface.co/nvidia/Nemotron-3-Diarization)
- [Exportador NVIDIA/din-deploy](https://github.com/NVIDIA/din-deploy)
- [Licencia OpenMDW-1.1](https://huggingface.co/tonythethompson/nemotron-3-diarization-onnx/blob/main/LICENSE.OpenMDW-1.1)
