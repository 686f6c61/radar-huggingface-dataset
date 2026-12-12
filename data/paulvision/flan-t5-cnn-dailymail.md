# paulvision/flan-t5-cnn-dailymail

## Resumen

`paulvision/flan-t5-cnn-dailymail` es un ajuste fino (fine-tuning) del modelo `google/flan-t5-base` orientado a la tarea de resumen abstractivo de noticias en inglés. Lo publica el usuario `paulvision` en Hugging Face y se entrena sobre el subconjunto de 2000 ejemplos de entrenamiento del dataset `abisee/cnn_dailymail` (configuración 3.0.0). El modelo resultante conserva la arquitectura encoder-decoder de T5 y los 247.577.856 parámetros del modelo base, con un tamaño de repositorio de 1.0 GB en formato safetensors.

El interés de esta ficha es doble. Por un lado, documenta un caso de ajuste fino ligero (una sola época, 2000 muestras, GPU NVIDIA L4 en Google Colab) que sirve como referencia de bajo coste para tareas de resumen. Por otro, los resultados publicados por el autor muestran que el ajuste fino no supera al modelo base en ninguna métrica ROUGE del conjunto de test, lo que lo convierte en un ejemplo útil de cómo un entrenamiento insuficiente puede degradar el rendimiento respecto al punto de partida.

