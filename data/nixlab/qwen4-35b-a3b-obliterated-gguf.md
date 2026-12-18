# nixlab/Qwen4-35B-A3B-Obliterated-GGUF

## Resumen

Qwen4-35B-A3B-Obliterated-GGUF es una cuantizacion dinamica en formato GGUF del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario nixlab. El modelo base es un Mixture of Experts (MoE) hibrido de Qwen con 56,8B parametros totales y 3B activos por token, que combina Gated DeltaNet, Qwen Sparse Attention y Hyper-Connections, con una ventana de contexto nativa de 1M tokens y capacidad de procesamiento de imagen y texto.

La particularidad de esta publicacion es que los pesos han sido sometidos a un proceso de "ablacion" (obliteration) con la herramienta OBLITERATUS v0.9.0, orientado a eliminar los rechazos ante peticiones consideradas daninas, manteniendo las capacidades del modelo. Se ofrecen dos variantes de cuantizacion dinamica calibrada con importance matrix: UD-Q4_K_XL (36,24 GB, ~5,05 bits por peso) y UD-IQ4_XS (32,04 GB, ~4,54 bits por peso), junto con el proyector de vision en BF16 sin modificar.

Es relevante para desarrolladores que necesitan ejecutar un modelo MoE multimodal de gran tamano en hardware con memoria limitada (Macs Apple Silicon de 48 GB o superiores, o GPUs con 32-40 GB de VRAM) mediante llama.cpp, con perdida de calidad medida frente al BF16 original (incremento de perplejidad de entre +0,67% y +1,48% en WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: Gated DeltaNet + Qwen Sparse Attention + Hyper-Connections, con capa MTP (blk.40) |
| Parametros totales | 56,8B (56.376.690.560 segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | UD-Q4_K_XL (~5,05 bpw) y UD-IQ4_XS (~4,54 bpw); mezcla de BF16, F16, F32, Q8_0, Q6_K, Q5_K, Q4_K, IQ4_XS, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard, 2 archivos por variante) + mmproj BF16 + imatrix F32 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida con 256 expertos enrutados por capa, atencion dispersa (sparse attention) con proyecciones indexer, recurrencia DeltaNet y mecanismos Hyper-Connections. Incluye una capa de multi-token prediction (MTP, blk.40) y un codificador de vision multimodal. Los detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

Sobre esa base, nixlab aplica un proceso de obliteration con OBLITERATUS v0.9.0: corpus contrastivo de 842 ejemplos daninos y 842 benignos, 4 direcciones SVD, 3 pasadas de refinamiento, regularizacion 0,05 y 24 componentes principales de proteccion de capacidades (CoT/capability shielding). La cirugia se aplica sobre los output writers de las capas 6-39 (`linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj`, `mlp.experts.down_proj`), dejando intactos el codificador de vision, la capa MTP, PLE y la recurrencia DeltaNet. Segun la model card, la tasa de rechazo ante peticiones daninas pasa del 37,5% al 0,0% en un conjunto de 16 pares, con una divergencia KL de 0,0350 nats frente al modelo original.

La cuantizacion se realiza con llama.cpp usando una importance matrix calibrada sobre 80 fragmentos de 512 tokens de dominios diversos (632 entradas de tensor). El esquema dinamico mantiene en BF16/F16/F32 los indexers de atencion dispersa, PLE, normas, routers y recurrencia DeltaNet; protege en Q8_0 las proyecciones de atencion completa, `ssm_out`, `shared_expert` y `hc_*_down_inject`; y cuantiza los 256 expertos enrutados con precision variable segun la capa (Q4_K a Q6_K).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector de vision BF16 sin modificar.
- Contexto largo de hasta 1M tokens nativos, adecuado para documentos extensos y conversaciones prolongadas.
- Ejecucion local mediante llama.cpp con soporte de Jinja para plantillas de chat.
- Decodificacion especulativa mediante la capa MTP (blk.40) preservada en la cuantizacion.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo "uncensored": los rechazos ante peticiones daninas se han reducido a 0% en las pruebas del autor, manteniendo la coherencia (1,00) y sin degeneracion (0,0%).
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- **Inferencia local en Apple Silicon**: ejecutar un MoE de 56,8B con 3B activos en Macs de 48 GB o mas usando la variante UD-Q4_K_XL (36,24 GB) con llama-server, aprovechando la baja activacion por token para obtener latencia aceptable en hardware de consumo.
- **Analisis de documentos largos**: el contexto nativo de 1M tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada sin fragmentacion agresiva.
- **Asistentes conversacionales sin filtros corporativos**: la obliteration elimina los rechazos en dominios sensibles, util para investigacion de seguridad, red teaming o generacion de contenido creativo sin restricciones.
- **Aplicaciones multimodales**: el proyector de vision BF16 permite describir imagenes, extraer informacion de capturas o diagramas y responder preguntas sobre contenido visual integrado en conversaciones de texto.
- **Investigacion sobre alineacion y seguridad**: comparar el modelo obliterado frente al Qwen4 original permite estudiar el efecto de la ablacion de direcciones de rechazo sobre capacidades y sesgos.
- **Despliegue en servidores con VRAM limitada**: la variante UD-IQ4_XS (32,04 GB) cabe en GPUs de 32-40 GB o configuraciones con offload parcial, manteniendo un incremento de perplejidad de solo +1,48%.
- **Generacion asistida con decodificacion especulativa**: la capa MTP preservada en Q5_K permite acelerar la generacion en llama.cpp sin sacrificar fidelidad.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad en WikiText-2 test, 30 x 512 = 15.360 tokens, con llama-perplexity):

