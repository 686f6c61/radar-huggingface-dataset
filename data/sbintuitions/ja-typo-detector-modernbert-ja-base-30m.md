# sbintuitions/ja-typo-detector-modernbert-ja-base-30m

## Resumen

ja-typo-detector-modernbert-ja-base-30m es un modelo de clasificación de tokens especializado en la detección de errores tipográficos y ortográficos en texto japonés. Lo desarrolla SB Intuitions, el laboratorio de inteligencia artificial de SoftBank, y se apoya en su modelo base ModernBERT-Ja-30M. El modelo recibe una frase y devuelve, para cada token, una etiqueta que indica si hay un error y de qué tipo (omisión, inserción, conversión errónea de kanji, sustitución, transposición u otros).

La relevancia del modelo radica en su especialización y su tamaño reducido: con 36,7 millones de parámetros (aproximadamente 0,1 GB de pesos) ofrece una tarea concreta de corrección lingüística que se puede desplegar en entornos con recursos limitados, incluso en CPU. Forma parte de una familia de cuatro tamaños (30M, 70M, 130M y 310M) que permite escalar según las necesidades de precisión y latencia.

El modelo sigue la estela del detector de erratas de Recruit (japanese-typo-detector-roberta-base), que sirve de referencia metodológica, pero sustituye el backbone por la arquitectura ModernBERT adaptada al japonés. Se distribuye con licencia MIT, lo que facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificación de tokens |
| Parametros totales | 36.773.641 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT soporta ventanas largas, pero la model card no especifica el valor exacto para esta variante) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización a int8/fp16 posible vía transformers, no documentada por el autor) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, una evolución de BERT que incorpora mejoras como atención con rotación posicional (RoPE), alternancia entre atención local y global y un preentrenamiento más eficiente. Sobre el backbone ModernBERT-Ja-30M de SB Intuitions se añade una cabeza de clasificación de tokens con 9 etiquetas (OK, deletion, insertion_a, insertion_b, kanji-conversion_a, kanji-conversion_b, substitution, transposition, others).

El ajuste fino se realizó sobre el dataset de errores de entrada de Wikipedia en japonés (v2) publicado por la Universidad de Kioto, que contiene pares de texto con errores anotados a nivel de carácter. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a una tarea de etiquetado). La innovación principal es el uso de un backbone ModernBERT japonés de tamaño muy reducido para una tarea de corrección lingüística fina, con etiquetas que distinguen tipos de error específicos del japonés (por ejemplo, la confusión entre kanjis con la misma lectura).

## Capacidades

- Detección de errores tipográficos a nivel de token en texto japonés, con clasificación en 9 categorías.
- Distinción de tipos de error propios del japonés: omisión de un carácter (deletion), inserción de caracteres sobrantes (insertion_a, insertion_b), conversión errónea de kanji por lectura idéntica o similar (kanji-conversion_a, kanji-conversion_b), sustitución de un carácter (substitution) y transposición de caracteres adyacentes (transposition).
- Salida con offsets de caracteres, lo que permite localizar exactamente el fragmento erróneo en el texto original.
- Funciona como modelo de clasificación de tokens, no como modelo generativo: no produce texto corregido, solo etiquetas.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un componente especializado dentro de un pipeline mayor.
- Capacidad monolingüe: solo japonés.

## Casos de uso

