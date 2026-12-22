# yunjae-won/CRISP-Qwen3-1.7B-OPD

## Resumen

CRISP-Qwen3-1.7B-OPD es un ajuste fino por destilación de conocimiento (knowledge distillation) del modelo Qwen3-1.7B de Alibaba, publicado por el usuario yunjae-won. El modelo se entrena con el método OPD (On-Policy Distillation) descrito en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027), donde la recompensa se define como la diferencia de log-probabilidades por token entre un profesor fuerte (Qwen3-14B) y un profesor débil (Qwen3-1.7B).

El objetivo es mejorar las capacidades matemáticas de un modelo pequeño de 1.700 millones de parámetros mediante destilación contrastiva, aprovechando el modelo base como "profesor peor" fiable. Se entrena sobre un subconjunto de OpenThoughts math (30.000 ejemplos) durante 100 pasos con coeficiente KL β=1, y se publica el checkpoint step-50 como versión principal.

Es relevante porque propone una técnica de destilación que no requiere un profesor perfecto y porque demuestra que modelos de menos de 2.000 millones de parámetros pueden mejorar en razonamiento matemático con un coste de entrenamiento muy reducido (100 pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (~1,72 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El ajuste se realiza mediante OPD (On-Policy Distillation), un método de destilación contrastiva en el que la señal de recompensa es la diferencia de log-probabilidades por token entre Qwen3-14B (numerador, profesor fuerte) y Qwen3-1.7B (denominador, profesor débil). Ambos profesores usan el prompt estándar de matemáticas.

El entrenamiento emplea el split de matemáticas de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`), con coeficiente KL β=1 y 100 pasos totales. Se publican checkpoints cada 10 pasos (`step-10` a `step-100`), y `main` apunta a `step-50`, que es el checkpoint reportado en la Tabla 3 del artículo con una precisión media Accuracy@12 del 17,68 %. La evaluación se realizó con el modo de pensamiento desactivado, 12 muestras por problema, temperatura 1.0, top-p 1.0, sin top-k y límite de 16.384 tokens nuevos.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento matemático: es el foco principal del ajuste, entrenado sobre OpenThoughts math.
- Destilación de conocimiento desde un modelo profesor de mayor tamaño (Qwen3-14B).
- Soporte de etiquetas think heredado de Qwen3 (la evaluación se hizo con el modo de pensamiento desactivado).
- Compatible con `text-generation-inference` y `endpoints_compatible` según los tags del Hub.
- Capacidades multilingües: no disponibles (no especificadas en la model card).
- Tool calling / function calling: no disponible (no documentado para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado específicamente sobre OpenThoughts math y evaluado en AMC23, AIME24, AIME25 y HMMT25, por lo que es adecuado para generar soluciones paso a paso en entornos educativos o de investigación.
- Destilación y experimentación académica: sirve como caso reproducible del método OPD para investigadores que quieran replicar destilación contrastiva con profesores fuertes y débiles sobre modelos pequeños.
- Generación de datos sintéticos matemáticos: al ser un modelo de 1,7B, puede desplegarse en lote para producir soluciones candidatas que luego se filtren con un modelo mayor.
- Prototipado en entornos con recursos limitados: con 1,72B de parámetros cabe en GPUs de consumo en cuantización de 4-8 bits, útil para pruebas locales de pipelines de razonamiento.
- Evaluación comparativa de técnicas de destilación: los checkpoints intermedios (`step-10` a `step-100`) permiten estudiar la evolución del rendimiento a lo largo del entrenamiento.
- Integración en pipelines de TGI: los tags `text-generation-inference` y `endpoints_compatible` indican compatibilidad con despliegues gestionados de Hugging Face.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 17,68 % (step-50) |
| Modo de evaluacion | thinking desactivado, 12 muestras, temp 1.0, top-p 1.0, sin top-k, max 16.384 tokens nuevos |

No se han publicado resultados de benchmarks individuales por conjunto (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en fp16/bf16 (1,72B × 2 bytes); ~1,8 GB en cuantización de 8 bits y ~1 GB en 4 bits (estimación estándar, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en fp16 y en tarjetas con 2 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles de Hugging Face. No se documentan integraciones con vLLM, llama.cpp u Ollama, aunque al ser un transformer Qwen3 estándar son viables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-1.7B-OPD | 1,72B | no disponible | 17,68 % Accuracy@12 medio en matemáticas | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face (modelo base) |
| Qwen/Qwen3-14B (profesor) | 14B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face (profesor) |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo base Qwen3-1.7B y la del propio ajuste.
- Idiomas soportados no disponibles: no se documenta el comportamiento multilingüe.
- Longitud de contexto no disponible en la model card; depende del modelo base.
- Riesgo de alucinación: es un modelo de 1,72B ajustado solo 100 pasos sobre datos matemáticos; fuera del dominio matemático su calidad puede degradarse respecto al base.
- Evaluación limitada: solo se reporta Accuracy@12 medio en cinco conjuntos matemáticos, sin benchmarks generales (MMLU, HumanEval, etc.).
- El rendimiento reportado (17,68 %) es bajo en términos absolutos, por lo que no es adecuado para tareas de matemáticas de alta fiabilidad sin verificación posterior.
- El modelo se entrenó con el modo de pensamiento desactivado en evaluación; el comportamiento con etiquetas think activadas no está documentado.
- Sin descargas ni likes en el Hub en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- El tamaño del repositorio (34,4 GB) es grande para un modelo de 1,72B, probablemente por incluir múltiples checkpoints; conviene descargar solo la revisión deseada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B-OPD
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B-OPD/tree/step-50
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Artículo: https://arxiv.org/abs/2612.15491
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
