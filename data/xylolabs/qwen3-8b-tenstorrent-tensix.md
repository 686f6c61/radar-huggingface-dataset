# Xylolabs/Qwen3-8B-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen3-8B de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent. No es un modelo nuevo, sino un artefacto de despliegue: los pesos originales en bf16 se han recodificado a formatos de bloque de coma flotante (block floating point, BFP) propietarios del hardware Tensix, concretamente bfloat4_b y bfloat8_b, mediante la herramienta tensix-bfp-gptq v0.1.0.

El modelo base Qwen3-8B es un transformer denso de 8.200 millones de parámetros con soporte nativo de modo thinking y non-thinking, entrenado por Qwen con un contexto nativo de 32.768 tokens extensible a 131.072. Esta versión mantiene la licencia Apache 2.0 del original y se distribuye en dos carpetas con distintos niveles de compresión: BFP4 (7,152 GB empaquetados, KL medio de 0,0342 frente a bf16) y BFP8 (9,870 GB, KL de 0,00100).

La relevancia de esta ficha es acotada: interesa a quien despliegue modelos en hardware Tenstorrent (Grayskull, Wormhole, Blackhole) mediante tt-metal, ttnn o tt-forge, y necesite un Qwen3-8B ya empaquetado en el formato nativo del silicio. Para inferencia convencional en GPU, lo recomendable es usar directamente el modelo base Qwen/Qwen3-8B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parámetros totales | 8.200 millones (modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativo; extensible a 131.072 (según Qwen3-8B) |
| Tipos de cuantización | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16); BFP8 (atención y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | no disponible en la model card de esta versión; el base Qwen3 soporta más de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de empaquetado Tensix (quant4.json, model.safetensors.index.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B original: un transformer decoder-only denso con atención completa, sin mezcla de expertos. Xylolabs no reentrena el modelo; aplica una cuantización post-entrenamiento basada en GPTQ adaptada al esquema de bloque de coma flotante del Tensix. El resultado son dos variantes: en BFP4, las capas MLP se almacenan en bfloat4_b y las de atención en bfloat8_b, dejando el resto en bf16; en BFP8, tanto atención como MLP usan bfloat8_b.

El proceso de empaquetado se documenta en el repositorio tensix-bfp-gptq v0.1.0, que incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip en dispositivo. La calidad de la cuantización se mide con divergencia KL sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat. El repo incluye además un archivo `BENCHMARKS.md` con la comparación completa frente a alternativas, aunque sus cifras no se han incluido en la información proporcionada.

## Capacidades

- Generación de texto y diálogo multi-turno, heredadas del Qwen3-8B base.
- Modo thinking y non-thinking conmutables dentro del mismo modelo, con etiquetas think para el razonamiento explícito.
- Razonamiento matemático y lógico, con mejoras notables frente a QwQ y Qwen2.5-Instruct según la model card upstream.
- Generación de código y soporte de tool calling / function calling en ambos modos.
- Capacidades de agente: integración con herramientas externas y razonamiento multi-paso.
- Multilingüismo amplio (más de 100 idiomas según Qwen3), aunque esta versión solo valida calidad de cuantización en inglés y coreano.
- Alineación con preferencias humanas para escritura creativa, role-play e instrucciones complejas.
- Despliegue en NPU Tensix mediante ttnn (bfloat4_b, bfloat8_b, TILE_LAYOUT, DRAM_MEMORY_CONFIG).

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp4/` o `bfp8/` en una NPU Grayskull, Wormhole o Blackhole mediante ttnn, usando el script de empaquetado incluido para validar la integridad de cada matriz antes de servir el modelo.
- Inferencia de bajo consumo en edge con aceleradores Tensix: la variante BFP4 ocupa 7,152 GB empaquetados, lo que permite servir un modelo de 8B en tarjetas con DRAM limitada, a costa de un KL de 0,0342 frente a bf16.
- Evaluación de calidad de cuantización: usar `verify_grid.py` con `--device` para hacer round-trip de los pesos empaquetados y medir la degradación real en el silicio antes de comprometer un despliegue en producción.
- Asistente de código en pipelines internos: el Qwen3-8B base soporta tool calling y generación de código; sobre Tensix se puede integrar en flujos de CI/CD o revisión automatizada donde el hardware disponible sea Tenstorrent.
- Razonamiento con modo thinking para tareas de matemáticas y lógica: activar el modo thinking del modelo base para problemas que requieran cadenas de razonamiento largas, aprovechando el contexto de 32.768 tokens.
- Chat multi-turno en inglés y coreano: la cuantización está validada en esos dos idiomas con plantilla de chat, lo que la hace adecuada para asistentes conversacionales en esos mercados sobre infraestructura Tensix.
- Investigación en formatos BFP: usar el repo como referencia para estudiar cómo se comporta bfloat4_b frente a bfloat8_b en capas MLP y de atención, con métricas KL reproducibles.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (KL frente a bf16), no benchmarks de tareas:

| Variante | Formatos | Tamaño empaquetado (GB) | KL medio vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 7,152 | 0,0342 |
| Xylolabs BFP8 | Atención y MLP bfloat8_b; resto bf16 | 9,870 | 0,00100 |

El KL se calcula sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta versión cuantizada; para esos datos habría que remitirse al modelo base Qwen3-8B.

## Requisitos de hardware

- VRAM/DRAM: 7,152 GB para BFP4 y 9,870 GB para BFP8 en formato empaquetado; el modelo se carga además con tensores bf16 en las capas no cuantizadas, por lo que el pico de memoria es superior al tamaño del repo.
- Hardware objetivo: NPUs Tenstorrent Tensix (Grayskull, Wormhole, Blackhole) mediante tt-metal y ttnn.
- GPU consumer: no es el objetivo de esta versión; para GPU conviene usar el Qwen3-8B base en GGUF o AWQ. Un 8B en bf16 requiere aproximadamente 16 GB de VRAM, por lo que cabría en RTX 4090, RTX 3090 o similar solo con el modelo base.
- Opciones de despliegue: ttnn (nativo), tt-forge; el cargador de ejemplo usa transformers con `dtype="bfloat16"` y `device_map="auto"`, útil para inspección pero no para explotar el formato BFP.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Tenstorrent-Tensix | 8,2B | 32.768 (ext. 131.072) | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8,2B | 32.768 (ext. 131.072) | bf16 original | Apache 2.0 | Hugging Face |
| Qwen3-8B en GGUF (p. ej. Q4_K_M) | 8,2B | 32.768 (ext. 131.072) | GGUF Q4/Q5/Q8 | Apache 2.0 | Hugging Face (comunidad) |
| Llama 3.1 8B Instruct | 8,0B | 131.072 | bf16, GGUF, AWQ | Llama 3.1 Community License | Hugging Face, Meta |

La comparación relevante es de formato y destino de hardware: esta versión solo tiene sentido si el destino es una NPU Tensix. Para GPU, el Qwen3-8B base o sus derivados GGUF/AWQ ofrecen mejor soporte de tooling y comunidad.

## Limitaciones y advertencias

- No es un modelo nuevo: hereda todos los sesgos y riesgos de alucinación del Qwen3-8B base.
- La cuantización BFP4 introduce una degradación medible (KL 0,0342 frente a bf16); para tareas sensibles a la fidelidad conviene BFP8 (KL 0,00100) o el modelo base.
- La validación de calidad solo cubre inglés y coreano; el comportamiento en castellano u otros idiomas no está verificado en esta versión.
- El formato BFP es específico de Tensix: los pesos no se cargan de forma óptima en GPU o CPU, y el ejemplo con transformers solo sirve para inspección.
- El repo pesa 30,3 GB porque incluye ambas variantes y utilidades; hay que descargar selectivamente la carpeta deseada con `--include`.
- Licencia Apache 2.0 permite uso comercial, pero se deben respetar las notas del archivo NOTICE sobre los cambios introducidos por Xylolabs.
- Dependencia de la versión de tt-metal/ttnn: la compatibilidad del formato bfloat4_b y bfloat8_b puede variar entre releases del SDK.
- Sin datos publicados de throughput ni latencia en el silicio, lo que dificulta planificar capacidad de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Qwen Chat: https://chat.qwen.ai/
- Paper referenciado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- README upstream de Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
