# scianek/gec-roberta-base

## Resumen

gec-roberta-base es un modelo encoder-only especializado en correccion de errores gramaticales (GEC, por sus siglas en ingles) en ingles, desarrollado por el autor scianek en el marco de una tesis de ingenieria en la Universidad AGH de Cracovia (Facultad de Informatica). Se trata de un fine-tune de FacebookAI/roberta-base (127,9 millones de parametros) que reformula la tarea de GEC como un problema de etiquetado de secuencias (sequence tagging), siguiendo el enfoque del sistema GECToR: en lugar de generar la frase corregida token a token, predice transformaciones de edicion sobre el texto de entrada.

El modelo se ha entrenado en una sola etapa sobre el corpus destilado cLANG-8 (aproximadamente 2,4 millones de pares) y emplea un vocabulario de 5.000 transformaciones de edicion (mantener, borrar, anadir, reemplazar y transformar). Esta formulacion permite una inferencia mucho mas rapida que los modelos generativos de correccion, con un throughput declarado de 10.813 tokens por segundo, lo que lo hace atractivo para escenarios de produccion con volumen alto de texto.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia MIT (uso comercial permitido) frente a correctores generativos de mayor tamano, con resultados publicados en CoNLL-2014 (F0.5 de 63,62) y BEA-2019 (F0.5 de 55,61). El modelo esta pensado exclusivamente para ingles y requiere el paquete de inferencia gec-tagger para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (RoBERTa-base) con cabeza de etiquetado de secuencias |
| Parametros totales | 127.903.884 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 80 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/roberta-base, un transformer encoder-only de 12 capas y 127,9 millones de parametros, y anade una cabeza de clasificacion sobre un vocabulario de 5.000 etiquetas de edicion. La tarea se plantea como tagging: cada token recibe una transformacion de entre cinco familias ($KEEP, $DELETE, $APPEND_*, $REPLACE_* y $TRANSFORM_*), y el texto corregido se reconstruye aplicando dichas transformaciones. Este diseno, heredado de GECToR, evita la decodificacion autoregresiva y reduce drasticamente el coste computacional en inferencia.

El entrenamiento se realizo en una unica etapa sobre cLANG-8, un corpus destilado de aproximadamente 2,4 millones de pares con una tasa de retencion (keep_ratio) de 0,1. El schedule combino una epoca "fria" con learning rate 1e-3 y el encoder congelado, seguida de un fine-tuning "caliente" con learning rate 3,0e-5, batch efectivo de 256, precision bf16 y longitud maxima de 80 tokens. Se aplico early stopping con paciencia 4 monitorizando la F0.5 en el split de desarrollo de BEA-2019.

## Capacidades

- Correccion de errores gramaticales en ingles mediante etiquetado de secuencias y transformaciones de edicion.
- Deteccion y correccion de errores ortograficos, de puntuacion, de concordancia y de uso de preposiciones o articulos.
- Aplicacion de transformaciones de tipo $TRANSFORM_* para cambios morfologicos o de forma de palabra.
- Inferencia de alta velocidad (10.813 tokens por segundo declarados), adecuada para procesamiento por lotes.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No soporta vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Correccion automatica en herramientas de escritura: el modelo puede integrarse en editores de texto o extensiones de navegador para sugerir correcciones gramaticales en ingles con baja latencia gracias a su enfoque de tagging no generativo.
- Preprocesado de corpus para entrenamiento de modelos: limpiar textos en ingles (reseñas, foros, transcripciones) antes de usarlos en pipelines de datos, reduciendo ruido gramatical de forma masiva y rapida.
- Correccion de textos de estudiantes no nativos: dado su origen en diagnostico de transferencia L1, encaja en plataformas de aprendizaje de ingles que necesiten senalar errores tipicos de aprendices.
- Moderacion y normalizacion de contenido generado por usuarios: normalizar comentarios y mensajes antes de analisis posteriores (clasificacion, busqueda, sentiment analysis) para mejorar la calidad de las entradas.
- Sistemas de revision en lote: procesar grandes volumenes de documentos (informes, articulos) con un throughput alto y coste computacional bajo, aplicando correcciones sobre la marcha.
- Investigacion en GEC: servir como baseline reproducible y ligero para experimentos academicos sobre etiquetado de secuencias y destilacion de datos, con licencia MIT y pesos en safetensors.

## Benchmarks y rendimiento

| Benchmark | Precision | Recall | F0.5 | Throughput |
|---|---|---|---|---|
| CoNLL-2014 (test) (M2) | 74,06 | 40,68 | 63,62 | 10.813 tok/s |
| BEA-2019 (dev) (ERRANT) | 64,77 | 35,51 | 55,61 | 10.813 tok/s |

Los datos proceden de la model card del autor. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision completa (fp32) para los 127,9 millones de parametros, mas el overhead de activaciones; en bf16 o fp16 se reduce a unos 0,25 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior funciona sin problemas. Para lotes grandes, una A100 o H100 permite maximizar el throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: el paquete oficial gec-tagger (pip install git+https://github.com/scianek/gec-tagger.git); al ser un modelo de transformers, tambien puede servirse con Hugging Face Transformers, TGI o vLLM, aunque el pipeline de reconstruccion de transformaciones requiere la logica especifica de gec-tagger.
- Latencia y throughput estimados: 10.813 tokens por segundo segun el autor, lo que equivale a procesar frases de 80 tokens en torno a 7 milisegundos por frase en el hardware de referencia (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gec-roberta-base | 127,9 M | 80 tokens | Sequence tagging (GECToR) | MIT | Hugging Face |
| Modelos GEC generativos tipo T5-base fine-tuneados | ~220 M | 512 tokens | Seq2seq generativo | Variable | Hugging Face |
| GECToR original (roberta-base) | ~125 M | 80 tokens | Sequence tagging | MIT | GitHub / Hugging Face |

No se dispone de comparaciones de rendimiento directas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse con otros idiomas.
- La longitud de contexto esta limitada a 80 tokens, por lo que frases o parrafos largos deben dividirse en segmentos.
- El recall es notablemente inferior a la precision (40,68 frente a 74,06 en CoNLL-2014), lo que implica que el modelo deja pasar bastantes errores.
- Riesgo de correcciones erroneas en textos con estilo informal, jerga o dominios especializados no representados en cLANG-8.
- El corpus de entrenamiento es destilado y con keep_ratio de 0,1, lo que puede introducir sesgos hacia ciertos tipos de edicion y limitar la diversidad de correcciones.
- No se han publicado evaluaciones de sesgo; al ser un corrector gramatical el riesgo de sesgo social es bajo, pero puede normalizar variantes dialectales o de registro.
- Requiere el paquete gec-tagger para la reconstruccion de transformaciones; no funciona como un pipeline estandar de transformers sin esa logica.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base RoBERTa y del corpus cLANG-8.
- Alucinacion: al ser un modelo de tagging, no genera texto libre, por lo que el riesgo de alucinacion es estructuralmente bajo, aunque puede aplicar transformaciones incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scianek/gec-roberta-base
- Repositorio gec-tagger: https://github.com/scianek/gec-tagger
- Modelo base RoBERTa: https://huggingface.co/FacebookAI/roberta-base
