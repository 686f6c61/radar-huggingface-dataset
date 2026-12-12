# ostris/caption_grounding_2B

## Resumen

Ostris Caption Grounding 2B es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-2B desarrollado por ostris, orientado a una tarea muy concreta: dado un par imagen-caption, localizar en la imagen los objetos o regiones que el texto menciona y devolver sus coordenadas en forma de cajas delimitadoras. El modelo no genera prosa ni razonamiento: responde exclusivamente con numeros, lo que lo convierte en una herramienta de anotacion automatica para datasets de imagenes.

La relevancia practica esta en el flujo de trabajo de entrenamiento de modelos generativos y de vision: anadir cajas (bounding boxes) a captions existentes permite construir datasets de grounding, deteccion o edicion condicionada por region sin etiquetado manual. El modelo se integra directamente en AI Toolkit, que escribe un fichero de cajas junto a cada caption del dataset.

Arquitectura basada en Qwen3.5 (transformer multimodal image-text-to-text) con 2.274.069.824 parametros totales en bf16, ventana de contexto heredada del modelo base (no especificada en la informacion disponible) y licencia Apache 2.0. El modelo procesa imagenes de hasta 1024 x 1024 pixeles de area y fue publicado el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fichero unico bf16, `ostris_caption_grounding_2B.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.5-2B, un transformer multimodal que procesa imagen y texto conjuntamente. Conserva la configuracion, el tokenizer y la plantilla de chat del modelo base, y los nombres de tensores son identicos, lo que facilita la carga con `transformers` mediante `AutoModelForImageTextToText`. El procesador incluido redimensiona las imagenes de entrada a un maximo de 1024 x 1024 pixeles de area.

El entrenamiento se ha orientado a una tarea de grounding puro: la entrada es la imagen seguida del caption con cada palabra precedida de su indice (separacion por espacios en blanco, contando desde 0), sin instruccion, sin system prompt y sin modo de razonamiento. La salida es una linea por frase localizada con el formato `first last x1 y1 x2 y2 [...]`, con coordenadas normalizadas en escala 0-1000 sobre ancho y alto de la imagen. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Grounding de captions: localiza en la imagen las frases del caption y devuelve una o varias cajas por frase.
- Deteccion de objetos multiples: una misma frase que nombra varios objetos recibe varias cajas en la misma linea (por ejemplo, dos gatos con dos cajas).
- Filtrado semantico: las palabras que no son objetos localizables (estilo, ambiente, iluminacion) no generan linea de salida.
- Salida estrictamente numerica: no genera texto libre, lo que simplifica el parseo y reduce el riesgo de alucinacion en la respuesta.
- Integracion con AI Toolkit: se usa como captioner dentro de un job de captioning que escribe ficheros `image.boxes.txt` junto a cada `image.txt`.
- Procesamiento por lotes: soporta batch de 16 imagenes en una RTX 5090 con 8,7 GB de VRAM.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo no tiene modo de pensamiento).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Anotacion automatica de datasets de imagenes: dado un dataset con captions y sin cajas, el modelo genera los ficheros de boxes por imagen, reduciendo el etiquetado manual a una revision de calidad. Es su caso de uso principal y esta integrado en AI Toolkit.
- Entrenamiento de modelos de edicion por region: las cajas permiten construir pares imagen-mascara para modelos de inpainting o edicion condicionada por region a partir de captions existentes.
- Construccion de datasets de deteccion de objetos: a partir de captions descriptivos se obtienen anotaciones debiles de bounding boxes que pueden servir como preetiquetado para un detector supervisado.
- Curacion y filtrado de datasets: si el modelo no devuelve cajas para una frase del caption, es senal de que esa parte del texto no corresponde a un objeto visible, lo que ayuda a detectar captions inconsistentes o alucinados.
- Preetiquetado en pipelines de anotacion humana: el modelo genera las cajas iniciales y los anotadores solo corrigen, con un ahorro de tiempo significativo en proyectos de vision por computador.
- Generacion de datos sinteticos con grounding: al combinar captions generados por un LLM con imagenes generadas, este modelo anade las cajas necesarias para entrenar modelos que requieran localizacion espacial.
- Evaluacion de la fidelidad de captions: comparar las frases localizadas con las esperadas permite medir cuanto del caption esta realmente presente en la imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es operativo: en una RTX 5090 con batch de 16, el modelo procesa entre 3 y 6 imagenes por segundo, con un consumo de 8,7 GB de VRAM, variando segun el numero de cajas por imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,7 GB en bf16 con batch de 16 en una RTX 5090, segun el autor. Para batch de 1 el consumo sera inferior, aunque no se especifica la cifra exacta.
- GPU recomendadas: RTX 5090 (dato verificado por el autor); por tamano del modelo (2,27 B parametros en bf16, ~4,5 GB de pesos) deberia caber en GPUs consumer con 12 GB o mas, aunque no se confirma en la informacion disponible.
- Cabe en GPU consumer: si, segun el dato de la RTX 5090; el modelo completo en bf16 ocupa unos 4,5 GB, por lo que tarjetas con 8-12 GB de VRAM deberian ser suficientes para batch pequeno.
- Opciones de despliegue: `transformers` (con soporte de Qwen3.5), AI Toolkit para jobs de captioning. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 3 a 6 imagenes por segundo con batch 16 en RTX 5090, segun el autor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos alternativos de grounding de captions con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Tarea restringida: el modelo solo hace grounding de captions; no genera descripciones, no responde preguntas y no admite instrucciones en lenguaje natural.
- Dependencia del formato de entrada: el caption debe ir con cada palabra precedida de su indice y separada por espacios en blanco; cualquier desviacion del formato puede degradar la salida.
- Resolucion limitada: las imagenes se redimensionan a un maximo de 1024 x 1024 pixeles de area, lo que puede perder detalle en objetos pequenos o imagenes de alta resolucion.
- Sin modo de razonamiento ni system prompt: no se puede guiar el comportamiento mediante instrucciones.
- Riesgo de alucinacion de cajas: al ser un modelo pequeno (2,27 B), puede asignar cajas a frases que no corresponden a objetos visibles o fallar en objetos pequenos, ocluidos o poco comunes.
- Idiomas no documentados: se desconoce el rendimiento en captions en castellano u otros idiomas distintos del ingles; la model card solo muestra ejemplos en ingles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B, que es tambien Apache 2.0 segun la informacion disponible.
- Madurez: publicado en diciembre de 2026 con 121 descargas y 11 likes, por lo que la validacion comunitaria es todavia escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ostris/caption_grounding_2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- AI Toolkit (repositorio del autor): https://github.com/ostris/ai-toolkit