- Corrección editorial automatizada: integrar el modelo en un pipeline de revisión de artículos para marcar erratas antes de publicar, usando los offsets de caracteres para resaltar el fragmento exacto y el tipo de error.
- Preprocesado de corpus para entrenamiento de LLM: filtrar o corregir texto japonés ruidoso (por ejemplo, de foros o redes sociales) antes de usarlo como datos de entrenamiento, reduciendo el ruido ortográfico.
- Asistentes de escritura en aplicaciones japonesas: añadir un corrector en tiempo real en editores de texto o procesadores de textos, aprovechando el tamaño reducido (36,7M de parámetros) para inferencia en CPU o en dispositivos con poca VRAM.
- Control de calidad en atención al cliente: detectar errores en respuestas generadas automáticamente o en mensajes de agentes humanos antes de enviarlos, especialmente en canales de chat con alto volumen.
- Normalización de datos en bases de conocimiento: limpiar entradas de Wikipedia, wikis internas o catálogos de producto en japonés, donde los errores de conversión de kanji son frecuentes.
- Investigación en procesamiento del lenguaje japonés: servir como baseline o componente de comparación en estudios sobre detección de erratas, dado que la familia de cuatro tamaños permite analizar el compromiso entre precisión y coste computacional.
- Moderación de contenido y SEO: detectar texto de baja calidad o generado automáticamente con erratas, como señal adicional en sistemas de filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (36,7M de parámetros, ~147 MB de pesos); en fp16 o int8, menos de 100 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en tarjetas de gama baja como GTX 1650, RTX 3050 o incluso en iGPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer e incluso en CPU, dado su tamaño reducido.
- Opciones de despliegue: transformers (versión >= 5.0.0 según la model card), con soporte de endpoints compatible; también es viable exportarlo a ONNX o ejecutarlo con torch en CPU para servicios de bajo coste.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU para frases cortas, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sbintuitions/ja-typo-detector-modernbert-ja-base-30m | 36,7M | no disponible | Detección de erratas en japonés (9 etiquetas) | MIT | Hugging Face |
| recruit-jp/japanese-typo-detector-roberta-base | no disponible en la información | no disponible | Detección de erratas en japonés (referencia metodológica) | no disponible | Hugging Face |
| sbintuitions/modernbert-ja-30m | 30M (aprox.) | no disponible | Modelo base japonés (encoder) | no disponible | Hugging Face |
| sbintuitions/ja-typo-detector-modernbert-ja-base-310m | ~310M | no disponible | Detección de erratas en japonés (variante mayor) | MIT | Hugging Face |

La comparación con el modelo de Recruit es la más directa por tarea, pero la model card no ofrece métricas comparativas. La familia de SB Intuitions permite escalar el tamaño manteniendo la misma tarea y licencia.

## Limitaciones y advertencias

- Modelo monolingüe: solo procesa japonés; no es aplicable a otros idiomas.
- No es un modelo generativo: no corrige el texto, solo etiqueta tokens; la corrección debe implementarse en una capa posterior.
- Dependencia del dataset de Wikipedia: el entrenamiento se basa en errores de entrada de Wikipedia, por lo que puede tener menor cobertura en jerga, dialectos, texto informal de redes sociales o dominios muy especializados.
- Riesgo de falsos positivos en nombres propios, neologismos o terminología técnica que no aparezcan en los datos de entrenamiento.
- La model card no documenta sesgos específicos, pero al derivar de un corpus enciclopédico puede reflejar los sesgos de ese corpus.
- No se han publicado métricas de rendimiento (precisión, recall, F1) en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.
- La licencia MIT permite uso comercial sin restricciones significativas, pero conviene revisar las licencias del modelo base (ModernBERT-Ja-30M) y del dataset de Kioto para confirmar su compatibilidad en producción.
- Requiere transformers >= 5.0.0, lo que puede implicar incompatibilidades con entornos más antiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-30m
- Modelo base ModernBERT-Ja-30M: https://huggingface.co/sbintuitions/modernbert-ja-30m
- Variante 70M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-70m
- Variante 130M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-130m
- Variante 310M: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-310m
- Detector de erratas de Recruit (referencia): https://huggingface.co/recruit-jp/japanese-typo-detector-roberta-base
- Blog técnico de Recruit sobre detección de erratas: https://blog.recruit.co.jp/data/articles/typo-detector/
- Dataset de errores de Wikipedia en japonés (v2), Universidad de Kioto: https://nlp.ist.i.kyoto-u.ac.jp/?%E6%97%A5%E6%9C%AC%E8%AA%9EWikipedia%E5%85%A5%E5%8A%9B%E8%AA%A4%E3%82%8A%E3%83%87%E3%83%BC%E3%82%BF%E3%82%BB%E3%83%83%E3%83%88
- Sitio de SB Intuitions: https://www.sbintuitions.co.jp/
- Licencia MIT: https://huggingface.co/sbintuitions/ja-typo-detector-modernbert-ja-base-30m/blob/main/LICENSE
