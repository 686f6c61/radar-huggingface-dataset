# samdei/samdei-type-base

## Resumen

Samdei Type Base es un modelo de traducción automática especializado en la conversión de jemer romanizado (tal y como se escribe en chats y mensajes informales) al alfabeto jemer. Lo desarrolla Samdei Labs, un proyecto centrado en herramientas de procesamiento del idioma jemer, y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema muy concreto y de gran utilidad práctica: la mayoría de usuarios de jemer escriben en caracteres latinos en sus dispositivos, y reconstruir la grafía jemer correcta a partir de esa romanización es una tarea difícil por la ambigüedad fonética y la falta de convenciones de transliteración.

Técnicamente es un encoder-decoder de tipo BlenderBot de 18,2 millones de parámetros que opera a nivel de carácter, no de subpalabra. Con ese tamaño reducido busca un equilibrio entre precisión y ligereza, pensado para escritorio y servidor (para móvil existe una variante Mini). La versión actual, v4.0, se apoya en un pipeline de decodificación con beam search y un reranking posterior mediante modelos de lenguaje de carácter y de palabra, lo que rebaja el CER (tasa de error de carácter) hasta 0,036 sobre su propio banco de evaluación.

Es relevante ahora porque demuestra que un modelo pequeño, bien entrenado y con un pipeline de decodificación cuidado, puede superar a alternativas de mayor tamaño en una tarea de nicho, y porque publica pesos en fp32, ONNX int8 y los propios modelos de lenguaje auxiliares, facilitando el despliegue real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo BlenderBot, a nivel de carácter |
| Parámetros totales | 18.757.777 (18,2 M según la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa en piezas de 8 palabras) |
| Tipos de cuantización | fp32 (safetensors) e int8 (ONNX) |
| Idiomas soportados | Jemer (km); entrada en jemer romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia BlenderBot, adaptado a una tarea de transliteración a nivel de carácter. La entrada es texto romanizado y la salida es la secuencia de caracteres jemer correspondiente. Con 18,2 millones de parámetros, el modelo es deliberadamente compacto: el peso en fp32 ocupa 71,6 MiB y la versión ONNX int8 se reparte en dos ficheros (encoder de 11,4 MiB y decoder de 6,3 MiB). El modelo parte de un preentrenamiento (`samdei-type-base-pretrained`) y se afina sobre datos específicos de transliteración (`samdei-type-finetuning-data`).

La innovación principal no está en la arquitectura sino en el pipeline de decodificación. El modelo base genera con beam search (k=5), lo que ya da un CER de 0,044. Para alcanzar 0,036 se aplica un reranking de las hipótesis del beam combinando la probabilidad del modelo con dos modelos de lenguaje auxiliares incluidos en el repositorio: un modelo de lenguaje de carácter de orden 5 (8,9 MiB) y un modelo de lenguaje de palabra de tipo bigrama (12,2 MiB). La puntuación de reranking suma `log P(y|x) + 0,1 log P_char(y) + 0,7 log P_word(y) − 2·#OOV(y) + 0,2 log P_ch(x|y)`, donde el término de canal verifica que la hipótesis explique toda la entrada y el término OOV penaliza palabras no vistas. El modelo se usa a sí mismo como modelo de canal. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Conversión de jemer romanizado a grafía jemer, a nivel de carácter.
- Conversión inversa (jemer a romanizado) mediante la opción `reverse=True` del paquete `samdei-type`.
- Manejo de mensajes informales de chat, incluyendo mezcla de palabras en inglés (por ejemplo, "wifi") dentro del texto jemer.
- Procesamiento por piezas de hasta 8 palabras con cortes en puntuación, lo que permite mensajes largos.
- Decodificación con beam search y reranking opcional con modelos de lenguaje auxiliares.
- Despliegue ligero: disponible en PyTorch (transformers) y en ONNX int8 para entornos con recursos limitados.
- No soporta tool calling, agentes, visión ni audio; es un modelo estrictamente de traducción/transliteración.

## Casos de uso

