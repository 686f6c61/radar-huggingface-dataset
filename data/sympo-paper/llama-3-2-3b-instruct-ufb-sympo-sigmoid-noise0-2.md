# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.2

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.2 es un fine-tune de investigación de Llama-3.2-3B-Instruct, publicado por el grupo sympo-paper junto con el artículo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde un checkpoint SFT del mismo grupo (Llama-3.2-3B-Instruct-UFB-SFT) y se entrena con SymPO, una variante de optimización de preferencias basada en pérdida sigmoide diseñada para ser robusta frente a ruido en las etiquetas.

Su particularidad es que el conjunto de entrenamiento (UltraFeedback binarizado) contiene un 20 % de pares con las etiquetas elegida/rechazada invertidas de forma aleatoria. El modelo sirve como artefacto reproducible para evaluar si las pérdidas simétricas mantienen la calidad de alineamiento cuando las preferencias están corruptas, un escenario habitual en pipelines reales de anotación.

Arquitectura transformer decoder-only de 3.212.749.824 parámetros (3,2 mil millones), contexto de 128 000 tokens heredado de la familia Llama 3.2 y pesos en safetensors en precisión bfloat16. Es un modelo de texto, sin visión ni audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.2; el entrenamiento usó max length 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; admisibles cuantizaciones estándar de Llama vía llama.cpp/GGUF, no verificadas por el autor) |
| Idiomas soportados | no disponible en la model card; hereda el multilingüismo de Llama 3.2 (8 idiomas oficiales) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se inicializa desde sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT. Sobre ese checkpoint se aplica SymPO con pérdida sigmoide, con β = 0.1 y clipping de la recompensa implícita β·log(π/π_ref) al intervalo [−20, 20]. El conjunto de datos es HuggingFaceH4/ultrafeedback_binarized (split `train_prefs`), con un 20 % de pares en los que elegida y rechazada se intercambian de forma independiente con probabilidad 0,2 (semilla 0).

Hiperparámetros de entrenamiento: 1 época, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud máxima 512 y longitud máxima de prompt 256, precisión bfloat16, semilla 0. La innovación técnica es el uso de una pérdida simétrica (sigmoid) en lugar de la logística estándar de DPO, de modo que el estimador de preferencias siga siendo consistente aunque una fracción de las etiquetas esté invertida. El tokenizer conserva la plantilla de chat de Llama 3.

## Capacidades

- Generación de texto conversacional con la plantilla de chat de Llama 3.
- Razonamiento de propósito general y respuesta a instrucciones, heredados del modelo base.
- Generación de código y matemáticas básicas (capacidades del modelo base, no reevaluadas en esta ficha).
- Soporte multilingüe limitado a los idiomas cubiertos por Llama 3.2 (no verificado en este checkpoint).
- No se documenta soporte específico de tool calling, function calling ni modo de razonamiento extendido en la model card.
- No dispone de visión, audio ni otras modalidades.
- El modelo está pensado como artefacto de investigación para estudiar robustez al ruido de etiquetas en optimización de preferencias, no como un asistente afinado para producción.

## Casos de uso

- Investigación en optimización de preferencias con ruido: reproducir el experimento del paper entrenando y comparando SymPO con DPO estándar sobre UltraFeedback con un 20 % de etiquetas invertidas, usando este checkpoint como referencia publicada.
- Evaluación de robustez de pérdidas: servir como baseline "entrenado con ruido" frente al mismo modelo entrenado sin ruido, para medir la degradación en benchmarks de alineamiento (MT-Bench, AlpacaEval, etc.).
- Estudio de calibración de recompensas implícitas: analizar cómo afecta el clipping [−20, 20] y β = 0.1 a la distribución de recompensas en un modelo pequeño de 3B.
- Prototipado de pipelines de RLHF/DPO: usar el checkpoint como punto de partida para experimentos de bajo coste en una sola GPU de 24 GB, antes de escalar a modelos mayores.
- Generación de texto en entornos con recursos limitados: al ser un modelo de 3B, puede ejecutarse en GPUs de consumo para tareas de chat o resumen no críticas.
- Docencia y formación: ejemplo reproducible de fine-tune con transformers, con todos los hiperparámetros y la semilla documentados, útil en cursos de alineamiento de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 6,4 GB solo de pesos, más overhead de activaciones y KV cache; con contexto de 128 000 tokens la KV cache crece de forma significativa.
- En cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits: en torno a 2-2,5 GB, más overhead.
- GPU recomendadas para bfloat16: A100 40/80 GB, H100, L40S; también cabe en RTX 4090 (24 GB) con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bfloat16 con contexto razonable, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (soporte oficial en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama/vLLM son plausibles por ser arquitectura Llama 3.2, aunque no están verificados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.2 | 3,2 B | 128 000 | SymPO sigmoide con 20 % de ruido en UltraFeedback | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 000 | RLHF oficial de Meta | Llama 3.2 Community License | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,2 B | 128 000 | SFT sobre UltraFeedback | Llama 3.2 Community License | Hugging Face (sympo-paper) |

Los tres comparten arquitectura, tamaño y licencia; la diferencia está en el objetivo de entrenamiento y en la presencia de ruido en las etiquetas. No se dispone de comparativas de rendimiento publicadas entre ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo se ha entrenado deliberadamente con un 20 % de etiquetas de preferencia invertidas; su calidad de alineamiento puede ser inferior a la de Llama-3.2-3B-Instruct original.
- No se han publicado evaluaciones de benchmarks ni de seguridad en la model card.
- Riesgo de alucinación y sesgos heredados de Llama 3.2 y de UltraFeedback; no se documentan mitigaciones específicas.
- El entrenamiento usó una longitud máxima de 512 tokens (prompt 256), por lo que el rendimiento con contextos largos no está validado aunque la arquitectura soporte 128 000.
- Idiomas soportados no documentados en la model card; el multilingüismo de Llama 3.2 no está verificado en este checkpoint.
- Uso comercial sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; es obligatorio cumplir ambas.
- Artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se documenta soporte de tool calling ni de modo de razonamiento; no asumir estas capacidades sin validarlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT inicial: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Paper (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Código SymPO: https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
