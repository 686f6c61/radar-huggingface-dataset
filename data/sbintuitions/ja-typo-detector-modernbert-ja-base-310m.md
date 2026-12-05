# sbintuitions/ja-typo-detector-modernbert-ja-base-310m

## Resumen

El modelo `ja-typo-detector-modernbert-ja-base-310m` es un detector de errores tipográficos y erratas en japones desarrollado por SB Intuitions. Se trata de un modelo de clasificacion de tokens (token-classification) construido sobre el encoder ModernBERT-Ja-310M del mismo autor, y su funcion es etiquetar cada token de un texto japones con el tipo de error que contiene, o marcarlo como correcto. Resuelve un problema concreto y acotado: la deteccion automatica de erratas en produccion de texto japones, con una taxonomia de nueve etiquetas que distingue tipos especificos de error (omision, insercion, conversion erronea de kanji, transposicion, etc.).

El modelo es relevante porque ofrece una alternativa abierta y ligera (315 millones de parametros) a detectores previos como el de Recruit, y porque forma parte de una familia escalonada de cuatro tamanos (30M, 70M, 130M y 310M) que permite elegir el equilibrio entre precision y coste computacional. Su licencia MIT facilita la integracion en productos comerciales sin restricciones.

La arquitectura subyacente es ModernBERT, un transformer encoder con atencion de longitud de contexto ampliada y mejoras de eficiencia respecto a BERT clasico. El modelo esta especializado exclusivamente en japones y se distribuye en formato safetensors a traves de la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 315.209.481 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens basado en el encoder ModernBERT-Ja-310M de SB Intuitions. ModernBERT es una revision de la familia BERT que incorpora mejoras de eficiencia en la atencion y en el preprocesamiento posicional, orientadas a manejar contextos mas largos con menor coste. Sobre esa base se anade una cabeza de clasificacion de tokens que emite una de nueve etiquetas por token: `OK`, `deletion`, `insertion_a`, `insertion_b`, `kanji-conversion_a`, `kanji-conversion_b`, `substitution`, `transposition` y `others`.

El entrenamiento se realizo sobre el dataset de errores de entrada de Wikipedia en japones (v2) publicado por la Universidad de Kioto, que contiene pares de texto con errores introducidos artificialmente y sus correcciones. El desarrollo se inspira en el detector de erratas de Recruit (`recruit-jp/japanese-typo-detector-roberta-base`). No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de ajuste fino adicionales como RLHF o DPO (no aplicables a un modelo de clasificacion de este tipo).

## Capacidades

