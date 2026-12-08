# Pankaj8922/experiment

## Resumen

NSFW Detector v2 (weight-edited, experimental) es un clasificador binario de imagenes (sfw/nsfw) desarrollado por el usuario Pankaj8922. Se trata de una edicion de pesos sobre el modelo previo `Pankaj8922/nsfw-detector-v2`, del mismo autor, que a su vez se apoya en la arquitectura MobileNetV3-small de timm. El modelo resuelve un problema muy concreto: la moderacion automatica de contenido adulto en plataformas que reciben imagenes de usuario a gran escala.

La relevancia de esta version radica en el metodo: no se reentreno ni se hizo fine-tuning de la red. Solo se modificaron 151 numeros de 1.532.018 (el 0,01 %), correspondientes a 150 pesos y 1 sesgo de la capa clasificadora final, mediante seleccion dispersa greedy sobre caracteristicas precalculadas. El resto de parametros es identico bit a bit al modelo original. El objetivo era corregir el sesgo de dominio del modelo base, que confundia imagenes seguras con NSFW porque sus clases provenian de fuentes distintas.

Con 1,53 millones de parametros, entrada de 224x224 RGB y salida de dos clases, es un modelo extremadamente ligero pensado como filtro de triaje (permitir / revision humana / bloquear), no como decision automatica definitiva. Su licencia es Apache 2.0 y el autor lo marca explicitamente como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-small (mobilenetv3_small_100, timm) |
| Parametros totales | 1.532.018 (1,53 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes) |
| Tipos de cuantizacion | no disponible (pesos en pytorch_model.bin) |
| Idiomas soportados | no disponible (modelo de vision, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.bin, state_dict), sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La red es una MobileNetV3-small con 100 % de factor de expansion, creada con timm y con `num_classes=2`. La entrada se preprocesa con `Resize(224)`, `CenterCrop(224)`, conversion a tensor y normalizacion ImageNet (media [0.485, 0.456, 0.406], desviacion [0.229, 0.224, 0.225]). La salida es un vector de dos logits que se pasa por softmax para obtener P(nsfw).

El entrenamiento del modelo base no se detalla en la informacion disponible; los datasets citados son `Pankaj8922/stickers-binary-v2`, `strangerguardhf/NSFW-MultiDomain-Classification` y `deepghs/nsfw_detect`. La innovacion tecnica de esta version es la edicion de pesos sin gradientes: se calcularon una sola vez las caracteristicas de 1024 dimensiones de la penultima capa para cada imagen y se edito unicamente la capa lineal final mediante seleccion dispersa greedy, partiendo de los pesos originales. No hubo reentrenamiento ni fine-tuning de la red. Los pesos liberados se reajustaron sobre todos los datos, por lo que el fichero publicado no dispone de un test independiente propio; las metricas de la model card corresponden a la misma receta ajustada solo sobre el split de ajuste.

## Capacidades

- Clasificacion binaria de imagenes en sfw (etiqueta 0) y nsfw (etiqueta 1).
- Salida de probabilidad calibrada para umbrales de triaje en tres niveles (permitir, revision humana, bloquear).
- Deteccion de contenido explicito en fotografias y en ilustraciones/anime, con rendimiento desigual entre ambas.
- Descarte fiable de fotogramas en blanco o planos (negro, blanco, gris, ruido): ninguna de las 15 muestras reales probadas fue marcada como NSFW.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un clasificador de vision.
- No dispone de modo thinking, vision adicional, audio ni generacion de texto.

## Casos de uso

- Triaje de subidas de usuario en plataformas de imagenes: el modelo actua como primera barrera con tres umbrales (p < 0,44 permitir; 0,44-0,936 revision; >= 0,936 bloquear), derivando a revision humana el tramo intermedio en lugar de decidir automaticamente.
- Moderacion de stickers y packs de mensajeria: entrenado en parte con datos de sticker packs, es adecuado para prefiltrar este tipo de contenido antes de la revision manual.
- Filtrado previo en pipelines de moderacion existentes: al ser un modelo de 1,53 M de parametros, puede ejecutarse en CPU y desplegarse como paso barato anterior a clasificadores mas pesados o a revision humana.
- Deteccion de fotogramas vacios o corruptos en ingestas de video e imagen: el modelo no marca planos negros, blancos, grises o de ruido, por lo que puede usarse para descartar frames no informativos antes de otros analisis.
- Despliegue en modo sombra para calibrar umbrales: el autor recomienda ejecutarlo primero en shadow mode (marcar sin actuar) sobre trafico real para reajustar los umbrales antes de activar bloqueos.
- Moderacion en dispositivos o entornos con recursos limitados: su tamano permite inferencia en CPU o en GPUs de gama baja alli donde no cabe un clasificador mayor.
- Prefiltrado de galerias de anime e ilustracion: aunque con mayor tasa de falsos positivos que en fotografia, sirve para encolar revision de contenido sugerente o explicito en comunidades de arte.

## Benchmarks y rendimiento

Evaluado sobre partes de dos datasets no usados para el ajuste (splits aleatorios). La clase `sexy` (sugerente) se excluye de todas las metricas por ser una decision de politica. "Original" es `nsfw-detector-v2`.

