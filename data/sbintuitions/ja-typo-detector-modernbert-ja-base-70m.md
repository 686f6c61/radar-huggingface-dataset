# sbintuitions/ja-typo-detector-modernbert-ja-base-70m

## Resumen

El modelo `ja-typo-detector-modernbert-ja-base-70m` es un detector de errores tipográficos y ortográficos en japonés desarrollado por SB Intuitions. Se trata de un modelo de clasificación de tokens (token classification) construido sobre ModernBERT-Ja-70M, el encoder de la familia ModernBERT adaptado al japonés por el mismo laboratorio. Su función es etiquetar cada token de un texto de entrada con un tipo de error concreto, distinguiendo entre ocho categorías de fallo además de la etiqueta "OK".

El modelo resuelve un problema muy específico del procesamiento del japonés: la detección automática de erratas en texto escrito por humanos, incluyendo omisiones de caracteres, inserciones espurias, conversiones kanji incorrectas, sustituciones y transposiciones. A diferencia de un corrector ortográfico genérico, clasifica el tipo exacto de error, lo que permite construir herramientas de corrección asistida, control de calidad editorial o preprocesado de corpus.

Con 70.154.121 parámetros y un peso de repositorio de 0,3 GB, es un modelo compacto pensado para inferencia eficiente. Forma parte de una familia de cuatro tamanos (30M, 70M, 130M y 310M) publicada bajo licencia MIT, lo que facilita su integración en productos comerciales. Su relevancia actual radica en que cubre una tarea de nicho con un encoder moderno y ligero, sin depender de un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), clasificacion de tokens |
| Parametros totales | 70.154.121 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `ModernBertForTokenClassification` con una cabeza de clasificacion sobre el encoder ModernBERT-Ja-70M de SB Intuitions. ModernBERT es una arquitectura de encoder transformer que incorpora mejoras sobre BERT clasico, como rotatory positional embeddings (RoPE), atencion con flash-attention y alternancia entre atencion global y local, lo que permite procesar secuencias largas con mayor eficiencia. La cabeza de clasificacion emite, para cada token, una distribucion sobre nueve etiquetas (OK, deletion, insertion_a, insertion_b, kanji-conversion_a, kanji-conversion_b, substitution, transposition, others).

El entrenamiento se realizo sobre el dataset de errores de entrada en Wikipedia japonesa (v2) publicado por la Universidad de Kioto, un corpus anotado con errores tipograficos reales y sus tipos. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a una tarea de clasificacion supervisada). El diseno sigue el trabajo previo de Recruit sobre deteccion de erratas en japones con RoBERTa, que el autor cita como referencia metodologica.

## Capacidades

