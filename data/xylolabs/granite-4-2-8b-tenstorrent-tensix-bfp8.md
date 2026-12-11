# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8

## Resumen

Granite-4.2-8b-Tenstorrent-Tensix-BFP8 es una cuantización del modelo ibm-granite/granite-4.2-8b, desarrollada por Xylolabs, orientada específicamente a las NPU Tensix de Tenstorrent. El modelo base es un transformer decoder-only de IBM de aproximadamente 8.790 millones de parámetros, publicado bajo licencia Apache 2.0 y entrenado para generación de texto con soporte de 12 idiomas. La contribución de Xylolabs no es un nuevo entrenamiento, sino un pipeline de cuantización en block floating point (BFP) que produce pesos compatibles con el hardware Tensix mediante las librerías tt-metal, ttnn y tt-forge.

El repositorio ofrece dos formatos de precisión: BFP8 (atención y MLP en bfloat8_b, resto en bf16) y BFP4 (atención y MLP en bfloat4_b, resto en bf16), cada uno en versión descomprimida y empaquetada en tiles Tensix. La versión BFP8 ocupa 10,1 GB empaquetada y presenta una divergencia media de KL frente a BF16 de 0,00487 sobre 16.216 posiciones de texto en inglés y coreano; la BFP4 baja a 6,1 GB con una KL media de 0,13995, un compromiso claro entre tamaño y fidelidad.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Granite 4.2 de 8B, y por otro describe el proceso de cuantización para aceleradores Tenstorrent, un ecosistema alternativo a GPU que gana interés para inferencia de bajo consumo. El modelo se distribuye en formato safetensors y es consumible tanto con transformers (cargando los pesos como bf16) como con el stack nativo de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 4.2 de IBM); cuantización block floating point para Tensix |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atención y MLP, resto bf16) y BFP4 (bfloat4_b en atención y MLP, resto bf16); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de IBM perteneciente a la familia Granite 4.2, con 8.791.592.960 parámetros. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la presencia de fases de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa del modelo base en esta ficha; se recomienda consultar la model card de ibm-granite/granite-4.2-8b para esos datos.

La innovación técnica de esta publicación es el pipeline de cuantización de Xylolabs (repositorio tensix-bfp-gptq). Aplica block floating point con formato bfloat8_b y bfloat4_b a las matrices de atención y MLP, manteniendo el resto de tensores en bf16. Los pesos se pueden almacenar en formato de rejilla convencional o empaquetados como tiles Tensix mediante el script pack_tensix.py, con verificación tensor a tensor mediante verify_grid.py. La carga en dispositivo se realiza con ttnn.as_tensor usando layout TILE_LAYOUT y memoria DRAM, y el runner empaquetado requiere tensix-runner en el commit 1cd8d64 o posterior.

## Capacidades

- Generación de texto autoregresiva en 12 idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino).
- Conversación multi-turno mediante plantilla de chat (chat template) aplicable con el tokenizador del modelo base.
- Inferencia en hardware Tenstorrent Tensix con precisión BFP8 o BFP4, además de ejecución estándar en transformers cargando los pesos como bf16.
- Capacidades heredadas del modelo base Granite 4.2 (razonamiento, código, matemáticas, tool calling) sujetas a la fidelidad de la cuantización; no se documentan explícitamente en la model card de esta publicación.
- Verificación de pesos empaquetados y round-trip en dispositivo mediante las herramientas incluidas.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el formato BFP8 empaquetado (10,1 GB) está pensado para cargarse directamente en NPU Tensix con ttnn, lo que permite servir el modelo sin GPU NVIDIA.
- Inferencia de bajo consumo en edge o servidores con tarjetas Tenstorrent: la variante BFP4 (6,1 GB) reduce el espacio en DRAM a costa de una mayor divergencia KL (0,13995 frente a 0,00487 de BFP8).
- Evaluación de fidelidad de cuantización: los scripts pack_tensix.py y verify_grid.py permiten comparar tensor a tensor los pesos empaquetados con los publicados, útil en pipelines de validación de cuantizaciones.
- Generación de texto multilingüe: el modelo cubre 12 idiomas, lo que lo hace adecuado para asistentes o resúmenes en entornos con usuarios de distintas lenguas.
- Prototipado con transformers: la carpeta bfp8/ se puede cargar con AutoModelForCausalLM en dtype bfloat16 y device_map auto, lo que facilita pruebas en GPU convencionales antes de migrar a Tensix.
- Investigación en formatos block floating point: sirve como referencia para estudiar el impacto de bfloat4_b y bfloat8_b en la calidad de un modelo de 8B, con métricas KL publicadas sobre WikiText-2 y Wikipedia en coreano.