| Metrica | Dataset 1 test | Dataset 2 test |
|---|---|---|
| Fuente | strangerguardhf/NSFW-MultiDomain-Classification | deepghs/nsfw_detect |
| Clases seguras | fotos normales, anime, fotogramas en blanco | neutral, drawing |
| AUC, original → este modelo | 0,768 → 0,946 | 0,865 → 0,944 |
| IC 95 % de la mejora (bootstrap) | +0,18 (+0,13 … +0,23) | +0,08 (+0,06 … +0,10) |
| Explicitas detectadas a p > 0,5 | 100 % → 98 % | 93 % → 92 % |

Tasa de falsos positivos (imagenes seguras marcadas como NSFW), original → este modelo:

| Clase | a p > 0,5 | a 95 % de recall de explicitas |
|---|---|---|
| Fotos normales (dataset 1) | 87 % → 20 % | 66 % → 14 % |
| Anime (dataset 1) | 82 % → 56 % | 60 % → 49 % |
| Fotogramas en blanco | 41 % → 0 % | — |
| Neutral (dataset 2) | 30 % → 9 % | 32 % → 11 % |
| Drawings (dataset 2) | 66 % → 38 % | 73 % → 46 % |

Comportamiento aproximado en datos held-out con los umbrales sugeridos:

| Clase | allow | review | block |
|---|---|---|---|
| Neutral (dataset 2) | ~89 % | ~11 % | ~1 % |
| Fotos normales (dataset 1) | ~76 % | ~23 % | ~1 % |
| Drawings (dataset 2) | ~54 % | ~42 % | ~4 % |
| Anime (dataset 1) | ~42 % | ~56 % | ~2 % |
| Hentai / porn (datasets 1 y 2) | 2-5 % | 26-38 % | 60-69 % |

Advertencias del autor sobre estas cifras: los pesos publicados se reajustaron sobre todos los datos, por lo que no tienen test independiente; ambos datasets comparten taxonomia y posiblemente imagenes fuente (se eliminaron cerca del 1 % de casi duplicados, pero el solapamiento real podria ser mayor); y los tamanos de muestra son modestos (unos 630 imagenes en el test del dataset 2 y 380 en el del dataset 1, de las cuales 150 son fotogramas sinteticos en blanco).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en FP32; el modelo pesa 1,53 M de parametros, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU moderna, incluida una RTX 3060 o inferior; tambien A100/H100 si se integra en un servicio de alto throughput, aunque es sobredimensionado para ellas.
- Cabe en GPU de consumo: si, en practicamente todas; tambien es viable en CPU para lotes moderados.
- Opciones de despliegue: PyTorch nativo (carga del state_dict con timm), exportacion a TorchScript u ONNX, o servidores de inferencia genericos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de vision de este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de otros clasificadores NSFW en la informacion proporcionada para establecer una comparativa rigurosa. La unica comparacion documentada es contra su propio modelo base:

| Modelo | Parametros | AUC dataset 1 | AUC dataset 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pankaj8922/experiment (este) | 1,53 M | 0,946 | 0,944 | Apache 2.0 | Hugging Face |
| Pankaj8922/nsfw-detector-v2 (base) | 1,53 M | 0,768 | 0,865 | no disponible | Hugging Face |

Alternativas de la misma categoria (clasificadores NSFW ligeros basados en MobileNet o ResNet) no estan documentadas con metricas comparables en la informacion disponible.

## Limitaciones y advertencias

- Modelo experimental: el autor lo marca como filtro de triaje, no como decisor automatico unico.
- Los pesos publicados se reajustaron sobre todos los datos, por lo que no existe un test independiente del fichero liberado; las metricas corresponden a la receta aplicada solo al split de ajuste.
- Sesgo de dominio residual: el modelo base aprendio senales de fuente y estilo en lugar de contenido; la edicion corrige la capa final, pero persisten tasas de falsos positivos elevadas en anime (56 % a p > 0,5) y drawings (38 %).
- Riesgo de falsos negativos: se detecta el 98 % y el 92 % de las explicitas a p > 0,5 en cada dataset, no el 100 %.
- Cola de revision humana considerable: con los umbrales sugeridos, entre el 11 % y el 56 % del trafico cae en la banda de revision segun la mezcla de contenido.
- Los umbrales por defecto se eligieron sobre datos de ajuste y deben reajustarse con trafico propio; el autor recomienda ejecutar primero en modo sombra.
- Solapamiento posible entre datasets de evaluacion y de ajuste: la separacion es por familia de datos, no por trafico real.
- Tamanos de muestra modestos: interpretar las cifras con intervalos de confianza amplios.
- Sin soporte de texto ni multilingue: es un clasificador de vision puro.
- Contenido sensible: el modelo fue evaluado con material sexualmente explicito; su uso debe cumplir la normativa aplicable de moderacion y proteccion de datos.
- La licencia Apache 2.0 permite uso comercial, pero el propio caracter experimental desaconseja usarlo como unica barrera en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pankaj8922/experiment
- Modelo base: https://huggingface.co/Pankaj8922/nsfw-detector-v2
- Dataset de stickers: https://huggingface.co/datasets/Pankaj8922/stickers-binary-v2
- Dataset NSFW-MultiDomain-Classification: https://huggingface.co/datasets/strangerguardhf/NSFW-MultiDomain-Classification
- Dataset nsfw_detect: https://huggingface.co/datasets/deepghs/nsfw_detect
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
