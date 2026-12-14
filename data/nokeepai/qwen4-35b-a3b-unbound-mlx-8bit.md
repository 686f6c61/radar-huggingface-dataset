# nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-8bit es una cuantizacion en 8 bits para Apple silicon del modelo Qwen4-35B-A3B-Unbound v1.4, una variante "abliterated" (sin censura) del Qwen4-35B-A3B. Lo publica nokeep labs bajo el identificador nokeepai y esta pensado para ejecutarse en Macs con el framework MLX de Apple. El modelo conserva la arquitectura MoE del Qwen4 original (35B parametros totales, 3B activos por token, segun la nomenclatura A3B) y anade capacidades multimodales de imagen a texto, ademas de tool calling, codigo y escritura creativa.

El objetivo del autor es ofrecer una version del modelo base con los "bordes rugosos" corregidos: menos respuestas en el idioma equivocado, llamadas a herramientas mas estables y margen para responder despues del razonamiento. La version 1.4 mejora sobre la 1.3 en Tool-Eval-Bench (del 87,0 % al 91,7 %) y en MMLU (de 233 a 244 aciertos sobre 300) sobre el checkpoint BF16 de referencia.

Esta ficha cubre exclusivamente el build MLX 8-bit, el de mayor precision de las tres variantes MLX publicadas (4, 6 y 8 bits). El conjunto completo de pesos ocupa 60,80 GB, por lo que requiere un Mac con memoria unificada abundante. La licencia declarada es Apache 2.0, con un termino adicional de atribucion para uso alojado que se detalla en el fichero NOTICE del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), multimodal image-text-to-text, con cabeza MTP |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64 (tambien existen builds MLX 4-bit y 6-bit) |
| Idiomas soportados | no disponible (la model card menciona pruebas en aleman y ruso; el autor etiqueta el modelo como multilingue) |
| Licencia | Apache 2.0, con termino de atribucion para uso alojado (ver NOTICE) |
| Formato de pesos | safetensors (MLX), 12 shards numerados mas model-mtp.safetensors |
| Tamano de pesos | 60,80 GB |
| Libreria | mlx, mlx-vlm |
| Hardware objetivo | Apple silicon (Metal); verificado en backend CPU de Linux |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con capacidad multimodal de imagen a texto, derivado de Qwen4-35B-A3B. Incluye una cabeza MTP (multi-token prediction) separada en el fichero model-mtp.safetensors, con 76 claves y 1207 parametros segun la verificacion del autor. La cuantizacion a 8 bits usa group size 64 y mantiene la configuracion de cuantizacion por modulo del layout de la version 1.3.

El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La variante "Unbound" es una version abliterated, es decir, con el comportamiento de rechazo eliminado o reducido mediante tecnicas de modificacion de pesos. La version 1.4 corrige problemas de la 1.3: respuestas en idioma incorrecto, inestabilidad en tool calling y falta de margen para responder tras el razonamiento. La verificacion del autor comprobo los 76 pesos de la cabeza MTP con una similitud coseno minima de 0,99969 frente al origen BF16 1.4, y confirmo carga sin codigo remoto personalizado con MLX 0.32.5, mlx-vlm 0.8.4 y Transformers 5.27.0.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think) y margen para responder despues del razonamiento.
- Tool calling y function calling, con mejoras de estabilidad en la version 1.4.
- Generacion de codigo.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Escritura creativa y roleplay, sin el filtrado de rechazo habitual (abliterated).
- Soporte multilingue, con pruebas verificadas en aleman y ruso.
- Prediccion multi-token (cabeza MTP) para aceleracion, aunque el autor no midio su rendimiento.

## Casos de uso

