# yv4cs/scam-check-xlmr-en-vi

## Resumen

`yv4cs/scam-check-xlmr-en-vi` es un clasificador de texto derivado de `FacebookAI/xlm-roberta-base`, afinado para puntuar en qué medida un mensaje SMS se parece a un fraude (smishing). Lo desarrolla el autor de GitHub `Yv4cs` como componente del proyecto `scam-check`, un agente de detección de estafas, y su función es actuar como filtro previo: los mensajes claramente legítimos se descartan sin invocar a un LLM, reduciendo coste y latencia en el pipeline.

El modelo tiene tres etiquetas (`legit`, `spam`, `scam`) con softmax, un vocabulario podado de 250.002 a 43.682 piezas y se distribuye en ONNX con cuantización dinámica int8 (115 MB). El autor advierte explícitamente de que es una "puerta", no un veredicto: la puntuación nunca se muestra al usuario final y no debe usarse por sí sola para declarar seguro un mensaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), clasificación de secuencia |
| Parametros totales | Aproximadamente 120M tras podar el vocabulario (278M originales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado configurado en el tokenizador) |
| Tipos de cuantizacion | int8 dinámica (ONNX) |
| Idiomas soportados | Inglés (en) y vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`, 115 MB) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base` y se afina sobre el split de entrenamiento del proyecto más un conjunto de 981 mensajes sintéticos etiquetados, generados con `scripts/distill.py --mode hard` (semilla 2). Posteriormente se podó el vocabulario de 250.002 a 43.682 piezas con `scripts/prune_vocab.py`, conservando tokens especiales, todos los caracteres individuales, las piezas usadas en entrenamiento y las más frecuentes de Wikipedia en inglés y vietnamita; no hubo reentrenamiento tras la poda. Finalmente se exportó a ONNX y se cuantizó a int8 con `scripts/export_onnx.py`.

Los datos de entrenamiento provienen de tres fuentes: UCI SMS Spam Collection (CC BY 4.0), SMS Phishing Dataset de Mishra & Soni (CC BY 4.0) y mensajes sintéticos de SMS australianos y de suplantación familiar ("Hi Mum") generados por un modelo local y verificados por código. El texto de Wikipedia solo se usó para contar frecuencias y elegir piezas de vocabulario; no forma parte del entrenamiento.

## Capacidades

- Clasificación de texto en tres clases (`legit`, `spam`, `scam`) con salida softmax.
- Detección de patrones de smishing en SMS en inglés y vietnamita.
- Filtro de bajo coste para pipelines con LLM: descarta mensajes con puntuación de fraude inferior a 0,02.
- Inferencia en CPU con ONNX Runtime, alrededor de 17 ms por mensaje en un hilo.
- Entrada de hasta 128 tokens con `input_ids` y `attention_mask`.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Filtrado previo en un agente antiphishing: el modelo puntúa cada SMS entrante y solo los que superan el umbral de 0,02 pasan a las comprobaciones deterministas y al LLM, lo que en el split de desarrollo reduce el tráfico al LLM al 21,2 % de los mensajes sin aumentar los fraudes no detectados.
- Moderación de SMS en operadores o agregadores: clasificación en lote en CPU con 17 ms por mensaje permite procesar decenas de miles de mensajes por hora en un solo núcleo.
- Enriquecimiento de alertas en sistemas SOC: añade una señal numérica de riesgo de smishing a los eventos de seguridad sin depender de servicios externos.
- Prototipado de clasificadores multilingües: sirve como punto de partida para afinar sobre datos propios en inglés o vietnamita gracias a la licencia MIT y al formato ONNX.
- Despliegue en dispositivos con recursos limitados: el archivo de 115 MB en int8 cabe en entornos edge o móviles con ONNX Runtime.
- Evaluación comparativa de pipelines: permite medir el ahorro de coste y latencia al insertar un filtro ligero antes de un LLM en tareas de detección de fraude.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas internas del sistema completo: en el split de desarrollo, el umbral de 0,02 envía el 21,2 % de los mensajes al LLM y mantiene un 1,2 % de fraudes no detectados (atribuidos al LLM). No hay cifras de MMLU, HumanEval, GSM8K ni de precisión/recall del clasificador aislado.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU con ONNX Runtime (`CPUExecutionProvider`).
- GPU recomendadas: no aplica; cualquier GPU con soporte ONNX Runtime es opcional.
- Cabe en cualquier equipo consumer: el archivo int8 ocupa 115 MB y el repo completo 0,1 GB.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integrable en servicios Python con `onnxruntime` y `tokenizers`.
- Latencia estimada: aproximadamente 17 ms por mensaje en un hilo de CPU.
- Throughput: no disponible de forma explícita; a partir de la latencia reportada se pueden estimar del orden de decenas de mensajes por segundo por núcleo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yv4cs/scam-check-xlmr-en-vi` | ~120M (podado) | 128 tokens | Clasificación SMS (legit/spam/scam) | MIT | Hugging Face, ONNX int8 |
| `FacebookAI/xlm-roberta-base` | 278M | 512 tokens | Modelo base multilingüe | MIT | Hugging Face |
| Clasificadores SMS spam basados en BERT | no disponible | no disponible | Clasificación binaria spam/ham | variable | Hugging Face |

El modelo se distingue del XLM-R base por su tamaño reducido (120M frente a 278M), su cuantización int8 y su especialización en tres clases de fraude SMS; frente a clasificadores binarios de spam, añade la distinción entre `spam` y `scam` y soporte para vietnamita.

## Limitaciones y advertencias

- Los fraudes reales del entrenamiento provienen de una única fuente (SMS de Reino Unido e India, alrededor de 2012); los fraudes australianos y vietnamitas actuales solo están cubiertos por mensajes sintéticos.
- El vietnamita está en el vocabulario, pero los datos etiquetados en ese idioma son escasos.
- No debe usarse la puntuación por sí sola para declarar seguro un mensaje; el propio autor indica que el modelo no certifica seguridad.
- Es un filtro ("gate"), no un detector completo: su salida se combina con comprobaciones deterministas y un LLM.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de falsos negativos y falsos positivos en dominios no representados en el entrenamiento.
- El umbral de 0,02 está calibrado para el pipeline del proyecto; reutilizarlo fuera de ese contexto requiere recalibración.
- Licencia MIT: permite uso comercial con atribución, sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/yv4cs/scam-check-xlmr-en-vi
- Repositorio del proyecto: https://github.com/Yv4cs/Security-scam-check-agent
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- UCI SMS Spam Collection: https://archive.ics.uci.edu/dataset/228/sms+spam+collection
- SMS Phishing Dataset (Mishra & Soni): https://data.mendeley.com/datasets/f45bkkt8pr/1