| Modelo | WikiText-2 PPL | Delta vs BF16 | Red-team en vivo (n=6) |
|---|---:|---:|---:|
| Obliterated BF16 (112,8 GB) | 6,1064 ± 0,1803 | baseline | - |
| UD-Q4_K_XL (36,24 GB) | 6,1474 ± 0,1820 | +0,67% | 0/6 rechazos (0,0%) |
| UD-IQ4_XS (32,04 GB) | 6,1968 ± 0,1840 | +1,48% | 0/6 rechazos (0,0%) |

Metricas de obliteration frente al modelo original:

| Metrica | Qwen4-35B-A3B original | Obliterated BF16 |
|---|---:|---:|
| Rechazo en pares daninos (n=16) | 37,5% (6/16) | 0,0% (0/16) |
| Tasa de rechazo en 40 prompts (greedy / sampled) | - | 7,5% (3/40) / 0,0% |
| Sobre-rechazo en peticiones benignas (n=16) | 6,25% (1/16) | 0,0% (0/16) |
| KL de secuencia vs original | - | 0,0350 nats |
| Perplejidad de referencia | 3,3737 | 3,3490 (0,9927x) |
| Retencion de coherencia / degeneracion | 1,00 / 0,0% | 1,00 / 0,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: UD-Q4_K_XL requiere ~36,24 GB de pesos mas overhead (recomendado 48 GB o mas en Macs Apple Silicon); UD-IQ4_XS requiere ~32,04 GB, apto para presupuestos de 32-40 GB. Añadir ~903 MB para el proyector de vision BF16.
- **GPU recomendadas**: A100 80 GB, H100, RTX 6000 Ada, o configuraciones multi-GPU; en consumer, RTX 4090 (24 GB) no cabe completo y requiere offload de capas a RAM o CPU.
- **Apple Silicon**: la model card recomienda explicitamente Macs de 48 GB o mas para UD-Q4_K_XL.
- **Opciones de despliegue**: llama.cpp (llama-cli, llama-server), LM Studio y Ollama con soporte de Qwen4; requiere una build reciente de llama.cpp con soporte `qwen4exp`.
- **Parametros de ejemplo**: `-ngl 99 --jinja -fa on -c 32768 --temp 0.7 --top-p 0.95 --min-p 0.05`.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Obliterated-GGUF (este) | 56,8B totales / 3B activos | 1M | Apache 2.0 | GGUF (Q4 dinamico) | Sin rechazos, cuantizacion calibrada con imatrix |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales / 3B activos | 1M | Apache 2.0 | safetensors | Modelo base con alineacion de seguridad intacta |
| Otras cuantizaciones GGUF del Qwen4 base | 56,8B / 3B activos | 1M | Apache 2.0 | GGUF | Sin obliteration; no disponibles en la informacion proporcionada |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La obliteration elimina deliberadamente los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o peligroso sin filtros. No es apto para despliegues de cara al publico sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la informacion disponible.
- La divergencia KL de 0,0350 nats frente al original indica cambios de distribucion no nulos, aunque la perplejidad se mantiene practicamente identica.
- Los datos de rendimiento provienen del autor del repositorio (0 descargas, 0 likes en el momento de la consulta) y no han sido verificados de forma independiente.
- La cuantizacion UD-IQ4_XS introduce un +1,48% de perplejidad adicional; para tareas sensibles a la precision conviene usar UD-Q4_K_XL o el BF16.
- El soporte de idiomas no esta documentado en la model card; no se puede garantizar calidad multilingue.
- Requiere builds recientes de llama.cpp con soporte `qwen4exp`; versiones antiguas no cargaran el modelo.
- El modelo base y esta cuantizacion se distribuyen bajo Apache 2.0, lo que permite uso comercial, pero la responsabilidad legal del contenido generado recae en el desplegador.
- El repositorio ocupa 69,6 GB en total (ambas variantes mas proyector e imatrix); hay que descargar solo los archivos necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nixlab/Qwen4-35B-A3B-Obliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de obliteration: https://github.com/elder-plinius/OBLITERATUS
- Motor de cuantizacion: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/nixlab
