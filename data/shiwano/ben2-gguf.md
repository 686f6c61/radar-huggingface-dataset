# shiwano/ben2-gguf

## Resumen

BEN2 es un modelo de segmentación de imágenes especializado en eliminación de fondos y cálculo de mattes alfa (image matting). Lo desarrolla Prama LLC y esta ficha documenta la conversión a formato GGUF realizada por el usuario shiwano para su uso con imaging.cpp, una implementación en C++ orientada a inferencia local sin dependencias de Python.

El modelo resuelve el problema de la segmentación dicotómica de imágenes (DIS, Dichotomous Image Segmentation): separar un objeto de primer plano de su fondo con alta precisión en los bordes, devolviendo una matte alfa en lugar de una máscara binaria. Con 101.726.725 parámetros y un tamaño de fichero de 209,3 MiB en F16, es lo bastante ligero para ejecutarse en CPU y en GPUs de gama media, lo que lo hace relevante para pipelines de procesamiento de imagen en local, herramientas de edición y automatización de flujos de trabajo sin depender de servicios en la nube.

La conversión mantiene la licencia MIT del modelo original y se distribuye como un único fichero GGUF que contiene pesos y configuración para la familia `ben2` de imaging.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación de imágenes; la model card no detalla la arquitectura interna) |
| Parametros totales | 101.726.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | F16 (única variante publicada en este repositorio) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | GGUF (generado desde safetensors originales de PramaLLC/BEN2) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo; se limita a indicar que es una conversión de PramaLLC/BEN2 a GGUF para imaging.cpp. El paper asociado, "BEN: Using Confidence-Guided Matting for Dichotomous Image Segmentation" (arXiv:2501.06230, 2025), de Maxwell Meyer y Jack Spruyt, describe el enfoque de matting guiado por confianza para segmentación dicotómica de imágenes, pero los detalles arquitectónicos concretos no están disponibles en la información proporcionada.

Respecto al proceso de conversión, los pesos lineales y de convolución se redondearon a F16, mientras que los sesgos, parámetros de normalización y embeddings posicionales se mantuvieron en F32. El checkpoint fuente es `model.safetensors` de PramaLLC/BEN2 en el commit `e48a20765fb421d19dcdb0bf3cc61e802ca5ec8f`, con SHA-256 `ea8b7907176a09667c86343dc7d00de6a6d871076cb90bb5f753618fd6fb3ebb`. El fichero GGUF resultante tiene SHA-256 `61e7940d4a3ac9d1b8759c01ca41ce2f603de19a506ce88386b123be5e007308`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de segmentación).

## Capacidades

- Eliminación de fondo de imágenes: genera una matte alfa que separa el primer plano del fondo.
- Image matting: produce valores de transparencia continuos en los bordes, no solo máscaras binarias.
- Segmentación dicotómica de imágenes (DIS): orientada a aislar objetos concretos con precisión en contornos.
- Salida en formato de matte alfa, adecuada para composición posterior.
- Ejecución local mediante CLI de imaging.cpp.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión general ni audio.

## Casos de uso

- Eliminación de fondo por lotes en local: usar `imaging-cli -m ben2-base-f16.gguf -i input.png -o output` para procesar carpetas de imágenes sin enviar datos a servicios externos, aprovechando el tamaño reducido del modelo (209,3 MiB) para ejecutarlo en CPU.
- Herramientas de edición de imagen: integrar el modelo en un editor para ofrecer recorte automático de sujetos con bordes suaves (matte alfa), útil en flujos de diseño gráfico y composición.
- Generación de assets para comercio electrónico: aislar productos sobre fondos limpios de forma automatizada antes de publicarlos en catálogos, con la ventaja de que el modelo funciona offline.
- Preprocesado para pipelines de visión por computador: obtener máscaras de primer plano como paso previo a tareas de clasificación, detección o reidentificación, reduciendo el ruido de fondo.
- Creación de miniaturas y avatares: recortar retratos o sujetos para generar miniaturas con transparencia en aplicaciones web o móviles, ejecutando la inferencia en el propio dispositivo.
- Automatización de flujos de trabajo en C++: al estar empaquetado como GGUF para imaging.cpp, se puede enlazar directamente en aplicaciones nativas sin dependencias de Python ni de frameworks de deep learning pesados.
- Procesado de vídeo fotograma a fotograma: aplicar la segmentación a secuencias para generar máscaras de rotoscopia básica, siempre que el rendimiento en CPU/GPU sea suficiente para el caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero F16 ocupa 209,3 MiB; con overhead de activaciones y buffers de inferencia, el consumo debería situarse en torno a 0,5-1 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.), dado el reducido tamaño del modelo.
- Opciones de despliegue: imaging.cpp (CLI `imaging-cli`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es PramaLLC/BEN2 (safetensors, mismo número de parámetros, licencia MIT), del que esta conversión GGUF deriva directamente. No se han encontrado en la información disponible alternativas comparables con datos verificables.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un modelo de segmentación, puede fallar en escenas complejas, objetos poco contrastados o fondos con texturas similares al sujeto.
- Riesgo de errores en los bordes: el matting puede producir halos o imprecisiones en contornos finos (pelo, transparencias, movimiento), aunque el enfoque del paper está orientado precisamente a mitigarlo.
- Solo se publica la variante F16; no hay cuantizaciones más agresivas (Q8, Q4) en este repositorio, lo que limita el ahorro de memoria en entornos muy restringidos.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; conservar el aviso de copyright de Prama LLC.
- Dependencia de imaging.cpp: el fichero GGUF está pensado para esa implementación concreta; no es directamente compatible con llama.cpp ni con otros runners GGUF genéricos.
- No apto para tareas de texto, razonamiento ni generación: es exclusivamente un modelo de segmentación de imágenes.
- La información sobre arquitectura interna, entrenamiento y rendimiento es escasa; para producción conviene validar la calidad de las mattes con un conjunto propio de imágenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/ben2-gguf
- Modelo base: https://huggingface.co/PramaLLC/BEN2
- Checkpoint fuente (commit): https://huggingface.co/PramaLLC/BEN2/tree/e48a20765fb421d19dcdb0bf3cc61e802ca5ec8f
- Implementación imaging.cpp: https://github.com/shiwano/imaging.cpp
- Checkout de imaging.cpp usado en la conversión: https://github.com/shiwano/imaging.cpp/tree/04394cdda748569b0c7faf068f4b644b5ac2e570
- Paper: https://arxiv.org/abs/2501.06230
