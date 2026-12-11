# Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit

## Resumen

Llama-3.2-3B-Instruct-MLX-6bit es una versión cuantizada a 6 bits en formato MLX del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. El modelo base es un transformer autorregresivo de 3.212.749.824 parámetros desarrollado por Meta, afinado con SFT y RLHF para diálogo multilingüe y casos de uso agénticos. Esta release concreta convierte los pesos originales a un formato optimizado para el framework MLX de Apple, lo que permite ejecutar el modelo de forma eficiente en hardware Apple Silicon (chips M1, M2, M3, M4 y superiores).

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en Mac con una ventana de contexto reducida a 8k tokens (frente a los 128k del modelo original en BF16), tal como documenta la model card para las versiones cuantizadas de Llama 3.2. El repositorio ocupa 2,8 GB y los pesos en 6 bits pesan 2,77 GB, con una degradación mínima frente a la referencia BF16: KL de 0,001929 en WikiText-2 y un 97,65% de coincidencia top-1.

Xylolabs publica además variantes de 3, 4 y 8 bits, lo que permite ajustar el equilibrio entre tamaño y fidelidad. El modelo conserva la licencia Llama 3.2 Community License del original, con restricciones comerciales específicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo optimizado (Llama 3.2), con Grouped-Query Attention (GQA) y shared embeddings |
| Parametros totales | 3.212.749.824 (3,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8k tokens en la versión cuantizada (128k en el modelo original BF16) |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica también 3, 4 y 8 bits |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español y tailandés (soporte oficial); entrenado en una colección más amplia |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer autorregresivo de Llama 3.2 con atención de consultas agrupadas (GQA) y embeddings compartidos, diseñado para mejorar la escalabilidad en inferencia. Según la model card, el modelo original fue preentrenado con hasta 9 billones (9T) de tokens sobre una mezcla nueva de datos públicos en línea, con fecha de corte de conocimiento en diciembre de 2023. Las versiones instruct se afinan con supervisión (SFT) y aprendizaje por refuerzo con retroalimentación humana (RLHF) para alinear el comportamiento con preferencias humanas de utilidad y seguridad.

Esta release de Xylolabs no reentrena ni modifica el comportamiento del modelo: aplica cuantización de 6 bits sobre los pesos originales (commit `0cb88a4f764b`) y los empaqueta en formato MLX. La model card reporta métricas de fidelidad frente a una referencia BF16 en GPU completa, con un control self-KL de 0,000000, lo que indica que la metodología de evaluación compara la salida cuantizada con la del modelo sin cuantizar. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en esta release.

## Capacidades

- Generación de texto y diálogo multilingüe en ocho idiomas oficiales, incluido el español.
- Razonamiento y tareas de resumen, recuperación de conocimiento y aplicaciones agénticas, según los usos previstos del modelo base.
- Generación de código, ya que el modelo base produce texto y código como salida.
- Soporte de conversaciones multi-turno en formato chat (modelo instruct).
- Capacidades agénticas de recuperación y resumen declaradas por Meta para la familia Llama 3.2 instruct.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.
- No se documenta modo thinking, visión ni audio en esta variante (el modelo base es solo texto).
- Capacidades multilingües limitadas a los idiomas oficialmente soportados; el resto requiere fine-tuning según la licencia.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar diálogos multi-turno en español y otros idiomas directamente en Apple Silicon mediante MLX, sin necesidad de GPU dedicada, gracias a su tamaño de 2,77 GB en 6 bits.
- Prototipado rápido en portátiles Apple: investigadores pueden cargar el modelo con la librería mlx y evaluar respuestas instruct en local con una fidelidad del 97,65% top-1 respecto a BF16, adecuado para experimentos que no requieran la ventana completa de 128k.
- Generación de código en entornos de desarrollo locales: al producir texto y código, puede integrarse en editores o scripts de automatización en macOS para autocompletado y explicación de fragmentos, con la ventaja de no enviar datos a la nube.
- Resumen de documentos de extensión moderada: con 8k tokens de contexto, es apto para resumir artículos, informes o hilos de conversación que quepan en esa ventana, ejecutándose de forma privada en el dispositivo.
- Aplicaciones de privacidad por diseño: al ejecutarse localmente en hardware Apple, permite procesar texto sensible (notas clínicas, contratos) sin salida a servidores externos, cumpliendo requisitos de confidencialidad.
- Evaluación comparativa de cuantizaciones: sirve como referencia de 6 bits frente a las variantes de 3, 4 y 8 bits del mismo autor para medir el impacto de la cuantización en tareas concretas antes de elegir un tamaño en producción.
- Educación y demos offline: útil para talleres y demostraciones en entornos sin conectividad, donde se necesita un modelo instruct multilingüe ligero que quepa en memoria unificada de un Mac.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de cuantización frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit | 2,77 GB | 0,001929 | 97,65% | 0,002904 | 97,80% | 0,002717 | 96,71% | 7/7 |
| MLX 8-bit | 3,41 GB | 0,001313 | 98,14% | 0,001379 | 98,69% | 0,001863 | 97,75% | no disponible |
| MLX 4-bit | 1,85 GB | 0,037574 | 90,15% | 0,041731 | 91,31% | 0,050510 | 87,10% | no disponible |
| MLX 3-bit | 1,680 GB | 0,097052 | 85,86% | 0,104113 | 86,78% | 0,112110 | 81,71% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos en 6 bits ocupan 2,77 GB; con overhead de runtime MLX, se recomienda al menos 4-6 GB de memoria unificada libre.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y superiores) con memoria unificada; el formato MLX no está pensado para GPU NVIDIA.
- Cabe en cualquier Mac con 8 GB o más de memoria unificada; en modelos con 16 GB o más hay margen para contexto largo y otras aplicaciones.
- Opciones de despliegue: librería `mlx` (MLX LM) en macOS; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en esta release, ya que el formato es específico de MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para GPU NVIDIA o despliegue en servidor, sería necesario usar los pesos originales BF16 o una cuantización GGUF/AWQ, no esta release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-6bit | 3,21B | 8k (cuantizado) | MLX safetensors | Llama 3.2 Community | Hugging Face, 40 descargas |
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3,21B | 8k (cuantizado) | MLX safetensors | Llama 3.2 Community | Hugging Face |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3,21B | 8k (cuantizado) | MLX safetensors | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128k | safetensors | Llama 3.2 Community | Hugging Face |

