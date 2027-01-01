# Rashik24/Zero-450M

## Resumen

Zero-450M (OpenZero 450M) es un ajuste supervisado (SFT) de allenai/olmicro-450m-base, publicado por Rashik24 dentro del proyecto de investigación de personajes Dramatist. Su objetivo no es resolver tareas generales, sino encarnar a "Zero", un personaje ficticio con voz propia que habla de forma directa, tiene intereses definidos y, en ocasiones, se niega a colaborar.

El modelo se entrenó con 5.602 conversaciones sintéticas y 300 de validación del dataset Rashik24/OpenZero-SFT-6K, mediante LoRA (rango 64, alpha 128, dropout 0.05) que se fusionó en los pesos finales. No incluye actualizaciones por refuerzo (RL). El único idioma declarado es inglés.

Su relevancia es acotada pero clara: sirve como referencia pequeña (450M) para investigación de consistencia de personaje frente al modelo de comparación Moving Castles Zero 8B. En la evaluación emparejada de 197 escenarios pasó 125 (63,5%), con contradicciones factuales detectadas en 35 conversaciones (17,8%). Es un modelo de investigación de personajes, no un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (implementación custom "olmicro", requiere `trust_remote_code`) |
| Parametros totales | 450M (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16/safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible en la información proporcionada; el autor indica que se conservan los avisos de licencia upstream en el archivo LICENSE |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de allenai/olmicro-450m-base, un transformer causal pequeño de la familia Olmicro, cuya implementación se distribuye como código Python personalizado dentro del repositorio. El ajuste se realizó con LoRA (rango 64, alpha 128, dropout 0.05) sobre 5.602 conversaciones sintéticas de entrenamiento y 300 de validación, con supervisión únicamente sobre el texto del asistente y el token de fin de turno (formato ChatML, sin system prompt).

Los hiperparámetros reportados son: 3 épocas (522 pasos de optimizador), learning rate 0.001, batch size 16 y longitud de secuencia 4096. La ejecución en CUDA también entrenó los embeddings y la cabeza de salida, y el adaptador se fusionó en los pesos exportados. La pérdida de validación final fue 1.9464. No hay actualizaciones RL ni DPO. El propósito del entrenamiento es la consistencia de personaje, evaluada con la auditoría Petri-Bloom (258 escenarios, de los que 197 son comparables entre los tres modelos OpenZero y el Zero 8B original).

## Capacidades

- Generación de texto conversacional en inglés con un personaje definido ("Zero").
- Diálogo multi-turno, con historial pasado mediante `apply_chat_template`.
- Juego de rol (roleplay) y mantenimiento de rasgos de personalidad (59 de 62 rasgos cubiertos en el conjunto de evaluación emparejado).
- Comportamientos de negativa y terquedad deliberadas, diseñados para la investigación de personajes.
- Sin soporte documentado de tool calling ni function calling.
- Sin capacidades de razonamiento avanzado, visión, audio ni modo "thinking".
- Multilingüe: no disponible (solo inglés).

## Casos de uso

- Investigación de consistencia de personaje: usar el modelo como línea base pequeña (450M) frente a modelos mayores (Zero 8B) con la auditoría Petri-Bloom para medir adherencia a rasgos y contradicciones.
- Laboratorio de diálogo con negativas controladas: estudiar cómo responde un modelo pequeño cuando el personaje debe rechazar peticiones del usuario.
- Prototipado rápido de chatbots de personaje en local: al ser un modelo de 450M, permite iterar plantillas de chat y temperaturas en una GPU de consumo.
- Generación de datos sintéticos de rol: producir respuestas de personaje para construir o ampliar datasets de SFT de roleplay.
- Evaluación de plantillas ChatML sin system prompt: probar cómo afecta el formato de prompt en un modelo afinado sin prompt de sistema.
- Docencia y experimentación con LoRA fusionado: el repositorio incluye `training.json`, `checksums.json` y el archivo combinado original, útil para reproducir el pipeline de fine-tuning.

## Benchmarks y rendimiento

Los únicos resultados publicados son los de la evaluación de personaje, no benchmarks estándar de conocimiento o código.

| Evaluación | Resultado |
|---|---|
| Escenarios emparejados Petri-Bloom (197 de 258) | 125 pasos / 197 intentos (63,5%) |
| Revisión factual separada (mismas 197 conversaciones) | Contradicción en 35 conversaciones (17,8%) |
| Rasgos cubiertos en el conjunto emparejado | 59 de 62 |
| Pérdida de validación (SFT) | 1.9464 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 450M en bfloat16 ocupa aproximadamente 0,9 GB solo en pesos; con caché de atención y activaciones para 4096 tokens, cabría holgadamente en 2-3 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte bfloat16 (RTX 30xx/40xx en adelante) o, en su defecto, CPU para pruebas puntuales.
- Cabe en GPU de consumo: sí, incluidas RTX 3060 12 GB, RTX 4060 Ti y superiores; también en tarjetas de 8 GB.
- Opciones de despliegue: `transformers==5.15.1` con PyTorch y `trust_remote_code=True`, tal como indica el autor. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Propósito |
|---|---|---|---|---|
| OpenZero 450M (este) | 450M | 4096 tokens | No disponible | Personaje de investigación |
| Moving Castles Zero 8B (`movingcastles/zero`) | 8B (aprox.) | No disponible | No disponible | Modelo de comparación para el mismo personaje |
| allenai/olmicro-450m-base | 450M | No disponible | No disponible | Base preentrenada sin fine-tuning |
| Otros modelos OpenZero de la colección | No disponible | No disponible | No disponible | Variantes del mismo proyecto |

Los tres modelos OpenZero y el Zero 8B original participaron en los 197 escenarios comparables de Petri-Bloom; no se dispone de los resultados individuales de las otras variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigación de personajes; el autor advierte explícitamente que puede ser grosero, incoherente o factualmente incorrecto.
- Los resultados de evaluación corresponden a escenarios y rúbricas concretas; no miden inteligencia general ni capacidades de razonamiento.
- Riesgo de alucinación relevante: el 17,8% de conversaciones evaluadas mostró al menos una contradicción factual.
- Solo soporta inglés.
- Licencia no explicitada en la ficha de Hugging Face; se indica que los avisos upstream están en el archivo LICENSE del repositorio. Revisar antes de cualquier uso comercial.
- Requiere `trust_remote_code=True` y versiones muy concretas de `transformers` (5.15.1); el autor recomienda revisar los archivos Python de Olmicro antes de habilitar código personalizado y fijar la revisión del repositorio.
- Contexto limitado a 4096 tokens (longitud de entrenamiento), lo que restringe el historial de conversación.
- El modelo fue entrenado con LoRA fusionado y sin RL; no se han publicado mejoras posteriores.
- Comportamiento de negativa y terquedad es intencional; no debe desplegarse en atención al cliente real sin un sistema de control adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Rashik24/OpenZero-450M
- Modelo base: https://huggingface.co/allenai/olmicro-450m-base/tree/24b0186980af347b9bad0ffc5b43363fef50892b
- Playground: https://huggingface.co/spaces/Rashik24/OpenZero-Playground
- Colección OpenZero: https://huggingface.co/collections/Rashik24/openzero-6b3415c572e3157c7514d158
- Datos de entrenamiento: https://huggingface.co/datasets/Rashik24/OpenZero-SFT-6K
- Evaluación de desarrollo Petri-Bloom: https://huggingface.co/datasets/Rashik24/OpenZero-Petri-Bloom
- Gráfico radar de evaluación: https://rashik24-openzero-playground.static.hf.space/radar.html
- Proyecto Dramatist: https://github.com/RashikShahjahan/dramatist
- Modelo de comparación (Moving Castles Zero 8B): https://huggingface.co/movingcastles/zero
- Archivo original combinado (SFT Epoch3): https://huggingface.co/Rashik24/OpenZero-SFT-Epoch3/tree/53bfbd4d824e29dbdd593f63ae2c657cc47b720a/450m
