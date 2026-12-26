# vivek2908/flan-t5-cnn-dailymail

## Resumen

`vivek2908/flan-t5-cnn-dailymail` es un ajuste fino de `google/flan-t5-base` para la tarea de resumen extractivo-abstra ctivo de noticias en ingles, publicado por el usuario `vivek2908` en Hugging Face. El modelo parte de la arquitectura T5 (encoder-decoder transformer) con aproximadamente 247,6 millones de parametros y una ventana de contexto de 512 tokens, y se ha entrenado sobre un subconjunto de 2000 ejemplos del corpus `abisee/cnn_dailymail` version 3.0.0.

La relevancia de esta ficha es acotada: se trata de un experimento de fine-tuning ejecutado en Google Colab sobre una Tesla T4, con una sola epoca de entrenamiento y un conjunto de validacion/prueba de 100 articulos. Los propios resultados publicados por el autor muestran que el ajuste fino no mejora la linea base de ROUGE; de hecho, los valores de ROUGE-1, ROUGE-2, ROUGE-L y ROUGE-Lsum son ligeramente inferiores a los del `flan-t5-base` sin ajustar. Por tanto, debe considerarse una pieza de demostracion o ejercicio academico mas que un modelo listo para produccion.

El modelo se distribuye con licencia Apache 2.0 y pesos en formato `safetensors`, con un tamano de repositorio de 1,0 GB. Su uso principal es la generacion de resumenes de noticias en ingles mediante el pipeline `summarization` de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) |
| Parametros totales | 247.577.856 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventana estandar de T5; el autor indica que los articulos de mas de 512 tokens se trocean en fragmentos independientes) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos `safetensors` en FP32; no se publican variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura T5 en configuracion base de `google/flan-t5-base`: un encoder-decoder transformer con 247,6 millones de parametros, entrenado originalmente con objetivos de generacion texto-a-texto. El ajuste fino anade una cabeza de generacion de secuencias para resumen, reutilizando el vocabulario y la tokenizacion del modelo base (revision `7bcac572`).

El entrenamiento se realizo sobre el subconjunto `abisee/cnn_dailymail` config `3.0.0` (revision `96df5e6`) con 2000 ejemplos de entrenamiento, 100 de validacion y 100 de prueba, semilla 42. La configuracion fue: GPU Tesla T4, precision FP32, batch size 2 con acumulacion de gradientes de 4 (tamano efectivo 8), learning rate 5e-05 y 1 epoca. El autor menciona tokenizacion determinista por ventanas aleatorias y entrenamiento en precision mixta, aunque la configuracion declarada indica FP32. La decodificacion empleada en inferencia es `num_beams=4`, `no_repeat_ngram_size=3`, `repetition_penalty=1.2` y `max_new_tokens=128`.

## Capacidades

- Generacion de resumenes de texto en ingles a partir de articulos de noticias.
- Generacion de texto condicionada a una instruccion o prefijo, heredada del modelo base `flan-t5-base`.
- Procesamiento de documentos de hasta 512 tokens por fragmento; los documentos mas largos se trocean en segmentos independientes.
- Capacidad multilingue: no disponible (el modelo esta etiquetado solo para ingles).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Resumen de titulares y entradillas de noticias en ingles: el modelo puede condensar articulos de hasta 512 tokens en resumenes de hasta 128 tokens nuevos, adecuado para boletines o feeds de actualidad.
- Prototipado de pipelines de NLP en entornos academicos: util como punto de partida para experimentar con fine-tuning de T5 sobre datos de resumen antes de escalar a modelos mayores.
- Generacion de resumenes de documentos cortos en aplicaciones internas de investigacion: aunque el rendimiento no supera la linea base, sirve para validar flujos de tokenizacion, decodificacion y evaluacion ROUGE.
- Evaluacion comparativa de tecnicas de entrenamiento: el repositorio documenta una configuracion reproducible (semilla 42, revisiones fijadas) que puede usarse como referencia en estudios de ablation sobre tamano de dataset y epocas.
- Generacion de resumenes en lote para corpus de noticias pequenos: con 247,6 M de parametros puede ejecutarse en GPU consumer y procesar cientos de articulos en minutos.
- Base para distillation o ajuste adicional: al ser Apache 2.0 y estar en `safetensors`, puede reentrenarse o cuantizarse sin restricciones de licencia para uso comercial.

