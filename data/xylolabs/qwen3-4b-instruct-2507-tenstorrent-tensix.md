# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Instruct-2507-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El trabajo lo publica Xylolabs, que aplica su pipeline de cuantización block-floating-point (BFP) implementado en el repositorio tensix-bfp-gptq, generando pesos en formatos bfloat4_b y bfloat8_b compatibles con tt-metal, TTNN y TT-Forge.

El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin contar embeddings) entrenado por Qwen con un contexto nativo de 256K tokens y optimizado para el modo no-thinking. Esta versión cuantizada conserva la licencia Apache 2.0 y se distribuye en dos carpetas: BFP4 (2,822 GB empaquetados, KL medio de 0,04267 frente a BF16) y BFP8 (4,639 GB empaquetados, KL medio de 0,00092).

Su relevancia es doble: por un lado, permite desplegar un modelo de 4B con contexto largo sobre hardware Tenstorrent, una alternativa a las GPU tradicionales; por otro, demuestra una metodología de cuantización BFP reproducible con herramientas de verificación incluidas (pack_tensix.py y verify_grid.py) y métricas de divergencia KL publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (modelo base Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4,0B (3,6B sin embeddings) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256K tokens (modelo base) |
| Tipos de cuantización | BFP4 (bfloat4_b en atención y MLP, resto bf16); BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | no disponible en la información proporcionada (el modelo base declara cobertura multilingüe amplia; la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantización en quant4.json e índice de shards); conversión a TTNN mediante pack_tensix.py |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507: un transformer causal decoder-only con 4.000 millones de parámetros totales (3.600 millones excluyendo embeddings), entrenado por Qwen en dos fases de preentrenamiento y postentrenamiento. La versión 2507 corresponde al modo no-thinking, con mejoras declaradas en seguimiento de instrucciones, razonamiento lógico, comprensión de texto, matemáticas, ciencia, código y uso de herramientas, además de mayor cobertura de conocimiento de cola larga en múltiples idiomas y mejor alineación con preferencias del usuario. El modelo base soporta comprensión de contexto largo de hasta 256K tokens.

Sobre esta base, Xylolabs aplica cuantización block-floating-point (BFP) dirigida a la arquitectura Tensix de Tenstorrent. Las capas de atención y MLP se almacenan en bfloat4_b o bfloat8_b, mientras que el resto de tensores permanece en bf16. El repositorio incluye un fichero quant4.json que describe el formato por capa y un índice de safetensors que mapea cada tensor a su shard. La metodología se documenta en el repositorio tensix-bfp-gptq (versión v0.1.0), que aporta las herramientas de empaquetado y verificación. La calidad de la cuantización se mide con divergencia KL sobre 16.272 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat.

## Capacidades

- Generación de texto e instrucciones en modo no-thinking, sin etiquetas think.
- Razonamiento lógico, comprensión de texto y respuesta a preguntas.
- Matemáticas y ciencia, con mejoras declaradas frente a versiones anteriores del modelo base.
- Generación de código y uso de herramientas (tool calling) heredados del modelo base.
- Comprensión de contexto largo de hasta 256K tokens.
- Cobertura multilingüe amplia según el modelo base, con evaluación de cuantización específica en inglés y coreano.
- Ejecución sobre NPU Tenstorrent Tensix mediante TTNN, con empaquetado de tensores en formatos bfloat4_b y bfloat8_b.
- Verificación de ida y vuelta de pesos empaquetados con verify_grid.py (opción --device para round-trip en dispositivo).

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está pensado para ejecutarse en NPU Tensix mediante tt-metal y TTNN; permite servir generación de texto en infraestructura Tenstorrent sin depender de GPU NVIDIA.
- Evaluación de cuantización BFP en producción: las métricas de divergencia KL publicadas y las herramientas de verificación permiten comparar BFP4 y BFP8 antes de elegir el formato, con BFP8 para máxima fidelidad y BFP4 para minimizar huella de memoria.
- Asistentes conversacionales multi-turno: la ventana de 256K tokens del modelo base permite mantener conversaciones largas o procesar documentos extensos en una sola pasada.
- Procesamiento de documentos largos: resumen, extracción y preguntas sobre contratos, informes o artículos que superan la ventana típica de modelos pequeños.
- Generación de código asistida: el modelo base declara mejoras en código y uso de herramientas, lo que permite integrarlo en flujos de autocompletado o revisión de parches.
- Investigación en cuantización para aceleradores: el repositorio sirve como referencia reproducible para estudiar el impacto de BFP4 frente a BFP8 en un transformer de 4B, con scripts de empaquetado y verificación incluidos.
- Prototipado con recursos limitados: la carpeta BFP4 ocupa 2,822 GB empaquetados, lo que facilita el almacenamiento y la distribución en entornos con restricciones de disco o ancho de banda.

## Benchmarks y rendimiento

La información disponible solo incluye métricas de fidelidad de cuantización (divergencia KL frente a BF16), no resultados de benchmarks de tareas como MMLU, HumanEval o GSM8K.

| Formato | Tamaño empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| Xylolabs BFP4 | 2,822 | 0,04267 |
| Xylolabs BFP8 | 4,639 | 0,00092 |

La divergencia KL se calcula sobre 16.272 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. El repositorio remite a BENCHMARKS.md para la comparación completa con alternativas.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix, mediante tt-metal, TTNN y TT-Forge.
- Huella de almacenamiento: 2,822 GB para BFP4 y 4,639 GB para BFP8 (pesos empaquetados); el repositorio completo ocupa 16,1 GB.
- Memoria de dispositivo: no disponible en la información proporcionada; depende de la NPU Tensix concreta y del runtime TTNN.
- GPU consumer: no es el objetivo del modelo; la carga en transformers con dtype bfloat16 y device_map="auto" se documenta como referencia, pero el formato BFP está pensado para Tensix.
- Opciones de despliegue: TTNN/TT-Forge sobre Tenstorrent; carga de referencia con transformers; scripts pack_tensix.py y verify_grid.py para empaquetado y verificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-Tenstorrent-Tensix (este) | 4,0B | 256K | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 155 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,0B | 256K | BF16 original | Apache 2.0 | Hugging Face |
| Versiones BFP4 y BFP8 previas | 4,0B | 256K | BFP4 o BFP8 por separado | Apache 2.0 | Repos separados, consolidados en este el 2026-11-27 |

No se dispone de datos de rendimiento en tareas comparables para establecer una comparativa cuantitativa con otras alternativas; la información disponible solo permite comparar huella de memoria y divergencia KL entre los formatos BFP4 y BFP8 de este mismo repositorio.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,04267 frente a BF16, notablemente superior a la de BFP8 (0,00092); para tareas sensibles a la fidelidad conviene usar BFP8.
- El modelo está especializado para hardware Tenstorrent Tensix; no es un artefacto pensado para inferencia convencional en GPU, y su uso fuera de TTNN requiere conversión.
- La evaluación de la cuantización se limita a inglés y coreano; el comportamiento en otros idiomas no está medido en la información disponible.
- Al ser una cuantización del modelo base, hereda sus sesgos y su riesgo de alucinación; no se documentan mitigaciones adicionales.
- El modelo base es de modo no-thinking, por lo que no genera cadenas de razonamiento explícitas.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse el aviso de cambios en NOTICE y la atribución correspondiente.
- No se publican resultados de benchmarks de tareas en la información disponible, solo métricas de divergencia KL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado y verificación: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Model card upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/README.md
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
