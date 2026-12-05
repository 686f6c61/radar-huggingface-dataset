# Soundsus/Qwen4-35B-A3B-Heretic-V2-DenseOnly-1.5x-exl3-5.13bpw-H6-NG8

## Resumen

Esta ficha describe una cuantización comunitaria en formato EXL3 del modelo `Soundsus/Qwen4-35B-A3B-Heretic-V2-DenseOnly-1.5x-merge`, un derivado del Qwen4-35B-A3B de Alibaba sometido a un proceso de abliteración (eliminación de direcciones de rechazo) mediante el framework Heretic y posteriormente fusionado con una variante "DenseOnly" a escala 1.5x. El resultado es un modelo de arquitectura `Qwen4MoeForConditionalGeneration` con 40 capas, mezcla de expertos (256 expertos, 8 activos) y atención híbrida que combina Gated DeltaNet con atención dispersa.

La cuantización la firma el usuario Soundsus y sigue la receta publicada por turboderp `5.13bpw_h6_ng8` para exllamav3, con una asignación de bits por tensor que reserva 5 bits para los expertos enrutados y el MTP, 8 bits para atención, expertos compartidos y tabla n-gram, y 6 bits para `lm_head` y la torre de visión. El resultado ocupa unos 43 GiB, de los cuales aproximadamente 21 GiB corresponden a la tabla de embeddings n-gram (K=8).

