# Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix

## Resumen

Cosmos3-Nano-Tenstorrent-Tensix es una distribución cuantizada del modelo de lenguaje Cosmos3-Nano de NVIDIA, publicada por Xylolabs y optimizada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent mediante la pila de software tt-metal, ttnn y tt-forge. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de los pesos originales a formatos de bloque de coma flotante (block-floating-point) bfloat4_b y bfloat8_b, pensados para el hardware de aceleración de Tenstorrent. La model card indica explícitamente que la torre de generación, el codificador de visión, el VAE de vídeo y el tokenizador de audio del modelo base quedan excluidos, por lo que esta versión es únicamente texto.

El interés de esta ficha reside en que demuestra una ruta práctica de portabilidad de modelos de NVIDIA a aceleradores alternativos, con métricas de fidelidad medibles. La cuantización BFP4 alcanza una divergencia KL media de 0,03028 frente a BF16 sobre 16.272 posiciones de texto en inglés y coreano, mientras que BFP8 baja a 0,00078, un valor muy cercano al original. El repositorio ocupa 42,8 GB e incluye variantes empaquetadas en tiles de Tensix listas para cargarse con tensix-runner.

La relevancia actual es doble: por un lado, ofrece a los equipos que trabajan con hardware Tenstorrent un punto de partida verificado para desplegar un modelo de la familia Cosmos3 en producción; por otro, documenta con rigor el coste de precisión de cada formato, algo que rara vez se publica con tanto detalle en cuantizaciones para aceleradores no convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Cosmos3-Nano de NVIDIA; pesos cuantizados para Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors; variantes empaquetadas como tiles de Tensix |

## Arquitectura y entrenamiento

El modelo base es Cosmos3-Nano de NVIDIA, del que esta ficha no dispone de detalles de arquitectura interna, número de parámetros ni composición del dataset de entrenamiento. Lo que sí documenta el autor es el proceso de cuantización: se aplican formatos de bloque de coma flotante (block-floating-point) bfloat4_b y bfloat8_b a las matrices de atención y MLP, manteniendo el resto de pesos en bf16. Este esquema agrupa valores en bloques que comparten un exponente, lo que reduce el coste de memoria y aprovecha las unidades de cómputo matricial de Tensix.

La innovación técnica destacable es la doble presentación de los pesos: carpetas "grid" con tensores convencionales y carpetas "packed" con los mismos valores almacenados como bytes de tiles de Tensix. El autor afirma que, tras descomprimir y comparar tensor a tensor, los valores son idénticos salvo el signo del cero (-0.0 se carga como +0.0), por lo que las métricas de precisión de la carpeta grid son aplicables a la empaquetada. Se incluyen scripts `pack_tensix.py` y `verify_grid.py` para reproducir el empaquetado y la verificación. No se especifica si hubo RLHF, DPO ni el volumen de tokens de entrenamiento.

## Capacidades

- Generación de texto autoregresiva en inglés y coreano, según el conjunto de evaluación de la divergencia KL.
- Ejecución sobre NPU Tensix de Tenstorrent mediante tt-metal v0.81.1 y tt-transformers, con soporte de `--use_hf_rope`.
- Compatibilidad con tt-forge a través del plugin pjrt-plugin-tt 1.4.0 y torch_xla con dispositivo "TT".
- Carga estándar con transformers (`AutoModelForCausalLM`) en bf16 y `device_map="auto"` para la variante grid.
- Plantilla de chat integrada, aplicable con `apply_chat_template` para conversaciones con roles.
- Cuantización selectiva por capa y por módulo (atención, MLP, KV cache) configurable en el demo de tt-transformers.
- No incluye visión, vídeo ni audio: el codificador visual, el VAE y el tokenizador de sonido fueron excluidos.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en clústeres con NPU Tenstorrent: el formato empaquetado permite cargar directamente los tiles en memoria DRAM de Tensix, evitando conversiones en tiempo de ejecución y reduciendo la latencia de arranque en entornos con hardware de Tenstorrent.
- Evaluación de precisión de cuantización: los scripts de verificación y las métricas KL publicadas permiten a un equipo medir el impacto real de BFP4 frente a BFP8 antes de comprometerse con un formato en producción.
- Investigación en aceleradores alternativos: sirve como caso de estudio reproducible de portabilidad de un modelo de NVIDIA a una pila no CUDA, con instrucciones concretas de tt-metal y tt-forge.
- Generación de texto en inglés y coreano: la evaluación sobre WikiText-2 y Wikipedia coreana respalda su uso en tareas de generación y resumen en esos dos idiomas, siempre que se valide el comportamiento en el dominio concreto.
- Servicio de chat básico: la plantilla de chat y el ejemplo de generación con transformers permiten montar un endpoint conversacional sencillo sobre la variante bf16 en GPU convencional o sobre Tensix con tt-transformers.
- Benchmarking interno de hardware: el demo `simple_text_demo.py` con configuraciones de precisión por capa (hifi2, lofi, bfp4, bfp8) facilita comparar configuraciones de fidelidad y rendimiento en un mismo equipo Tensix.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| text-BFP4 | Atención y MLP bfloat4_b; resto bf16 | 6,397 | 0,03028 |
| text-BFP4 packed | Igual, en tiles de Tensix | 6,409 | 0,03028 |
| text-BFP8 | Atención y MLP bfloat8_b; resto bf16 | 9,870 | 0,00078 |
| text-BFP8 packed | Igual, en tiles de Tensix | 9,881 | 0,00078 |

