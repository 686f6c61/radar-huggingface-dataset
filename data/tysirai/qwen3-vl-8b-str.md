# tysirai/Qwen3-VL-8B-STR

## Resumen

Qwen3-VL-8B-STR es un modelo alojado (hosted) publicado por TysirAI bajo el identificador `tysirai/Qwen3-VL-8B-STR`, versión v1. No se trata de un conjunto de pesos nuevo: es un grafo de inferencia que carga los pesos originales de `Qwen/Qwen3-VL-8B-Instruct` desde su repositorio de Hugging Face y los expone con una interfaz fija y especializada para reconocimiento de texto en escena (scene text recognition, STR). El repositorio no contiene pesos propios (tamaño 0.0 GB); únicamente la definición del grafo y la tarjeta del modelo.

El modelo subyacente es Qwen3-VL-8B-Instruct, un modelo de lenguaje y visión de 8.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba, descrito en el informe técnico Qwen3-VL (Bai et al., arXiv:2511.21631, 2025). La aportación de esta ficha es la envoltura de tarea: recibe un lote de imágenes y devuelve, por un lado, las etiquetas de texto reconocidas (`text:labels`) y, por otro, una marca booleana de limpieza (`text:clean`) por cada elemento del lote.

La relevancia de esta publicación es metodológica: sigue los ajustes del estudio DeepTextRecognition (DTR) para evaluar el rendimiento de un VLM en STR en modo zero-shot, con decodificación greedy, un máximo de 16 tokens nuevos, pesos en bfloat16 y una normalización concreta de la salida. Es útil para quien quiera reproducir esas condiciones sin montar el pipeline por su cuenta, pero conviene tener presente que no aporta entrenamiento adicional ni datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en transformer (Qwen3-VL-8B-Instruct); grafo hosted de TysirAI para STR |
| Parametros totales | 8.000 millones (modelo subyacente Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat16 (único indicado en la model card); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código, pesos y modelo subyacente); datos de entrenamiento: undisclosed |
| Formato de pesos | no aplica en este repo (0.0 GB); los pesos se cargan desde Qwen/Qwen3-VL-8B-Instruct en el commit `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-VL-8B-Instruct, es un transformer multimodal que procesa entradas de imagen y texto y genera texto. Esta publicación no entrena ni ajusta esos pesos: define un grafo de inferencia con una entrada `images` de tipo imagen y dos salidas, `text:labels` (texto por elemento del lote) y `text:clean` (booleano por elemento). La carga se hace vía `tysirai.load("hf://tysirai/Qwen3-VL-8B-STR@v1")` y los pesos se resuelven en tiempo de ejecución desde el repositorio de Qwen, fijados a un commit concreto para garantizar reproducibilidad.

La configuración de inferencia sigue el protocolo del estudio DeepTextRecognition (DTR): decodificación greedy, un máximo de 16 tokens nuevos, pesos en bfloat16 y eliminación de espacios en blanco y de los caracteres `'.,\!?` en ambos extremos de la respuesta. No se documentan datos de entrenamiento propios (aparecen como `undisclosed`), ni fases de RLHF o DPO específicas para esta tarea. La model card advierte que las salidas de fidelidad se generaron en una NVIDIA L4 en bfloat16 y que un VLM puede responder de forma distinta en otro dispositivo o versión de librería.

## Capacidades

- Reconocimiento de texto en escena (STR) zero-shot sobre imágenes, devolviendo la etiqueta de texto reconocida por imagen.
- Salida booleana `text:clean` por elemento, orientada a filtrar o validar la calidad de la etiqueta reconocida.
- Procesamiento por lotes: la interfaz declara dimensión de lote `B` tanto en la entrada como en las salidas.
- Hereda las capacidades del modelo subyacente Qwen3-VL-8B-Instruct (comprensión de imagen y texto, generación de texto), aunque la interfaz publicada solo expone la tarea de reconocimiento.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo thinking para esta envoltura concreta.

## Casos de uso

