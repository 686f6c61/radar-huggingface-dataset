# omkar334/beit3-large-patch16-224

## Resumen

BEiT-3 large patch16-224 es el backbone preentrenado del modelo BEiT-3 de Microsoft Research, convertido al formato de Transformers. BEiT-3 se presento en el articulo "Image as a Foreign Language: BEiT Pretraining for All Vision and Vision-Language Tasks" (arXiv:2208.10442) y propone un unico transformer multimodal ("Multiway Transformer") entrenado con modelado de datos enmascarados sobre imagenes, texto y pares imagen-texto. Este repositorio concreto contiene el checkpoint de preentrenamiento (tarea `pretrain`, tamano `large`, resolucion 224) convertido desde el `.pth` original de Microsoft, sin modificacion de pesos y verificado con paridad numerica en CPU y GPU.

El modelo no es un modelo generativo ni un clasificador de tareas: es un extractor de caracteristicas que produce codificaciones conjuntas de imagen y texto, util como base para fine-tuning en tareas de vision, vision-lenguaje y recuperacion multimodal. Con 672.698.368 parametros y un repositorio de 2,7 GB en safetensors, se posiciona en la gama alta de los backbones visuales.

Su relevancia actual es doble: por un lado, ofrece una implementacion compatible con la libreria `transformers` (clase `Beit3Model`) mientras la integracion oficial sigue en revision (PR huggingface/transformers#22178); por otro, permite experimentar con el enfoque de preentrenamiento unificado de BEiT-3 sin depender del codigo original de `unilm`. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiway Transformer (BEiT-3), ViT con atencion multimodal compartida |
| Parametros totales | 672.698.368 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (texto con `max_length` configurable, el ejemplo usa 64 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Resolucion de imagen | 224 x 224, patch 16 |
| Pipeline | feature-extraction |
| Libreria | transformers (`Beit3Model`, `AutoProcessor`) |

## Arquitectura y entrenamiento

BEiT-3 emplea un Multiway Transformer en el que cada bloque contiene modulos especificos por modalidad (vision y lenguaje) ademas de un modulo compartido de auto-atencion multi-cabeza. Esto permite que las representaciones de imagen y texto interactuen en un espacio comun sin necesidad de un encoder separado por modalidad. El preentrenamiento combina tres objetivos de modelado enmascarado: imagenes (prediccion de tokens visuales discretos), texto (prediccion de tokens enmascarados) y pares imagen-texto (prediccion de tokens enmascarados de ambas modalidades de forma conjunta).

Este checkpoint corresponde a la fase de preentrenamiento del backbone `large` a 224 px, no a un modelo afinado para una tarea concreta. La model card indica que la conversion se realizo con el script `convert_beit3_original_to_pytorch.py` (tarea `pretrain`, tamano `large`, imagen 224) y que se verifico la paridad numerica con la implementacion original tanto en CPU como en GPU. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Extraccion de caracteristicas visuales a partir de imagenes (encoder de vision).
- Codificacion conjunta imagen-texto: el forward devuelve una secuencia combinada de tokens de imagen y tokens de texto.
- Base para fine-tuning en tareas de clasificacion de imagen, deteccion, segmentacion y vision-lenguaje.
- Base para tareas de recuperacion multimodal (retrieval imagen-texto) tras el ajuste correspondiente.
- Procesamiento de texto en el mismo espacio latente que la imagen (util para tareas cross-modales).
- No incluye cabezas de generacion de texto ni de descripcion de imagenes por si mismo; requiere fine-tuning o cabezas adicionales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Capacidades especiales (thinking mode, vision, audio): vision y vision-lenguaje; sin audio ni modo de razonamiento.

## Casos de uso

- Extraccion de embeddings de imagen para busqueda visual: usar `Beit3Model` como encoder para indexar imagenes en un motor de busqueda vectorial y recuperar por similitud.
- Recuperacion imagen-texto: tras fine-tuning con pares imagen-texto, construir un sistema de busqueda donde una consulta textual recupera imagenes relevantes del catalogo.
- Base para clasificacion de imagenes medicas o industriales: conectar una cabeza lineal sobre las caracteristicas del backbone y ajustar con un dataset etiquetado reducido.
- Preentrenamiento de modelos downstream de vision-lenguaje: usar el backbone como inicializacion en tareas de VQA o captioning, aprovechando la codificacion conjunta.
- Deteccion y segmentacion de objetos: adaptar el backbone con cabezas de deteccion (por ejemplo, en el estilo de DETR) para pipelines de inspeccion visual.
- Clasificacion zero-shot mediante prototipos textuales: codificar etiquetas de clase como texto y comparar con la codificacion de imagen en el espacio comun.
- Moderacion de contenido visual: extraer caracteristicas de imagenes subidas por usuarios y alimentar un clasificador de politicas entrenado sobre esas representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de tareas de vision como ImageNet, COCO o VQA; solo menciona la verificacion de paridad numerica con la implementacion original de Microsoft.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,7 GB solo para pesos, mas activaciones; en la practica, entre 4 y 6 GB con batch pequeno.
- VRAM estimada en FP16/BF16: alrededor de 1,4 GB de pesos, con margen para activaciones y procesador de imagen.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y fine-tuning a escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia y ajuste ligero.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante) para inferencia en precision reducida.
- Opciones de despliegue: `transformers` con PyTorch (ruta documentada); vLLM, llama.cpp, Ollama y TGI no estan soportados de forma nativa para este modelo de extraccion de caracteristicas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEiT-3 large patch16-224 (este) | 672,7 M | 224 px, texto configurable | Feature extraction multimodal | MIT | Hugging Face (repo no oficial) |
| CLIP ViT-L/14 | ~428 M | 224 px (336 en variantes) | Recuperacion imagen-texto | MIT (variant dependiente) | Hugging Face oficial |
| SigLIP large | ~878 M | 384 px | Recuperacion imagen-texto | Apache 2.0 | Hugging Face oficial |
| BLIP-2 (variante) | >1 B | variable | Vision-lenguaje generativo | variant dependiente | Hugging Face oficial |

La comparacion con CLIP y SigLIP es la mas directa en cuanto a uso como encoder multimodal, aunque BEiT-3 se distingue por su preentrenamiento unificado con modelado enmascarado en lugar de contraste. Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un alojamiento temporal no oficial ("Temporary home") mientras la integracion en `transformers` esta en revision; la API puede cambiar.
- El modelo es un backbone de preentrenamiento: no produce texto de salida ni respuestas; requiere fine-tuning o cabezas adicionales para tareas concretas.
- No se documentan sesgos, composicion del dataset de entrenamiento ni evaluaciones de robustez; el riesgo de sesgos visuales y culturales es plausible pero no cuantificado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las representaciones pueden producir similitudes erroneas en recuperacion si no se ajusta el modelo.
- Limitaciones de idioma: no se especifican idiomas soportados en la codificacion de texto.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar la licencia del checkpoint original de Microsoft y del paper asociado.
- Para produccion: verificar la paridad numerica en el hardware objetivo, ya que la model card solo menciona verificacion en CPU y GPU sin detallar configuraciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omkar334/beit3-large-patch16-224
- Paper BEiT-3: https://arxiv.org/abs/2208.10442
- Repositorio oficial de Microsoft unilm (BEiT-3): https://github.com/microsoft/unilm/tree/master/beit3
- Pull request de integracion en transformers: https://github.com/huggingface/transformers/pull/22178
