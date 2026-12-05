# sbintuitions/ja-typo-detector-modernbert-ja-base-130m

## Resumen

El modelo `ja-typo-detector-modernbert-ja-base-130m` es un detector de errores tipográficos y erratas en japones desarrollado por SB Intuitions. Se trata de un modelo de clasificacion de tokens (token classification) construido sobre el encoder ModernBERT-Ja-130M de la misma compania, que asigna a cada token de un texto de entrada una etiqueta que indica si contiene un error y de que tipo. Resuelve el problema de la deteccion automatica y categorizacion de erratas en texto japones, una tarea relevante para la correccion de textos, la limpieza de corpus y los sistemas de edicion asistida.

Con 132.407.817 parametros (aproximadamente 130M), el modelo es lo bastante ligero como para ejecutarse en CPU o en GPUs de consumo con latencia baja, lo que lo hace adecuado para integrarse en pipelines de procesamiento de texto a gran escala. Forma parte de una familia de cuatro tamanos (30M, 70M, 130M y 310M) publicada por SB Intuitions, lo que permite elegir el equilibrio entre precision y coste computacional.

La relevancia actual del modelo radica en su enfoque granular: no se limita a marcar si una frase contiene un error, sino que clasifica cada token en una de nueve categorias (desde omisiones de un caracter hasta conversiones kanji erroneas o transposiciones), lo que facilita la correccion automatica y el analisis linguistico detallado. Su licencia MIT y su compatibilidad con la libreria `transformers` (a partir de la version 5.0.0) simplifican su adopcion tanto en investigacion como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificacion de tokens |
| Parametros totales | 132.407.817 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT-Ja-130M, un encoder transformer de la familia ModernBERT adaptado al japones por SB Intuitions. Sobre esta base se anade una cabeza de clasificacion de tokens que emite una etiqueta por token entre nueve clases: `OK` (sin error), `deletion` (omision de un caracter), `insertion_a` (insercion de un caracter extra), `insertion_b` (insercion de dos o mas caracteres que coinciden con la cadena precedente), `kanji-conversion_a` (intercambio de kanji con la misma lectura), `kanji-conversion_b` (intercambio de kanji con lectura proxima), `substitution` (sustitucion de un caracter), `transposition` (transposicion de dos caracteres adyacentes) y `others` (otros errores).

El entrenamiento se realizo sobre el dataset de errores de entrada de Wikipedia en japones (version 2) publicado por la Universidad de Kioto. El desarrollo se inspiro en el modelo detector de erratas de Recruit (`recruit-jp/japanese-typo-detector-roberta-base`). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni sobre el uso de tecnicas de RLHF o DPO, que en un modelo de clasificacion de tokens no resultan de aplicacion directa.

## Capacidades