- Digitalización de carteles y rótulos: enviar fotografías de señalética urbana o de comercio en lote y obtener la etiqueta de texto reconocida por imagen, usando `text:clean` para descartar lecturas dudosas antes de volcarlas a una base de datos.
- Extracción de texto en documentos escaneados: procesar páginas o recortes como imágenes y recuperar el texto visible, con el filtro booleano como control de calidad previo a la revisión manual.
- Automatización de inventario y logística: leer etiquetas y códigos textuales de embalajes en imágenes de cámara y marcar como limpias solo las lecturas que superan el criterio del modelo.
- Moderación y auditoría de contenido visual: detectar y transcribir texto incrustado en imágenes subidas por usuarios, con la marca `text:clean` para separar transcripciones fiables de las que requieren revisión.
- Reproducción de investigación en STR: replicar las condiciones del estudio DeepTextRecognition (greedy, 16 tokens, bfloat16, normalización de caracteres) sin reconstruir el pipeline, útil para comparar VLMs en reconocimiento de texto.
- Procesamiento de accesibilidad: generar transcripciones del texto presente en imágenes para lectores de pantalla o índices de búsqueda, con el lote como unidad de trabajo.
- Evaluación comparativa de modelos: usar la interfaz fija como referencia para medir la variabilidad de un mismo VLM entre dispositivos y versiones de librería, dado el aviso explícito de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de fidelidad numérica: para `text:labels`, tolerancia absoluta (atol) 0 y tolerancia relativa (rtol) 0, es decir, coincidencia exacta con la salida de referencia generada en NVIDIA L4 en bfloat16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 8.000 millones de parámetros en bfloat16 se requiere del orden de 16 GB solo para pesos, más memoria para activaciones y el codificador visual.
- GPU recomendadas: no especificadas en la información disponible. La model card cita una NVIDIA L4 como dispositivo de referencia para las salidas de fidelidad.
- GPU de consumo: no confirmado en la documentación; un modelo de 8B en bfloat16 queda en el límite de tarjetas con 16-24 GB de VRAM, pero no se aportan datos de despliegue.
- Opciones de despliegue: la vía documentada es la librería `tysirai` con `tysirai.load("hf://tysirai/Qwen3-VL-8B-STR@v1")`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para esta envoltura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-8B-STR | 8B (subyacente) | no disponible | STR zero-shot con salida etiqueta + booleano | Apache-2.0 | Repo hosted, 0 descargas, requiere librería `tysirai` |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | VLM generalista (imagen + texto) | Apache-2.0 | Pesos públicos en Hugging Face |
| Estudio DeepTextRecognition (DTR) | no disponible | no disponible | Evaluación de VLMs en STR | no disponible | Referencia metodológica, no un modelo |

La comparación con otras alternativas de STR especializado no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: es una envoltura de inferencia sobre Qwen3-VL-8B-Instruct; su calidad depende enteramente del modelo subyacente y del prompt implícito del grafo.
- Los datos de entrenamiento figuran como `undisclosed`, lo que impide auditar composición, sesgos o procedencia.
- La model card advierte de que un VLM puede responder de forma distinta en otro dispositivo o versión de librería; la fidelidad exacta (atol 0, rtol 0) solo está garantizada en las condiciones de referencia (NVIDIA L4, bfloat16).
- El límite de 16 tokens nuevos restringe la salida a cadenas cortas; textos largos o de varias líneas pueden truncarse.
- La normalización elimina espacios en blanco y los caracteres `'.,\!?` en los extremos, lo que puede alterar etiquetas que legítimamente empiecen o terminen con esos caracteres.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni datos de benchmarks; la madurez y el soporte son limitados.
- Licencia Apache-2.0 para código y pesos, pero la licencia de los datos de entrenamiento no se declara, lo que conviene revisar antes de un uso comercial en producción.
- No se documentan idiomas soportados ni comportamiento multilingüe específico para esta tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-8B-STR
- Pesos originales: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Commit fijado de los pesos: `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`
- Paper de referencia: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631, 2025 (https://arxiv.org/abs/2511.21631)
