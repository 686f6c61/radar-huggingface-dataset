# OmarMaqousi/arabic-intent-massive-xlmr-large

## Resumen

`arabic-intent-massive-xlmr-large` es un modelo de clasificación de intenciones en árabe desarrollado por OmarMaqousi, obtenido mediante ajuste fino de `FacebookAI/xlm-roberta-large` (aproximadamente 560 millones de parámetros totales) sobre el split oficial en árabe Saudí (`ar-SA`) del benchmark Amazon MASSIVE. Su tarea es mapear una frase de usuario en árabe, tanto en árabe estándar moderno como en variantes dialectales cotidianas, a una de 60 intenciones predefinidas propias de asistentes virtuales (alarmas, calendario, clima, música, domótica, transporte, consultas factuales, etc.).

El modelo resuelve el primer paso de cualquier pipeline de NLU conversacional: la detección de intención previa a la extracción de entidades y a la ejecución de la acción. Frente a enfoques basados en palabras clave o reglas, ofrece una clasificación probabilística con 60 clases y una precisión top-3 superior al 95 %, lo que permite enrutar peticiones ambiguas hacia mecanismos de desambiguación o confirmación con el usuario.

Es relevante ahora porque el árabe está infrarrepresentado en herramientas de NLU para asistentes, y MASSIVE proporciona un conjunto de evaluación estandarizado y reproducible con splits oficiales sin fuga de datos. El modelo se publica con licencia MIT y en formato `safetensors` compatible con `transformers`, lo que facilita su integración en producción sin restricciones comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large, `AutoModelForSequenceClassification` con 60 etiquetas) |
| Parámetros totales | 559.951.932 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible oficialmente; el entrenamiento usó `max_length=96` tokens |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors; admisible cuantización posterior con herramientas estándar) |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (tamaño del repositorio: 2,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-large`, un encoder transformer de tipo RoBERTa multilingüe con 24 capas y 1.024 dimensiones de representación oculta, y le añade una cabeza de clasificación secuencial de 60 clases. Se ajustó sobre el split oficial de Amazon MASSIVE en árabe Saudí (`mteb/amazon_massive_intent`, configuración `ar`), con 11.514 ejemplos de entrenamiento, 2.033 de validación y 2.974 de test, preservando los splits oficiales sin fuga de datos.

El procedimiento de entrenamiento incluyó varias técnicas para mejorar la generalización en un conjunto desbalanceado de 60 clases: decaimiento del learning rate por capas (LLRD) con factor 0,95 y multiplicador de 3,0 en la cabeza de clasificación; regularización R-Drop con divergencia KL simétrica (`alpha=0,3`) entre dos pasadas con dropout; label smoothing de 0,05; schedule coseno con 10 % de warmup; clipping de gradientes (`max_grad_norm=1,0`); y early stopping con paciencia 3. Los hiperparámetros principales fueron batch efectivo de 32, learning rate base de 1,5e-05, longitud máxima de secuencia de 96 tokens, hasta 8 épocas, weight decay de 0,01 y semilla 42.

## Capacidades

- Clasificación de texto en árabe en 60 intenciones de asistente virtual (alarmas, calendario, clima, música, domótica, listas, correo, consultas factuales, recomendaciones, transporte, comida a domicilio, redes sociales, etc.).
- Manejo de árabe estándar moderno y de variantes dialectales cotidianas presentes en MASSIVE (`ar-SA`).
- Salida probabilística por clase (softmax sobre 60 logits), apta para umbrales de confianza y desambiguación top-k.
- Calibración de probabilidades: ECE de 0,0428 sin calibrar y 0,0290 con temperatura `T=1,04`.
- Integración directa con `transformers` (`pipeline("text-classification")` y `AutoModelForSequenceClassification`).
- No es un modelo generativo: no produce texto, no soporta tool calling, ni razonamiento multi-paso, ni capacidades de visión o audio.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz en árabe: el modelo clasifica cada transcripción (ASR) en una de las 60 intenciones y permite despachar la petición al módulo correspondiente (alarmas, música, clima). Su top-3 del 95,02 % es útil para pedir confirmación cuando la primera predicción no es suficientemente confiable.
- Atención al cliente automatizada en árabe: como primera etapa de un pipeline de NLU, clasifica la consulta del usuario antes de invocar un modelo generativo o un flujo de negocio, reduciendo el coste computacional frente a usar un LLM para todo.
- Automatización de domótica por voz: las clases `iot_*` (encendido/apagado de luces Hue, WeMo, café, limpieza) permiten construir comandos estructurados a partir de frases en árabe dialectal.
- Moderación y análisis de tráfico conversacional: clasificar los mensajes entrantes de un chatbot en categorías de intención sirve para métricas de producto (qué piden los usuarios) y para priorizar mejoras del sistema.
- Sistemas de reservas y pedidos: las clases `takeaway_*`, `transport_taxi`, `transport_ticket` y `calendar_set` permiten construir interfaces conversacionales para pedir comida, taxis o entradas sin requerir un LLM en la ruta crítica.
- Investigación en NLU árabe: el modelo sirve como baseline reproducible sobre MASSIVE (`ar-SA`), con splits oficiales y métricas publicadas, para comparar nuevas arquitecturas o técnicas de ajuste fino.
- Extracción de intención en formularios o buscadores internos: clasificar consultas escritas en árabe para redirigirlas al departamento o sección correspondiente.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test oficial de Amazon MASSIVE en árabe (`ar-SA`, 2.974 ejemplos, 60 intenciones). Los valores están marcados como no verificados en el model-index:

| Métrica | Valor |
|---|---:|
| Accuracy | 84,16 % |
| Macro F1 (60 clases) | 80,17 % |
| Weighted F1 | 84,04 % |
| Top-3 Accuracy | 95,02 % |
| Top-5 Accuracy | 97,01 % |
| Expected Calibration Error (ECE) | 0,0428 (calibrado con `T=1,04`: 0,0290) |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 2,2 GB de pesos más overhead de activaciones; el repositorio ocupa 2,3 GB.
- En fp16/bf16: aproximadamente 1,1-1,2 GB de pesos, más el overhead del runtime (típicamente 1,5-2 GB en total).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en inferencia por lotes pequeños; A100, H100 o L4 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4070, RTX 4090 y GPUs similares; también en GPUs de 4-6 GB con fp16 y lotes reducidos.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` (etiqueta `text-embeddings-inference` y `endpoints_compatible` en el Hub), exportación a ONNX y despliegue con servidores de inferencia estándar; el modelo no está pensado para `llama.cpp` u Ollama porque no es generativo.
- Latencia y throughput: no disponibles en la información proporcionada. La longitud máxima de entrenamiento (96 tokens) sugiere que las entradas son cortas y que la latencia será baja por petición, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks de modelos comparables en MASSIVE árabe, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia cualitativa:

| Modelo | Parámetros | Contexto | Métrica MASSIVE (ar) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `OmarMaqousi/arabic-intent-massive-xlmr-large` | 559.951.932 | entrenado a 96 tokens | Accuracy 84,16 %, Macro F1 80,17 % | MIT | Hugging Face |
| `FacebookAI/xlm-roberta-large` (base sin ajustar) | ~560 M | 512 tokens (arquitectura) | no disponible | MIT | Hugging Face |
| Otros modelos ajustados en MASSIVE árabe | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al entrenarse solo con el split `ar-SA` de MASSIVE, el modelo puede no generalizar igual de bien a otros dialectos árabes (egipcio, marroquí, levantino) ni a registros formales alejados del dominio de asistentes virtuales.
- Riesgo de alucinación: el modelo no genera texto, por lo que no alucina contenido; sin embargo, puede asignar con alta confianza una intención incorrecta cuando la frase está fuera del dominio de las 60 clases de MASSIVE.
- Limitaciones de contexto: el entrenamiento usó `max_length=96` tokens; frases más largas se truncarán y pueden degradar la predicción. No hay datos publicados sobre comportamiento con entradas muy cortas o con mezcla de idiomas.
- Cobertura de clases: solo clasifica entre las 60 intenciones de MASSIVE; cualquier petición fuera de ese conjunto se forzará a la clase más cercana sin señal explícita de "fuera de dominio".
- Licencia: MIT, sin restricciones para uso comercial, pero conviene revisar la licencia del dataset MASSIVE y del modelo base (`FacebookAI/xlm-roberta-large`, MIT) para cumplir con sus términos.
- Métricas no verificadas: los resultados del model-index figuran como `verified: false`; deben tomarse como declaraciones del autor hasta ser reproducidos.
- Advertencia de producción: la calibración sin ajustar (ECE 0,0428) puede ser insuficiente para umbrales estrictos; aplicar temperatura `T=1,04` si se necesita mayor fiabilidad probabilística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmarMaqousi/arabic-intent-massive-xlmr-large
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Dataset Amazon MASSIVE (intent): https://huggingface.co/datasets/mteb/amazon_massive_intent
- Benchmark Amazon Science MASSIVE: no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
