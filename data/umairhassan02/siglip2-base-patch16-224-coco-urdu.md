# umairhassan02/siglip2-base-patch16-224-coco-urdu

## Resumen

`siglip2-base-patch16-224-coco-urdu` es un ajuste fino de `google/siglip2-base-patch16-224`, publicado por Umair Hassan, para alinear texto en urdu con imagenes mediante el paradigma de contraste de SigLIP 2. El modelo original se entrena con gran volumen de pares imagen-texto multilingues, pero su rendimiento en urdu es practicamente nulo; este ajuste reentrena unicamente la torre de texto sobre las 292.318 descripciones en urdu del split de entrenamiento de COCO-Urdu (58.547 imagenes).

El resultado es un encoder vision-lenguaje de 375 millones de parametros que eleva el Recall@1 text-to-image en urdu del 2,4 % al 45,5 % en el split de test de COCO-Urdu (5.000 imagenes y 24.970 descripciones), manteniendo la torre de vision intacta. Se distribuye con licencia Apache 2.0, pesos en safetensors y compatibilidad con `transformers` 4.57.6.

Su relevancia ahora es doble: por un lado, muestra que un ajuste de bajo coste sobre una sola torre basta para obtener recuperacion bilingue funcional en un idioma de bajos recursos como el urdu; por otro, llega acompanado de un dataset y un pipeline de evaluacion reproducibles (COCO-Urdu) que permiten replicar el experimento con otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de doble torre (SigLIP 2 base, image encoder ViT patch16-224 y text encoder) |
| Parametros totales | 375.187.970 (aproximadamente 375M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; en entrenamiento e inferencia la entrada de texto se limita a 64 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF o cuantizadas publicadas) |
| Idiomas soportados | urdu (etiqueta `ur`); los demas idiomas no se han reevaluado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Resolucion de entrada | 224 x 224 (patch de 16) |
| Datos de entrenamiento | COCO-Urdu train, 292.318 descripciones en urdu de 58.547 imagenes |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SigLIP 2 base (`google/siglip2-base-patch16-224`): dos torres independientes, un encoder de imagenes tipo vision transformer con patch de 16 pixeles y resolucion 224 x 224, y un encoder de texto transformer, entrenadas con una funcion de perdida sigmoide sobre la similitud entre pares imagen-texto, en lugar del softmax contrastivo clasico de CLIP. La innovacion practica de este ajuste es que solo se ha entrenado la torre de texto, que representa 282M de los 375M de parametros totales; la torre de vision y sus pesos originales permanecen sin cambios, lo que reduce el coste de entrenamiento y conserva la calidad de las representaciones visuales del modelo base.

El entrenamiento se realizo durante 2 epocas, con tamano de lote 256, optimizador AdamW, tasa de aprendizaje 2e-5, weight decay 0,01 y precision bf16. Las entradas visuales se redimensionan a 224 x 224 y las cadenas de texto se truncan o rellenan a un maximo de 64 tokens, una restriccion que conviene respetar en inferencia. El autor senala que los mismos hiperparametros se usaron para todos los modelos comparados y que no se ajusto ningun parametro sobre el split de test. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Representacion conjunta de imagenes y texto en urdu: produce embeddings normalizados de cada modalidad en un espacio comun comparable por producto escalar.
- Recuperacion text-to-image: dado un texto en urdu, ordena imagenes candidatas por relevancia.
- Recuperacion image-to-text: dada una imagen, selecciona las descripciones en urdu mas apropiadas entre un conjunto de candidatas.
- Clasificacion zero-shot de imagenes: la tarea declarada en la pipeline del Hub (`zero-shot-image-classification`), usando etiquetas textuales en urdu.
- Busqueda semantica y filtrado por similitud: soporta tanto busqueda textual sobre catalogos de imagenes como busqueda inversa.
- Entrada multimodal de imagen unica con resolucion de 224 x 224 y texto de hasta 64 tokens.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, soporte de agentes, vision densa (deteccion o segmentacion) ni modos de pensamiento; es exclusivamente un encoder contrastivo.

## Casos de uso

- Busqueda de imagenes en urdu en un catalogo fotografico: se indexan los embeddings de imagen y se consulta con texto en urdu; con Recall@5 del 73,3 % sobre COCO-Urdu el primer resultado es util en la mayoria de consultas cortas, por lo que sirve para un buscador con recuperacion de decenas de candidatas y reordenacion posterior.
- Etiquetado automatico de bancos de imagenes: para cada imagen se comparan embeddings contra un repertorio de descripciones en urdu y se proponen las mas proximas, lo que acelera el etiquetado manual de conjuntos con contenido en urdu.
- Alineacion de captions en conjuntos de datos: dada una imagen y varias descripciones candidatas, el modelo puntua cual corresponde, como hace en COCO-Urdu; util para verificar o limpia traducciones automaticas de descripciones.
- Clasificacion zero-shot con etiquetas en urdu: se construyen descripciones textuales de cada clase (por ejemplo, "un gato tumbado en un sofa") y se asigna a cada imagen la etiqueta con mayor similitud, sin necesidad de anadir una cabeza de clasificacion.
- Moderacion y filtrado de contenido por similitud: comparar imagenes contra textos prohibidos en urdu para priorizar revisiones humanas, usando un umbral de similitud y siempre con revision posterior.
- Investigacion en vision-lenguaje para idiomas de bajos recursos: el modelo y su receta reproducible sirven como linea base y como plantilla para repetir el ajuste de una sola torre en otros idiomas y medir la ganancia de Recall@K.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de COCO-Urdu (5.000 imagenes y 24.970 descripciones), con Recall@K en porcentaje. La fila "This model" corresponde a la semilla 0 y los demas entrenamientos son la media de 3 semillas.

