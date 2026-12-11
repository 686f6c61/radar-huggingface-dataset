# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4 es una cuantización del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix mediante formatos de bloque en coma flotante (block floating point, BFP). El modelo base es un transformer denso de 4.411.424.256 parámetros en su versión original, perteneciente a la familia Qwen3 en su variante "non-thinking" de julio de 2025, que elimina el modo de razonamiento extendido para priorizar respuestas directas y baja latencia.

El problema que resuelve esta ficha es la portabilidad del modelo a hardware NPU de Tenstorrent: en lugar de pesos en bf16 estándar, ofrece matrices de atención y MLP cuantizadas a `bfloat4_b` (BFP4) o `bfloat8_b` (BFP8), con el resto de tensores en bf16, y variantes "packed" almacenadas como tiles Tensix listas para cargar con tensix-runner. El repo incluye cuatro carpetas (bfp4, bfp4-packed, bfp8, bfp8-packed) con tamaños empaquetados de 2,822 GB a 5,428 GB.

Es relevante ahora porque permite desplegar un modelo de 4B con licencia Apache 2.0 en hardware alternativo a GPU, manteniendo una divergencia controlada respecto a BF16 (KL media de 0,04267 para BFP4 y 0,00092 para BFP8 sobre 16.272 posiciones de texto inglés y coreano). La ficha cubre tanto el modelo base como el artefacto cuantizado, dado que las capacidades funcionales provienen del primero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen3, variante non-thinking) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) y BFP8 (`bfloat8_b`) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con carpetas packed en tiles Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer decoder-only denso de aproximadamente 4,4 mil millones de parámetros, en la variante "non-thinking" de la familia Qwen3 publicada en julio de 2025. Esta variante suprime el modo de razonamiento extendido del Qwen3 original y responde de forma directa, lo que reduce latencia y longitud de salida. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO aplicadas por el autor original.

La aportación de Xylolabs es un proceso de cuantización post-entrenamiento (GPTQ con formatos de bloque) implementado en el repositorio tensix-bfp-gptq v0.1.0. Las matrices de atención y MLP se almacenan en `bfloat4_b` o `bfloat8_b`, formatos de bloque en coma flotante nativos de Tensix, mientras que el resto de tensores permanece en bf16. El repo incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar los pesos como tiles Tensix y verificar la equivalencia tensor a tensor con los ficheros publicados (idénticos salvo el signo del cero, -0.0 se carga como +0.0). Las variantes "packed" se cargan con tensix-runner 1cd8d64 o posterior y mantienen las mismas métricas de precisión que sus carpetas de origen.

## Capacidades

