# theluka2/xplainverse-pass1-siglip2-dinov2

## Resumen

XPlainVerse Pass-1 (SigLIP2 + DINOv2) es un clasificador binario de imagenes (`real` / `fake`) desarrollado por el autor de Hugging Face `theluka2` en el marco del reto ACM MM 2026 XPlainVerse sobre deteccion explicable de deepfakes. El modelo es una de las dos torres del detector presentado por la Universidad de Ljubljana (FRI) y se publica como checkpoint de investigacion para reproducir la submission del equipo.

Tecnicamente es un ensemble de dos codificadores visuales de gran tamano: SigLIP2-SO400M (google/siglip2-so400m-patch14-384) y DINOv2-Large (facebook/dinov2-large), ambos adaptados con LoRA (r=32, alpha=64), cuyas embeddings se concatenan y se pasan por una cabeza lineal que produce una probabilidad escalar `p_fake` por imagen. La resolucion de entrada es de 392 px y el artefacto publicado es un unico fichero `ckpt.pt` de aproximadamente 2 GB que incluye el `model_state_dict` y la configuracion.

Su relevancia es doble: por un lado, ofrece un punto de partida reproducible para tareas de deteccion de imagenes sinteticas con licencia Apache-2.0 sobre el checkpoint; por otro, documenta un pipeline de entrenamiento en dos etapas sobre casi 3 millones de imagenes procedentes de cuatro datasets publicos (XPlainVerse, OpenFake, DFBench y SID-Set), con un macro-F1 de aproximadamente 0,970 sobre un holdout estratificado de 1.000 filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos torres: SigLIP2-SO400M + DINOv2-Large con LoRA (r=32, alpha=64), concatenacion de embeddings y cabeza lineal |
| Parametros totales | no disponible (el repo ocupa 2,1 GB; el checkpoint `ckpt.pt` ronda los 2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagen, entrada de 392 px) |
| Tipos de cuantizacion | no disponible (solo se publica `ckpt.pt` en precision de entrenamiento) |
| Idiomas soportados | no disponible (la tarea es visual, no linguistica) |
| Licencia | Apache-2.0 para el checkpoint; los pesos base de SigLIP2 y DINOv2 siguen sus licencias respectivas |
| Formato de pesos | `ckpt.pt` (PyTorch, incluye `model_state_dict` y configuracion) |

## Arquitectura y entrenamiento

El modelo sigue un diseno de ensemble de doble flujo al estilo Bombek: dos codificadores visuales preentrenados, SigLIP2-SO400M y DINOv2-Large, se adaptan con LoRA (r=32, alpha=64) y se combinan concatenando sus embeddings para alimentar una cabeza lineal de clasificacion binaria. La funcion de perdida es focal loss con gamma=2 y alpha=0,25, y el pipeline de augmentation es agnostico a la calidad de imagen, pensado para que el detector no dependa de artefactos de compresion o resolucion.

El entrenamiento se realizo en dos etapas. La primera uso el split train mas val de XPlainVerse excluyendo las 1.000 filas de holdout, en total 559.000 imagenes (`manifest_trainval_pooled.parquet`). La segunda etapa, que corresponde a este checkpoint, partio del mejor checkpoint de la etapa 1 y entreno durante 4 epocas sobre `manifest_all_v3.parquet`, un pool de 2.965.261 imagenes: 559.000 de XPlainVerse, 1.729.876 de OpenFake (JPEG, grupos 0-23), 436.385 de DFBench (split train) y 240.000 de SID-Set (train mas val). La seleccion de modelo se hizo por macro-F1 sobre el holdout. En la submission final, los logits de este modelo se fusionan con los de `theluka2/xplainverse-pass1-dinov3-mac` mediante la regla 0,4 x ensemble + 0,6 x DINOv3, con umbral de decision 0,360 y TTA de flip horizontal en test.

## Capacidades

- Clasificacion binaria de imagenes en `real` / `fake` con salida escalar `p_fake` por imagen.
- Test-time augmentation integrada en el pipeline de evaluacion: media de la prediccion sobre la imagen original y su flip horizontal.
- Deteccion de imagenes generadas o manipuladas por modelos generativos, orientada a escenarios de deepfake visual.
- Robustez declarada frente a variaciones de calidad de imagen gracias al esquema de augmentation agnostico a la calidad.
- Capacidad de ensemble: los logits pueden fusionarse con otros detectores (en la submission, con la variante DINOv3-MAC) mediante ponderacion y umbral calibrado.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un clasificador de vision puro.
- Capacidades multilingues: no aplica.

## Casos de uso

