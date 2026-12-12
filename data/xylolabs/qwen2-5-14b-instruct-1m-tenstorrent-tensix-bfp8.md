# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8 es una cuantización del modelo Qwen2.5-14B-Instruct-1M de Alibaba Qwen, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que publica los pesos en formato block floating point (BFP4 y BFP8) junto con las herramientas de empaquetado y verificación necesarias para cargarlos en hardware Tensix mediante ttnn y tt-metal.

El modelo base es un transformer denso de 14.770.033.664 parámetros con una ventana de contexto de hasta 1 millón de tokens, entrenado por el equipo Qwen para tareas de instrucción e inglés/chino. Esta variante no reentrena ni altera la arquitectura: aplica cuantización post-entrenamiento con un esquema de precisión mixta (bfloat8_b en atención y MLP, bf16 en el resto, o bfloat4_b en las proyecciones gate/up del MLP en la variante BFP4) y ofrece los pesos tanto en formato safetensors estándar como empaquetados en tiles Tensix.

La relevancia actual es doble: por un lado, permite desplegar un modelo de 14B con contexto de 1M en aceleradores Tensix (no GPU), lo que abre la puerta a inferencia de largo contexto con menor presión sobre VRAM; por otro, la model card documenta explícitamente la degradación de calidad medida como divergencia KL frente a BF16 (0,00197 para BFP8 y 0,07850 para BFP4 sobre 16.184 posiciones de inglés y coreano), lo que facilita decisiones informadas de compromiso precisión/espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado para Tensix |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 1.000.000 tokens (modelo base Qwen2.5-14B-Instruct-1M) |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atención y MLP, resto bf16); BFP4 (bfloat4_b en gate/up del MLP, bfloat8_b en atención y down del MLP, resto bf16); también bf16 de referencia |
| Idiomas soportados | en (según model card); el modelo base Qwen2.5 soporta multilingüe, aunque la ficha declara solo inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp8/) y tiles Tensix empaquetados (bfp4-packed/, bfp8-packed/) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B-Instruct-1M: un transformer decoder-only denso con atención causal estándar, sin mezcla de expertos, y con RoPE extendido para alcanzar contextos de hasta 1M tokens. El modelo base fue entrenado por el equipo Qwen con un pipeline de preentrenamiento a gran escala seguido de ajuste supervisado y optimización por preferencias (RLHF/DPO), según la documentación pública de Qwen2.5-1M. Esta variante de Xylolabs no modifica el entrenamiento: solo aplica cuantización post-entrenamiento y reempaquetado.

La innovación técnica de esta ficha reside en el esquema de cuantización block floating point (BFP) propio de Tenstorrent. En BFP8 se usa bfloat8_b en las proyecciones de atención y MLP, manteniendo el resto en bf16; en BFP4 se baja a bfloat4_b en las proyecciones gate y up del MLP, con bfloat8_b en atención y down, y bf16 en el resto. La model card reporta la divergencia KL frente a BF16 sobre 16.184 posiciones de WikiText-2 y Wikipedia en coreano, lo que cuantifica la pérdida de fidelidad de cada variante. Además, se ofrecen copias empaquetadas en tiles Tensix que cargan con tensix-runner (requiere la revisión e4361257 o posterior) y que, verificadas tensor a tensor, son idénticas a las carpetas no empaquetadas salvo por el signo del cero (-0,0 se carga como +0,0).

## Capacidades

- Generación de texto e instrucción conversacional multi-turno, heredadas del modelo base Qwen2.5-14B-Instruct-1M.
- Razonamiento de largo contexto: ventana de hasta 1M tokens, adecuada para documentos extensos, libros completos o historiales largos.
- Generación de código y matemáticas, capacidades presentes en la familia Qwen2.5-Instruct.
- Soporte de tool calling / function calling, según las capacidades del modelo base.
- Capacidades multilingües del modelo base (aunque la model card de esta cuantización declara solo inglés).
- Ejecución sobre NPU Tensix mediante ttnn/tt-metal, con pesos en formato block floating point.
- Carga en transformers con dtype bfloat16 y device_map auto para las carpetas safetensors.
- No se documentan en la información disponible capacidades de visión, audio ni modo thinking explícito para esta variante.

## Casos de uso