Las variantes del mismo autor difieren en tamaño y fidelidad: 8 bits ofrece mayor precisión (98,14% top-1 en WikiText-2) a costa de 3,41 GB; 4 bits reduce a 1,85 GB con caída notable (90,15% top-1); 3 bits baja a 1,680 GB con 85,86% top-1. El modelo original BF16 conserva la ventana de 128k tokens, mientras que las versiones cuantizadas se limitan a 8k según la model card.

## Limitaciones y advertencias

- La ventana de contexto se reduce a 8k tokens en la versión cuantizada, frente a los 128k del modelo original; esto limita tareas de contexto largo.
- Riesgo de alucinación inherente a los modelos de lenguaje de 3B parámetros; la cuantización puede amplificar ligeramente las desviaciones, aunque el KL reportado es bajo (0,001929 en WikiText-2).
- Sesgos conocidos del modelo base Llama 3.2, derivados de los datos de preentrenamiento y del proceso de RLHF; no se documentan evaluaciones de sesgo específicas para esta release.
- Licencia Llama 3.2 Community License: permite uso comercial con restricciones (por ejemplo, obligaciones de atribución "Built with Llama" y límites para empresas con más de 700 millones de usuarios mensuales); debe revisarse el texto completo antes de producción.
- Restricciones de la Acceptable Use Policy de Meta, incluidas en `USE_POLICY.md`.
- Solo texto: no soporta visión ni audio.
- Compatibilidad limitada a MLX y hardware Apple Silicon; no es portable a GPU NVIDIA sin reconversión.
- El modelo es estático (entrenado con un dataset offline con corte en diciembre de 2023); no incorpora conocimiento posterior.
- El número de descargas (40) y likes (0) es bajo, lo que sugiere poca validación comunitaria de esta release concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- README de Llama Models: https://github.com/meta-llama/llama-models/blob/main/README.md
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
- Paper referenciado (arxiv:2204.05149): https://arxiv.org/abs/2204.05149
- Paper referenciado (arxiv:2405.16406): https://arxiv.org/abs/2405.16406