| Modelo | Text->image R@1 | R@5 | R@10 | Image->text R@1 | R@5 | R@10 |
|---|---:|---:|---:|---:|---:|---:|
| Modelo original (`siglip2-base-patch16-224`) | 2,4 | 7,2 | 11,1 | 7,2 | 17,8 | 24,3 |
| Ajustado con descripciones en ingles (media de 3 semillas) | 4,2 | 11,0 | 15,5 | 10,3 | 22,7 | 30,4 |
| Ajustado con COCO-Urdu (media de 3 semillas) | 45,8 | 73,3 | 82,6 | 65,0 | 87,2 | 93,0 |
| Este modelo (semilla 0) | 45,5 | 73,3 | 82,7 | 65,2 | 86,9 | 93,1 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas con MetaCLIP 2 Huge, aunque el autor afirma que el modelo queda cerca de ese modelo en calidad con aproximadamente una quinta parte de sus parametros.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,5 GB, por lo que en bf16 o fp16 se necesitan aproximadamente 1,5 a 3 GB de VRAM teniendo en cuenta pesos, procesador y activaciones de un lote pequeno; en fp32 sube al entorno de 3 a 6 GB. Los valores son estimaciones a partir del numero de parametros y no cifras medidas por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequenos en bf16; encajan tanto tarjetas de centro de datos (A100, H100, L4, T4) como consumer (RTX 3060, 4070, 4090). En CPU la inferencia es viable aunque mas lenta.
- Cabe en GPU de consumo: si, en bf16 con holgura desde una GPU de 4 GB y con lotes de cientos de imagenes en tarjetas de 8 a 24 GB.
- Opciones de despliegue: `transformers` (probado con la version 4.57.6), un servidor de embeddings propio con la API `AutoModel`/`AutoProcessor`, y batching para indexacion. No hay versiones oficiales en llama.cpp, Ollama ni cuantizaciones GGUF publicadas; vLLM no aporta ventajas claras para una tarea de similitud contrastiva, que se resuelve mejor con inferencia directa y base vectorial.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones.
- Notas de ejecucion: usar `padding="max_length"` con `max_length=64` y `truncation=True` en el texto, como en el codigo de ejemplo; al cargar puede aparecer un aviso sobre un "incorrect regex pattern" que debe ignorarse, y no hay que activar `fix_mistral_regex=True` porque falla con el tokenizer original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Recuperacion en urdu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`siglip2-base-patch16-224-coco-urdu`) | 375M | 64 tokens | Text->image R@1 45,5 / Image->text R@1 65,2 (COCO-Urdu test) | Apache 2.0 | Hugging Face, `transformers` |
| `google/siglip2-base-patch16-224` | 375M | 64 tokens | Text->image R@1 2,4 / Image->text R@1 7,2 (misma evaluacion) | Apache 2.0 | Hugging Face, `transformers` |
| Ajuste con COCO-Urdu (media de 3 semillas) | 375M | 64 tokens | Text->image R@1 45,8 / Image->text R@1 65,0 | Apache 2.0 | citado por el autor, no publicado como repo |
| MetaCLIP 2 Huge | no disponible en la informacion | no disponible | no disponible numericamente; el autor indica calidad cercana con unas 5 veces mas parametros | no disponible en la informacion | no disponible en la informacion |

## Limitaciones y advertencias

- Las descripciones de COCO-Urdu son traducciones automaticas; tanto el entrenamiento como la evaluacion usan texto generado por la misma maquina de traduccion. El rendimiento con urdu escrito por personas no se ha medido y probablemente sea inferior.
- El modelo se ha entrenado con descripciones breves de fotos cotidianas; su comportamiento con documentos, texto largo, imagenes medicas, tecnicas o de otros dominios no se ha probado.
- Los demas idiomas no se han reevaluado: el ajuste exclusivo en urdu puede haber degradado el rendimiento en ingles y otras lenguas.
- Hereda los sesgos del modelo original y del conjunto COCO; no debe usarse para identificar personas ni para tomar decisiones sobre ellas.
- El maximo de 64 tokens en la entrada de texto recorta descripciones largas, lo que puede perjudicar consultas complejas.
- Las metricas del `model-index` estan marcadas como no verificadas (`verified: false`), y la comparacion con MetaCLIP 2 Huge es una afirmacion del autor sin numeros reproducibles en la informacion disponible.
- Aviso de carga conocido con `transformers`: un mensaje sobre "incorrect regex pattern" que se puede ignorar; no activar `fix_mistral_regex=True`.
- Licencia Apache 2.0 compatible con uso comercial, pero conviene revisar los terminos del modelo base y del conjunto de datos COCO/COCO-Urdu antes de desplegar en producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umairhassan02/siglip2-base-patch16-224-coco-urdu
- Dataset COCO-Urdu: https://huggingface.co/datasets/umairhassan02/coco-urdu
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Codigo del proyecto COCO-Urdu: https://github.com/umair-hassan2/COCO-Urdu
- Paper arXiv de SigLIP 2 (2502.14786): https://arxiv.org/abs/2502.14786
