# netprojects/Nemotron-Dory-1.0-4B-LayerFit-MLX-3bit

## Resumen

Nemotron-Dory-1.0-4B LayerFit MLX 3bit es una cuantización de 3 bits en formato MLX del modelo NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 de NVIDIA, publicada por NetProjects (Paris Michalas) para ejecución en Apple Silicon. El modelo base es un transformer de 4.000 millones de parámetros con arquitectura "looped" (reutilización iterativa de capas), y esta build aplica LayerFit, una técnica de búsqueda por capa que asigna presupuesto de bits de forma no uniforme según la sensibilidad de cada bloque (atención, MLP, embeddings y cabeza de salida).

La relevancia de esta ficha radica en el compromiso que ofrece: el repositorio ocupa 1,8 GB (1,7 GB en disco según la model card) y se recomienda para Macs con 8 GB de memoria unificada, lo que permite ejecutar un modelo de 4B en hardware de consumo Apple. La model card reporta que, frente a una cuantización estándar de 3 bits del mismo tamaño, LayerFit mejora la concordancia top-1 con el BF16 de referencia del 68,8 % al 75,0 %, reduce la divergencia KL de 0,5581 a 0,3301 (un 41 % menos) y sube GSM8K (30 ítems) de 21/30 a 24/30.

No hay información sobre idiomas soportados, longitud de contexto ni datos de entrenamiento en la información disponible; esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (reutilización iterativa de capas), según el modelo base NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 |
| Parametros totales | 4B (según el nombre del modelo base); recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (LayerFit, precisión mixta por capa); escalas de norma, pesos de bucle y logit scale en bf16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (openmdw-1.1) |
| Formato de pesos | safetensors (MLX), librería `mlx`; código del modelo incluido (`dory.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4B parámetros con arquitectura "looped", es decir, que reutiliza un conjunto de capas de forma iterativa en lugar de apilar capas únicas. Esta build no modifica la arquitectura, sino que cuantiza los pesos a 3 bits mediante LayerFit: un procedimiento de búsqueda por capa que mide cuánto se degrada cada componente (atención, MLP de cada capa, embeddings y cabeza de salida) al bajar a pocos bits y reparte el presupuesto de bits donde más ayuda. Los parámetros sensibles (norm scales, loop weights y logit scale) se mantienen en bf16. La receta exacta está en `layerfit-recipe.json` dentro del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base usó RLHF, DPO u otras técnicas de alineamiento. Tampoco se detallan innovaciones de decodificación especulativa o atención lineal. La model card sí documenta la metodología de evaluación de LayerFit: pasajes held-out en varios idiomas y GSM8K con el modo "thinking" desactivado, medido en un MacBook Pro M5 Max el 28 de noviembre de 2026.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: la model card reporta resultados en GSM8K, con modo "thinking" desactivable.
- Capacidad multilingüe: la evaluación de LayerFit usa pasajes held-out en varios idiomas, aunque no se enumeran los idiomas soportados oficialmente.
- Ejecución local en Apple Silicon mediante `mlx-lm`, con soporte de `mlx_lm.generate`, `mlx_lm.server` (API compatible con OpenAI) y la API de Python `load`/`generate`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades.
- No se documenta explícitamente un modo de razonamiento extendido más allá de la mención a "thinking off" en la evaluación.

## Casos de uso

- Asistente conversacional local en Mac: con 1,7 GB en disco y 8 GB de memoria unificada recomendados, el modelo puede servir como chatbot privado en un portátil Apple sin conexión a la nube, usando `mlx_lm.server` para exponer una API compatible con OpenAI.
- Prototipado de aplicaciones de IA en Apple Silicon: desarrolladores que quieran integrar un LLM de 4B en apps macOS o iOS (vía MLX) pueden usar esta build como modelo de referencia con un footprint reducido.
- Evaluación de técnicas de cuantización: investigadores que comparen LayerFit frente a cuantizaciones estándar de 3 bits pueden reproducir la receta (`layerfit-recipe.json`) y los resultados reportados (concordancia top-1, KL, GSM8K).
- Razonamiento matemático ligero: la model card reporta 24/30 en GSM8K con thinking desactivado, lo que lo hace adecuado para tareas aritméticas de pocos pasos en entornos con recursos limitados.
- Generación de texto multilingüe en local: la evaluación de LayerFit emplea pasajes en varios idiomas, por lo que es una opción razonable para tareas de generación de texto en varios idiomas en hardware de consumo Apple.
- Servidor de inferencia personal: `mlx_lm.server` permite montar un endpoint local en el puerto 8080 para integrarlo con clientes que hablen la API de OpenAI, útil para pruebas de integración y desarrollo de agentes ligeros.
- Educación y experimentación: el tamaño reducido y la licencia OpenMDW-1.1 facilitan su uso en entornos académicos para estudiar cuantización de precisión mixta y arquitecturas looped.

## Benchmarks y rendimiento

La model card proporciona una comparación interna entre la cuantización estándar de 3 bits y LayerFit 3 bits, ambas frente a la build BF16 del mismo autor:

| Prueba (mismo tamaño) | Concordancia top-1 con bf16 | Error (KL) | GSM8K (30) |
|---|---|---|---|
| 3 bits estándar (mismos bits en cada capa) | 68,8 % | 0,5581 | 21/30 |
| LayerFit 3 bits (esta build) | 75,0 % | 0,3301 (41 % menor) | 24/30 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) frente a otros modelos en la información disponible. Las cifras anteriores son medidas por el autor de la build contra su propia build BF16, en un MacBook Pro M5 Max, con pasajes held-out en varios idiomas y GSM8K con thinking desactivado.

## Requisitos de hardware

- VRAM/memoria: 1,7 GB en disco; la model card sugiere 8 GB de memoria unificada en Mac.
- GPU recomendadas: Apple Silicon (la model card cita un MacBook Pro M5 Max para las mediciones); no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Macs con 8 GB o más de memoria unificada; no aplica a GPU discretas porque el formato es MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.server`, API Python `load`/`generate`); requiere `--trust-remote-code` porque el código del modelo (`dory.py`) se incluye en el repositorio.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Dory-1.0-4B LayerFit MLX 3bit (esta build) | 4B (sin verificar) | no disponible | 75,0 % top-1 vs bf16; KL 0,3301; GSM8K 24/30 | OpenMDW-1.1 | Hugging Face, formato MLX |
| Nemotron-Dory-1.0-4B MLX 8bit (mismo autor) | 4B (sin verificar) | no disponible | no disponible | OpenMDW-1.1 | Hugging Face, formato MLX |
| Nemotron-Dory-1.0-4B MLX bf16 (mismo autor) | 4B (sin verificar) | no disponible | referencia | OpenMDW-1.1 | Hugging Face, formato MLX |
| NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 (modelo base) | 4B (sin verificar) | no disponible | referencia | OpenMDW-1.1 | Hugging Face, safetensors |

