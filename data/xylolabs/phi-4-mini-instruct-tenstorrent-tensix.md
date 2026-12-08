# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix es una versión cuantizada del modelo microsoft/Phi-4-mini-instruct, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix mediante la pila de software tt-metal/ttnn. El trabajo lo publica Xylolabs, que aplica su herramienta tensix-bfp-gptq para generar pesos en formatos de bloque de coma flotante (block floating point, BFP) compatibles con el hardware de Tenstorrent. El resultado se distribuye en un único directorio `bfp4/` con una mezcla de precisión: las capas MLP en bfloat4_b, las capas de atención en bfloat8_b y el resto en bf16.

El modelo base es un transformer decoder-only de Microsoft, de aproximadamente 3.800 millones de parámetros, con una ventana de contexto de 128.000 tokens y entrenado con un enfoque de datos sintéticos y curriculares orientado a razonamiento, matemáticas y código. Esta versión no reentrena ni modifica el comportamiento del modelo; únicamente reduce el tamaño de los pesos (3,44 GB empaquetados frente a los ~7,7 GB en bf16 del original) y los formatea para que ttnn pueda cargarlos directamente en DRAM de las NPU Tensix.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas conversiones públicas de un modelo Phi-4-mini a hardware Tenstorrent; por otro, sirve como referencia práctica para quien quiera desplegar modelos pequeños en aceleradores no-GPU con pérdida de calidad controlada (KL medio de 0,0503 frente a bf16 en la referencia indicada por el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Phi-4-mini-instruct) |
| Parametros totales | ~3.800 millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada; el adaptador reconstruye el prefijo al superar 4.096 tokens) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP), BFP8 (bfloat8_b en atencion), bf16 en el resto |
| Idiomas soportados | Ingles (la model card declara `en`; el modelo base soporta varios idiomas, pero esta version no lo declara) |
| Licencia | MIT (pesos); adaptador y herramientas bajo Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` y `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Phi-4-mini-instruct: un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm, activación SwiGLU y embeddings de tipo rotary (RoPE). El modelo base fue entrenado por Microsoft sobre una mezcla de datos web filtrados, datos sintéticos generados por modelos mayores y datasets centrados en razonamiento matemático y código, con fases posteriores de ajuste supervisado y optimización por preferencias (DPO) para alineamiento. La ventana de contexto nativa es de 128.000 tokens.

Sobre esa base, Xylolabs aplica una cuantización de tipo block floating point (BFP) mediante su pipeline tensix-bfp-gptq. Los pesos MLP se reempaquetan en bfloat4_b (bloques de 4 bits con exponente compartido) y los pesos de atención en bfloat8_b. El resto de tensores (embeddings, normas, sesgos y capas no cuantizadas) se mantienen en bf16. El autor reporta una divergencia media de KL de 0,05027 frente a bf16, medida sobre 16.312 posiciones en una referencia bilingüe inglés/coreano. Además, la model card incluye un adaptador `install_prefix_rebuild` que reconstruye el prefijo de caché cuando la generación supera los 4.096 tokens, necesario para mantener la coherencia en generaciones largas con caché.

## Capacidades

