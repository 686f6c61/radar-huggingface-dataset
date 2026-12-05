# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix es una versión cuantizada del modelo base Qwen/Qwen3-8B-Base, adaptada específicamente para ejecutarse en aceleradores NPU de Tenstorrent basados en la arquitectura Tensix. El trabajo lo ha realizado Xylolabs, un estudio independiente que publica pesos ya empaquetados en formatos de coma flotante por bloques (BFP4 y BFP8) compatibles con tt-metal, ttnn y tt-forge, evitando al usuario tener que realizar la conversión por su cuenta.

El modelo hereda la arquitectura transformer densa de Qwen3-8B-Base, con aproximadamente 8.200 millones de parámetros y una ventana de contexto nativa de 32.768 tokens ampliable mediante RoPE. Al tratarse de un modelo base (no instruction-tuned), su función es la continuación de texto y el preentrenamiento, no el diálogo directo ni el seguimiento de instrucciones. La relevancia actual radica en que permite desplegar un modelo de 8B en hardware Tenstorrent con una huella de memoria reducida (6,4 GB en BFP4 y 9,9 GB en BFP8) y con una degradación de calidad medida en términos de divergencia KL frente al BF16 original.

La cuantización se aplica únicamente a las capas de atención y MLP, dejando el resto de los pesos en bf16. Xylolabs publica métricas de KL sobre 8.184 posiciones de texto en inglés y coreano, lo que permite comparar el coste de calidad de cada formato antes de elegir uno para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), adaptado a Tensix NPU |
| Parametros totales | ~8.200 millones (heredados de Qwen3-8B-Base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (nativo en Qwen3-8B-Base) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención y MLP; resto en bf16 |
| Idiomas soportados | No disponible (el modelo base Qwen3 soporta multilingüe amplio, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con metadatos de cuantización (quant4.json, index.json) y scripts pack_tensix.py / verify_grid.py |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-8B-Base, es un transformer decoder-only denso de la familia Qwen3, entrenado por el equipo Qwen (Alibaba) sobre un corpus multilingüe masivo que combina texto web, código, matemáticas y datos multilingües. La model card de esta versión cuantizada no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, remitiendo al informe técnico de Qwen3 (arXiv:2505.09388) para esos datos.

La innovación de esta ficha no está en el entrenamiento sino en el proceso de cuantización: Xylolabs aplica un esquema de block floating point (BFP) con GPTQ sobre las matrices de atención y MLP, generando dos variantes. La variante BFP4 empaqueta los pesos en bfloat4_b (6,397 GB) con una KL media de 0,04163 frente a BF16; la variante BFP8 usa bfloat8_b (9,870 GB) con una KL de 0,00161. La KL se mide sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano. El repositorio incluye scripts para empaquetar las matrices en tensores ttnn (TILE_LAYOUT, DRAM_MEMORY_CONFIG) y verificar el round-trip de los valores empaquetados.

## Capacidades

- Generación de texto y continuación de secuencias (modelo base, no instruction-tuned).
- Razonamiento y conocimiento general heredados de Qwen3-8B-Base.
- Generación de código y matemáticas (capacidad del modelo base, no evaluada específicamente en esta versión cuantizada).
- Capacidades multilingües del modelo base (la model card no especifica la lista de idiomas).
- No incluye tool calling ni function calling nativo: al ser un modelo base, no está alineado para seguir instrucciones ni para invocar herramientas.
- No soporta modo thinking explícito ni vision ni audio.
- Compatible con el ecosistema Tenstorrent (tt-metal v0.81.1, tt-transformers, tt-forge) para inferencia en NPU Tensix.

## Casos de uso

- Investigación en cuantización de bajo nivel: el par BFP4/BFP8 con métricas KL publicadas permite estudiar el compromiso entre huella de memoria y fidelidad de salida en hardware Tenstorrent concreto, sin tener que reimplementar el pipeline de GPTQ.
- Despliegue en aceleradores Tenstorrent: equipos con NPU Tensix que necesiten un modelo de 8B en menos de 10 GB de memoria pueden usar la variante BFP8 con una degradación de KL de 0,00161, adecuada para tareas de generación de texto en producción.
- Prototipado de pipelines de inferencia en tt-metal: los scripts pack_tensix.py y verify_grid.py permiten validar el empaquetado de matrices y la integridad de los pesos antes de integrarlos en un servicio.
- Generación de texto a gran escala en inglés y coreano: la KL se ha medido sobre estos dos idiomas, por lo que son los escenarios con garantías de calidad documentadas.
- Fine-tuning posterior sobre el modelo base: al ser un modelo base en safetensors, puede servir como punto de partida para ajuste fino, aunque la cuantización BFP puede complicar el entrenamiento y requeriría partir del BF16 original.
- Evaluación comparativa de hardware: útil para comparar throughput y latencia de un 8B en Tensix frente a GPU, usando la variante BFP4 (6,4 GB) como configuración de mínima huella.
- Docencia y reproducción de experimentos: el repositorio incluye comandos concretos para descargar, empaquetar y ejecutar el demo simple_text_demo.py con configuraciones de precisión explícitas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). El único dato cuantitativo disponible es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 (bfloat4_b) | 6,397 | 0,04163 |
| BFP8 (bfloat8_b) | 9,870 | 0,00161 |

La KL se calcula sobre 8.184 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, en texto plano. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM / memoria de NPU estimada: 6,4 GB para BFP4 y 9,9 GB para BFP8 (pesos empaquetados), más overhead de activaciones y caché KV.
- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix, ejecutando tt-metal v0.81.1 y tt-transformers con la opción --use_hf_rope.
- GPU consumer: no es el objetivo del modelo; los pesos están empaquetados para ttnn y no se garantiza su ejecución directa en CUDA sin reconversión.
- Opciones de despliegue: tt-metal + tt-transformers (demo simple_text_demo.py), tt-forge; el README muestra también carga con transformers en bfloat16 para inspección, pero la ruta de producción es Tensix.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix | ~8,2B | 32.768 | Apache 2.0 | safetensors BFP4/BFP8 para Tensix | Cuantizado para NPU Tenstorrent |
| Qwen/Qwen3-8B-Base | ~8,2B | 32.768 | Apache 2.0 | safetensors BF16 | Modelo original, sin cuantizar |
| Qwen/Qwen3-8B | ~8,2B | 32.768 | Apache 2.0 | safetensors BF16 | Variante instruction-tuned del mismo tamaño |

La comparación con otros modelos de 8B cuantizados para hardware específico (por ejemplo, versiones GGUF o AWQ para GPU) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene diálogos estructurados y no debe usarse directamente como asistente sin ajuste fino o prompting adecuado.
- La cuantización BFP4 introduce una KL media de 0,04163 frente a BF16, lo que puede degradar la calidad en tareas sensibles; BFP8 es la opción recomendada si la fidelidad es prioritaria.
- La evaluación de calidad se limita a inglés y coreano sobre WikiText-2 y Wikipedia; no hay datos para otros idiomas ni para código o matemáticas.
- Dependencia fuerte de una versión concreta de tt-metal (v0.81.1) y de la opción --use_hf_rope; cambios de versión pueden romper la compatibilidad.
- El repositorio pesa 30,3 GB, pero solo una fracción corresponde a cada formato; hay que descargar selectivamente la carpeta bfp4/ o bfp8/.
- Riesgo de alucinación inherente al modelo base, no mitigado por RLHF ni por alineamiento.
- Licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE debe conservarse y las modificaciones deben documentarse.
- No se han publicado evaluaciones de sesgo ni de seguridad para esta versión cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal (rama v0.81.1): https://github.com/tenstorrent/tt-metal
- Informe técnico de Qwen3: https://arxiv.org/abs/2505.09388
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix/blob/main/LICENSE