El modelo es relevante para quienes necesitan un resumen extractivo-abstra ctivo de artículos periodísticos en inglés con recursos mínimos, siempre que se asuma su limitación de contexto (512 tokens) y la necesidad de revisión humana. No está pensado para uso en producción de alto riesgo sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, variante FLAN-T5) |
| Parametros totales | 247.577.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite de entrada de T5; el autor indica que los artículos más largos se dividen en fragmentos independientes) |
| Tipos de cuantizacion | no disponible en la model card; al ser un modelo T5 de 247M es compatible con cuantización a 8 y 4 bits mediante herramientas estándar (bitsandbytes, GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-base`, un transformer encoder-decoder con atención completa (no es MoE ni SSM) preentrenado por Google con instrucciones FLAN. El ajuste fino se realiza sobre el dataset `abisee/cnn_dailymail` versión 3.0.0, con un subconjunto de 2000 ejemplos de entrenamiento, 100 de validación y 100 de test (semilla 42). El entrenamiento se ejecuta en una GPU NVIDIA L4 con precisión BF16 y TF32, batch size de 4 con 2 pasos de acumulación (tamaño efectivo 8), learning rate 5e-05 y una sola época. La tokenización emplea ventanas aleatorias deterministas.

La decodificación en inferencia usa `num_beams=4`, `no_repeat_ngram_size=3`, `repetition_penalty=1.2` y `max_new_tokens=128`. No se documenta uso de RLHF, DPO ni técnicas de alineación adicionales; es un ajuste fino supervisado estándar sobre pares artículo-resumen. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del subconjunto indicado.

## Capacidades

- Generación de resúmenes abstractivos de artículos periodísticos en inglés.
- Comprensión lectora y extracción de ideas principales en textos de hasta 512 tokens por fragmento.
- Generación de texto condicionada a una instrucción (herencia del preentrenamiento FLAN del modelo base).
- Capacidad multilingüe limitada: el ajuste fino se realiza solo en inglés y la model card declara únicamente `en`.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking mode).
- No se documenta capacidad de código ni matemáticas más allá de lo que herede del modelo base.

## Casos de uso

- Resumen de noticias para boletines internos: el modelo recibe el cuerpo de un artículo de hasta 512 tokens y devuelve un resumen de hasta 128 tokens nuevos, adecuado para generar titulares y entradillas en un pipeline de curación de contenido en inglés.
- Preprocesado de corpus periodísticos para investigación: se puede usar para generar resúmenes de referencia de un subconjunto de CNN/DailyMail y comparar con otros sistemas de resumen en experiments académicos de bajo coste.
- Generación de resúmenes de actas o comunicados breves: cualquier texto en inglés que quepa en 512 tokens (comunicados de prensa, notas de producto) puede resumirse con la configuración de decodificación documentada.
- Prototipado rápido de funcionalidades de resumen: al ser un modelo de 247M parámetros y 1 GB de pesos, se puede desplegar en una GPU consumer o incluso en CPU para validar una idea de producto antes de invertir en modelos mayores.
- Filtrado y triaje de contenido: en un sistema de monitorización de medios, el modelo puede generar un resumen corto de cada artículo para que un humano decida si merece lectura completa, reduciendo el tiempo de revisión.
- Docencia y experimentación con fine-tuning: sirve como ejemplo reproducible de ajuste fino de T5 en Colab con métricas ROUGE publicadas, útil para cursos de NLP que quieran mostrar el impacto de un entrenamiento insuficiente frente al modelo base.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test retenido (100 artículos), comparando el modelo base `google/flan-t5-base` con el modelo ajustado:

| Metrica | Baseline | Fine-Tuned |
|---|---:|---:|
| ROUGE-1 | 0.3799 | 0.3698 |
| ROUGE-2 | 0.1686 | 0.1574 |
| ROUGE-L | 0.2510 | 0.2434 |
| ROUGE-Lsum | 0.3184 | 0.3095 |
| Articulos con trigramas repetidos | 36 | 34 |
| Articulos con frases duplicadas | 0 | 0 |

El ajuste fino empeora todas las métricas ROUGE respecto al baseline. La única mejora es una reducción marginal de artículos con trigramas repetidos (de 36 a 34). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,5 GB para los pesos (247M parámetros) más overhead de activaciones y KV cache; en la práctica, menos de 2 GB en total.
- VRAM estimada en cuantización de 8 bits: en torno a 0,3 GB de pesos; en 4 bits, alrededor de 0,15 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el autor entrenó en una NVIDIA L4. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (PyTorch), `vLLM` (soporte de T5 encoder-decoder), `TGI`, `llama.cpp` (si se convierte a GGUF), `Ollama` (mediante GGUF). Para CPU, `llama.cpp` o `onnxruntime` son viables.
- Latencia y throughput estimados: no disponibles en la model card. Por el tamaño del modelo, se espera latencia de decenas de milisegundos por resumen en GPU moderna con `num_beams=4`, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `paulvision/flan-t5-cnn-dailymail` | 247M | 512 tokens | Resumen en inglés | apache-2.0 | Hugging Face |
| `google/flan-t5-base` (baseline) | 247M | 512 tokens | Generación y resumen multilingüe | apache-2.0 | Hugging Face |
| `facebook/bart-large-cnn` | 406M | 1024 tokens | Resumen en inglés | apache-2.0 | Hugging Face |
| `google/pegasus-cnn_dailymail` | 568M | 1024 tokens | Resumen en inglés | apache-2.0 | Hugging Face |

Frente al baseline `google/flan-t5-base`, el modelo ajustado no mejora las métricas ROUGE y pierde la versatilidad multilingüe del original. Frente a `facebook/bart-large-cnn` y `google/pegasus-cnn_dailymail`, el modelo de `paulvision` es más pequeño y con menor contexto, y no se han publicado comparaciones directas con esas alternativas en la información disponible.

## Limitaciones y advertencias

- Los artículos de más de 512 tokens se dividen en fragmentos independientes; los límites entre fragmentos pueden repetir hechos o alucinar en pasajes centrales con poco contexto, según advierte el propio autor.
- ROUGE mide solapamiento léxico, no corrección factual; se requiere revisión humana antes de cualquier uso en producción o de alto riesgo.
- El ajuste fino empeora todas las métricas ROUGE respecto al modelo base en el conjunto de test publicado, lo que sugiere un entrenamiento insuficiente (una época, 2000 muestras).
- El modelo solo está ajustado para inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- No se documentan sesgos específicos, pero al entrenarse sobre CNN/DailyMail hereda los sesgos de la cobertura periodística de ese corpus.
- Riesgo de alucinación en resúmenes de textos con información ambigua o poco representada en el corpus de entrenamiento.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías y recomienda revisión humana.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento; no debe usarse como sustituto de un LLM generalista en tareas que requieran esas capacidades.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulvision/flan-t5-cnn-dailymail
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset: https://huggingface.co/datasets/abisee/cnn_dailymail
- Paper de FLAN-T5 (Google): https://arxiv.org/abs/2210.11416
- Paper de T5 (Google): https://arxiv.org/abs/1910.10683
