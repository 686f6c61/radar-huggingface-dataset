# sympo-paper/Llama-3.2-3B-Instruct-UFB-ROPO-noise0.4

## Resumen

Llama-3.2-3B-Instruct-UFB-ROPO-noise0.4 es un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, desarrollado por el autor sympo-paper como parte de la investigación publicada en el paper "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se entrena sobre UltraFeedback (binarizado) aplicando el método ROPO (α = 14), una técnica de optimización de preferencias diseñada para ser robusta frente a ruido en las etiquetas: en concreto, el 40% de los pares de preferencia del conjunto de entrenamiento tienen las etiquetas "chosen" y "rejected" intercambiadas de forma aleatoria.

Se trata de un modelo de 3.212.749.824 parámetros con arquitectura Transformer tipo Llama 3.2, orientado a generación de texto conversacional y a la experimentación con métodos de alineación robustos al ruido. Su relevancia radica en que sirve como referencia empírica para validar si las funciones de pérdida simétricas (como ROPO) mantienen el rendimiento del ajuste fino con preferencias cuando el dataset contiene un porcentaje elevado de anotaciones erróneas, un escenario frecuente en datasets construidos por anotadores humanos o modelos.

No es un modelo pensado para producción generalista, sino un artefacto de investigación reproducible (seed 0, hiperparámetros documentados) que permite comparar el efecto del ruido en las preferencias sobre el comportamiento final del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se inicializa desde el checkpoint `sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT`, es decir, se aplica un ajuste fino de preferencias sobre una versión previamente sometida a SFT con el mismo dataset. La arquitectura es la de Llama 3.2 3B Instruct: un decoder-only Transformer denso de 3.212.749.824 parámetros, sin mezcla de expertos.

El entrenamiento utiliza el dataset `HuggingFaceH4/ultrafeedback_binarized` (split `train_prefs`) con una inyección de ruido controlada: el 40% de los pares de preferencia tienen las etiquetas intercambiadas de forma independiente con probabilidad 0.4 (seed 0). El método de optimización es ROPO con α = 14 y β = 0.1, una variante de optimización de políticas con pérdida simétrica diseñada para ser insensible al ruido de etiquetas. Los hiperparámetros son: 1 época, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud máxima 512 tokens (prompt máximo 256), precisión bfloat16 y seed 0. El tokenizador conserva la plantilla de chat de Llama 3 con la que se entrenó el modelo.

## Capacidades

- Generación de texto conversacional en formato multi-turno usando la plantilla de chat de Llama 3.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Llama-3.2-3B-Instruct.
- Generación de código y matemáticas básicas (capacidades propias del modelo base, no verificadas en la información disponible).
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada; el modelo base Llama 3.2 3B Instruct sí lo soporta, pero no se documenta en esta ficha.
- Capacidades multilingües: no disponible (los idiomas no están declarados en los metadatos).
- Modo de razonamiento extendido (thinking): no disponible.
- Visión y audio: no disponible (el modelo base Llama-3.2-3B-Instruct es solo texto).

## Casos de uso

- Investigación en alineación robusta al ruido: el modelo sirve como checkpoint de referencia para reproducir los experimentos del paper SymPO y comparar ROPO frente a otros métodos (DPO, IPO, etc.) bajo el mismo nivel de ruido (40%).
- Evaluación de funciones de pérdida simétricas: permite medir empíricamente si la pérdida ROPO mantiene la calidad de las respuestas cuando el dataset de preferencias contiene etiquetas corruptas, usando el modelo SFT como línea base.
- Generación de respuestas conversacionales en entornos de laboratorio: al conservar la plantilla de chat de Llama 3, puede usarse con `transformers` para probar diálogos multi-turno y comparar la calidad frente al modelo base.
- Estudio de sensibilidad al ruido en datasets de anotación humana: útil para cuantificar cuánto degrada el rendimiento un 40% de etiquetas invertidas y si el método simétrico lo mitiga.
- Benchmarking de pipelines de preferencia: integrable en scripts de evaluación que comparen checkpoints entrenados con distintos niveles de ruido (0%, 20%, 40%) y distintos métodos.
- Docencia y formación: ejemplo reproducible (seed 0, hiperparámetros completos) para explicar cómo funciona la optimización de políticas con preferencias ruidosas y por qué las pérdidas simétricas son relevantes.
- Prototipado de asistentes conversacionales de bajo coste: con 3B parámetros puede ejecutarse en GPU de consumo para pruebas internas, aunque no está validado para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB de pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 8-10 GB de VRAM para contextos moderados.
- En cuantización de 8 bits: en torno a 3,5-4 GB de VRAM; en 4 bits: en torno a 2-2,5 GB (estimaciones basadas en el tamaño de parámetros, no verificadas en la información proporcionada).
- GPU recomendadas: A100, H100, L40S para inferencia de alta concurrencia; RTX 4090, RTX 3090 y RTX 4080 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16, y en tarjetas de 6 GB o más con cuantización de 4 bits.
- Opciones de despliegue: `transformers` (documentado en la model card), Text Generation Inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado en la información proporcionada).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo de alineacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-ROPO-noise0.4 | 3.212.749.824 | no disponible | ROPO con 40% de ruido en etiquetas | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | no disponible en esta ficha | RLHF/DPO de Meta | Llama 3.2 Community License | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3.212.749.824 | no disponible | SFT sobre UltraFeedback | Llama 3.2 Community License | Hugging Face (sympo-paper) |

La comparación principal es con el modelo base de Meta y con el checkpoint SFT del mismo autor: el modelo ROPO-noise0.4 se diferencia por aplicar optimización de preferencias robusta al ruido sobre el SFT, lo que permite medir el efecto del 40% de etiquetas corruptas frente a un entrenamiento sin ruido.

## Limitaciones y advertencias

- El modelo se entrenó con un 40% de etiquetas de preferencia invertidas de forma deliberada; su comportamiento puede diferir del modelo base en calidad de respuestas y alineación, y no se han publicado benchmarks que cuantifiquen esa diferencia.
- Riesgo de alucinación: heredado del modelo base Llama-3.2-3B-Instruct; no hay evaluación específica en la información disponible.
- Idiomas soportados no declarados en los metadatos; no se garantiza un rendimiento multilingüe más allá del comportamiento del modelo base.
- Longitud de contexto no documentada en la ficha; el entrenamiento usó longitud máxima 512 tokens, lo que puede limitar el rendimiento en contextos largos aunque la arquitectura base soporte más.
- Restricciones de licencia: sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial requiere cumplir con esas condiciones.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni soporte.
- No está pensado para producción: es un artefacto experimental del paper SymPO, sin garantías de robustez ni de seguridad en despliegues reales.
- El tokenizador conserva la plantilla de chat de Llama 3; un uso incorrecto de la plantilla puede degradar la calidad de las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-ROPO-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de inicialización: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Código: https://github.com/nissymori/SymPO