- Deteccion de errores tipograficos a nivel de token en texto japones.
- Clasificacion del tipo de error en ocho categorias: deletion, insertion_a, insertion_b, kanji-conversion_a, kanji-conversion_b, substitution, transposition y others.
- Etiquetado "OK" para tokens sin error.
- Salida con offsets de caracteres (start/end) que permite localizar el error en el texto original.
- No es un modelo generativo: no corrige el texto, solo lo senala y clasifica.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al japones; no se documenta soporte de otros idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Correccion editorial asistida: el modelo marca cada error y su tipo, y un sistema posterior puede aplicar la correccion sugerida o presentarla al editor humano con la localizacion exacta (offsets) del fallo.
- Control de calidad en publicacion web: integrado en un pipeline previo a la publicacion de articulos en japones, detecta erratas antes de que lleguen al lector y permite bloquear o marcar contenido.
- Preprocesado de corpus para entrenamiento: limpia textos japoneses recopilados de fuentes diversas antes de usarlos en el entrenamiento de modelos mayores, reduciendo ruido ortografico.
- Herramientas de escritura (editores, correctores): al ser un modelo de 70M y 0,3 GB, puede desplegarse en servidor ligero o incluso en entornos con recursos limitados para ofrecer correccion en tiempo real.
- Analisis de calidad de traducciones automaticas: detecta errores tipograficos introducidos en la salida japonesa de un sistema de traduccion, como transposiciones o conversiones kanji erroneas.
- Investigacion en NLP japones: sirve como baseline reproducible y ligero para experimentos de deteccion de errores, comparacion de arquitecturas encoder y evaluacion de la familia ModernBERT-Ja.
- Moderacion de contenido generado por usuarios: en plataformas con comentarios o formularios en japones, senala erratas y permite sugerir correcciones automaticas o mostrar avisos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (70M parametros, ~0,28 GB de pesos) y alrededor de 0,15 GB en fp16; el modelo completo ocupa 0,3 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien puede ejecutarse en CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: transformers (version >= 5.0.0 segun la model card), con soporte de `AutoModelForTokenClassification`; compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta soporte explicito de vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sbintuitions/ja-typo-detector-modernbert-ja-base-70m | 70M | no disponible | Deteccion de erratas (token classification) | MIT | Hugging Face |
| sbintuitions/ja-typo-detector-modernbert-ja-base-30m | ~30M | no disponible | Deteccion de erratas | MIT | Hugging Face |
| sbintuitions/ja-typo-detector-modernbert-ja-base-130m | ~130M | no disponible | Deteccion de erratas | MIT | Hugging Face |
| sbintuitions/ja-typo-detector-modernbert-ja-base-310m | ~310M | no disponible | Deteccion de erratas | MIT | Hugging Face |
| recruit-jp/japanese-typo-detector-roberta-base | no disponible | no disponible | Deteccion de erratas | no disponible | Hugging Face |

La comparativa mas directa es con las otras tres variantes de la misma familia (30M, 130M y 310M), que comparten arquitectura, dataset y esquema de etiquetas, diferenciandose solo en tamano. El modelo de Recruit es el referente metodologico citado por el autor y constituye la alternativa historica basada en RoBERTa.

## Limitaciones y advertencias

- Solo procesa japones; no es util para otros idiomas.
- No corrige el texto, unicamente detecta y clasifica errores; la correccion debe implementarse en una capa posterior.
- El esquema de etiquetas esta limitado a los ocho tipos definidos; errores que no encajen se etiquetan como "others" o pueden pasar desapercibidos.
- Entrenado sobre errores de Wikipedia japonesa: puede tener menor rendimiento en dominios muy distintos (redes sociales, texto tecnico, jerga) no representados en el corpus.
- Riesgo de falsos positivos en nombres propios, neologismos o variantes ortograficas legitimas no vistas en entrenamiento.
- La model card no documenta evaluacion cuantitativa (precision, recall, F1), por lo que no hay garantia publicada de rendimiento en produccion.
- No se detalla la longitud maxima de contexto soportada; debe verificarse experimentalmente antes de usarlo con documentos largos.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales documentadas.
- Requiere transformers >= 5.0.0 segun la model card, lo que puede limitar la compatibilidad con entornos con versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-70m
- Modelo base ModernBERT-Ja-70M: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Variante 30M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-30m
- Variante 130M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-130m
- Variante 310M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-310m
- Modelo de referencia de Recruit: https://huggingface.co/recruit-jp/japanese-typo-detector-roberta-base
- Blog tecnico de Recruit sobre deteccion de erratas: https://blog.recruit.co.jp/data/articles/typo-detector/
- Dataset de errores de Wikipedia japonesa (v2), Universidad de Kioto: https://nlp.ist.i.kyoto-u.ac.jp/?%E6%97%A5%E6%9C%AC%E8%AA%9EWikipedia%E5%85%A5%E5%8A%9B%E8%AA%A4%E3%82%8A%E3%83%87%E3%83%BC%E3%82%BF%E3%82%BB%E3%83%83%E3%83%88
- SB Intuitions: https://www.sbintuitions.co.jp/
- Licencia MIT: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-70m/blob/main/LICENSE
