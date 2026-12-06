# ngqtrung/M3OPD-MixRL-Baseline-9B

## Resumen

M3OPD-MixRL-Baseline-9B es un modelo multimodal de tipo image-text-to-text publicado por el investigador ngqtrung (Nguyen Quang Trung) como parte del recetario M3OPD-Reasoner, orientado al post-entrenamiento de razonamiento multimodal. Se construye sobre Qwen3.5-9B mediante un ajuste fino supervisado (SFT) sobre los datos combinados de tres dominios (MixSFT) seguido de un entrenamiento con refuerzo usando el algoritmo GSPO sobre el conjunto completo de prompts de M3OPD-RL-193K. Es, por tanto, una línea base (baseline) del paper y no el modelo principal del recetario.

El modelo conserva la arquitectura, tokenizador, procesador y plantilla de chat de Qwen3.5-9B, con 9.409.813.744 parámetros reales según los pesos en safetensors (18,8 GB de repositorio). Su pipeline es image-text-to-text, por lo que acepta entradas de imagen y texto y genera respuestas razonadas en modo thinking. La relevancia actual reside en que documenta una receta reproducible de destilación on-policy con múltiples profesores y refuerzo para razonamiento multimodal, con datasets y checkpoints publicados abiertamente bajo licencia Apache 2.0.

La información disponible no detalla la longitud de contexto nativa ni los idiomas soportados más allá de la herencia de Qwen3.5-9B; el autor recomienda servir el modelo con `--max-model-len 40960` en vLLM, lo que sugiere un uso práctico en torno a 40.960 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal heredada de Qwen3.5-9B (detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; el autor sirve con `--max-model-len 40960` |
| Tipos de cuantizacion | no disponibles (solo pesos safetensors publicados) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y mantiene su arquitectura, tokenizador, procesador y plantilla de chat, por lo que es compatible con Transformers, vLLM y SGLang. El pipeline declarado es image-text-to-text, lo que confirma la capacidad de procesar imágenes junto a texto, aunque la model card no detalla el codificador visual ni la disposición de las capas internas.

El entrenamiento sigue dos fases: primero un SFT sobre los datos mixtos de los tres dominios del recetario (MixSFT), y después un refuerzo con GSPO sobre todos los prompts de M3OPD-RL-193K, usando los hiperparámetros GSPO de los profesores de cada dominio. Los conjuntos de datos empleados son M3OPD-SFT-1.35M y M3OPD-RL-193K, ambos publicados por el mismo autor. La evaluación y el entrenamiento se realizan con la plantilla de chat nativa de Qwen3.5, thinking activado, sin system prompt y con una línea de formato de respuesta tras la pregunta (por ejemplo, `Put your final answer within \boxed{}.`). No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas adicionales de DPO o RLHF más allá del GSPO descrito.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto y produce cadenas de razonamiento en modo thinking.
- Razonamiento matemático y de dominio científico, derivado del entrenamiento con datos SFT y RL de los tres dominios del recetario.
- Respuesta con formato controlado: admite instrucciones de formato como el encapsulado de la respuesta final en `\boxed{}`.
- Compatibilidad con tool calling y function calling: no disponible de forma explícita en la información proporcionada; al heredar la plantilla de Qwen3.5-9B, es plausible pero no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; el modo thinking y el entrenamiento con RL apuntan a razonamiento multi-paso, pero la model card no lo detalla.
- Capacidades multilingües: no disponibles.
- Capacidad de visión: confirmada por el pipeline image-text-to-text.

## Casos de uso

- Razonamiento sobre documentos escaneados: el modelo puede recibir una imagen de una página con texto y fórmulas y generar una respuesta razonada con el resultado final encapsulado, útil para tareas de extracción y cálculo sobre documentos científicos.
- Resolución de problemas matemáticos con imagen: adecuado para escenarios donde el enunciado llega como captura o fotografía y se requiere una cadena de razonamiento explícita antes de la respuesta, gracias al modo thinking y al formato `\boxed{}`.
- Evaluación de recetas de post-entrenamiento: sirve como línea base reproducible para comparar técnicas de destilación on-policy y RL en modelos multimodales de ~9B, con datasets y checkpoints públicos.
- Investigación en razonamiento multimodal: permite reproducir experimentos del paper M3OPD-Reasoner sobre los mismos datos y configuración GSPO, al estar toda la receta publicada.
- Asistente técnico con soporte de imágenes: puede integrarse en un servicio vLLM para responder consultas que combinen diagramas, gráficos o capturas con preguntas textuales, con un contexto práctico de hasta 40.960 tokens.
- Fine-tuning posterior y destilación: al compartir arquitectura y tokenizador con Qwen3.5-9B, es un punto de partida para ajustes específicos de dominio sobre datos propios, manteniendo compatibilidad con el ecosistema Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 19 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 24 GB o más para contextos cortos y 40-80 GB para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para servir con vLLM a 40.960 tokens de contexto; RTX 4090 24 GB puede alojar los pesos en BF16 pero con margen limitado para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB o RTX 3090 24 GB con contextos moderados; en GPUs de 16 GB requeriría cuantización, que no está publicada en el repositorio.
- Opciones de despliegue: vLLM (`vllm serve ngqtrung/M3OPD-MixRL-Baseline-9B --max-model-len 40960`), SGLang y Transformers; llama.cpp y Ollama no están confirmados al no haber pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M3OPD-MixRL-Baseline-9B | 9,4B | ~40.960 tokens (uso recomendado) | Imagen + texto | Apache 2.0 | Hugging Face, safetensors |
| Qwen3.5-9B (modelo base) | ~9B | no disponible | Imagen + texto | Apache 2.0 | Hugging Face |
| Checkpoints del recetario M3OPD-Reasoner | ~9B | no disponible | Imagen + texto | Apache 2.0 | Colección en Hugging Face |

La comparación con alternativas de otros autores no está disponible en la información proporcionada; el modelo base Qwen3.5-9B y los demás checkpoints del recetario son las referencias naturales.

## Limitaciones y advertencias

- Es una línea base del paper, no el modelo principal del recetario; su rendimiento puede ser inferior al de los checkpoints finales de M3OPD-Reasoner.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en razonamiento multimodal con imágenes ambiguas o de baja calidad.
- Sesgos conocidos: no documentados en la información disponible; al heredar el preentrenamiento de Qwen3.5-9B, arrastra los sesgos de su corpus.
- Idiomas soportados no declarados; el comportamiento fuera del inglés o del chino (idiomas típicos del ecosistema Qwen) no está verificado.
- Longitud de contexto nativa no especificada; el valor de 40.960 tokens corresponde a la configuración de servicio recomendada, no a un límite confirmado del modelo.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.
- Requiere respetar el formato de respuesta y la plantilla de chat de Qwen3.5 para un rendimiento óptimo; usos fuera de ese formato pueden degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datasets empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-MixRL-Baseline-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://arxiv.org/abs/2611.23034
- Página del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Código: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Colección del recetario: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
