# Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix

## Resumen

Qwen3-VL-8B-Instruct-Tenstorrent-Tensix es una cuantizacion del modelo vision-lenguaje Qwen/Qwen3-VL-8B-Instruct, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una distribucion de pesos cuantizados en formatos de bloque (BFP4) que reducen el peso del checkpoint de 17,5 GB a 7,152 GB empaquetados, manteniendo una divergencia KL media de 0,0253 frente a la referencia en BF16.

El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer multimodal de 8 mil millones de parametros que procesa entradas de imagen y texto y genera texto. Esta version de Xylolabs resuelve el problema de desplegar un VLM de esta categoria sobre hardware de aceleracion no-GPU, un nicho relevante para quienes trabajan con inferencia de bajo consumo energetico o con aceleradores Tensix en entornos de investigacion y produccion.

La relevancia actual radica en que la mayoria de cuantizaciones para VLM estan pensadas para GPU (GGUF, AWQ, GPTQ clasicos), mientras que esta version aplica un esquema de cuantizacion por bloques adaptado al formato de datos nativo de Tensix. El repo incluye herramientas de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) Qwen3-VL; cuantizacion por bloques para Tensix |
| Parametros totales | 8 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16 |
| Idiomas soportados | en, ko (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), empaquetado adicional para Tensix |
| Tamano del repo | 17,5 GB (checkpoint BFP4 empaquetado: 7,152 GB) |
| Divergencia KL media vs BF16 | 0,0253 |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer multimodal que combina un codificador visual con un decodificador de lenguaje, siguiendo la linea Qwen-VL, Qwen2-VL y Qwen2.5-VL documentada en los papers citados (arXiv:2308.12966, 2409.12191, 2502.13923, 2505.09388). Esta version concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento con esquema de bloques compartidos (block floating point) sobre los pesos originales en BF16.

La innovacion tecnica de esta distribucion es el esquema de precision mixta: las capas MLP usan bfloat4_b (4 bits con exponente compartido por bloque), las capas de atencion usan bfloat8_b y el resto de parametros permanecen en bf16. Segun la model card, una revision del 27 de noviembre de 2026 paso de un KL de 0,0318 a 0,0253 y de 6,40 GB a 7,15 GB empaquetados al ajustar la mezcla de precision en el MLP. No se detallan en la informacion disponible los datos de entrenamiento, el volumen de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos multimodales.
- Procesamiento de entradas multimodales mediante `AutoModelForImageTextToText` y `AutoProcessor` de Transformers.
- Conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct (razonamiento, codigo, matematicas, vision), aunque no se detallan en la model card de esta cuantizacion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada para esta version cuantizada.
- Capacidades multilingues: metadatos declaran en y ko; el resto de idiomas del modelo base no se confirma en esta ficha.
- Ejecucion sobre NPU Tensix mediante scripts de empaquetado y verificacion incluidos.

## Casos de uso

- Inferencia de vision-lenguaje sobre aceleradores Tensix: desplegar Qwen3-VL-8B en Wormhole o Blackhole usando la carpeta `bfp4/` y los scripts `pack_tensix.py` y `verify_grid.py`, evitando depender de GPU NVIDIA.
- Descripcion automatizada de imagenes en pipelines de bajo consumo: el checkpoint de 7,15 GB empaquetado permite ejecutar captioning sobre hardware Tensix en entornos con restricciones energeticas.
- Investigacion en cuantizacion: usar el esquema BFP4 como referencia para estudiar el impacto de precision mixta (bfloat4_b en MLP, bfloat8_b en atencion) sobre tareas multimodales, comparando el KL de 0,0253 frente a BF16.
- Prototipado de asistentes visuales: el ejemplo de la model card con `AutoModelForImageTextToText` permite validar rapidamente respuestas a preguntas sobre imagenes antes de portar a produccion.
- Validacion de portabilidad de pesos: los scripts de verificacion (`verify_grid.py` con `--device`) permiten comprobar el round-trip de valores empaquetados, util en procesos de QA de despliegues en hardware no convencional.
- Docencia y experimentacion con VLM en hardware abierto: al ser Apache 2.0 y estar pensado para Tensix, sirve para laboratorios que trabajan con aceleradores de Tenstorrent.

## Benchmarks y rendimiento

La model card solo reporta la divergencia KL media frente a BF16 para el checkpoint BFP4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| KL media vs BF16 (BFP4) | 0,0253 |
| KL media vs BF16 (version anterior) | 0,0318 |
| Tamano empaquetado BFP4 | 7,152 GB |
| Tamano empaquetado version anterior | 6,40 GB |

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el objetivo es NPU Tensix (Wormhole, Blackhole). El checkpoint empaquetado ocupa 7,152 GB.
- GPU: no especificadas para esta version; el ejemplo de la model card usa `device_map="auto"` con dtype bfloat16, por lo que podria ejecutarse en GPU con memoria suficiente para el checkpoint completo, pero no es el objetivo declarado.
- Consumer GPU: no confirmado en la informacion disponible.
- Despliegue: Transformers (`AutoModelForImageTextToText`, `AutoProcessor`), scripts `pack_tensix.py` y `verify_grid.py` para Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix | 8B | no disponible | BFP4 (bfloat4_b/bfloat8_b) | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | no disponible | BF16 original | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 8B | no disponible | 4-8 bits | Apache 2.0 | GPU/CPU |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del Qwen3-VL-8B-Instruct base, que no se detallan en la model card.
- La cuantizacion introduce degradacion medible (KL 0,0253 frente a BF16); tareas sensibles a precision pueden verse afectadas.
- Idiomas declarados limitados a en y ko en los metadatos; el resto de idiomas del modelo base no se confirma.
- Hardware objetivo especifico (Tensix); el uso en GPU no es el caso de diseno y puede requerir conversion adicional.
- Riesgo de alucinacion: inherente al modelo base; no cuantificado en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de `NOTICE` y `CODE_LICENSE` de las herramientas incluidas.
- El repo pesa 17,5 GB; la descarga selectiva de `bfp4/*` es necesaria para obtener solo el checkpoint empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL: https://arxiv.org/abs/2409.12191
- Paper Qwen-VL: https://arxiv.org/abs/2308.12966
