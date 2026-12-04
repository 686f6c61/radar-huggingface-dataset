# Xylolabs/CLIP-ViT-B-32-Tenstorrent-Tensix

## Resumen

CLIP ViT-B/32 para Tenstorrent Tensix es una redistribucion parcial de los pesos del codificador de texto del modelo openai/clip-vit-base-patch32, preparada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo ni de un fine-tuning: el repositorio contiene unicamente los operandos del text encoder (doce bloques transformer mas embeddings, posicion, normalizacion, proyeccion y selector) empaquetados como componentes individuales en FP32/BF16, listos para ser cargados de forma secuencial por hardware Tensix.

El interes de esta publicacion es de infraestructura mas que de modelado: permite desplegar la parte de texto de CLIP en NPUs de Tenstorrent sin depender de un runtime completo de PyTorch sobre GPU. El repositorio excluye explicitamente el codificador visual y la escala de logits imagen-texto, por lo que no sirve por si solo para clasificacion zero-shot de imagenes, pese a que la pipeline declarada sea `zero-shot-image-classification`.

El modelo base, CLIP ViT-B/32, es el clasico contraste imagen-texto de OpenAI (2021) con ViT-B/32 como vision tower y un transformer de texto de 12 capas y 512 dimensiones ocultas. Esta redistribucion ocupa 0,3 GB y se publica bajo licencia MIT, con el aviso MIT de la integracion OmniVLA conservado aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (12 bloques) del modelo CLIP ViT-B/32, empaquetado como componentes para Tensix |
| Parametros totales | no disponible (solo se distribuye el text encoder; el recuento completo de CLIP ViT-B/32 no se declara en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens (limite estandar del text encoder de CLIP ViT-B/32; no se explicita en la model card) |
| Tipos de cuantizacion | FP32 y BF16 (formatos incluidos en el repo); no se declaran otros |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (modelo original OpenAI); el loader de Xylolabs usa Apache 2.0 |
| Formato de pesos | safetensors, organizados por componentes y bloques (`text-encoder-fp32/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el text encoder de CLIP ViT-B/32: un transformer con 12 bloques, atencion multi-cabeza y 512 dimensiones de representacion, que proyecta texto a un espacio compartido con las imagenes mediante entrenamiento contrastivo. El repositorio no reentrena ni modifica los pesos: los reorganiza en operandos individuales (embedding, posicion, norm, proyeccion, selector y los doce bloques) para que un cargador en streaming los entregue bloque a bloque al hardware Tensix.

No hay informacion en la model card sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO), ya que se heredan del modelo original de OpenAI. La innovacion tecnica de esta publicacion es el formato de empaquetado y el script `load_components.py`, que permite iterar sobre los tensores de cada bloque sin cargar el modelo completo en memoria. El codificador visual y la escala de logits imagen-texto estan excluidos de forma deliberada.

## Capacidades

- Generacion de embeddings de texto compatibles con el espacio latente de CLIP ViT-B/32.
- Clasificacion zero-shot de imagenes cuando se combina con el codificador visual de CLIP (no incluido en este repo).
- Busqueda texto-imagen y texto-texto en el espacio compartido de CLIP.
- Carga por componentes en streaming, adecuada para memoria limitada en NPU.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante el formato preparado.
- Soporte multilingue: limitado a ingles (`language: en`).
- Tool calling / function calling: no soportado (no es un modelo generativo de instrucciones).
- Razonamiento multi-paso o modo thinking: no soportado.
- Vision, audio: no incluidos en esta distribucion.

## Casos de uso

- Recuperacion multimodal en NPU: desplegar el text encoder en un acelerador Tenstorrent para indexar descripciones y consultas, emparejando despues con embeddings visuales calculados en otro nodo. Aprovecha el bajo consumo del formato por componentes.
- Clasificacion zero-shot en el borde: usar el text encoder junto con un vision tower separado para etiquetar imagenes con vocabulario abierto en entornos con NPU Tensix y sin GPU dedicada.
- Filtrado y moderacion de contenido: generar embeddings de texto para comparar contra un banco de descripciones de referencia y detectar contenido proximo a categorias prohibidas.
- Busqueda semantica en catalogos: indexar titulos y descripciones de productos en el espacio CLIP para recuperacion cruzada texto-imagen en un motor de busqueda interno.
- Integracion en pipelines de robotica (OmniVLA): la model card referencia la integracion OmniVLA, por lo que el encoder puede alimentar tareas de instruccion en lenguaje natural dentro de politicas de navegacion o manipulacion.
- Prototipado en hardware Tenstorrent: validar el cargador en streaming y el rendimiento de los doce bloques antes de portar modelos mayores al mismo backend.
- Benchmark de NPU: medir latencia y throughput del text encoder en Wormhole/Blackhole como referencia para comparar con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de latencia, throughput ni evaluaciones de calidad (ImageNet zero-shot, retrieval, etc.) para esta redistribucion.

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 0,3 GB; el text encoder en FP32 pesa aproximadamente 0,26 GB segun la tabla de carpetas.
- GPU: no es el objetivo; el modelo esta preparado para NPUs Tenstorrent Wormhole y Blackhole.
- Consumer GPU: cabe en cualquier GPU con mas de 1 GB de memoria si se usa PyTorch como referencia, pero el formato esta pensado para Tensix.
- Despliegue: cargador propio `load_components.py` sobre PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del modelo de NPU y del numero de tensores cargados por bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| Xylolabs CLIP-ViT-B-32-Tenstorrent-Tensix | solo text encoder (repo 0,3 GB) | 77 tokens | MIT | Hugging Face, 0 descargas | Text encoder empaquetado para Tensix |
| openai/clip-vit-base-patch32 | modelo completo CLIP ViT-B/32 | 77 tokens | MIT | Hugging Face, ampliamente usado | CLIP original imagen-texto |
| SigLIP base (google/siglip-base-patch16-224) | modelo completo | 64 tokens | Apache 2.0 | Hugging Face | Alternativa contrastiva imagen-texto |
| OpenCLIP ViT-B/32 (laion/CLIP-ViT-B-32-laion2B-s34B-b79K) | modelo completo | 77 tokens | MIT | Hugging Face | Reentrenamiento de CLIP a mayor escala |

La comparativa directa es limitada: esta publicacion no es un modelo autonomo sino un artefacto de despliegue del text encoder de CLIP. Frente a las alternativas, la diferencia clave es el formato por componentes para NPU y la ausencia del codificador visual.

## Limitaciones y advertencias

- No es un modelo completo: sin el codificador visual ni la escala de logits, no puede realizar clasificacion zero-shot por si solo.
- La pipeline declarada (`zero-shot-image-classification`) no se corresponde con el contenido real del repositorio, lo que puede confundir a quien lo descargue esperando un CLIP funcional.
- Solo ingles: el vocabulario y el entrenamiento original estan orientados a ingles.
- Ventana de contexto de 77 tokens, insuficiente para documentos largos.
- Riesgo de sesgos heredados de los datos de entrenamiento de OpenAI CLIP (genero, raza, cultura), no documentados en esta ficha.
- Riesgo de alucinacion en la similitud: los embeddings pueden asignar alta proximidad a pares texto-imagen incorrectos en dominios fuera de distribucion.
- Dependencia de hardware: el formato esta preparado para Tensix; en GPU requiere adaptar el cargador y no se garantiza compatibilidad con runtimes estandar.
- Licencia: MIT para los pesos originales, pero el loader de Xylolabs es Apache 2.0; conviene revisar `NOTICE`, `LICENSE`, `OMNIVLA_MIT_LICENSE` y `CODE_LICENSE` antes de uso comercial.
- Cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria del cargador ni del rendimiento en NPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/CLIP-ViT-B-32-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch32
- Repositorio de CLIP de OpenAI: https://github.com/openai/CLIP
- Integracion OmniVLA: https://github.com/NHirose/OmniVLA
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio de utilidades Tensix de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cargador de componentes: https://huggingface.co/Xylolabs/CLIP-ViT-B-32-Tenstorrent-Tensix/blob/main/text-encoder-fp32/load_components.py
