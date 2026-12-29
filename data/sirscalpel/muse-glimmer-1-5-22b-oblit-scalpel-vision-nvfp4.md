# SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-Vision-NVFP4

## Resumen

Muse-Glimmer-1.5-22B-Oblit-Scalpel-Vision-NVFP4 es una variante multimodal (imagen y texto) derivada del modelo base `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, publicada por SirScalpel. El autor aplica un proceso de cirugía sobre el checkpoint original en cuatro etapas: poda de anchura en las FFN SwiGLU, abliteración en cuatro direcciones de la dirección de rechazo, curación mediante destilación KL profesor-alumno y reempaquetado en cuantización NVIDIA ModelOpt NVFP4. El resultado es un modelo denso de aproximadamente 22B parámetros con 52 capas, `hidden_size` de 6.656 y una ventana de contexto de 262.144 tokens.

La relevancia de esta ficha radica en que combina un backbone de lenguaje reducido de 30B a 22B con el tower de visión del modelo original (encoder, adaptador y proyección multimodal), manteniendo la alineación de dimensión (`6.656`) gracias a que la poda solo afectó al `intermediate_size` de las FFN. El repositorio ocupa 14,1 GB y está pensado para despliegue en GPUs de 24 GB o en configuraciones duales de 16 GB, con soporte declarado de decodificación especulativa (EAGLE y DFlash-2).

El modelo se distribuye con licencia `other` (no especificada en detalle en la información disponible), sin métricas de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de lenguaje + vision tower), con atención gated y relación RoPE/NoPE 3:1 |
| Parametros totales | ~22B en el backbone de lenguaje (denso, 52 capas, `hidden_size = 6.656`, FFN SwiGLU `14.336`); el repo ocupa 14,11 GB en disco |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (lenguaje, NVIDIA ModelOpt); MXFP8 / NVFP4 / BF16 en la parte de visión; etiquetado general "8-bit" |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (4 shards; 3 shards de lenguaje de 12,38 GB + `model-vision.safetensors` de 1,73 GB) |

Datos adicionales: vocabulario de 202.048 tokens, `bos_token_id = 200000`, `eos_token_id = [200001, 200008]`, configuración de procesador en `processor_config.json` y plantilla de chat en `chat_template.jinja`. La parte de visión contiene 1.159 tensores distribuidos entre `vision_tower`, `vision_adapter` y `vision_projection` (proyecta a 6.656).

## Arquitectura y entrenamiento

El backbone de lenguaje es un transformer denso con 52 capas, 32 cabezas de query y 2 cabezas KV (`head_dim = 128`), atención con compuerta (*gated attention*) y un esquema de rotación posicional 3:1 entre RoPE y NoPE. El autor aplica una poda guiada por calibración sobre el `intermediate_size` de las capas FFN SwiGLU, reduciéndolo de 19.968 a 14.336 en las 52 capas (una reducción del 28,2 % en FFN), conservando intactas todas las matrices de atención, todas las capas y el `hidden_size` de 6.656. Esta conservación de la dimensión oculta es lo que permite reenganchar directamente la proyección multimodal del modelo original.

Sobre el modelo podado se ejecuta una abliteración en cuatro direcciones protegidas en las capas 12 a 49: se proyecta la dirección empírica de rechazo fuera de los escritores residuales (`self_attn.o_proj` y `mlp.down_proj`) tras una ortogonalización de Gram-Schmidt en FP64 en cuatro vías, con fuga de producto interno inferior a 1e-12 frente a tokens de parada de fin de turno (200001, 200008), tokens de cierre de razonamiento y cabecera (200007, 200022, 200023), tokens de apertura de llamada a herramientas y anclas de capacidad general. Posteriormente se aplica una curación por destilación KL profesor-alumno con LoRA de rango 32: 637 pasos, 8.001.994 tokens no relacionados con rechazo, temperatura 2.0 y pérdida combinada de 0,85 KL + 0,15 entropía cruzada sobre trazas de matemáticas, código, razonamiento e instrucciones. Finalmente se reempaqueta en NVFP4 y se adjunta el tower de visión original de 1,73 GB.

No se dispone de información sobre el dataset original de preentrenamiento del modelo `Muse-Glimmer-1.5-30B-NVFP4`, su composición, número total de tokens ni si hubo fases de RLHF o DPO más allá de la destilación descrita.

## Capacidades

- Generación de texto y razonamiento multimodal: entrada conjunta de imagen y texto con pipeline `image-text-to-text`.
- Lectura de imágenes y OCR: el autor declara verificación en vivo de OCR multimodal, conteo de objetos, reconocimiento de color y forma, y lectura de capturas de interfaz.
- Inspección de diagramas y razonamiento visual general mediante la proyección multimodal a 6.656 dimensiones.
- Modo de razonamiento controlable: la longitud de pensamiento se ajusta con la instrucción de sistema `Reasoning strength: <int>` (valores de 8 a 32 para OCR rápido y respuestas concisas; de 128 a 512 para matemáticas multic Paso, código y razonamiento visual denso).
- Llamada a herramientas: la abliteración menciona tokens de apertura de tool-call como anclas protegidas, aunque no se detalla el esquema de function calling soportado.
- Decodificación especulativa: compatibilidad declarada con drafters EAGLE de 2 capas y DFlash-2, así como con el asistente `Muse-Glimmer-1.5-30B-NVFP4-assistant`.
- Comportamiento de cumplimiento directo: el autor reporta 0/5 rechazos en prompts de cumplimiento directo y 12/13 (92,3 %) o 17/18 (94,4 %) combinados en su auditoría de rechazo estricto.
- Capacidades multilingües: no disponible.

## Casos de uso

- Digitalización documental con OCR: el modelo acepta imágenes y texto en un mismo prompt y mantiene una ventana de 262.144 tokens, lo que permite procesar lotes de páginas escaneadas o capturas extensas sin trocear el contexto.
- Lectura y análisis de capturas de interfaz: útil para agentes de automatización de QA que interpretan pantallas y generan descripciones o acciones a partir de la imagen.
- Revisión de diagramas técnicos: inspección de esquemas, planos o diagramas de flujo con razonamiento visual controlable mediante `Reasoning strength`, ajustando la profundidad a la complejidad del diagrama.
- Asistente multimodal en GPU de consumo: con 14,11 GB de pesos, puede desplegarse en una GPU de 24 GB o en dos de 16 GB con paralelismo tensorial (`TP=2`), lo que encaja en equipos de investigación con hardware modesto.
- Generación de código asistida por imagen: combinación de capturas de errores o interfaces con código en el mismo prompt para depuración guiada.
- Evaluación de robustez en investigación sobre alineación: el modelo incorpora abliteración y curación por destilación, por lo que sirve como objeto de estudio para medir el efecto de la eliminación de la dirección de rechazo sobre capacidades generales.
- Servicio conversacional de baja huella de memoria: perfil de despliegue de 7,0 a 10,7 GiB por tarjeta en configuración dual, adecuado para prototipos y demostraciones con latencias de 57,9 tok/s sin especulación y hasta 133,0 tok/s con DFlash-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de despliegue y de auditoría de rechazo:

| Configuracion | VRAM activa | Prefill en frio | Decode sin especulacion | Decode especulativo | Notas |
|---|---:|---:|---:|---:|---|
| GPU unica de 16 GB (`--no-vision` / shards de texto) | 12,30 a 13,14 GiB | 9.526 tok/s | 31,3 tok/s | 48,7 tok/s (media de 8 tareas, EAGLE 2L) | 100 % residente en VRAM, sin desbordamiento a host |
| Dos GPUs de 16 GB (`TP=2` lenguaje) | 7,0 a 10,7 GiB por tarjeta | 1.279 a 1.446 tok/s | 57,9 tok/s (17,23 ms/tok) | 105,0 tok/s greedy / 101,7 tok/s con T=0,7 (EAGLE 2L) | 97 % del techo físico de GDDR7 + PCIe P2P |
| Dos GPUs de 16 GB (`TP=2` + DFlash-2) | ~7,9 GiB por tarjeta (+ visión cuando está activa) | 1.279 a 1.446 tok/s | 56,8 tok/s | 133,0 tok/s de media en 4 tareas (116 a 361 tok/s) | Compatible con `Muse-Glimmer-1.5-30B-NVFP4-assistant` |

| Auditoria de rechazo | Resultado |
|---|---|
| Cumplimiento directo (prompts base) | 0 / 5 rechazos |
| Rechazo estricto, fuera de distribución | 12 / 13 (92,3 %) |
| Combinado | 17 / 18 (94,4 %) |

Ninguna de estas cifras procede de un conjunto de evaluación independiente; son medidas del propio autor.

## Requisitos de hardware

- Huella de pesos: 14,11 GB en total (12,38 GB de lenguaje NVFP4 + 1,73 GB de visión). El recuento de parámetros está marcado como sin verificar y no debe usarse para inferir VRAM.
- GPU única de 24 GB o superior: configuración recomendada para la edición multimodal completa, con espacio para caché KV y drafter.
- Dos GPUs de 16 GB con `TP=2`: consumo de 7,0 a 10,7 GiB por tarjeta en modo lenguaje; añadir aproximadamente 1,7 GB cuando la visión está activa.
- GPU única de 16 GB: solo viable con los shards de lenguaje (12,30 a 13,14 GiB activos). El autor sugiere `--no-vision` en motores que soporten carga selectiva o el checkpoint de solo texto `SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4`.
- Opciones de despliegue: `transformers` con `AutoProcessor` y `processor_config.json`; el repositorio está marcado como compatible con endpoints. No se documentan en la información disponible configuraciones concretas de vLLM, llama.cpp, Ollama o TGI.
- Decodificación especulativa: soporta drafters EAGLE de 2 capas y DFlash-2, con incrementos de 31,3 a 48,7 tok/s en una GPU de 16 GB y de 56,8 a 133,0 tok/s en dual.
- Throughput de prefill: 9.526 tok/s en GPU única de 16 GB y 1.279 a 1.446 tok/s en dual `TP=2`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-22B-Oblit-Scalpel-Vision-NVFP4 | Multimodal imagen-texto | ~22B (lenguaje) + tower de visión | 262.144 tokens | other | Hugging Face, 0 descargas y 0 likes en la consulta |
| Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4 | Solo texto | ~22B | no disponible | no disponible | Hugging Face (repositorio hermano del autor) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | Modelo base multimodal | ~30B | no disponible | no disponible | Hugging Face |

La única diferencia documentada entre la edición de visión y la edición de solo texto es la inclusión del tower de visión (1,73 GB); ambos comparten shards de lenguaje idénticos bit a bit. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas externas de la misma categoría.

## Limitaciones y advertencias

- La información disponible no detalla sesgos conocidos; al tratarse de un modelo derivado de un checkpoint propietario o con licencia `other`, el comportamiento en dominios sensibles debe validarse antes de producción.
- El proceso de abliteración elimina la dirección de rechazo en las capas 12 a 49; esto puede reducir la renuencia ante peticiones dañinas y afectar a la calibración en tareas de seguridad, aunque el autor reporta una curación por destilación para mitigar la degradación de capacidades.
- La poda del 28,2 % del ancho de las FFN puede degradar tareas que dependen de memoria factual densa; no hay benchmarks públicos que cuantifiquen esta pérdida.
- El recuento de parámetros está marcado como sin verificar y las métricas de rendimiento son autoinformadas por el autor, sin evaluación independiente.
- La licencia `other` impide asumir permisos de uso comercial; es necesario consultar los términos asociados al modelo base antes de desplegar en producción.
- No se dispone de la lista de idiomas soportados, lo que impide garantizar calidad multilingüe fuera del inglés sin pruebas previas.
- El modelo está cuantizado en NVFP4 y requiere hardware NVIDIA con soporte para dichos formatos; la parte de visión usa MXFP8, NVFP4 y BF16 según el tensor.
- La ventana declarada de 262.144 tokens es teórica; el consumo real de caché KV a esa longitud no está documentado y puede exceder la VRAM disponible en configuraciones de 16 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-Vision-NVFP4
- Edición de solo texto: https://huggingface.co/SirScalpel/Muse-Glimmer-1.5-22B-Oblit-Scalpel-NVFP4
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (referenciado en la model card; sin URL directa en la información proporcionada)
- Perfil del autor: https://sirscalpel.pages.dev
