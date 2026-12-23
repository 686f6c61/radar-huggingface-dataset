# Pratyush1907/flan-t5-cnn-dailymail

## Resumen

FLAN-T5-Base fine-tuneado sobre CNN/DailyMail es un modelo de resumen extractivo-generativo en ingles desarrollado por el usuario Pratyush1907 a partir del checkpoint `google/flan-t5-base`. El modelo emplea la arquitectura T5 (encoder-decoder transformer) con unos 247,6 millones de parametros y una ventana de contexto de 512 tokens, y se ha especializado en la tarea de resumir articulos de noticias del corpus CNN/DailyMail.

Se trata de un experimento de ajuste fino realizado en Google Colab sobre una GPU Tesla T4, con un subconjunto muy reducido del dataset (2000 ejemplos de entrenamiento, 100 de validacion y 100 de test) durante una sola epoca. El resultado es notable: el modelo fine-tuneado obtiene metricas ROUGE ligeramente inferiores al baseline sin ajustar, lo que sugiere que el ajuste no aporta mejoras medibles en esta configuracion. Es relevante ahora como caso practico de referencia sobre los riesgos de sobreajuste o de ajuste fino insuficiente en tareas de resumen, y como ejemplo reproducible de pipeline de fine-tuning con T5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) |
| Parametros totales | 247.577.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (limite estandar de T5) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/flan-t5-base |
| Dataset de ajuste | abisee/cnn_dailymail (config 3.0.0) |
| Pipeline | summarization |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-base`, un T5 encoder-decoder preentrenado con el objetivo span corruption y posteriormente ajustado con instrucciones (FLAN). La arquitectura T5 procesa la entrada en el encoder y genera el resumen token a token en el decoder, con atencion cruzada entre ambos. El contexto maximo de 512 tokens obliga a trocear articulos largos en fragmentos independientes.

El ajuste fino se realizo sobre el dataset `abisee/cnn_dailymail` (version 3.0.0), usando un subconjunto de 2000 ejemplos de entrenamiento, 100 de validacion y 100 de test con semilla 42. El entrenamiento se ejecuto en una Tesla T4 en precision FP32, con batch size efectivo de 8 (2 x 4 de acumulacion), learning rate 5e-05 y una sola epoca. La tokenizacion empleo ventanas aleatorias deterministas. En inferencia se usa busqueda por haces (`num_beams=4`), `no_repeat_ngram_size=3`, `repetition_penalty=1.2` y `max_new_tokens=128`. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de resumenes en ingles de articulos de noticias.
- Generacion de texto condicionada a una instruccion (herencia de FLAN-T5).
- Razonamiento basico y respuesta a preguntas en ingles (capacidades heredadas del modelo base).
- No soporta tool calling ni function calling de forma nativa.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Resumen de boletines y notas de prensa: el modelo puede condensar articulos de hasta 512 tokens en resumenes de hasta 128 tokens, adecuado para generar sumarios automaticos en portales de noticias.
- Prototipado de pipelines de resumen en investigacion: sirve como punto de partida reproducible para comparar estrategias de fine-tuning sobre T5 en tareas de summarization.
- Generacion de titulares y entradillas: a partir del cuerpo de una noticia, el modelo produce un resumen corto util como borrador para editores.
- Clasificacion y enrutado de contenido informativo: el resumen generado puede alimentar sistemas de tagging o categorizacion posterior.
- Estudio de degradacion por ajuste fino: util como caso de analisis de por que un fine-tuning con pocos datos y una epoca puede empeorar metricas ROUGE respecto al baseline.
- Docencia y formacion: ejemplo practico de configuracion de entrenamiento (batch, LR, acumulacion, decodificacion) en Colab con T4.

## Benchmarks y rendimiento

Metricas en el conjunto de test retenido (100 articulos), comparando baseline frente a fine-tuned:

| Metrica | Baseline | Fine-Tuned |
|---|---:|---:|
| ROUGE-1 | 0.3802 | 0.3718 |
| ROUGE-2 | 0.1686 | 0.1635 |
| ROUGE-L | 0.2516 | 0.2457 |
| ROUGE-Lsum | 0.3183 | 0.3106 |
| Articulos con trigramas repetidos | 35 | 36 |
| Articulos con frases duplicadas | 0 | 0 |

El fine-tuning no mejora el baseline en ninguna metrica ROUGE; de hecho, todas empeoran ligeramente. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los pesos (247,6 M de parametros x 4 bytes) mas overhead de activaciones y KV cache; en la practica, 2-3 GB son suficientes.
- En FP16/BF16: aproximadamente 0,5 GB de pesos, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). El propio autor uso una Tesla T4 para el entrenamiento.
- Cabe en GPU consumer sin problemas, incluso en equipos modestos.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, y conversion a GGUF para llama.cpp/Ollama si se desea inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pratyush1907/flan-t5-cnn-dailymail | 247,6 M | 512 | Summarization (en) | Apache 2.0 | Hugging Face |
| google/flan-t5-base | 247,6 M | 512 | Generacion/instrucciones (en) | Apache 2.0 | Hugging Face |
| google/pegasus-cnn_dailymail | ~568 M | 1024 | Summarization (en) | Apache 2.0 | Hugging Face |
| facebook/bart-large-cnn | ~406 M | 1024 | Summarization (en) | MIT | Hugging Face |

El modelo fine-tuneado no supera a su propio baseline (`flan-t5-base`) en ROUGE, por lo que en la practica no ofrece ventaja frente al modelo base para resumen. Modelos especializados como `pegasus-cnn_dailymail` o `bart-large-cnn` estan entrenados a mayor escala sobre CNN/DailyMail y suelen obtener ROUGE superiores, aunque no se dispone de sus cifras exactas en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tuning degrada ligeramente todas las metricas ROUGE respecto al baseline; no se recomienda su uso en produccion frente al modelo base.
- Los articulos de mas de 512 tokens se dividen en fragmentos independientes, lo que puede duplicar hechos o alucinar en pasajes intermedios con poco contexto.
- ROUGE mide solapamiento lexico, no correccion factual; se requiere revision humana antes de cualquier uso en produccion o de alto riesgo.
- El modelo solo soporta ingles.
- Entrenado con un subconjunto muy pequeno (2000 ejemplos) y una sola epoca, con riesgo de sobreajuste y baja generalizacion.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas anteriores desaconsejan su despliegue sin validacion adicional.
- No se han publicado evaluaciones humanas ni de factualidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pratyush1907/flan-t5-cnn-dailymail
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset: https://huggingface.co/datasets/abisee/cnn_dailymail