Es relevante por dos motivos: por un lado, demuestra que es posible servir un modelo MoE multimodal de gran tamaño en hardware de consumo (dos RTX 4060 Ti de 16 GB más 61 GB de RAM) con velocidades de generación de 67-74 tok/s gracias al decodificado especulativo MTP; por otro, ilustra las tensiones del ecosistema de cuantizaciones comunitarias, donde la receta se replica pero el corpus de calibración no, por lo que la equivalencia con el original es aproximada y no bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration` (MoE híbrida: Gated DeltaNet + atención dispersa, 40 capas) |
| Parametros totales | 12.504.014.464 (según safetensors del repo cuantizado; el modelo base nominal es 35B-A3B) |
| Parametros activos | 8 de 256 expertos por token (A3B nominal) |
| Longitud de contexto | Entrenado para 1.048.576 tokens; verificado en servicio a 262.144 con caché Q8 |
| Tipos de cuantizacion | EXL3 5.13 bpw (5.1265 real); expertos enrutados y MTP a 5 bpw, atención/lineal/shared experts/n-gram a 8 bpw, `lm_head` y visión a 6 bpw |
| Idiomas soportados | Inglés (según model card y metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, requiere exllamav3 ≥ 1.7.0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que combina capas de atención lineal Gated DeltaNet con capas de atención dispersa, 256 expertos enrutados de los cuales se activan 8 por token, y un `hc_count` de 4. Incluye además una tabla de embeddings n-gram de 20.500 millones de filas (PLE, *prompt lookup embedding*) con K=8 y 128 dimensiones por vector, que actúa como memoria asociativa de n-gramas y que en esta cuantización se almacena a 8 bits por peso.

Sobre el modelo original se aplicó primero una abliteración con Heretic (V1) y después una fusión con una variante DenseOnly escalada a 1.5x (V2), que da nombre al merge. Esta cuantización EXL3 añade además los 31 tensores `mtp.*` procedentes del `Qwen/Qwen4-35B-A3B` original, ya que la release Heretic los omite. La calibración no es la de turboderp (su traza no está publicada): se construyó un conjunto local de 384 × 4096 tokens combinando datos incluidos y un suplemento de WikiText-103, por lo que la calidad es comparable pero no idéntica a la del quant de referencia. El cuantizador es exllamav3 1.7.0 con codebook `mul1` y `out_scales auto`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens verificados en servicio, 1.048.576 en entrenamiento).
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de visión de 27 bloques más merger cuantizada a 6 bpw.
- Razonamiento con modo explícito (`--reasoning true` en el ejemplo de despliegue).
- Tool calling / function calling, con formato de herramientas `qwen3_coder` en la configuración de ejemplo.
- Decodificación especulativa mediante cabezal MTP (draft de 3 tokens, 43-51% de aceptación medida).
- Capacidades multilingües limitadas al inglés según la model card.
- Al ser un modelo abliterado, no aplica rechazos por contenido en la misma medida que el base, lo que puede ser deseable para investigación pero arriesgado en producción.

## Casos de uso

- Investigación sobre abliteración y alineación: permite estudiar empíricamente cómo afecta la eliminación de direcciones de rechazo a la calidad general y a la seguridad del modelo, comparando contra el Qwen4-35B-A3B original.
- Servicio de chat multimodal en hardware de consumo: con dos RTX 4060 Ti de 16 GB y 61 GB de RAM se obtienen 67-74 tok/s de generación, suficiente para prototipos de asistentes con entrada de imagen.
- Procesamiento de documentos largos: la ventana de 262.144 tokens verificada permite resumir o extraer información de contratos, informes o expedientes completos en una sola pasada.
- Generación de código en pipelines internos: el soporte de tool calling con formato `qwen3_coder` y el modo razonamiento lo hacen apto para agentes de refactorización o generación de tests en entornos controlados.
- Agentes multi-paso: la combinación de contexto largo, tool calling y decodificación especulativa permite cadenas de razonamiento y llamadas a herramientas con latencia aceptable en local.
- Experimentación con cuantización EXL3: el repo incluye la receta `recipe_5.13bpw_h6_ng8.yaml` y el conjunto de calibración `cal_data_384x4096.safetensors`, lo que facilita reproducir y comparar asignaciones de bits.
- Análisis de imágenes en local: la torre de visión a 6 bpw permite clasificación, descripción y extracción de información de capturas o fotografías sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de servicio medidas en el hardware de referencia (2× RTX 4060 Ti 16 GB + 61 GB RAM):

| Metrica | Resultado |
|---|---|
| Tiempo de carga | 13-15 s |
| VRAM en reposo | 15,1 GiB + 13,0 GiB |
| Pico (prefill de 15,6k tokens) | 15,7 GiB + 13,5 GiB |
| Prefill | 2.700-4.500 tok/s |
| Generación | 67-74 tok/s (MTP draft 3, aceptación 43-51%) |

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa unos 43 GiB, pero la tabla n-gram (21 GiB) puede transmitirse desde disco o residir en RAM; con `--ngram-ram true` se necesitan unos 21 GB de RAM libres adicionales.
- Configuración mínima medida: 2× RTX 4060 Ti de 16 GB (15,1 + 13,0 GiB en reposo) más 61 GB de RAM del sistema.
- GPU recomendadas: para el modelo completo sin offload, una A100 80 GB o H100 80 GB; en consumer, dos RTX 4090 de 24 GB o dos RTX 4060 Ti de 16 GB con reparto `--gpu-split`.
- Offload de expertos: `--cpu-moe-offload-layers N` mueve aproximadamente 0,5 GiB de expertos por capa a RAM del sistema, permitiendo configuraciones con menos VRAM a costa de latencia.
- Opciones de despliegue: exclusivamente exllamav3 ≥ 1.7.0 (TabbyAPI o el servidor propio de exllamav3). No hay GGUF ni soporte para llama.cpp, Ollama o vLLM en este repo.
- Latencia y throughput: 2.700-4.500 tok/s de prefill y 67-74 tok/s de generación en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (EXL3 5.13 bpw) | 12,5B en safetensors (35B-A3B nominal) | 1.048.576 entrenado / 262.144 verificado | EXL3 safetensors | Apache-2.0 | Cuantización comunitaria, abliterada, multimodal |
| `Soundsus/Qwen4-35B-A3B-Heretic-V2-DenseOnly-1.5x-merge` | 35B-A3B nominal | 1.048.576 | safetensors (bf16/fp16 presumiblemente) | Apache-2.0 | Modelo base del quant, sin cuantizar, mayor huella de VRAM |
| `synthetic0x/Qwen4-35B-A3B-Heretic` (V1) | 35B-A3B nominal | no disponible | safetensors | Apache-2.0 | Primera versión de la abliteración, sin fusión DenseOnly |
| `Qwen/Qwen4-35B-A3B` | 35B-A3B | 1.048.576 | safetensors | Apache-2.0 | Modelo original de Alibaba, sin abliterar, referencia de calidad y seguridad |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterado: la eliminación de direcciones de rechazo puede aumentar la probabilidad de contenido inseguro, ofensivo o inexacto; la propia model card advierte de ello.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización; el modo razonamiento no garantiza corrección factual.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está verificado y probablemente sea deficiente.
- La cuantización no es bit a bit equivalente al quant de referencia de turboderp: el corpus de calibración es distinto (384 × 4096 local frente a la traza no publicada), por lo que la calidad puede diferir.
- Requiere exllamav3 ≥ 1.7.0 con soporte `qwen4_exp`; no es portable a otros motores de inferencia sin reconversión.
- El modelo base fusionado (1.5x DenseOnly) es un experimento comunitario sin evaluación publicada; no hay garantía de que la fusión preserve las capacidades del Qwen4 original.
- La licencia Apache-2.0 permite uso comercial, pero las herramientas de abliteración (Heretic) están bajo AGPL-3.0; el uso del modelo resultante no queda cubierto por esa licencia, aunque conviene revisar la cadena de derivación.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes independientes de calidad.
- El pipeline declarado es `image-text-to-text`, pero la evaluación de la torre de visión a 6 bpw no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soundsus/Qwen4-35B-A3B-Heretic-V2-DenseOnly-1.5x-exl3-5.13bpw-H6-NG8
- Modelo base del quant: https://huggingface.co/Soundsus/Qwen4-35B-A3B-Heretic-V2-DenseOnly-1.5x-merge
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abliteración V1: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Repositorio de la suite de evaluación Heretic para Qwen4: https://github.com/synthetic0x/heretic-qwen4
- Framework Heretic: https://github.com/p-e-w/heretic
- exllamav3: https://github.com/turboderp-org/exllamav3
