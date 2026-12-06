# Starw1/Qwen3.8-27B-absolute-heresy-W4A16

## Resumen

Qwen3.8-27B-absolute-heresy-W4A16 es una cuantizacion de 4 bits del modelo multimodal MuXodious/Qwen3.8-27B-absolute-heresy, publicada por el usuario Starw1. Se trata de un derivado comunitario construido sobre la familia Qwen3.5, con pipeline image-text-to-text, es decir, acepta entradas de texto e imagen y genera texto. El modelo base pertenece a la clase de 27B parametros y esta empaquetado en formato compressed-tensors con esquema W4A16 (pesos enteros de 4 bits, activaciones en 16 bits).

El objetivo declarado del autor es habilitar inferencia en una unica GPU de 24 GB (RTX 3090), reduciendo el peso en disco a 15,79 GB (14,71 GiB) y dejando margen para la cache KV, activaciones y graficas CUDA. La cuantizacion se realizo con AutoRound, simetrica, con group_size=128 y empaquetado quantized, manteniendo el torre de vision en bf16 para preservar la comprension de imagenes.

Es relevante ahora porque demuestra el patron habitual de la comunidad: adaptar modelos multimodales de ~28B a hardware de consumo mediante cuantizacion de solo pesos y decodificacion especulativa con pesos MTP incluidos. No obstante, es un artefacto derivado: no documenta arquitectura, entrenamiento ni licencia propios, y remite a la model card del modelo fuente para esos detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), vision tower en bf16; detalles no disponibles |
| Parametros totales | 27.991.143.152 (~28B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 140.000 tokens en la configuracion de servicio vLLM sugerida; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | W4A16: pesos int4, activaciones 16 bits; AutoRound simetrico, group_size=128, pack-quantized; vision tower en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con compressed-tensors (quant_method: compressed-tensors) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada: la model card de esta cuantizacion remite explicitamente al modelo fuente para arquitectura, entrenamiento y licencia. Por los tags y el pipeline se deduce una arquitectura transformer con torre de vision (image-text-to-text) y pesos MTP (multi-token prediction) para decodificacion especulativa. El numero de parametros reales en safetensors es 27.991.143.152.

El proceso de cuantizacion si esta documentado: AutoRound con esquema W4A16, simetrico, group_size=128 y empaquetado pack-quantized en compressed-tensors, ejecutado con el script del repositorio syv-ai/qwen38-27b-rtx3090 (carpeta single-user). Los bloques visuales se incluyen en la lista ignore de la cuantizacion, de modo que la torre de vision permanece en bf16. No hay datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes: pipeline image-text-to-text con torre de vision preservada en bf16.
- Decodificacion especulativa mediante pesos MTP incluidos, con hasta 5 tokens especulativos por paso segun la configuracion sugerida.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en vLLM.

## Casos de uso

- Analisis de documentos con imagenes en una sola GPU de 24 GB: el modelo puede procesar hasta 4 imagenes por prompt (limit-mm-per-prompt image=4) junto con texto, adecuado para extraer datos de facturas, capturas o diagramas en estaciones de trabajo con RTX 3090.
- Asistente conversacional de contexto largo: con max-model-len 140000 y cache KV en fp8, permite mantener conversaciones o resumir documentos extensos sin truncar, en un unico equipo.
- Prototipado de aplicaciones multimodales: al caber en 24 GB, sirve para validar pipelines de image-text-to-text en local antes de migrar a modelos mayores o a infraestructura cloud.
- Descripcion y etiquetado de imagenes a escala moderada: la torre de vision en bf16 evita la perdida de calidad que sufriria si se cuantizara, lo que lo hace util para generar metadatos o alt-text.
- Inferencia de bajo coste con vLLM: la decodificacion especulativa MTP con 5 tokens reduce la latencia por token en comparacion con decodificacion autoregresiva estandar, util para servicios interactivos.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de W4A16 AutoRound frente al modelo base en tareas de vision y texto, dentro de un banco de pruebas interno.
- Despliegue en entornos con restricciones de VRAM: al ocupar ~14,71 GiB de pesos, deja espacio para cache KV y graficas CUDA, lo que permite servir el modelo en una sola tarjeta consumer de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~14,71 GiB solo para pesos; el resto de la VRAM se destina a cache KV (fp8), activaciones y graficas CUDA.
- GPU objetivo declarada: RTX 3090 de 24 GB, con --gpu-memory-utilization 0.97.
- Cabe en GPU consumer de 24 GB (RTX 3090, RTX 4090); en tarjetas de 16 GB no hay margen documentado para cache KV con contexto largo.
- GPU profesionales: A100 y H100 son compatibles por memoria, aunque el modelo esta optimizado para una sola tarjeta de 24 GB.
- Despliegue: vLLM con soporte de compressed-tensors y configuracion especulativa MTP; no se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa con 5 tokens MTP se ofrece como mecanismo de mejora, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Starw1/Qwen3.8-27B-absolute-heresy-W4A16 | ~28B | hasta 140.000 en config vLLM | W4A16 AutoRound, compressed-tensors | no disponible | Hugging Face, 88 descargas |
| MuXodious/Qwen3.8-27B-absolute-heresy (base) | ~27B | no disponible | bf16 (presumiblemente) | no disponible | Hugging Face |
| Otros modelos de la familia Qwen3.5 de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de especificaciones de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento del modelo base en dominios sensibles.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas para esta cuantizacion.
- La cuantizacion W4A16 puede degradar ligeramente la calidad frente al modelo base en tareas de razonamiento o codigo; no se aportan mediciones de esa perdida.
- Licencia no disponible: no se puede confirmar el uso comercial. Es imprescindible revisar la licencia del modelo fuente (MuXodious/Qwen3.8-27B-absolute-heresy) antes de cualquier despliegue en produccion.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- El contexto de 140.000 tokens es una configuracion de servicio sugerida, no necesariamente el contexto nativo del modelo; superar el limite real puede producir degradacion.
- Modelo derivado de un autor comunitario con 0 likes y 88 descargas: no hay garantia de mantenimiento, soporte ni reproducibilidad de la cuantizacion mas alla del script enlazado.
- La limitacion a 4 imagenes por prompt en la configuracion de ejemplo restringe casos de uso con muchas imagenes simultaneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Starw1/Qwen3.8-27B-absolute-heresy-W4A16
- Modelo base: https://huggingface.co/MuXodious/Qwen3.8-27B-absolute-heresy
- Script de cuantizacion: https://github.com/syv-ai/qwen38-27b-rtx3090/tree/main/single-user
