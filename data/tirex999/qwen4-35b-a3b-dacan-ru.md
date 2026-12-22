# tirex999/Qwen4-35B-A3B-DACAN-RU

## Resumen
Qwen4-35B-A3B-DACAN-RU es una cuantización GGUF del modelo MoE Qwen4-35B-A3B (desarrollado por Qwen) publicada por el usuario tirex999, pensada para ejecutarse con el motor DACAN en GPUs de consumo. El modelo base es un transformer disperso (MoE) de 40 capas con 256 expertos enrutados y top-8 activos, con un total de 55.518.096.512 parámetros según los metadatos del Hub, y ventana de contexto no disponible en la información proporcionada.

La particularidad de esta variante es que la matriz de salida (`output.weight` / lm_head) ya lleva fusionada la Russian-Fix-LoRA de 0xHgageface (rank 1, alpha 1.0, coeficiente 1.0), aplicada en FP32 sobre la cabeza BF16 original y recuantizada después a Q8_0. El resto de tensores es byte-idéntico a la cuantización base `tirex999/Qwen4-35B-A3B-DACAN`: expertos NVFP4 con escalas FP32, PLE en Q8_0 y tensores densos en Q8_0/BF16/F16/F32.

Es relevante para quienes quieren ejecutar un MoE grande en hardware modesto (el autor reporta 134,7–139,7 tok/s de decodificación en 2× RTX 2080 Ti de 22 GB) con respuestas en ruso mejoradas, a costa de posibles desplazamientos en respuestas multilingües y en el formato de llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados, top-8 activos); arquitectura `qwen4exp` en el motor DACAN |
| Parametros totales | 55.518.096.512 (metadatos del Hub) |
| Parametros activos | no disponible (top-8 de 256 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos NVFP4 con escalas FP32; PLE Q8_0; tensores densos Q8_0, BF16, F16 y F32; cabeza de salida Q8_0 |
| Idiomas soportados | ru, en |
| Licencia | Apache 2.0 (base y cuantización); expertos NVFP4 bajo NVIDIA Open Model License; adaptador LoRA bajo los términos de su propia model card |
| Formato de pesos | GGUF (2 shards: `Qwen4-35B-A3B-Swift-NVFP4-Q8_0-00001-of-00002.gguf` y `...-00002-of-00002.gguf`), más `pack/`, `mtp-q2/`, `mmproj/`, `mtp-q8-small/`, `mtp-draft-vocab.bin` y ficheros de tokenizer/configuración |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, de los cuales se activan los 8 principales (top-8). La cuantización DACAN almacena los expertos en NVFP4 con escalas en FP32, el módulo PLE en Q8_0 y el resto de tensores densos en Q8_0, BF16, F16 o F32 según `quant-types.json`. El repositorio incluye además artefactos de decodificación especulativa: cabezas MTP (`mtp-q2/`, `mtp-q8-small/`) y un vocabulario borrador (`mtp-draft-vocab.bin`).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La única modificación respecto a la cuantización base es la fusión de la Russian-Fix-LoRA en la cabeza de salida: el producto externo `B × A` de rango 1 se sumó en FP32 a las filas originales y el resultado se cuantizó a Q8_0. El registro de compilación (`RU-build.json`) documenta que 213.844 filas cambiaron (431.942.256 bytes), 34.476 filas tienen delta cero y 24.614.398.944 bytes del shard 1 quedaron intactos; la compilación de control sin corrección reprodujo la cabeza base byte a byte (`baseline_mismatch_bytes: 0`). El L2 relativo pasa de 0,005566 (cabeza base) a 0,005610 (cabeza RU), con un delta de 0,032428.

## Capacidades
- Generación de texto conversacional en ruso e inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código: no hay evaluación publicada en la información disponible, pero el modelo base es de propósito general.
- Soporte de tool calling / function calling: el autor advierte de que la fusión del adaptador puede provocar desplazamientos en el formato de las llamadas a herramientas.
- Capacidades multilingües limitadas a ru y en según los metadatos; el autor señala posibles cambios en respuestas multilingües tras la fusión.
- Decodificación especulativa mediante cabezas MTP incluidas en el repositorio (`mtp-q2/`, `mtp-q8-small/`, `mtp-draft-vocab.bin`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de visión: el repositorio incluye `mmproj/`, pero no se detalla en la información disponible qué capacidades multimodales habilita.

## Casos de uso
- Asistente conversacional en ruso: el modelo incorpora la corrección Russian-Fix-LoRA en la cabeza de salida, por lo que es adecuado para chat multi-turno en ruso sin necesidad de adjuntar el adaptador por separado.
- Despliegue en hardware de consumo: con expertos NVFP4 y tensores densos en Q8_0, el autor lo ejecuta en 2× RTX 2080 Ti de 22 GB con 134,7–139,7 tok/s de decodificación, lo que permite servir un MoE de 55.500 millones de parámetros en estaciones de trabajo con GPUs antiguas.
- Procesamiento de prompts largos: el prefill medido de 3.652,6 tok/s (40.790 tokens en 11,2 s) lo hace viable para tareas de resumen o análisis de documentos extensos, siempre que se confirme la ventana de contexto real del modelo base.
- Generación de código con llamadas a herramientas: al soportar tool calling, puede integrarse en pipelines de agentes, aunque deben validarse los formatos de llamada tras la fusión del adaptador.
- Inferencia de baja latencia con decodificación especulativa: las cabezas MTP incluidas permiten acelerar la generación en el motor DACAN sin entrenar un modelo borrador adicional.
- Evaluación e investigación de cuantizaciones NVFP4: el repositorio documenta el proceso de compilación byte a byte (`RU-build.json`, `SHA256SUMS`), lo que lo convierte en una referencia reproducible para estudiar el impacto de fusionar adaptadores de rango 1 en cabezas cuantizadas.
- Servicio compatible con endpoints: el tag `endpoints_compatible` facilita su exposición mediante infraestructura de inferencia gestionada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta mediciones de rendimiento del motor en su banco de pruebas:

| Metrica | Base `Qwen4-35B-A3B-DACAN` | Esta variante (`-RU`) |
|---|---|---|
| Decodificacion | 133,0 tok/s | 134,7–139,7 tok/s |
| Prefill | 3.660,0 tok/s | 3.652,6 tok/s (40.790 tokens en 11,2 s) |
| Hardware | 2× RTX 2080 Ti 22 GB, CUDA 13, un usuario | 2× RTX 2080 Ti 22 GB, CUDA 13, un usuario |

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 45,9 GB en disco; el autor lo ejecuta en 2× RTX 2080 Ti de 22 GB (44 GB en total), por lo que se necesita aproximadamente esa cantidad de VRAM para cargar los pesos completos.
- GPU recomendadas: el autor valida 2× RTX 2080 Ti de 22 GB; no se proporcionan mediciones para A100, H100 ni otras GPUs.
- GPU de consumo: sí cabe en configuraciones de doble GPU de consumo con 22 GB cada una; no hay datos sobre si cabe en una única GPU de consumo.
- Opciones de despliegue: motor DACAN con arquitectura `qwen4exp` y tokenizer `qwen4`, pasando `pack/` y el primer GGUF como `--native` y `--ple-gguf`; cabeza MTP en `mtp-q8-small/`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: decodificación de 134,7–139,7 tok/s y prefill de 3.652,6 tok/s en el banco de pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tirex999/Qwen4-35B-A3B-DACAN-RU` (este) | 55.518.096.512 (MoE top-8/256) | no disponible | 134,7–139,7 tok/s decodificación en 2× RTX 2080 Ti | Apache 2.0 (expertos NVFP4: NVIDIA Open Model License) | Hugging Face, GGUF |
| `tirex999/Qwen4-35B-A3B-DACAN` (base cuantizada) | 55.518.096.512 | no disponible | 133,0 tok/s decodificación, 3.660,0 tok/s prefill | Apache 2.0 | Hugging Face, GGUF |
| `Qwen/Qwen4-35B-A3B` (modelo original) | 55.518.096.512 | no disponible | no disponible | Apache 2.0 | Hugging Face, safetensors |

La diferencia entre esta variante y la cuantización base es únicamente la cabeza de salida con la LoRA rusa fusionada; el resto de tensores es byte-idéntico.

## Limitaciones y advertencias
- La LoRA ya está fusionada en `output.weight`: no debe volver a adjuntarse el adaptador Russian-Fix-LoRA.
- El autor advierte de posibles desplazamientos en respuestas multilingües y en el formato de llamadas a herramientas tras la fusión; conviene validar estos comportamientos antes de usar el modelo en producción.
- Riesgo de alucinación: no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas soportados limitados a ruso e inglés según los metadatos; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no disponible en la información proporcionada; debe consultarse la model card del modelo base antes de planificar cargas de contexto largo.
- Restricciones de licencia: la cuantización y el modelo base son Apache 2.0, pero los expertos NVFP4 están bajo NVIDIA Open Model License y el adaptador LoRA bajo los términos de su propia model card; es necesario revisar ambas para uso comercial.
- Requiere el motor DACAN (`qwen4exp`); no hay evidencia en la información disponible de que los pesos funcionen con otros runners GGUF estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.
- El repositorio incluye direcciones de donación en la model card; no afectan al uso técnico del modelo, pero conviene tenerlas en cuenta al citar la fuente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tirex999/Qwen4-35B-A3B-DACAN-RU
- Cuantización base: https://huggingface.co/tirex999/Qwen4-35B-A3B-DACAN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- Motor DACAN: https://github.com/tirex999/DACAN
- Repositorio de soporte del autor: https://github.com/tirex999/2x2080ti-nvlink-44gb
- Ficheros de la cuantización: `quant-types.json`, `quantization.json`, `RU-build.json`, `RU.md`, `SHA256SUMS`, `LICENSE` (en el repositorio de Hugging Face)
