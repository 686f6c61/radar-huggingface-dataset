# yale-cultural-heritage/manuscript-page-cleaner-qwen-image-lora

## Resumen
Manuscript Page Cleaner es un adaptador LoRA para el modelo generativo de imagen Qwen-Image 2.1, desarrollado por Yale Cultural Heritage. Su funcion es convertir un recorte (tile) de 1024 px de una pagina de manuscrito historico en una imagen limpia en blanco y negro donde la tinta principal aparece en negro solido y todo lo demas en blanco, eliminando pergamino, manchas, sangrado de tinta, lineas de pautado, agujeros y bordes de pagina.

El adaptador se publica como pesos LoRA en formato ai-toolkit para la libreria diffusers, con rango 32 y un pipeline image-to-image. Es relevante porque aborda una tarea concreta de patrimonio cultural (binarizacion de documentos y eliminacion de bleed-through) sobre un modelo base de generacion de imagen de gran tamano, aunque sus propios autores recomiendan para la mayoria de usos sus modelos de segmentacion, mucho mas rapidos (unos 2 segundos por pagina frente a unos 2 minutos en una H100).

El repositorio ocupa 0,2 GB y lleva 13 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre el modelo de difusion Qwen-Image 2.1 (arquitectura `qwen_image_2` en ai-toolkit) |
| Parametros totales | no disponible (adaptador LoRA; no se indica el numero de parametros del adaptador ni del base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; trabaja por tiles de 1024x1024 px) |
| Tipos de cuantizacion | no disponible; el entrenamiento se hizo en bf16 sin cuantizacion |
| Idiomas soportados | no disponible (el prompt de instruccion esta en ingles) |
| Licencia | `other` / `qwen-research` (derivada de la licencia de investigacion de Qwen-Image 2.1) |
| Formato de pesos | formato LoRA de ai-toolkit (compatible con diffusers); no probado con otros loaders |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32 entrenado sobre Qwen-Image 2.1 (pesos base `Comfy-Org/Qwen-Image-2.1`) mediante `ostris/ai-toolkit` con arquitectura `qwen_image_2`. El entrenamiento uso 4.000 pasos, batch 1, learning rate 1e-4, precision bf16 y sin cuantizacion; la configuracion esta en `train_config.yaml` con rutas locales reemplazadas.

El conjunto de entrenamiento consta de 2.000 pares de tiles de 1024x1024: 1.200 procedentes de 215 paginas reales de manuscritos cuyos objetivos se generaron con un modelo de generacion de imagen y se mapearon de vuelta sobre el original, y 800 tiles sinteticos con dano simulado. Las paginas fuente provienen de e-codices (CC BY-NC 4.0) y de la Wellcome Collection. En inferencia, las paginas completas se procesan como tiles solapados de 1024 px que se mezclan, se umbralizan y se mapean de vuelta al escaneo original para que los trazos finales procedan del original a resolucion completa; ese pipeline esta en `clean_page.py` del repositorio de segmentacion.

## Capacidades
- Edicion image-to-image de un tile de 1024x1024 px de pagina de manuscrito a imagen binaria limpia.
- Eliminacion de fondo: pergamino, manchas, sangrado y transparencia de la cara opuesta (bleed-through y show-through), lineas de pautado, agujeros y bordes de pagina.
- Conservacion de la tinta principal como negro solido sobre blanco puro, con instruccion explicita de no mover, anadir ni eliminar trazos.
- Eliminacion mas limpia de bordes e iniciales decoradas que los modelos de segmentacion en paginas decoradas (unica ventaja observada por los autores).
- No es un modelo de texto ni multimodal conversacional: no hay tool calling, agentes, razonamiento ni capacidades multilingues documentadas.

## Casos de uso
- Digitalizacion de fondos manuscritos: procesar escaneos de e-codices o archivos similares tile a tile para obtener imagenes binarias limpias antes de OCR o transcripcion, aprovechando que el mapeo de vuelta conserva los trazos del original a resolucion completa.
- Limpieza de paginas decoradas: cuando la pagina tiene iniciales ornamentadas o bordes decorativos, el LoRA los elimina con mas limpieza que los modelos de segmentacion, segun la evaluacion de los autores.
- Eliminacion de bleed-through en manuscritos escritos por ambas caras: el prompt elimina explicitamente el sangrado y la transparencia de la cara opuesta, util en documentos donde el papel es fino.
- Preparacion de datasets para entrenamiento de OCR historico: generar mascaras o imagenes binarias de referencia a partir de paginas reales para entrenar o evaluar modelos de reconocimiento de escritura.
- Investigacion en patrimonio cultural: experimentos academicos sobre binarizacion generativa de documentos frente a enfoques de segmentacion clasicos.
- Procesado por lotes de baja prioridad: dado su coste (unos 2 minutos por pagina en H100), es adecuado para tareas offline donde la calidad en paginas dificiles importa mas que la latencia, no para pipelines en tiempo real.