La divergencia KL se calcula sobre 16.272 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia coreana), en formato plano y con plantilla de chat. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU Tensix de Tenstorrent como plataforma objetivo; requiere tt-metal v0.81.1 y la rama correspondiente de tt-transformers.
- Alternativa en GPU: la variante grid puede cargarse con transformers en bf16 y `device_map="auto"`, por lo que necesita memoria suficiente para los pesos en bf16 (el repositorio completo ocupa 42,8 GB; la carpeta BFP4 empaquetada ronda 6,4 GB).
- VRAM estimada: no disponible de forma oficial; como referencia, BFP4 empaquetado son 6,4 GB y BFP8 empaquetado 9,9 GB de pesos, a los que hay que sumar caché KV y activaciones.
- GPU consumer: no confirmado; por tamaño, las variantes BFP4 y BFP8 podrían caber en GPUs de 24 GB o más, pero no hay validación publicada.
- Despliegue: transformers con safetensors, tt-transformers sobre tt-metal, tt-forge con pjrt-plugin-tt 1.4.0 y torch_xla. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el demo de rendimiento se ejecuta con batch-1 y configuraciones de precisión mixtas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Cosmos3-Nano-Tenstorrent-Tensix | no disponible | no disponible | BFP4 / BFP8 | openmdw-1.1 | Tensix, GPU (bf16) |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | bf16 original | openmdw-1.1 | GPU NVIDIA |
| Otras cuantizaciones del base | no disponible | no disponible | no disponible | openmdw-1.1 | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: se han eliminado la torre de generación, el codificador de visión, el VAE de vídeo y el tokenizador de audio del modelo base, por lo que no reproduce las capacidades multimodales de Cosmos3-Nano.
- La licencia openmdw-1.1 impone condiciones que deben revisarse antes de un uso comercial; no se detallan en la información disponible.
- La cuantización BFP4 introduce una divergencia KL de 0,03028 frente a BF16, que puede traducirse en degradación perceptible en tareas sensibles a la precisión; BFP8 es considerablemente más fiel (0,00078).
- La evaluación de fidelidad se limita a inglés y coreano y a 16.272 posiciones; no cubre otros idiomas ni dominios especializados.
- Riesgo de alucinación inherente al modelo base; no se aportan datos específicos de mitigación.
- Dependencia fuerte de versiones concretas de software (tt-metal v0.81.1, pjrt-plugin-tt 1.4.0, tensix-runner 1cd8d64); cambios de versión pueden romper la carga de los pesos empaquetados.
- El ejemplo de código de la model card aparece truncado en la información disponible, por lo que la integración con tt-forge debe validarse contra la documentación oficial.
- No hay información sobre sesgos, idiomas soportados oficialmente ni parámetros totales del modelo base.

## Enlaces

- [Hugging Face: Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix)
- [Modelo base: nvidia/Cosmos3-Nano](https://huggingface.co/nvidia/Cosmos3-Nano)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [tensix-runner (commit 1cd8d64)](https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6)
- [tt-metal v0.81.1](https://github.com/tenstorrent/tt-metal)
- [Documentación de Tenstorrent](https://docs.tenstorrent.com)
- [BENCHMARKS.md del repositorio](https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/BENCHMARKS.md)
- [Licencia openmdw-1.1](https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/LICENSE)
