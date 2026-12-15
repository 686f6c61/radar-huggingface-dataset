# paulvision/flan-t5-cnn-dailymail

## Resumen

`paulvision/flan-t5-cnn-dailymail` es un ajuste fino (fine-tuning) del modelo `google/flan-t5-base` de Google, especializado en la tarea de resumen extractivo y abstractivo de articulos de noticias en ingles. Lo publica el usuario `paulvision` en Hugging Face y se entrenó sobre el dataset `abisee/cnn_dailymail` (version 3.0.0), el corpus de referencia para evaluar sistemas de sumarizacion en ingles. El modelo base emplea una arquitectura encoder-decoder de tipo T5 con aproximadamente 247,6 millones de parametros, y el ajuste se realizo en una unica epoca sobre un subconjunto reducido de 2000 articulos de entrenamiento.

Su relevancia actual es limitada pero ilustrativa: sirve como ejemplo de pipeline de fine-tuning reproducible en Google Colab (GPU Tesla T4, precision FP32) y como caso de estudio de los riesgos de sobreajuste o infraentrenamiento, ya que las metricas ROUGE del modelo ajustado son ligeramente inferiores a las del modelo base sin ajustar en el conjunto de test retenido. No obstante, el modelo es funcional para tareas de resumen de noticias en ingles y puede desplegarse con infraestructura modesta gracias a su tamano compacto y su licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) |
| Parametros totales | 247.577.856 (~247,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite del modelo base T5) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de T5 si se convierte a GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/flan-t5-base`, un transformer encoder-decoder de la familia T5 con 247,6 millones de parametros. FLAN-T5-base fue entrenado originalmente por Google con instruction tuning sobre una mezcla de tareas (FLAN), lo que le confiere cierta capacidad de seguir instrucciones en tareas de generacion condicionada. El ajuste fino aqui se realizo sobre el dataset `abisee/cnn_dailymail` config `3.0.0` (revision `96df5e6`), con un subconjunto de 2000 ejemplos de entrenamiento, 100 de validacion y 100 de test (semilla 42).

La configuracion de entrenamiento fue: GPU Tesla T4, precision FP32, batch size 2 con 4 pasos de acumulacion (efectivo 8), learning rate 5e-05, 1 epoca. La tokenizacion empleo ventanas aleatorias deterministas (random-window tokenization). En inferencia se usa decodificacion por haz con `num_beams=4`, `no_repeat_ngram_size=3`, `repetition_penalty=1.2` y `max_new_tokens=128`. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el ajuste es supervisado puro sobre pares articulo-resumen.

## Capacidades

- Generacion de resumenes de articulos de noticias en ingles, tanto extractivos como abstractivos.
- Seguimiento de instrucciones basicas heredadas del ajuste FLAN del modelo base (formato prompt-respuesta).
- Generacion de texto condicionada a un contexto de hasta 512 tokens.
- Capacidad multilingue limitada al ingles (el modelo base FLAN-T5 tiene algo de multilingue, pero el ajuste esta orientado a ingles).
- No dispone de soporte nativo de tool calling ni function calling.
- No dispone de modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.
- No esta disenado para razonamiento multi-paso ni uso como agente autonomo.

## Casos de uso

- Resumen automatico de noticias en ingles para boletines o agregadores: el modelo recibe un articulo (hasta 512 tokens) y devuelve un resumen de hasta 128 tokens, adecuado para generar entradillas o sumarios breves en un pipeline editorial.
- Prototipado rapido de pipelines de sumarizacion en entornos con recursos limitados: al tener 247,6 M de parametros, cabe en una GPU consumer y permite validar arquitecturas de sumarizacion antes de escalar a modelos mayores.
- Generacion de resumenes para articulos de longitud media: para textos que quepan en 512 tokens, el modelo produce resumenes coherentes con la configuracion de decodificacion por haz indicada.
- Base para experimentos academicos de fine-tuning: el modelo sirve como punto de partida reproducible (configuracion documentada, semilla fija, dataset publico) para estudiar el efecto de hiperparametros en tareas de sumarizacion.
- Extraccion de ideas principales en corpus de noticias para indexacion o busqueda semantica: los resumenes generados pueden alimentar indices o embeddings para recuperacion de informacion.
- Evaluacion comparativa de tecnicas de decodificacion: la configuracion de inferencia (`num_beams=4`, `no_repeat_ngram_size=3`, `repetition_penalty=1.2`) permite experimentar con parametros de generacion y medir su impacto en ROUGE y en calidad humana.
- Demostraciones educativas de sumarizacion con transformers: por su tamano y licencia permisiva, es adecuado para talleres y tutoriales sobre fine-tuning de T5.

## Benchmarks y rendimiento

El autor publica metricas ROUGE en un conjunto de test retenido de 100 articulos, comparando el modelo base sin ajustar con el modelo ajustado:

| Metrica | Baseline (flan-t5-base) | Fine-Tuned |
|---|---:|---:|
| ROUGE-1 | 0.3802 | 0.3718 |
| ROUGE-2 | 0.1686 | 0.1635 |
| ROUGE-L | 0.2516 | 0.2457 |
| ROUGE-Lsum | 0.3183 | 0.3106 |
| Articulos con trigramas repetidos | 35 | 36 |
| Articulos con frases duplicadas | 0 | 0 |

Los resultados muestran que el ajuste fino no mejoro al modelo base en ninguna metrica ROUGE en el conjunto de test; de hecho, todas las metricas disminuyen ligeramente. El numero de articulos con trigramas repetidos es practicamente identico (35 frente a 36). Esto sugiere que el ajuste con 2000 ejemplos y 1 epoca no aporta ganancias medibles y podria estar ligeramente degradando el rendimiento del modelo base en esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP32 (247,6 M de parametros x 4 bytes), alrededor de 500 MB en FP16/BF16 y menos de 300 MB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; Tesla T4 (usada en el entrenamiento), RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: Hugging Face `transformers` (pipeline `summarization`), vLLM (con soporte para T5), TGI, y conversion a GGUF para llama.cpp/Ollama si se requiere ejecucion en CPU.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; para un modelo de este tamano en GPU consumer se espera decodificacion en decenas de milisegundos por token, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `paulvision/flan-t5-cnn-dailymail` | 247,6 M | 512 tokens | Apache 2.0 | Hugging Face | Ajuste fino sobre CNN/DailyMail; ROUGE inferior al base |
| `google/flan-t5-base` | 247,6 M | 512 tokens | Apache 2.0 | Hugging Face | Modelo base sin ajustar; mejores ROUGE en el test del autor |
| `google/flan-t5-large` | ~780 M | 512 tokens | Apache 2.0 | Hugging Face | Version mayor del mismo linaje; mayor calidad general |
| `facebook/bart-large-cnn` | ~406 M | 1024 tokens | MIT | Hugging Face | Referencia clasica en sumarizacion CNN/DailyMail |

La comparativa directa mas relevante es con `google/flan-t5-base`, del que deriva: segun las metricas del propio autor, el modelo base obtiene ROUGE-1 de 0.3802 frente a 0.3718 del ajustado, por lo que el ajuste no supera al baseline. Frente a `facebook/bart-large-cnn`, un modelo especificamente entrenado para CNN/DailyMail con mayor contexto (1024 tokens) y mayor tamano, el modelo aqui descrito es mas ligero pero previsiblemente inferior en calidad de resumen. No se dispone de comparativas con modelos mas recientes de sumarizacion (por ejemplo, variantes de Llama o Qwen ajustadas) en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino no mejora al modelo base en las metricas ROUGE publicadas; todas las metricas disminuyen ligeramente, lo que sugiere infraentrenamiento (1 epoca, 2000 ejemplos) o sobreajuste al subconjunto.
- Los articulos de mas de 512 tokens se dividen en fragmentos independientes; los limites entre fragmentos pueden repetir hechos o alucinar en pasajes intermedios con poco contexto.
- ROUGE mide solapamiento lexico, no correccion factual; se requiere revision humana antes de cualquier uso en produccion o de alto riesgo.
- El modelo solo soporta ingles; no es adecuado para sumarizacion en castellano u otros idiomas.
- Riesgo de alucinacion en resumenes de articulos largos o con informacion poco densa, segun advierte el propio autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base FLAN-T5 tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El numero de descargas (51) y likes (0) indica un uso muy limitado y poca validacion por parte de la comunidad; no hay evidencia de evaluacion independiente.
- No se han publicado resultados de benchmarks en la informacion disponible mas alla de las metricas ROUGE del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulvision/flan-t5-cnn-dailymail
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset CNN/DailyMail: https://huggingface.co/datasets/abisee/cnn_dailymail
- Paper de FLAN-T5 (Scaling Instruction-Finetuned Language Models): https://arxiv.org/abs/2210.11416
- Paper de T5 (Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer): https://arxiv.org/abs/1910.10683