No se dispone de comparativas con modelos de otros fabricantes (por ejemplo, Llama, Qwen o Gemma de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación respecto al BF16: la propia model card reporta 75,0 % de concordancia top-1 y 24/30 en GSM8K, no el 100 % del modelo original.
- Riesgo de alucinación: no se documenta evaluación de veracidad; como todo LLM de 4B, es esperable un riesgo no despreciable.
- Idiomas soportados no documentados oficialmente; la evaluación multilingüe se menciona sin enumerar idiomas.
- Longitud de contexto no disponible, lo que impide planificar tareas de contexto largo.
- Licencia OpenMDW-1.1: es una licencia "other" con términos propios; debe revisarse el texto completo antes de uso comercial. La model card indica que `LICENSE` contiene el texto y `NOTICE` describe la conversión.
- Solo ejecutable en Apple Silicon con MLX; no es directamente utilizable en CUDA, vLLM ni llama.cpp.
- Requiere `--trust-remote-code` al cargar, porque el código del modelo (`dory.py`) se incluye en el repositorio; esto implica ejecutar código de terceros.
- El recuento de parámetros no está verificado; no debe inferirse VRAM a partir del tamaño del repositorio.
- La build no está afiliada a NVIDIA; es una conversión de terceros (NetProjects), por lo que el soporte y las garantías dependen del autor de la conversión.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Build 8-bit del mismo autor: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-8bit
- Build bf16 del mismo autor: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-bf16
- Build nvfp4 del mismo autor: https://huggingface.co/netprojects/Nemotron-Dory-1.0-4B-MLX-nvfp4
- Colección de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Sitio del autor (NetProjects): https://netprojects.com
