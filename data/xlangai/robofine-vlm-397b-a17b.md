# xlangai/RoboFine-VLM-397B-A17B

## Resumen

RoboFine-VLM es un modelo de visión-lenguaje (VLM) especializado en la comprensión de vídeos de manipulación robótica, desarrollado por el equipo xlangai (XLang Lab) y presentado en el artículo "FineVLA: Fine-Grained Instruction Alignment for Steerable Vision-Language-Action Policies". Se construye mediante ajuste supervisado (SFT) sobre el modelo base Qwen3.5-VL-397B-A17B, una arquitectura Mixture of Experts (MoE) de 397 mil millones de parámetros totales con aproximadamente 17 mil millones activos por token. El modelo resuelve el problema de la anotación y comprensión fina de secuencias de manipulación robótica, descomponiendo la ejecución en diez dimensiones semánticas (secuencia de acciones, actor activo, objeto objetivo, configuración inicial y final, contacto y aproximación, trayectoria y orientación, movimiento corporal, interacción entre objetos y recuperación de fallos).

Su relevancia actual radica en que supera a modelos propietarios de primer nivel (GPT-5.4, Gemini-3.1-Pro, Doubao-Seed-2.0-Pro) en el benchmark RoboFine-Bench, con un 68,2 % global en VQA de robótica frente al 60,2 % de GPT-5.4, y un 82,2 % en el subconjunto difícil de captioning. El modelo mantiene una ventana de contexto de 262.144 tokens, soporta vídeo multi-vista y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en pipelines de investigación en robótica y visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (Mixture of Experts), transformer con encoder de visión |
| Parametros totales | 403.397.928.944 (~403B, reportado como 397B en la model card) |
| Parametros activos | ~17B (10 de 512 expertos por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión completa; la model card menciona requisitos por precisión pero el detalle de cuantizaciones no se especifica) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Backbone de texto | 60 capas, hidden=4096 |
| Encoder de visión | 27 capas, hidden=1152, patch=16 |
| Modelo base | Qwen/Qwen3.5-VL-397B-A17B |
| Pipeline | video-text-to-text |
| Tamano del repo | 806,8 GB |

## Arquitectura y entrenamiento

RoboFine-VLM hereda la arquitectura Qwen3.5 MoE del modelo base Qwen3.5-VL-397B-A17B: un backbone de texto de 60 capas con dimensión oculta de 4096 y un encoder de visión de 27 capas con dimensión oculta de 1152 y parches de 16 píxeles. La capa MoE activa 10 de 512 expertos por token, lo que resulta en aproximadamente 17 mil millones de parámetros activos sobre un total de 397-403 mil millones, permitiendo un equilibrio entre capacidad y coste de inferencia. El modelo soporta entradas de vídeo multi-vista y procesa hasta 512 fotogramas a 4 fps en la configuración de evaluación.

El entrenamiento se realizó mediante ajuste supervisado (SFT) sobre datos de manipulación robótica, según indica la model card. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal del trabajo FineVLA es la alineación de instrucciones de grano fino para políticas visión-lenguaje-acción (VLA), descomponiendo la manipulación en diez dimensiones anotables que el modelo aprende a predecir. En la evaluación, RoboFine-VLM es el único modelo que no utiliza modo thinking, lo que sugiere que su rendimiento se obtiene con decodificación directa.

## Capacidades