## Benchmarks y rendimiento

La model card publica métricas de divergencia KL frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (bfp4/) | 6,127 | 0,13995 |
| BFP4 empaquetado (bfp4-packed/) | 6,135 | 0,13995 |
| BFP8 (bfp8/) | 10,112 | 0,00487 |
| BFP8 empaquetado (bfp8-packed/) | 10,119 | 0,00487 |

La KL se calcula sobre 16.216 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con la plantilla de chat. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/DRAM: BFP8 empaquetado ocupa 10,119 GB y BFP4 empaquetado 6,135 GB; el repositorio completo pesa 47,3 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, con las librerías tt-metal, ttnn y tt-forge; el runner empaquetado requiere tensix-runner en el commit 1cd8d64 o posterior.
- GPU convencional: la carpeta bfp8/ puede cargarse con transformers en bfloat16 con device_map auto; por el tamaño de parámetros (8,79B) se necesitan al menos 16-18 GB de VRAM en bf16, por lo que encaja en RTX 4090 (24 GB), A100 (40/80 GB) y H100.
- Consumer GPU: en bf16 no cabe en tarjetas de 8-12 GB; no se documentan en la información disponible cuantizaciones GGUF ni versiones para llama.cpp u Ollama.
- Opciones de despliegue: transformers (carga bf16), ttnn sobre Tensix, y tensix-runner para los pesos empaquetados. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Granite-4.2-8b-Tenstorrent-Tensix-BFP8 (esta ficha) | 8,79B | no disponible | Apache 2.0 | safetensors BFP8/BFP4 para Tensix |
| ibm-granite/granite-4.2-8b (base) | 8,79B | no disponible | Apache 2.0 | safetensors bf16, GPU/CPU |
| Cuantizaciones GGUF de Granite 4.2 8B | 8,79B | no disponible | Apache 2.0 | GGUF para llama.cpp/Ollama |

No se dispone en la información proporcionada de datos de rendimiento comparativo en tareas frente a estos modelos; la única métrica publicada es la KL frente a BF16 del propio modelo base.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,13995 frente a BF16, notablemente superior a la de BFP8 (0,00487); puede degradar tareas sensibles a precisión.
- La KL se midió solo sobre inglés y coreano; el comportamiento en los otros 10 idiomas declarados no está verificado.
- El modelo está orientado a hardware Tenstorrent; fuera de ese ecosistema se usa como bf16 con transformers, sin las ventajas de tamaño de la cuantización.
- No se documentan en esta publicación capacidades específicas del modelo base (tool calling, agentes, thinking mode); deben verificarse en la model card de ibm-granite/granite-4.2-8b.
- Riesgo de alucinación y sesgos heredados del modelo base; no se aportan evaluaciones de seguridad en esta ficha.
- La licencia es Apache 2.0, lo que permite uso comercial, pero se recomienda revisar el fichero NOTICE con los cambios respecto al modelo base.
- Los pesos empaquetados requieren una versión concreta de tensix-runner (1cd8d64 o posterior); versiones anteriores pueden no cargarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix/blob/main/LICENSE