- Teclados y métodos de entrada para jemer: el modelo convierte sobre la marcha lo que el usuario escribe en caracteres latinos a la grafía jemer correcta, con un tamaño (18 M de parámetros, 71,6 MiB en fp32) que permite ejecutarlo en escritorio y servidor sin GPU dedicada.
- Normalización de mensajes en plataformas de chat y redes sociales: permite reconstruir el texto jemer canónico a partir de mensajes romanizados para indexación, búsqueda o moderación, procesando en piezas de 8 palabras.
- Procesamiento de corpus y datasets: conversión masiva de texto romanizado recogido de foros o redes a jemer estándar antes de entrenar otros modelos o construir bases de datos lingüísticas.
- Accesibilidad y localización: ayuda a usuarios que no dominan el teclado jemer a producir texto en grafía correcta, integrándose en formularios o herramientas de edición.
- Búsqueda y recuperación de información: normalizar consultas romanizadas a jemer para que coincidan con documentos indexados en grafía nativa.
- Despliegue en el borde con ONNX int8: los ficheros ONNX (11,4 + 6,3 MiB) permiten inferencia en dispositivos con poca memoria, útil para aplicaciones móviles o embebidas cuando no se usa la variante Mini.
- Investigación en transliteración de lenguas de bajos recursos: sirve como referencia reproducible con pesos, modelos de lenguaje auxiliares y banco de evaluación públicos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Samdei Type Bench (2.094 ítems sin solapamiento con datos de entrenamiento):

| Sistema | CER | Exact match |
|---|---|---|
| Samdei Type Base v4.0, con reranking | 0,036 | 42 % |
| Samdei Type Base v4.0, solo beam search | 0,044 | 34 % |
| Samdei Type Base v1, con reranking | 0,040 | 39 % |
| Samdei Type Mini v4.0, con reranking | 0,045 | 34 % |
| Akkhara-mini (piezas de 6 palabras) | 0,061 | 26 % |
| AkaraAlpha | 0,280 | <1 % |

Notas del autor: en los 136 ítems romanizados "a ciegas" el modelo v4.0 queda ligeramente por detrás de v1 (CER 0,038 frente a 0,035, dentro del ruido estadístico). Si se decodifica la entrada completa en lugar de en piezas de 8 palabras, el CER con solo beam search sube a 0,123. Sobre los 2.155 ítems completos, las cifras varían como máximo 0,0001.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 (71,6 MiB de pesos más overhead de activaciones); en torno a 100-200 MB en ONNX int8.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (int8), y el paquete `samdei-type` (pip) con pipeline completo de reranking. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (bench del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Samdei Type Base v4.0 | 18,2 M | No disponible (piezas de 8 palabras) | 0,036 | Apache 2.0 | Hugging Face, PyTorch + ONNX |
| Samdei Type Mini v4.0 | No disponible | No disponible | 0,045 | No disponible en la información | Hugging Face |
| Akkhara-mini | No disponible | No disponible | 0,061 | No disponible en la información | No disponible en la información |
| AkaraAlpha | No disponible | No disponible | 0,280 | No disponible en la información | No disponible en la información |

## Limitaciones y advertencias

- El modelo solo cubre jemer y jemer romanizado; no es un modelo multilingüe general.
- La calidad depende críticamente de decodificar en piezas de 8 palabras: sobre entradas completas el CER se dispara a 0,123.
- El mejor resultado (CER 0,036) exige el pipeline de reranking con los modelos de lenguaje auxiliares; el uso con transformers solo alcanza 0,044.
- En romanizaciones escritas "a ciegas" rinde ligeramente peor que la versión v1 (0,038 frente a 0,035), aunque el autor lo considera dentro del ruido.
- Riesgo de alucinación y de sustitución de palabras raras por frecuentes: el término OOV y el término de canal del reranking mitigan este problema, pero no lo eliminan.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- No se documentan sesgos específicos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- Al ser un modelo de 18 M de parámetros, su capacidad de generalización fuera del dominio de mensajes cotidianos es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samdei/samdei-type-base
- Modelo Mini: https://huggingface.co/samdei/samdei-type-mini
- Modelo preentrenado base: https://huggingface.co/samdei/samdei-type-base-pretrained
- Dataset de preentrenamiento: https://huggingface.co/datasets/samdei/samdei-type-pretraining-data
- Dataset de ajuste fino: https://huggingface.co/datasets/samdei/samdei-type-finetuning-data
- Banco de evaluación: https://huggingface.co/datasets/samdei/samdei-type-bench
- Repositorio y paper: https://github.com/Samdei-Labs/samdei-type
- Artículo de lanzamiento: https://huggingface.co/blog/mengsay/samdei-type
- Revisiones anteriores: https://huggingface.co/samdei/samdei-type-base/tree/v1 y https://huggingface.co/samdei/samdei-type-base/tree/v0.1
