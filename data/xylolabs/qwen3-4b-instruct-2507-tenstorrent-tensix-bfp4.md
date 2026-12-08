# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, adaptada específicamente para su ejecución sobre NPUs Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que aplica un esquema de cuantización de bloque en coma flotante (block floating point, BFP) sobre las capas de atención y MLP, manteniendo el resto en bf16. El resultado son pesos empaquetados con los formatos nativos `bfloat4_b` y `bfloat8_b` que entiende el stack `tt-metal`/`ttnn` de Tenstorrent.

El modelo base es un transformer causal de 4.000 millones de parámetros (3.600 millones sin embeddings; el checkpoint safetensors declara 4.411.424.256 parámetros totales), entrenado por Qwen con una ventana de contexto nativa de 256K tokens y modo instruct sin razonamiento explícito. Esta variante conserva las capacidades del original —instrucciones, razonamiento lógico, matemáticas, código, tool calling y comprensión de contexto largo— pero sustituye el objetivo de despliegue: en lugar de GPU convencionales, apunta a aceleradores Tensix.

La relevancia es doble. Por un lado, demuestra que la cuantización BFP4/BFP8 con calibración GPTQ permite llevar un modelo de 4B a menos de 3 GB empaquetados con una degradación de distribución (KL media de 0,04267 frente a BF16 en BFP4 y 0,00092 en BFP8) medible y acotada. Por otro, ofrece una vía práctica para ejecutar LLMs en hardware alternativo a NVIDIA, con licencia Apache 2.0 y herramientas de empaquetado y verificación publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), derivado de Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.411.424.256 (safetensors); 4.0B reportados por el autor del modelo base, 3.6B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atención y MLP con resto en bf16; BFP8 (`bfloat8_b`) en atención y MLP con resto en bf16 |
| Idiomas soportados | No disponible (la model card no enumera idiomas; el modelo base declara cobertura multilingüe amplia, incluyendo inglés y coreano en la evaluación KL) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con empaquetado adicional para `ttnn` (TILE_LAYOUT, DRAM_MEMORY_CONFIG) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer decoder-only denso con atención multi-cabeza estándar, sin mezcla de expertos. El modelo base fue preentrenado y posteriormente ajustado (pretraining + post-training) por Qwen, con mejoras declaradas en seguimiento de instrucciones, razonamiento lógico, comprensión de texto, matemáticas, ciencia, código y uso de herramientas, además de un modo instruct sin razonamiento explícito (non-thinking). La ventana de contexto es de 256K tokens.

La innovación de esta ficha no está en el entrenamiento sino en la compresión para hardware Tensix. Xylolabs aplica cuantización de bloque en coma flotante (BFP) sobre las matrices de atención y MLP, con calibración tipo GPTQ (el repositorio de código se llama `tensix-bfp-gptq`), y deja el resto de tensores en bf16. Se publican dos variantes: BFP4, que empaqueta a 2,822 GB con una KL media de 0,04267 frente a BF16, y BFP8, que ocupa 4,639 GB con una KL media de 0,00092. La métrica KL se calcula sobre 16.272 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip de valores sobre el dispositivo.

## Capacidades

- Generación de texto conversacional en modo instruct, sin modo de razonamiento explícito (non-thinking).
- Razonamiento lógico y comprensión de texto de dominio general.
- Matemáticas y ciencia a nivel de modelo de 4B.
- Generación y comprensión de código.
- Tool calling y function calling, según las capacidades declaradas del modelo base.
- Comprensión de contexto largo: ventana nativa de 256K tokens.
- Cobertura multilingüe amplia y mejora declarada en conocimiento de cola larga en varios idiomas.
- Capacidad de ejecutarse sobre NPUs Tensix mediante `ttnn`, con formatos `bfloat4_b` y `bfloat8_b`.
- No dispone de visión, audio ni otras modalidades; es un modelo estrictamente de texto.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Un equipo con una NPU Tensix puede cargar la carpeta `bfp4/` (2,822 GB empaquetados) y servir generación de texto sin depender de GPU NVIDIA, usando `ttnn.as_tensor` con `bfloat4_b` y `TILE_LAYOUT`.
- Asistentes conversacionales multi-turno: la ventana de 256K tokens permite mantener historiales largos y documentos de referencia en el contexto sin truncar, adecuado para atención al cliente con base de conocimiento extensa.
- Procesamiento de documentos largos: resumen, extracción y preguntas sobre informes, contratos o artículos que superan ampliamente los 32K tokens habituales en modelos pequeños.
- Generación de código en pipelines internos: el modelo base soporta tool calling, por lo que puede integrarse en flujos de CI/CD para autocompletar, revisar parches o generar pruebas, siempre que el entorno de ejecución sea Tensix o se use la variante bf16 en GPU.
- Prototipado e investigación en cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y medir la fidelidad del round-trip, útil para estudiar el impacto de BFP4 frente a BFP8.
- Evaluación de alternativas de hardware en producción: sirve para comparar latencia y throughput de un LLM de 4B en Tensix frente a GPU consumer, con una huella de memoria inferior a 3 GB en BFP4.
- Educación y demos: el tamaño reducido en BFP4 facilita desplegar un asistente instruct en entornos con memoria limitada, manteniendo una degradación de distribución acotada (KL 0,04267).

