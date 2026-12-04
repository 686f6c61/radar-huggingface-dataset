# omkar334/beit3-base-patch16-384-coco-retrieval

## Resumen

BEiT-3 base fine-tuned para retrieval imagen-texto sobre COCO es un checkpoint de la familia BEiT-3, desarrollada originalmente por Microsoft Research y presentada en el articulo "Image as a Foreign Language: BEiT Pretraining for All Vision and Vision-Language Tasks". Este repositorio concreto no es un entrenamiento nuevo, sino una conversion a formato Transformers del checkpoint oficial `beit3_base_patch16_384_coco_retrieval.pth`, publicada por el usuario omkar334 como alojamiento temporal mientras se revisa la integracion de BEiT-3 en la libreria Transformers (PR huggingface/transformers#22178).

El modelo resuelve tareas de recuperacion y clasificacion imagen-texto en modo zero-shot: dado un par imagen-texto, produce una puntuacion de similitud que permite ordenar candidatos o asignar una etiqueta textual a una imagen sin entrenamiento adicional. Con 222,5 millones de parametros y una resolucion de entrada de 384x384 pixeles, se situa en la gama media de los modelos vision-lenguaje y esta pensado para experimentacion e integracion en pipelines de Transformers.

Su relevancia actual es principalmente practica: permite usar el checkpoint original de Microsoft sin depender del codigo de `unilm`, con paridad numerica verificada en CPU y GPU, y bajo licencia MIT. No obstante, se trata de un repositorio con muy poca traccion (1 descarga, 0 likes) y con la integracion aun en revision, por lo que debe considerarse un artefacto de transicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BEiT-3 (Multiway Transformer) |
| Parametros totales | 222.455.040 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (texto truncado a 64 tokens en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

BEiT-3 se basa en un Multiway Transformer: una arquitectura unica con modulos especificos para vision, lenguaje y fusion vision-lenguaje, entrenada con masked data modeling sobre imagenes, texto y pares imagen-texto. Esta variante concreta parte del checkpoint base con patch size 16 y resolucion 384, y ha sido fine-tuned sobre COCO para la tarea de retrieval imagen-texto (`Beit3ForImageTextRetrieval`).

El repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de COCO, ni sobre el uso de RLHF o DPO. La conversion a formato Transformers se realizo con el script `convert_beit3_original_to_pytorch.py` (tarea `retrieval`, tamano `base`, imagen 384) y se verifico paridad numerica con la implementacion original en CPU y GPU. Los pesos no fueron modificados respecto al checkpoint de Microsoft.

## Capacidades

- Recuperacion imagen-texto (image-text retrieval): calculo de similitud entre una imagen y una lista de textos candidatos.
- Clasificacion zero-shot de imagenes: asignacion de etiquetas textuales arbitrarias sin reentrenamiento, mediante softmax sobre `logits_per_image`.
- Representaciones multimodales conjuntas para busqueda semantica entre modalidades.
- Procesamiento de texto truncado a una longitud configurable (64 tokens en el ejemplo de la model card).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision generativa, audio ni modo thinking.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: indexar las representaciones de imagen del modelo y ordenar resultados frente a una consulta textual, aprovechando la cabeza de retrieval entrenada sobre COCO.
- Etiquetado automatico de imagenes con vocabulario abierto: pasar una lista de etiquetas candidatas y usar `logits_per_image.softmax(-1)` para asignar la mas probable, util en triaje de datasets no anotados.
- Moderacion y filtrado de contenido visual: comparar imagenes entrantes contra descripciones textuales de categorias prohibidas para priorizar revision humana.
- Enriquecimiento de bases de datos de producto: generar etiquetas y descripciones candidatas para imagenes de e-commerce y validarlas contra un vocabulario controlado.
- Verificacion de pares imagen-caption en pipelines de curación de datos: detectar captions mal emparejados calculando la similitud imagen-texto y descartando los que caen por debajo de un umbral.
- Prototipado de sistemas de recuperacion multimodal en investigacion: punto de partida reproducible con paridad numerica respecto al checkpoint oficial de Microsoft, bajo licencia MIT.
- Evaluacion comparativa de modelos vision-lenguaje: como baseline de retrieval de 222 M de parametros frente a alternativas mayores en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la verificacion de paridad numerica con la implementacion original en CPU y GPU, sin cifras de metricas como Recall@K, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,9 GB solo para pesos, mas activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- VRAM estimada en fp16/bf16: aproximadamente 0,45 GB para pesos, mas activaciones y cache del procesador de imagen a 384x384.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o servicio de alta concurrencia, A100 o H100 aportan margen pero no son necesarias.
- Despliegue: la via documentada es `transformers` con `AutoProcessor` y `Beit3ForImageTextRetrieval`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no ser un modelo generativo estas herramientas no aplican de forma directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beit3-base-patch16-384-coco-retrieval (este) | 222,5 M | no disponible (64 tokens en el ejemplo) | Retrieval imagen-texto / clasificacion zero-shot | MIT | Hugging Face, integracion en revision |
| BEiT-3 base original (Microsoft, `unilm`) | ~222 M (misma familia) | no disponible | Retrieval y tareas vision-lenguaje | MIT | GitHub microsoft/unilm, requiere codigo propio |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens | Retrieval imagen-texto / clasificacion zero-shot | MIT | Hugging Face, ampliamente soportado |
| SigLIP base (Google) | ~203 M (variante base) | 64 tokens | Retrieval imagen-texto / clasificacion zero-shot | Apache 2.0 | Hugging Face, transformers |

La comparativa con CLIP y SigLIP se ofrece como referencia de categoria (modelos de retrieval imagen-texto de tamano similar); no se dispone de datos de rendimiento comparativo publicados en la informacion proporcionada para este checkpoint concreto.

## Limitaciones y advertencias

- Repositorio de transicion: el autor lo describe como alojamiento temporal mientras se revisa la integracion en Transformers, por lo que la ruta de carga o el nombre del modelo pueden cambiar.
- Traccion minima: 1 descarga y 0 likes; no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- Entrenado para retrieval sobre COCO: el dominio esta sesgado hacia escenas cotidianas y descripciones en ingles; el rendimiento en otros dominios (medico, industrial, satelital) no esta documentado.
- Idiomas: no se especifican idiomas soportados; el entrenamiento original de BEiT-3 y COCO son predominantemente en ingles, por lo que el uso en castellano no esta garantizado.
- Riesgo de alucinacion: en clasificacion zero-shot el modelo siempre devuelve una distribucion sobre las etiquetas dadas, aunque ninguna sea correcta; es necesario aplicar umbrales y validacion humana.
- Sesgos: no se documentan analisis de sesgo; los datasets tipo COCO arrastran sesgos demograficos y de representacion conocidos en la literatura.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el uso recae en el integrador.
- Longitud de texto limitada en el ejemplo (64 tokens): descripciones largas pueden truncarse y degradar la similitud.
- No es un modelo generativo: no produce texto ni respuestas; cualquier caso de uso conversacional requiere combinarlo con un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omkar334/beit3-base-patch16-384-coco-retrieval
- Paper BEiT-3: https://arxiv.org/abs/2208.10442
- Repositorio oficial de Microsoft (unilm / beit3): https://github.com/microsoft/unilm/tree/master/beit3#pretrained-models
- Pull request de integracion en Transformers: https://github.com/huggingface/transformers/pull/22178