## Benchmarks y rendimiento

El autor publica metricas ROUGE en un conjunto de prueba retenido de 100 articulos, comparando el modelo base `flan-t5-base` con el modelo ajustado:

| Metrica | Baseline | Fine-Tuned |
|---|---:|---:|
| ROUGE-1 | 0.3802 | 0.3718 |
| ROUGE-2 | 0.1686 | 0.1635 |
| ROUGE-L | 0.2516 | 0.2457 |
| ROUGE-Lsum | 0.3183 | 0.3106 |
| Articulos con trigramas repetidos | 35 | 36 |
| Articulos con frases duplicadas | 0 | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los pesos (247,6 M de parametros) mas memoria para activaciones y cache de atencion; en la practica, entre 1,5 y 2 GB dependiendo del tamano de lote y la longitud de secuencia.
- GPU recomendadas: Tesla T4 (usada por el autor en entrenamiento), cualquier GPU con al menos 4 GB de VRAM para inferencia.
- Cabe en GPU consumer: si, por ejemplo GTX 1650, RTX 3050, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: `transformers` con el pipeline `summarization`; exportacion a ONNX o cuantizacion a int8 mediante `optimum` para reducir huella; no se publican pesos GGUF para `llama.cpp`, aunque puede convertirse con `transformers` a `gguf` si se desea.
- Latencia y throughput estimados: no disponible (no se publican mediciones; en T4 con `num_beams=4` y `max_new_tokens=128` se espera un orden de decenas de milisegundos a pocos segundos por articulo, pero es una estimacion no verificada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vivek2908/flan-t5-cnn-dailymail` | 247,6 M | 512 tokens | ROUGE-1 0.3718 en prueba de 100 articulos (inferior al base) | Apache 2.0 | Hugging Face |
| `google/flan-t5-base` | 247,6 M | 512 tokens | ROUGE-1 0.3802 en el mismo conjunto de prueba | Apache 2.0 | Hugging Face |
| `google/flan-t5-large` | ~780 M | 512 tokens | No evaluado en esta ficha | Apache 2.0 | Hugging Face |
| `facebook/bart-large-cnn` | ~406 M | 1024 tokens | No evaluado en esta ficha; referencia habitual en CNN/DailyMail | MIT | Hugging Face |

La comparativa se limita a los datos publicados en la model card; no se dispone de resultados homogeneos para los modelos alternativos en el mismo conjunto de 100 articulos.

## Limitaciones y advertencias

- El ajuste fino no mejora la linea base: todas las metricas ROUGE publicadas disminuyen respecto a `flan-t5-base` (por ejemplo ROUGE-1 de 0.3802 a 0.3718).
- Entrenamiento muy limitado: 2000 ejemplos y 1 epoca, lo que reduce la capacidad de generalizacion.
- Los articulos de mas de 512 tokens se dividen en fragmentos independientes; los limites entre fragmentos pueden duplicar hechos o inducir alucinaciones en pasajes con poco contexto.
- ROUGE mide solapamiento lexico, no correccion factual; el autor recomienda revision humana antes de cualquier uso en produccion o de alto riesgo.
- El modelo esta orientado solo a ingles; no se garantiza calidad en otros idiomas.
- Se observan trigramas repetidos en 36 de 100 articulos de prueba, lo que indica tendencia a la repeticion pese a la penalizacion configurada.
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad demostrada no lo hace recomendable para produccion sin reentrenamiento y evaluacion adicionales.
- No se publican variantes cuantizadas oficiales; cualquier cuantizacion corre a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/vivek2908/flan-t5-cnn-dailymail
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset: https://huggingface.co/datasets/abisee/cnn_dailymail
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