## Benchmarks y rendimiento

La model card publica únicamente métricas de fidelidad de cuantización (KL media frente a BF16), no resultados de benchmarks de tareas como MMLU, HumanEval o GSM8K.

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Atención y MLP `bfloat4_b`; resto bf16 | 2,822 | 0,04267 |
| Xylolabs BFP8 | Atención y MLP `bfloat8_b`; resto bf16 | 4,639 | 0,00092 |

La KL se mide sobre 16.272 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido convencional; el destino es la memoria DRAM de la NPU Tensix. Como referencia, el repo completo ocupa 16,1 GB, pero la carpeta `bfp4/` empaquetada son 2,822 GB y la `bfp8/` son 4,639 GB.
- GPU recomendadas: ninguna específica; el modelo está pensado para NPUs Tensix. La model card muestra un ejemplo con `transformers` y `device_map="auto"` en bf16, lo que requiere una GPU con al menos ~9 GB de VRAM para los pesos en bf16 más overhead de activaciones y caché KV.
- GPU consumer: la variante bf16 podría caber en tarjetas de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080), aunque el objetivo declarado es Tensix. En BFP4/BFP8 el despliegue nativo es sobre `ttnn`, no sobre CUDA.
- Opciones de despliegue: `ttnn`/`tt-metal` con `ttnn.as_tensor` y `TILE_LAYOUT`; `transformers` para la carga en bf16; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4 | 4,41B (4,0B reportados) | 256K | BFP4/BFP8 para Tensix, safetensors | Apache 2.0 | Hugging Face, 149 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,0B | 256K | bf16 safetensors | Apache 2.0 | Hugging Face |
| Qwen3-4B (versión previa) | 4,0B | 32K-128K según variante | bf16, GGUF, AWQ | Apache 2.0 | Hugging Face |

La comparación directa con alternativas de cuantización para GPU (GGUF Q4_K_M, AWQ, GPTQ) no está disponible en la información proporcionada, ya que no se aportan métricas de rendimiento de tareas ni de latencia para esas variantes. La ventaja diferencial de esta ficha es el soporte nativo de Tensix y la métrica KL publicada; su desventaja es la dependencia de un stack de hardware concreto.

## Limitaciones y advertencias

- Es un modelo de 4B: la calidad en razonamiento complejo, matemáticas avanzadas y código de producción es inferior a modelos de 30B o superiores; no debe usarse como sustituto de modelos grandes en tareas críticas.
- La cuantización BFP4 introduce una degradación medible (KL 0,04267 frente a BF16), superior a la de BFP8 (0,00092); en aplicaciones sensibles a la fidelidad conviene evaluar BFP8 o bf16.
- Riesgo de alucinación inherente a los LLM de este tamaño, especialmente en conocimiento factual de cola larga y en contextos muy largos donde la atención se diluye.
- La model card no enumera los idiomas soportados; aunque el modelo base declara cobertura multilingüe, no hay garantía documentada para idiomas distintos del inglés y el coreano evaluados.
- Dependencia del hardware Tensix: la ejecución nativa requiere `ttnn`/`tt-metal`; fuera de ese stack, el modelo se comporta como un checkpoint bf16 convencional y pierde la ventaja de compresión.
- El repo completo pesa 16,1 GB; la descarga selectiva por carpeta (`--include "bfp4/*"`) es necesaria para no arrastrar ambas variantes.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios y la atribución a Xylolabs y a Qwen.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante cuantizada, por lo que la evaluación de calidad en producción debe hacerse por cuenta del adoptante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Model card del modelo base (commit referenciado): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/README.md
- Repositorio de código `tensix-bfp-gptq` v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