- Generación de texto condicionada por chat template (formato de mensajes `user`/`assistant`).
- Razonamiento de varios pasos y matemáticas básicas, heredado del entrenamiento del modelo base.
- Generación y explicación de código en lenguajes habituales (Python, JavaScript, etc.).
- Soporte de tool calling / function calling según el formato del modelo base.
- Capacidad de razonamiento multi-turno y agentes simples con contexto largo (hasta 128.000 tokens en teoría; en la práctica limitado por la memoria de la NPU).
- Capacidades multilingües parciales heredadas del modelo base, aunque la model card solo declara inglés.
- Ejecución nativa en hardware Tenstorrent Tensix mediante ttnn, con empaquetado directo de matrices en DRAM.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Permite ejecutar un modelo de 3.800 millones de parámetros en NPU Tensix sin GPU, usando los pesos ya empaquetados en BFP4/BFP8 y la API ttnn para cargar tensores en DRAM.
- Asistente conversacional de bajo consumo: al reducir el peso a 3,44 GB empaquetados, el modelo cabe en tarjetas Tenstorrent de gama de entrada y permite servir chat multi-turno con latencia moderada.
- Generación de código en entornos embebidos: el modelo puede integrarse en pipelines de CI/CD o en herramientas de desarrollo que corran sobre hardware Tenstorrent, aprovechando su capacidad de razonamiento y su contexto largo.
- Procesamiento de documentos largos: con 128.000 tokens de contexto y el adaptador de reconstrucción de prefijo, es viable resumir o extraer información de contratos, informes o código fuente extenso.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de BFP4/BFP8 en la calidad de un modelo pequeño, comparando la KL reportada con otras técnicas (GPTQ, AWQ, etc.).
- Prototipado de agentes con tool calling: el modelo soporta function calling y puede orquestar llamadas a APIs en flujos de automatización, siempre que el backend de inferencia respete el chat template.
- Evaluación comparativa de hardware: útil para medir throughput y latencia de Phi-4-mini en Tensix frente a GPU, con una pérdida de calidad cuantificada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4/) | 3,444 GB |
| KL medio frente a bf16 | 0,0502733368136 |
| Posiciones evaluadas en KL | 16.312 (16 secuencias, referencia ingles/coreano) |
| Precisión MLP | bfloat4_b |
| Precisión atencion | bfloat8_b |
| Resto de tensores | bf16 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a BENCHMARKS.md para la comparación completa con modelos rivales, pero los datos no se incluyen en la model card proporcionada.

## Requisitos de hardware

- VRAM/NPU: el paquete `bfp4/` ocupa 3,44 GB, por lo que se necesita al menos esa cantidad de DRAM en la NPU Tensix, más overhead de caché KV y activaciones (dependiente de la longitud de contexto).
- GPU recomendadas: no aplica de forma nativa; el modelo está pensado para Tenstorrent Tensix. Para ejecutarlo en GPU habría que reconvertir los pesos a un formato estándar (bf16 o GGUF), lo que no está soportado por esta publicación.
- Consumer GPU: no es el objetivo; el modelo no se distribuye en GGUF ni en formatos compatibles con llama.cpp u Ollama.
- Opciones de despliegue: ttnn (tt-metal) para Tensix; Transformers 5.23.0 con el adaptador `phi3_longrope_generation` para inspección o conversión en CPU/GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix (este) | ~3.800 M | 128.000 | MIT | safetensors BFP4/BFP8 para Tensix |
| microsoft/Phi-4-mini-instruct | ~3.800 M | 128.000 | MIT | safetensors bf16, GPU/CPU |
| Qwen2.5-3B-Instruct | ~3.100 M | 32.768 | Apache 2.0 | safetensors, GGUF, múltiples backends |
| Llama-3.2-3B-Instruct | ~3.200 M | 128.000 | Llama 3.2 Community License | safetensors, GGUF |

La comparación con Qwen2.5-3B y Llama-3.2-3B es pertinente por tamaño y categoría, pero no se dispone de datos de benchmarks de esta versión cuantizada que permitan una comparación numérica directa. El modelo base Phi-4-mini-instruct sí cuenta con evaluaciones públicas de Microsoft, pero no se reproducen aquí por no estar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4/BFP8 introduce degradación medible (KL medio 0,0503 frente a bf16); no es apta para tareas que exijan máxima fidelidad numérica.
- El adaptador `install_prefix_rebuild` es necesario para generaciones que superen los 4.096 tokens; sin él, la caché puede quedar inconsistente.
- La model card solo declara inglés; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente al modelo base, especialmente en dominios especializados.
- El modelo está atado al hardware Tenstorrent Tensix y a la versión de ttnn/tt-metal; no es portable directamente a GPU sin reconversión.
- La licencia MIT de los pesos no cubre el adaptador ni las herramientas, que están bajo Apache 2.0; conviene revisar NOTICE y CODE_LICENSE antes de uso comercial.
- No se han publicado benchmarks de tareas en la información disponible, por lo que las afirmaciones sobre calidad deben tomarse con cautela.
- El repositorio tiene pocas descargas (173) y ningún "like", lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia de pesos: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix/blob/main/LICENSE