- Roleplay y escritura creativa sin restricciones: el modelo esta disenado para personajes y narrativa sin los rechazos del modelo original, con ajustes de chat recomendados (temperatura 0,7, top-p 0,95, top-k 20).
- Asistente local en Mac: al ejecutarse con MLX en Apple silicon, permite conversaciones privadas sin enviar datos a la nube, siempre que el equipo tenga memoria suficiente para los 60,80 GB de pesos mas el sistema y los buffers.
- Generacion de codigo en local: util para autocompletado y explicacion de codigo en entornos de desarrollo sobre macOS, integrable mediante mlx-vlm en scripts y herramientas propias.
- Automatizacion con tool calling: la mejora en Tool-Eval-Bench (91,7 %) lo hace adecuado para pipelines de agentes que invocan funciones externas, con la advertencia de anadir moderacion y aprobacion de efectos secundarios.
- Procesamiento de imagenes con texto: al ser image-text-to-text, sirve para describir imagenes, extraer texto o responder preguntas sobre capturas, con la salvedad de que el autor no midio la calidad de imagen en este build.
- Prototipado de investigacion sobre modelos sin censura: util para estudiar comportamiento abliterated, sesgos y seguridad en entornos controlados.
- Traduccion y asistencia multilingue: con pruebas verificadas en aleman y ruso, aunque la lista completa de idiomas no esta publicada.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint BF16 de referencia, no a este build MLX 8-bit. El autor separa resultados BF16 de las comprobaciones de runtime.

| Benchmark | v1.3 (BF16) | v1.4 (BF16) | Notas |
|---|---|---|---|
| Tool-Eval-Bench | 87,0 % | 91,7 % | Media de tres ejecuciones emparejadas |
| MMLU (300 preguntas) | 233 aciertos | 244 aciertos | Sobre 300 preguntas |

No se han publicado mediciones de velocidad en Metal, LM Studio u oMLX para este build. Las pruebas se hicieron en backend CPU de Linux de MLX. No se midio la calidad de imagen ni la aceleracion MTP.

## Requisitos de hardware

- Pesos: 60,80 GB en 8 bits; el Mac necesita ademas memoria para el sistema operativo, el contexto y los buffers de trabajo.
- Memoria unificada recomendada: muy por encima de 64 GB para operar con contexto; los builds 4-bit (32,65 GB) y 6-bit (46,72 GB) son alternativas para equipos con menos memoria.
- GPU: Apple silicon con Metal. No se han publicado mediciones de velocidad en Metal para este build.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente; no esta pensado para GPUs NVIDIA de consumo en este formato.
- Despliegue: mlx-vlm (`python -m mlx_vlm.generate`), con soporte de Qwen4. El autor advierte que se necesita un runner con soporte de Qwen4.
- Latencia y throughput: no disponibles para este build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-8bit | 35B totales / 3B activos (no verificado) | no disponible | 8 bits MLX | Apache 2.0 + atribucion | Hugging Face |
| Qwen4-35B-A3B-Unbound-MLX-6bit | 35B totales / 3B activos (no verificado) | no disponible | 6 bits MLX (46,72 GB) | Apache 2.0 + atribucion | Hugging Face |
| Qwen4-35B-A3B-Unbound-MLX-4bit | 35B totales / 3B activos (no verificado) | no disponible | 4 bits MLX (32,65 GB) | Apache 2.0 + atribucion | Hugging Face |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos (no verificado) | no disponible | BF16 | Apache 2.0 + atribucion | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: puede responder a peticiones daninas. El autor recomienda moderacion independiente y aprobacion obligatoria para efectos secundarios fuera del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos de este build.
- No se han publicado mediciones de velocidad en Metal, LM Studio u oMLX; el rendimiento real en Mac no esta verificado.
- No se midio la calidad de imagen ni la aceleracion MTP en este build.
- La longitud de contexto no esta publicada; el autor sugiere aumentar el presupuesto de tokens si el razonamiento consume toda la respuesta.
- La lista completa de idiomas no esta disponible; solo hay pruebas en aleman y ruso.
- Licencia Apache 2.0 con un termino adicional de atribucion para uso alojado; revisar LICENSE y NOTICE antes de desplegar en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Requiere mantener juntos los 12 shards, el fichero MTP, el tokenizer y la configuracion; si un shard falla, verificar con SHA256SUMS.txt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Build MLX 4-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Build GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Build FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Build NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Build Basalt: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Build Strata: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
- Pagina del autor: https://nokeep.ai/labs/models/qwen4-unbound/