- Deteccion de erratas a nivel de token en textos japoneses, con clasificacion del tipo de error.
- Distincion de nueve categorias de error, incluyendo omision de un caracter, insercion de caracteres sobrantes, conversion erronea de kanji por lectura identica o similar, sustitucion de un caracter y transposicion de caracteres adyacentes.
- Salida con offsets de caracteres (start/end) que permite localizar el error en el texto original.
- Integracion directa con la libreria transformers mediante `AutoModelForTokenClassification`.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es un modelo discriminativo de clasificacion.
- No dispone de modo thinking ni capacidades de agente.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Correccion automatica en editores de texto y plataformas de publicacion: el modelo etiqueta cada token sospechoso con su tipo de error, lo que permite mostrar subrayados contextuales y sugerencias de correccion al usuario en herramientas de escritura en japones.
- Control de calidad en pipelines de contenido editorial: integrado como paso previo a la publicacion, detecta erratas en articulos, notas de prensa o documentacion tecnica en japones y bloquea o marca los textos que superan un umbral de errores.
- Preprocesamiento de corpus para entrenamiento de modelos: limpia y normaliza textos japoneses extraidos de la web antes de usarlos en el entrenamiento de modelos de lenguaje, reduciendo el ruido tipografico del dataset.
- Moderacion y validacion de entradas de usuario: en formularios, resenas o comentarios, detecta errores tipograficos frecuentes y puede sugerir correcciones o marcar contenido de baja calidad.
- Analisis linguistico y estudios de errores: la taxonomia detallada permite investigar patrones de error en corpus japoneses (por ejemplo, que tipos de conversion de kanji son mas frecuentes) y construir estadisticas por categoria.
- Integracion en sistemas OCR o de transcripcion: tras extraer texto de imagenes o audio, el detector identifica posibles errores de reconocimiento y permite corregirlos antes de almacenar el resultado.
- Herramientas de asistencia a la traduccion: marca erratas en el texto origen japones antes de traducir, evitando propagar errores al texto de destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,3 GB para los pesos; en fp16 o bf16, alrededor de 0,65 GB. Con cuantizacion a 8 bits, en torno a 0,35 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es lo bastante pequeno para ejecutarse tambien en CPU.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 en adelante) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (requiere `transformers>=5.0.0` segun la model card), y potencialmente servidores de inferencia compatibles con modelos de clasificacion de tokens; no se confirma soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sbintuitions/ja-typo-detector-modernbert-ja-base-310m | 315 M | no disponible | Deteccion de erratas (9 etiquetas) | MIT | Hugging Face |
| recruit-jp/japanese-typo-detector-roberta-base | no disponible | no disponible | Deteccion de erratas | no disponible | Hugging Face |
| sbintuitions/ja-typo-detector-modernbert-ja-base-130m | 130 M (aprox.) | no disponible | Deteccion de erratas (9 etiquetas) | MIT | Hugging Face |
| sbintuitions/ja-typo-detector-modernbert-ja-base-30m | 30 M (aprox.) | no disponible | Deteccion de erratas (9 etiquetas) | MIT | Hugging Face |

La comparativa con el modelo de Recruit es la mas directa, ya que el propio autor lo cita como referencia. Las variantes de 30M, 70M y 130M del mismo autor permiten ajustar el coste computacional a cambio de posible perdida de precision, aunque no se dispone de datos comparativos de rendimiento entre ellas.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para japones; no es util para otros idiomas.
- Al ser un clasificador de tokens, no genera correcciones: solo detecta y clasifica errores. La correccion debe implementarse aparte.
- El entrenamiento se basa en un dataset de errores introducidos artificialmente sobre Wikipedia; puede no generalizar bien a errores reales de otros dominios (redes sociales, texto informal, jerga).
- Riesgo de falsos positivos en nombres propios, neologismos, variantes ortograficas legitimas o texto creativo.
- La etiqueta `others` agrupa errores no cubiertos por la taxonomia, lo que limita la granularidad en esos casos.
- No se dispone de informacion sobre sesgos especificos ni sobre evaluacion de robustez en dominios fuera del corpus de entrenamiento.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el usuario debe verificar el cumplimiento de las licencias de los datos de entrenamiento subyacentes si los redistribuye.
- Requiere `transformers>=5.0.0`, lo que puede suponer incompatibilidades con entornos que usen versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-310m
- Modelo base ModernBERT-Ja-310M: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Variante 30M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-30m
- Variante 70M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-70m
- Variante 130M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-130m
- Modelo de referencia de Recruit: https://huggingface.co/recruit-jp/japanese-typo-detector-roberta-base
- Blog tecnico de Recruit sobre el detector: https://blog.recruit.co.jp/data/articles/typo-detector/
- Dataset de errores de Wikipedia en japones (v2), Universidad de Kioto: https://nlp.ist.i.kyoto-u.ac.jp/?%E6%97%A5%E6%9C%AC%E8%AA%9EWikipedia%E5%85%A5%E5%8A%9B%E8%AA%A4%E3%82%8A%E3%83%87%E3%83%BC%E3%82%BF%E3%82%BB%E3%83%83%E3%83%88
- Sitio de SB Intuitions: https://www.sbintuitions.co.jp/
- Licencia MIT: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-310m/blob/main/LICENSE
