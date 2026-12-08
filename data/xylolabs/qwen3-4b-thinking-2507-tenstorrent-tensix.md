# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix es una cuantización del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent. El modelo base es un transformer denso de 4 mil millones de parámetros con modo de razonamiento extendido (thinking) y una ventana de contexto de 256K tokens, orientado a tareas de razonamiento complejo, matemáticas, ciencia y código. Esta variante no modifica la arquitectura ni los pesos de forma sustancial: aplica cuantización en bloque de punto flotante (block floating point, BFP) sobre las capas de atención y MLP, manteniendo el resto en bf16.

La relevancia de esta ficha radica en que es una de las pocas distribuciones públicas de pesos Qwen3 optimizados para hardware Tensix mediante tt-metal y ttnn, lo que permite desplegar un modelo de razonamiento de 4B en aceleradores Tenstorrent con huellas de memoria reducidas: 2,822 GB en BFP4 y 4,639 GB en BFP8 (tamaños empaquetados). El repositorio incluye dos carpetas independientes por formato, scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) y métricas de divergencia KL frente a bf16.

El modelo conserva la licencia Apache 2.0 del modelo base y está pensado para desarrolladores que trabajan con el stack de Tenstorrent o que necesitan una versión cuantizada de Qwen3-4B-Thinking con degradación controlada y medible. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Thinking-2507) |
| Parametros totales | 4 mil millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens (modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la model card no los enumera; la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix; también cargables con transformers) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-4B-Thinking-2507, es un transformer denso de 4B parámetros entrenado por Alibaba Qwen con un modo de razonamiento extendido que produce cadenas de pensamiento más largas que la versión original Qwen3-4B. La model card upstream indica mejoras en razonamiento lógico, matemáticas, ciencia, código, seguimiento de instrucciones, uso de herramientas y comprensión de contexto largo de 256K tokens. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La contribución de Xylolabs es puramente de cuantización: aplica block floating point (BFP) con formatos `bfloat4_b` y `bfloat8_b` de tt-metal sobre las matrices de atención y MLP, dejando el resto de pesos en bf16. El repositorio incluye un script de empaquetado (`pack_tensix.py`) y otro de verificación (`verify_grid.py`) que permiten comprobar el round-trip de los valores empaquetados contra los originales en torch. La calidad de la cuantización se mide con divergencia KL sobre 16.256 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking extendido.
- Razonamiento matemático, lógico y científico orientado a benchmarks académicos.
- Generación y comprensión de código.
- Seguimiento de instrucciones y alineación con preferencias humanas (según la model card upstream).
- Uso de herramientas y function calling (tool usage) según las mejoras declaradas del modelo base.
- Comprensión de contexto largo hasta 256K tokens.
- Capacidades multilingües: la model card no las enumera; la evaluación KL del cuantizador cubre inglés y coreano.
- Ejecución sobre NPU Tensix mediante tt-metal/ttnn, además de carga estándar con transformers.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de varios pasos con cadenas de pensamiento largas, adecuado para herramientas educativas o de verificación de cálculos donde se requiere trazar el razonamiento.
- Generación de código en pipelines internos: su soporte de tool calling y su contexto de 256K permiten integrarlo en asistentes de desarrollo que necesitan analizar repositorios grandes o múltiples archivos en una sola pasada.
- Despliegue en hardware Tenstorrent: equipos que ya operan aceleradores Tensix pueden ejecutar la variante BFP4 (2,822 GB empaquetados) para inferencia de razonamiento con huella de memoria reducida, sin depender de GPU NVIDIA.
- Análisis de documentos largos: con 256K tokens de contexto, es viable resumir o extraer información de informes extensos, contratos o transcripciones sin trocear en exceso.
- Investigación en cuantización: los scripts de empaquetado y verificación y las métricas KL publicadas permiten reproducir y comparar el impacto de BFP4 frente a BFP8 en tareas de razonamiento.
- Asistentes técnicos con razonamiento explícito: en dominios donde conviene auditar el proceso de pensamiento (ciencia, ingeniería), el modo thinking extendido facilita la revisión humana de los pasos intermedios.
- Prototipado en entornos con restricciones de memoria: la variante BFP8 (4,639 GB empaquetados) ofrece una divergencia KL muy baja (0,00087) frente a bf16, útil cuando se prioriza fidelidad sobre ahorro máximo.

## Benchmarks y rendimiento

La model card de esta variante solo publica métricas de divergencia KL frente a bf16 para las dos cuantizaciones. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta variante cuantizada.

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 2,822 | 0,04599 |
| Xylolabs BFP8 (`bfp8/`) | 4,639 | 0,00087 |

La KL se calcula sobre 16.256 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/DRAM estimada: aproximadamente 2,822 GB para BFP4 y 4,639 GB para BFP8 en tamaños empaquetados; la carga con transformers en bf16 requiere más memoria que el tamaño empaquetado.
- GPU recomendadas: no especificadas en la información disponible; el destino principal es la NPU Tensix de Tenstorrent mediante tt-metal y ttnn.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño, un modelo de 4B en bf16 cabe en GPUs de consumo con 8-16 GB, pero esta variante está pensada para Tensix.
- Opciones de despliegue: ttnn/tt-metal sobre Tensix (con `pack_tensix.py` y `verify_grid.py`), y carga estándar con transformers (`AutoModelForCausalLM`, `dtype="bfloat16"`, `device_map="auto"`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507-Tenstorrent-Tensix | 4B | 256K | BFP4 / BFP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B | 256K | bf16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-4B-Thinking (GGUF, AWQ, GPTQ) | 4B | 256K | GGUF / AWQ / GPTQ | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos de rendimiento comparativo en benchmarks de tareas para esta variante; la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,04599 frente a bf16, notablemente superior a la de BFP8 (0,00087); puede degradar tareas sensibles al razonamiento fino.
- No se han publicado benchmarks de tareas para esta variante; el impacto real en MMLU, GSM8K o HumanEval no está cuantificado.
- El modelo base puede alucinar en tareas de razonamiento y generación factual; la cuantización no corrige ese riesgo.
- La model card no enumera los idiomas soportados; la evaluación KL solo cubre inglés y coreano, por lo que el comportamiento en castellano no está verificado.
- El destino principal es hardware Tensix; el rendimiento en GPU u otros aceleradores no está documentado para esta variante.
- Licencia Apache 2.0 heredada del modelo base, con cambios listados en `NOTICE`; conviene revisar dicho archivo antes de uso comercial.
- El repositorio pesa 16,1 GB e incluye ambas carpetas de formato; la descarga selectiva por carpeta es recomendable para evitar transferencias innecesarias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- README upstream: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/768f209d9ea81521153ed38c47d515654e938aea/README.md
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