- VQA sobre vídeos de manipulación robótica, con soporte multi-vista.
- Anotación fina de manipulación en 10 dimensiones: secuencia de acciones, actor activo, objeto objetivo, configuración inicial, configuración final, contacto y aproximación, trayectoria y orientación, movimiento corporal, interacción entre objetos y fallo/recuperación.
- Descomposición paso a paso de vídeos de manipulación (captioning de grano fino).
- Comprensión de estado final y recuperación de errores en secuencias robóticas.
- Procesamiento de vídeo con hasta 512 fotogramas a 4 fps.
- Soporte de API compatible con OpenAI Chat Completions (endpoints_compatible).
- Capacidades multilingües limitadas a inglés y chino.
- No se menciona soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Anotación automática de datasets de robótica: el modelo genera descripciones paso a paso en 10 dimensiones sobre vídeos de manipulación, lo que permite etiquetar grandes volúmenes de demostraciones para entrenar políticas VLA sin anotación humana exhaustiva.
- Evaluación de políticas de manipulación: dado un vídeo de ejecución, el modelo identifica configuración inicial y final, trayectoria y errores de recuperación, sirviendo como métrica automática de calidad de una política entrenada.
- Supervisión de robots en producción: con 262.144 tokens de contexto y soporte multi-vista, puede analizar secuencias largas de operación para detectar fallos de contacto, desviaciones de trayectoria o recuperaciones fallidas.
- Generación de instrucciones para aprendizaje por imitación: la descomposición fina (actor activo, objeto objetivo, orientación de herramienta) se puede convertir en instrucciones de alto nivel para políticas VLA ajustables.
- Investigación en visión-lenguaje-acción: como componente de percepción y razonamiento en arquitecturas FineVLA, el modelo interpreta el estado del entorno y guía la selección de acciones.
- Análisis de vídeo multi-vista en laboratorios de robótica: el soporte de múltiples cámaras permite reconstruir la escena y desambiguar objetos o brazos en configuraciones complejas.
- Benchmarking de modelos de robótica: al estar entrenado sobre RoboFine-Bench, sirve como referencia para comparar nuevos VLM en tareas de comprensión de manipulación.

## Benchmarks y rendimiento

Resultados en RoboFine-Bench (VQA, 500 muestras de manipulación en 10 datasets). Gnd. = grounding (AA, TO, IC); Act. = acción (AS, C&A, T&O, BM); State = estado (OI, FC, F&R).

| Modelo | Global | AA | TO | IC | AS | C&A | T&O | BM | OI | FC | F&R |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-Plus | 47,7 | 57,7 | 47,1 | 44,2 | 56,0 | 45,2 | 46,9 | 60,0 | 46,2 | 39,6 | 42,9 |
| Qwen3.5-Plus | 55,9 | 73,1 | 60,0 | 58,4 | 56,6 | 49,4 | 53,8 | 80,0 | 38,5 | 57,1 | 42,9 |
| Doubao-Seed-2.0-Pro | 58,5 | 63,5 | 55,3 | 53,2 | 62,4 | 49,7 | 58,8 | 70,0 | 53,8 | 64,3 | 50,0 |
| Gemini-3.1-Pro | 59,6 | 84,6 | 60,0 | 53,2 | 65,1 | 58,7 | 51,7 | 80,0 | 50,0 | 58,8 | 57,1 |
| GPT-5.4 | 60,2 | 84,6 | 60,0 | 49,4 | 64,7 | 60,7 | 53,1 | 80,0 | 61,5 | 59,9 | 50,0 |
| RoboFine-VLM | 68,2 | 82,7 | 65,9 | 68,8 | 70,6 | 69,0 | 63,0 | 100,0 | 61,5 | 65,4 | 78,6 |

Resultados en captioning (descomposición fina de pasos). Easy y Hard con métricas Cons., Cov. y A-Hal.

| Modelo | Easy Global | Easy Cons. | Easy Cov. | Easy A-Hal. | Hard Global | Hard Cons. | Hard Cov. | Hard A-Hal. |
|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-Plus | 75,4 | 75,2 | 58,2 | 92,8 | 64,4 | 67,4 | 54,3 | 71,6 |
| Qwen3.5-Plus | 76,6 | 75,3 | 59,1 | 95,5 | 72,4 | 71,0 | 55,1 | 91,2 |
| Doubao-Seed-2.0-Pro | 80,2 | 78,5 | 68,2 | 93,8 | 73,4 | 72,4 | 63,7 | 84,1 |
| Gemini-3.1-Pro | 80,1 | 79,9 | 62,7 | 97,7 | 75,9 | 75,7 | 58,5 | 93,4 |
| GPT-5.4 | 81,4 | 79,5 | 72,1 | 92,5 | 78,0 | 73,8 | 66,8 | 93,4 |
| RoboFine-VLM | 83,2 | 82,1 | 72,7 | 94,8 | 82,2 | 80,4 | 71,6 | 94,8 |