- Generación de texto conversacional multi-turno en modo instruct, sin modo de razonamiento extendido.
- Razonamiento directo y respuestas concisas, orientadas a baja latencia.
- Generación de código y matemáticas (capacidad heredada del modelo base Qwen3-4B-Instruct-2507).
- Soporte de plantilla de chat mediante `apply_chat_template` del tokenizer.
- Capacidades multilingües del modelo base (la evaluación KL del artefacto cuantizado cubre inglés y coreano; el conjunto completo de idiomas no está detallado en la información proporcionada).
- Ejecución en hardware Tenstorrent Tensix mediante ttnn y tt-metal, además de inferencia estándar con transformers en bf16.
- Soporte de tool calling y function calling: no confirmado en la información proporcionada para esta variante.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp4-packed/` o `bfp8-packed/` con tensix-runner para servir generación de texto en NPU Tensix sin GPU, aprovechando que los pesos ya están empaquetados como tiles.
- Inferencia en entornos con memoria limitada: la variante BFP4 empaquetada ocupa 3,612 GB, lo que permite alojar un modelo de 4B en dispositivos con DRAM reducida frente a los 22,8 GB del repo completo o los ~8,8 GB de pesos bf16.
- Evaluación de precisión de cuantización: usar las métricas KL publicadas (0,04267 para BFP4, 0,00092 para BFP8) para decidir el formato según la tolerancia del caso de uso, por ejemplo BFP8 en tareas sensibles a la fidelidad y BFP4 cuando prima el ahorro de memoria.
- Prototipado con transformers: cargar la carpeta `bfp4/` con `AutoModelForCausalLM` en `bfloat16` y `device_map="auto"` para validar el comportamiento del modelo antes de portarlo a Tensix.
- Asistente conversacional ligero: el modo non-thinking del modelo base responde de forma directa, adecuado para chatbots de atención al cliente o asistentes internos donde la latencia importa más que el razonamiento profundo.
- Generación de código en pipelines de desarrollo: el modelo base Qwen3-4B-Instruct-2507 está orientado a tareas de código; la versión cuantizada permite integrarlo en herramientas de autocompletado o revisión siempre que la pérdida de precisión de BFP4 sea aceptable.
- Verificación de integridad de pesos: ejecutar `verify_grid.py` con `--device` para comprobar el round-trip de los valores empaquetados en el hardware destino antes de poner el modelo en producción.

## Benchmarks y rendimiento

La model card publica métricas de divergencia KL respecto a BF16 sobre 16.272 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| bfp4 | Atención y MLP en bfloat4_b; resto bf16 | 2,822 | 0,04267 |
| bfp4-packed | Igual que bfp4, en tiles Tensix | 3,612 | 0,04267 |
| bfp8 | Atención y MLP en bfloat8_b; resto bf16 | 4,639 | 0,00092 |
| bfp8-packed | Igual que bfp8, en tiles Tensix | 5,428 | 0,00092 |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para este artefacto cuantizado. La model card remite a BENCHMARKS.md del repositorio para la comparación completa con modelos rivales, sin que se detallen sus cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 22,8 GB, pero cada carpeta se descarga por separado; BFP4 empaquetado son 3,612 GB de ficheros y BFP8 empaquetado 5,428 GB, a los que hay que sumar activaciones y caché KV en el dispositivo.
- Hardware objetivo: NPUs Tenstorrent Tensix mediante ttnn, tt-metal y tt-forge, con carga de variantes packed a través de tensix-runner 1cd8d64 o posterior.
- GPU: la inferencia con transformers en bf16 requiere aproximadamente 9 GB de VRAM para los pesos, por lo que cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y A100/H100; en GPUs de 8 GB sería necesario cuantizar adicionalmente.
- Consumer GPU: sí, en tarjetas con 12 GB o más para bf16; las carpetas BFP4/BFP8 no están pensadas para GPU estándar sino para Tensix.
- Opciones de despliegue: transformers (carpetas bfp4 y bfp8), tensix-runner (carpetas packed), y ttnn para integración directa en aplicaciones Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4 | 4,41 B | no disponible | Apache 2.0 | Hugging Face, requiere Tensix o transformers | Cuantización BFP4/BFP8 para NPU Tenstorrent; KL 0,04267 (BFP4) y 0,00092 (BFP8) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,41 B | no disponible | Apache 2.0 | Hugging Face | Modelo base en bf16; referencia de precisión completa |
| Qwen3-4B (variante thinking) | 4,41 B | no disponible | Apache 2.0 | Hugging Face | Modo de razonamiento extendido, mayor latencia |
| Otros modelos de ~4B (p. ej. Llama 3.2 3B, Phi-3.5-mini) | 3-4 B | no disponible | licencias variables | Hugging Face | Alternativas de tamaño similar; sin datos de comparación directa en la información disponible |

No se dispone de cifras de benchmarks de tareas que permitan una comparación cuantitativa directa con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia medible (KL media 0,04267), superior a la de BFP8 (0,00092); en tareas sensibles a la fidelidad conviene usar BFP8 o el modelo base en bf16.
- Las carpetas BFP4 y BFP8 están diseñadas para Tensix; en GPU estándar solo son utilizables a través de transformers, no como pesos cuantizados nativos de otras librerías.
- Las variantes packed requieren tensix-runner 1cd8d64 o posterior; versiones anteriores no las cargan.
- El modelo base es la variante non-thinking: no dispone de modo de razonamiento extendido, lo que puede penalizar tareas que requieran cadenas de pensamiento largas.
- Riesgo de alucinación inherente a un modelo de 4B, mayor que en modelos de mayor tamaño; no se han publicado evaluaciones específicas de sesgo o alucinación para este artefacto.
- La evaluación de la cuantización solo cubre inglés y coreano; el comportamiento en otros idiomas no está verificado en la información disponible.
- Licencia Apache 2.0, que permite uso comercial; los cambios respecto al modelo base se documentan en NOTICE y los scripts pack_tensix.py y verify_grid.py proceden de tensix-bfp-gptq v0.1.0 bajo la misma licencia.
- El repo completo pesa 22,8 GB; descargar solo la carpeta necesaria con `--include` para evitar transferencias innecesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Model card upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/README.md
- Repositorio tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo (referenciado en la model card)
- Licencia: LICENSE en el repositorio del modelo