- Inferencia de largo contexto sobre hardware Tensix: desplegar el modelo en NPU Tenstorrent para procesar documentos de cientos de miles de tokens (por ejemplo, auditoría de contratos o análisis de informes anuales) sin depender de GPUs con VRAM masiva.
- Procesamiento de corpus legales o científicos: resumir y extraer entidades de expedientes completos aprovechando la ventana de 1M tokens y la variante BFP8, que mantiene una divergencia KL baja (0,00197) frente a BF16.
- Asistente conversacional de atención al cliente: gestionar diálogos multi-turno con historial largo gracias a la ventana extendida, ejecutando el modelo en aceleradores Tensix para reducir coste por token frente a GPU.
- Generación de código en pipelines internos: integrar el modelo en herramientas de revisión o autocompletado, usando la variante BFP4 (13,7 GB empaquetados) cuando el espacio en memoria del dispositivo sea la restricción principal.
- Investigación en cuantización: comparar el comportamiento de BFP4 y BFP8 frente a BF16 usando los scripts pack_tensix.py y verify_grid.py incluidos, para estudiar el impacto de la precisión en tareas concretas.
- Prototipado en entornos con transformers: cargar la carpeta bfp8/ con AutoModelForCausalLM en bfloat16 y device_map auto para validar prompts y flujos antes de pasar al hardware Tensix.
- Evaluación de tool calling y agentes: usar el modelo como planificador en flujos de múltiples pasos donde el contexto acumulado crece rápidamente, beneficiándose de la ventana de 1M tokens.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL frente a BF16) pero no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Formato | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (bfp4/) | gate/up bfloat4_b; atención y down bfloat8_b; resto bf16 | 13,756 | 0,07850 |
| Xylolabs BFP4 empaquetado (bfp4-packed/) | mismos valores, tiles Tensix | 13,764 | 0,07850 |
| Xylolabs BFP8 (bfp8/) | atención y MLP bfloat8_b; resto bf16 | 17,154 | 0,00197 |
| Xylolabs BFP8 empaquetado (bfp8-packed/) | mismos valores, tiles Tensix | 17,161 | 0,00197 |

La KL se calcula sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/espacio en dispositivo: la variante BFP8 empaquetada ocupa 17,161 GB y la BFP4 empaquetada 13,764 GB, según los tamaños de fichero reportados; el repo completo ocupa 82,2 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, ejecutadas mediante ttnn, tt-metal y tt-forge; requiere tensix-runner e4361257 o posterior para las carpetas empaquetadas.
- GPUs: no se documentan requisitos de GPU para esta variante; la carga en transformers con bfloat16 y device_map auto es posible, pero el objetivo declarado es Tensix.
- ¿Cabe en GPU de consumo? No hay datos específicos para esta cuantización; el modelo base de 14B en bf16 requeriría del orden de 28-30 GB, por encima de GPUs de consumo de 24 GB, aunque no se aportan cifras verificadas para esta variante.
- Opciones de despliegue: ttnn/tt-metal sobre Tensix (vía tensix-runner), y transformers para las carpetas safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8 (esta ficha) | 14,77B | 1M | BFP8 / BFP4 para Tensix | Apache 2.0 | Hugging Face, 169 descargas |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14,77B | 1M | bf16 (referencia) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 14,77B | 1M | 4-8 bits típicos | Apache 2.0 | Hugging Face (no verificadas en esta búsqueda) |

No se dispone de datos de benchmarks de tareas que permitan comparar rendimiento cualitativo entre estas variantes; la comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,07850 frente a BF16, notablemente superior a la de BFP8 (0,00197); para tareas sensibles a la precisión conviene usar BFP8 o bf16.
- La model card declara únicamente inglés como idioma soportado, aunque el modelo base Qwen2.5 es multilingüe; el comportamiento multilingüe de esta cuantización no está verificado.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de factualidad para esta variante.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) y la atribución correspondiente.
- El despliegue en Tensix requiere toolchain específica (ttnn, tt-metal, tensix-runner e4361257 o posterior); no es un artefacto plug-and-play en GPU convencional.
- Los pesos empaquetados en tiles son idénticos a los no empaquetados salvo por el signo del cero, según la verificación del autor; no se aportan evaluaciones independientes.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible, por lo que el rendimiento cualitativo no puede contrastarse con cifras.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper referenciado (arXiv:2501.15383): https://arxiv.org/abs/2501.15383
- BENCHMARKS.md del repositorio (enlace relativo en la model card): ./BENCHMARKS.md