Ajustes de evaluación: fps=4, max_frames=512, temperature=0.0, top_p=0.95, thinking activo en todos los modelos excepto RoboFine-VLM.

## Requisitos de hardware

- Peso del modelo: 806,8 GB en el repositorio de Hugging Face (safetensors en precisión completa).
- VRAM estimada: la model card incluye una tabla de requisitos por precisión que no se ha podido recuperar completa en la información disponible; para pesos en FP16/BF16 se requiere un orden de magnitud de 800 GB de VRAM, lo que implica múltiples GPUs de 80 GB.
- GPU recomendadas: para inferencia en precisión completa, clústeres de GPUs de centro de datos (H100 80 GB, A100 80 GB) en configuración multi-GPU. No cabe en GPUs consumer (RTX 4090, 24 GB) en precisión completa.
- Opciones de cuantización: no se detallan cuantizaciones oficiales en la información disponible; el despliegue recomendado es mediante vLLM o SGLang con los pesos safetensors.
- Despliegue: vLLM y SGLang son los frameworks recomendados por el autor; el modelo expone una API compatible con OpenAI Chat Completions. No se menciona soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La model card advierte que la eficiencia de inferencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RoboFine VQA (global) | RoboFine Caption Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RoboFine-VLM | 397B (17B activos) | 262.144 | 68,2 | 82,2 | Apache 2.0 | Pesos abiertos en HF |
| Qwen3.5-Plus | no disponible | no disponible | 55,9 | 72,4 | propietaria | API |
| Gemini-3.1-Pro | no disponible | no disponible | 59,6 | 75,9 | propietaria | API |
| GPT-5.4 | no disponible | no disponible | 60,2 | 78,0 | propietaria | API |
| Doubao-Seed-2.0-Pro | no disponible | no disponible | 58,5 | 73,4 | propietaria | API |

RoboFine-VLM es el único de la comparativa con pesos abiertos y licencia Apache 2.0, y lidera el benchmark global de VQA de robótica y el subconjunto difícil de captioning. Los modelos propietarios comparados no publican parámetros ni contexto en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en vídeos de manipulación robótica; su rendimiento en tareas generales de visión-lenguaje fuera de ese dominio no se ha evaluado en la información disponible.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación en la descripción de pasos o estados no visibles en el vídeo, especialmente en secuencias largas o con oclusiones.
- El tamaño del repositorio (806,8 GB) y los requisitos de VRAM en precisión completa limitan su despliegue a infraestructura de centro de datos; no es viable en GPUs consumer sin cuantización, y no se documentan cuantizaciones oficiales.
- La model card advierte de que la eficiencia de inferencia varía entre frameworks; es necesario usar versiones recientes de vLLM o SGLang para un rendimiento óptimo.
- El modelo se entrenó con SFT sobre datos de robótica; no se documentan mitigaciones de sesgo ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, el uso comercial en robótica crítica requiere validación adicional por el riesgo de errores en la interpretación de estados o recuperaciones de fallos.
- No se especifican los datos de entrenamiento ni el número de tokens, lo que dificulta evaluar la cobertura de dominios y la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xlangai/RoboFine-VLM-397B-A17B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-VL-397B-A17B
- Dataset RoboFine-Bench: https://huggingface.co/datasets/xlangai/RoboFine-bench
- Artículo (arXiv): https://arxiv.org/abs/2605.27284
- Página del paper en HF: https://huggingface.co/papers/2605.27284
- Página del proyecto: https://finevla.xlang.ai/
- Repositorio GitHub: https://github.com/xlang-ai/FineVLA
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