- Deteccion token a token de errores tipograficos y erratas en texto japones.
- Clasificacion del tipo de error en nueve categorias diferenciadas (omision, insercion, sustitucion, transposicion, conversion kanji erronea, entre otras).
- Salida con offsets de caracteres (start/end) gracias al tokenizador con `return_offsets_mapping`, lo que permite localizar exactamente el fragmento erroneo en el texto original.
- Procesamiento de texto a nivel de token con etiquetado BIO-like por token (clasificacion multiclase).
- No soporta tool calling ni function calling: es un modelo discriminativo de clasificacion, no generativo.
- No soporta razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de vision ni audio.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Correccion ortografica en editores de texto: el modelo permite subrayar y clasificar erratas en tiempo real en aplicaciones de escritura en japones, indicando al usuario el tipo de error (por ejemplo, una omision o una conversion kanji erronea) para sugerir la correccion adecuada.
- Limpieza de corpus para entrenamiento de LLM: al procesar grandes volumenes de texto japones extraido de la web o de foros, el modelo detecta y marca erratas antes de incorporar los datos a un dataset de preentrenamiento, mejorando la calidad del corpus.
- Control de calidad en publicacion editorial: integrado en un pipeline de prepublicacion, permite revisar articulos, libros o documentacion tecnica en japones y generar un informe de erratas categorizadas para el editor.
- Moderacion y normalizacion de contenido generado por usuarios: en plataformas con comentarios o resenas en japones, el modelo puede marcar automaticamente textos con erratas para su revision o para aplicar correcciones automaticas antes de mostrarlos.
- Analisis linguistico y estudios de errores: investigadores pueden usar las etiquetas por tipo de error para estudiar patrones de erratas en distintos generos textuales o en produccion de aprendices de japones.
- Asistencia en la ensenanza de japones: el modelo puede emplearse en herramientas educativas que muestren al estudiante donde y como ha cometido un error de escritura, con retroalimentacion categorizada.
- Preprocesamiento en buscadores y sistemas de recuperacion: normalizar consultas y documentos con erratas antes de la indexacion o de la busqueda, reduciendo fallos de coincidencia por errores tipograficos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precision FP32 (132M parametros), y del orden de 0,25 GB en FP16/BF16. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU con latencia aceptable. En GPU, cualquier modelo desde una GTX 1650 o RTX 3060 en adelante es mas que suficiente; tambien funciona en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` (requiere version >= 5.0.0), con soporte de `AutoModelForTokenClassification` y `AutoTokenizer`. Al ser un modelo de clasificacion de tokens, no es adecuado para vLLM ni llama.cpp/Ollama orientados a generacion; el despliegue tipico es via `transformers` o mediante un servidor de inferencia (por ejemplo, FastAPI + PyTorch, o TGI si se adapta a token classification).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por frase en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sbintuitions/ja-typo-detector-modernbert-ja-base-130m | 132M | No disponible | Deteccion de erratas ja (9 clases) | MIT | Hugging Face |
| recruit-jp/japanese-typo-detector-roberta-base | No disponible en la informacion | No disponible | Deteccion de erratas ja | No disponible en la informacion | Hugging Face |
| sbintuitions/ja-typo-detector-modernbert-ja-base-30m | ~30M | No disponible | Deteccion de erratas ja (9 clases) | MIT | Hugging Face |
| sbintuitions/ja-typo-detector-modernbert-ja-base-310m | ~310M | No disponible | Deteccion de erratas ja (9 clases) | MIT | Hugging Face |

El modelo de Recruit es la referencia directa en la que se inspiro este trabajo; los modelos de 30M y 310M de la misma familia permiten ajustar el coste computacional. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta japones; no es util para otros idiomas.
- Al ser un modelo discriminativo de clasificacion, no genera correcciones: solo detecta y categoriza el error, por lo que la correccion debe implementarse aparte.
- Riesgo de falsos positivos en texto con variaciones estilisticas, dialectos o terminologia especializada no representada en el dataset de Wikipedia.
- El entrenamiento se basa en un unico dataset (Wikipedia japonesa con errores inducidos), lo que puede limitar la generalizacion a otros dominios (redes sociales, textos tecnicos, lenguaje coloquial).
- La longitud de contexto no esta documentada; textos muy largos pueden requerir truncamiento o segmentacion.
- Posibles sesgos derivados de la distribucion del corpus de entrenamiento (registro enciclopedico).
- Licencia MIT: permite uso comercial sin restricciones, pero se recomienda conservar el aviso de copyright.
- No se han publicado metricas de evaluacion en la informacion disponible, por lo que se recomienda validar el modelo en el dominio concreto de uso antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-130m
- Modelo base ModernBERT-Ja-130M: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Modelo de referencia de Recruit: https://huggingface.co/recruit-jp/japanese-typo-detector-roberta-base
- Blog tecnico de Recruit sobre deteccion de erratas: https://blog.recruit.co.jp/data/articles/typo-detector/
- Dataset de errores de Wikipedia japonesa (v2), Universidad de Kioto: https://nlp.ist.i.kyoto-u.ac.jp/?%E6%97%A5%E6%9C%AC%E8%AA%9EWikipedia%E5%85%A5%E5%8A%9B%E8%AA%A4%E3%82%8A%E3%83%87%E3%83%BC%E3%82%BF%E3%82%BB%E3%83%83%E3%83%88
- Version de 30M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-30m
- Version de 70M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-70m
- Version de 310M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-310m
- Sitio de SB Intuitions: https://www.sbintuitions.co.jp/
- Licencia MIT: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-130m/blob/main/LICENSE