- Moderacion de contenido en plataformas: integrado como filtro previo a revision humana, el modelo asigna un `p_fake` a cada imagen subida y permite priorizar la cola de revision con el umbral de 0,360 documentado por el autor.
- Verificacion periodistica de imagenes virales: dado un fichero de imagen, el clasificador devuelve una probabilidad calibrada que el periodista puede usar como senal complementaria antes de publicar una verificacion.
- Deteccion de imagenes sinteticas en pipelines de datasets: al construir corpus de entrenamiento o evaluacion, el modelo sirve para etiquetar y filtrar imagenes generadas de forma automatica antes de la curacion manual.
- Analisis forense de evidencia digital: en un flujo pericial, el modelo aporta una puntuacion reproducible y documentada (con TTA y umbral fijados) que puede citarse junto al informe humano.
- Investigacion en deteccion explicable de deepfakes: el checkpoint es una de las dos torres del detector del reto XPlainVerse y permite reproducir la submission, comparar variantes y servir de baseline para nuevos metodos.
- Construccion de ensembles especializados: al exponer logits fusionables, el modelo se puede combinar con otros detectores (por ejemplo, la variante DINOv3-MAC) para mejorar la robustez frente a generadores concretos.
- Filtrado en pipelines de adquisicion de datos: en procesos de scraping o ingesta masiva, el clasificador descarta imagenes sinteticas no deseadas antes de que lleguen a etapas costosas de anotacion.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Macro-F1 en holdout | ~0,970 | 1.000 filas estratificadas, mejor epoca |
| Umbral de decision en submission | 0,360 | Con TTA de flip horizontal y fusion 0,4/0,6 con DINOv3-MAC |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en benchmarks estandar (MMLU, HumanEval, GSM8K u otros), ya que la tarea es de clasificacion de imagen y el autor solo reporta el macro-F1 interno sobre su propio holdout.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa aproximadamente 2 GB en disco, por lo que la inferencia en precision de entrenamiento requiere del orden de 4-6 GB de VRAM contando activaciones a 392 px; no se ha publicado una medicion oficial.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia poder ejecutar el modelo; para lotes grandes se recomiendan A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: el modelo se distribuye como `ckpt.pt` de PyTorch y requiere el codigo del proyecto (`load_ensemble_ckpt.py` del repositorio GitHub) para cargarse; no se publican pesos en GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XPlainVerse Pass-1 SigLIP2 + DINOv2 | no disponible (~2 GB en disco) | Imagen 392 px | Macro-F1 ~0,970 en holdout propio | Apache-2.0 (checkpoint) | Hugging Face, requiere codigo del proyecto |
| theluka2/xplainverse-pass1-dinov3-mac | no disponible | Imagen (no especificada) | Fusionado con este modelo en la submission | no disponible | Hugging Face |
| Detectores genericos de deepfake (p. ej. CLIP-based) | Variable | Imagen | Depende del dataset | Variable | Variable |

No se dispone de datos publicados que permitan una comparacion cuantitativa homogenea con alternativas de la misma categoria; la unica comparacion documentada es la fusion interna con la variante DINOv3-MAC del mismo autor.

## Limitaciones y advertencias

- El modelo es un clasificador binario `real` / `fake`; no proporciona explicaciones ni mapas de saliencia, a pesar del contexto del reto XPlainVerse.
- El umbral de decision 0,360 esta calibrado para la fusion con DINOv3-MAC y el TTA de flip; usarlo de forma aislada puede producir una tasa de falsos positivos distinta a la reportada.
- El macro-F1 de ~0,970 se midio sobre 1.000 filas de holdout del propio autor; no hay validacion externa independiente.
- Riesgo de alucinacion no aplica en sentido estricto, pero si de falsos positivos y falsos negativos en imagenes fuera de la distribucion de entrenamiento (nuevos generadores, dominios visuales no vistos).
- La licencia Apache-2.0 cubre el checkpoint, pero los pesos base de SigLIP2 y DINOv2 mantienen sus licencias originales, que deben revisarse antes de uso comercial.
- El uso requiere el codigo del repositorio GitHub del autor (`load_ensemble_ckpt.py`); no es un modelo cargable directamente con `transformers` sin adaptacion.
- No se publican pesos cuantizados ni formatos alternativos, lo que limita el despliegue en entornos sin PyTorch.
- El modelo se publico el 29 de noviembre de 2026 y no tiene descargas ni likes, por lo que no existe validacion de la comunidad.
- No hay informacion sobre sesgos demograficos, etnicos o de genero en el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/theluka2/xplainverse-pass1-siglip2-dinov2
- Modelo complementario (DINOv3-MAC): https://huggingface.co/theluka2/xplainverse-pass1-dinov3-mac
- Repositorio de codigo: https://github.com/TheLukaDragar/XPlainVerse-ACMChallenge
- Paper (MRAC '26): https://doi.org/10.1145/3840474.3840547
- Sitio del reto XPlainVerse: https://explainable-deepfake-detection.github.io/
- Dataset XPlainVerse: https://huggingface.co/datasets/Abhijeet8901/XPlainVerse
- Dataset OpenFake: https://huggingface.co/datasets/ComplexDataLab/OpenFake
- Dataset DFBench: https://huggingface.co/datasets/IntMeGroup/DFBench
- Dataset SID-Set: https://huggingface.co/datasets/saberzl/SID_Set
- Modelo base SigLIP2: https://huggingface.co/google/siglip2-so400m-patch14-384
- Modelo base DINOv2: https://huggingface.co/facebook/dinov2-large