## Benchmarks y rendimiento
La evaluacion mide F1 de pixeles de tinta frente a la salida del modelo de generacion de imagen usado para crear los objetivos, sobre 43 paginas no vistas, tras el paso compartido de mapeo de vuelta. El propio autor advierte que la referencia es una salida de modelo, por lo que estas cifras miden acuerdo con ella, no exactitud absoluta.

| Modelo | Dev (14 paginas) | Test (24 paginas) | Hard set (5 paginas) | Tiempo por pagina (H100) |
|---|---|---|---|---|
| Este LoRA | 0,947 | 0,956 | 0,873 | unos 2 min |
| Modelo de segmentacion UPerNet | 0,948 | 0,956 | 0,861 | unos 2 s |

## Requisitos de hardware
- El adaptador LoRA ocupa 0,2 GB en el repositorio, pero la inferencia exige cargar el modelo base Qwen-Image 2.1 completo; no se indica VRAM exacta en la informacion disponible.
- GPU de referencia en la evaluacion: NVIDIA H100, con 18,6 segundos por tile y unas 6 tiles por pagina (aproximadamente 2 minutos por pagina).
- No hay datos publicados sobre ejecucion en GPU de consumo (RTX 4090 u otras); el autor indica que sin H100 el tiempo es "mucho mayor".
- Opciones de despliegue: libreria diffusers; los pesos estan en formato LoRA de ai-toolkit y no se han probado con otros loaders.
- Throughput estimado: unas 6 tiles por pagina a 18,6 s por tile en H100, es decir, del orden de 2 minutos por pagina.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (F1 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este LoRA (Qwen-Image 2.1) | LoRA sobre modelo de difusion | no disponible | tiles de 1024 px | 0,956 | qwen-research | Hugging Face, diffusers |
| UPerNet segmentation model (yale-cultural-heritage/manuscript-page-cleaner) | Modelo de segmentacion | no disponible | tiles de 1024 px | 0,956 | no disponible | Hugging Face, mismo autor |
| Otros modelos de binarizacion de documentos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo de segmentacion del mismo autor alcanza la misma puntuacion en test, es ligeramente mejor en dev (0,948 frente a 0,947) y peor en el conjunto dificil (0,861 frente a 0,873), pero es unas 60 veces mas rapido por pagina. Los autores recomiendan usarlo por defecto.

## Limitaciones y advertencias
- Lentitud: 18,6 s por tile en H100 y tipicamente 6 tiles por pagina; sin H100 el tiempo crece mucho.
- Al ser un modelo generativo, puede redibujar trazos; el paso de mapeo de vuelta limita el problema tomando las formas del original, pero no puede recuperar texto que el modelo haya eliminado.
- En escaneos en escala de grises de bajo contraste conserva mas lineas de pautado que los modelos de segmentacion.
- Las cifras de evaluacion miden acuerdo con la salida de otro modelo generativo, no exactitud absoluta.
- Licencia de investigacion (`qwen-research`) heredada del modelo base: hay que revisar los terminos de Qwen-Image 2.1 antes de cualquier uso comercial.
- Las imagenes de entrenamiento de e-codices son CC BY-NC 4.0, lo que anade restricciones de uso no comercial sobre esos datos.
- No se ha probado con loaders distintos de ai-toolkit; el prompt debe usarse exactamente como se indica en la model card.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera de paginas de manuscritos.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/yale-cultural-heritage/manuscript-page-cleaner-qwen-image-lora
- Modelo base Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Pesos base usados en entrenamiento: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Repositorio de segmentacion del mismo autor: https://huggingface.co/yale-cultural-heritage/manuscript-page-cleaner
- ai-toolkit: https://github.com/ostris/ai-toolkit
- e-codices: https://www.e-codices.ch
- Wellcome Collection: https://wellcomecollection.org
