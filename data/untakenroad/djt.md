# untakenRoad/DJT

## Resumen

DJT (Denoise-decode Joint Transformer) es un modelo de generacion de imagenes desarrollado por el usuario untakenRoad, presentado en el articulo "Unifying Latent Denoiser with Decoder Makes Robust Image Generation" (arXiv:2612.36551). Su propuesta principal es unificar en una sola columna vertebral Transformer el proceso de denoising latente y la reconstruccion de imagenes, en lugar de emplear un decodificador separado como en los difusores latentes clasicos. El modelo se publica con dos variantes, DJT-S (12 bloques compartidos) y DJT-XL (28 bloques compartidos, 870M de parametros), ambas con un codificador DINOv2-B congelado.

La relevancia actual del modelo reside en su enfoque de entrenamiento conjunto: un router de Bernoulli asigna cada ejemplo a la tarea de denoising o de reconstruccion durante el entrenamiento, y en inferencia el modelo alterna entre ambos modos para generar la imagen final. En ImageNet a 256x256, DJT-XL reporta un gFID de 1,29 sin guiado y 0,97 con guiado sobre 50.000 muestras balanceadas por clase. El repositorio ocupa 5,2 GB e incluye checkpoints en formato PyTorch (`.pt`), con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compartido con cabezales especificos de denoising y decodificacion (dos bloques cada uno) y codificador DINOv2-B congelado |
| Parametros totales | 870M (DJT-XL); DJT-S no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de generacion de imagenes) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

DJT emplea una columna vertebral Transformer compartida entre dos tareas: denoising latente y reconstruccion de imagen. Cada tarea dispone de un cabezal ligero de dos bloques. El codificador de entrada es un DINOv2-B congelado con registros, lo que aporta representaciones visuales preentrenadas sin actualizar sus pesos. Las variantes se diferencian en el numero de bloques compartidos: 12 en DJT-S y 28 en DJT-XL.

Durante el entrenamiento, un router de Bernoulli asigna cada ejemplo a denoising o a reconstruccion, de modo que la misma columna vertebral aprende ambas tareas de forma conjunta. En generacion, el modelo itera primero en modo denoising sobre un latente y despues conmuta a modo reconstruccion para decodificar el latente final en imagen. El articulo reporta resultados sobre 50.000 muestras balanceadas por clase a 256x256 en ImageNet. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; tampoco se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion incondicional de imagenes (etiqueta de pipeline `unconditional-image-generation`).
- Generacion condicional por clase: el repositorio menciona ejemplos de muestreo para generacion condicional por clase.
- Reconstruccion de imagenes: los checkpoints sirven tanto para generacion como para reconstruccion.
- Denoising iterativo de latentes con conmutacion a modo reconstruccion para la decodificacion final.
- Autoguidado (autoguidance): el checkpoint DJT-S de la epoca 14 se usa como modelo guia para DJT-XL.
- No se documentan capacidades de texto, codigo, vision por comprension, tool calling, agentes, multilingue, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes sinteticas para investigacion en vision: DJT permite producir imagenes a 256x256 con FID competitivo (1,29 sin guiado, 0,97 con guiado en ImageNet) para aumentar datasets de entrenamiento o estudiar el comportamiento de modelos generativos.
- Generacion condicional por clase: util para crear muestras balanceadas de clases concretas de ImageNet, por ejemplo para analisis de sesgos o evaluacion de clasificadores en clases poco representadas.
- Reconstruccion de imagenes: los checkpoints incluyen modo reconstruccion, lo que permite experimentar con tareas de compresion o denoising de imagenes latentes dentro de flujos de investigacion.
- Estudio de arquitecturas unificadas denoiser-decoder: el modelo sirve como referencia reproducible (con codigo en GitHub) para comparar frente a difusores latentes con decodificador separado.
- Experimentos de autoguidado: el checkpoint DJT-S de la epoca 14 esta pensado como guia para DJT-XL, lo que facilita reproducir la generacion guiada reportada en el articulo.
- Prototipado academico de generacion en ImageNet: con 870M de parametros y pesos publicados en el repositorio, es adecuado para laboratorios que quieran validar metodologias de entrenamiento conjunto sin partir de cero.
- Base para derivados condicionales: al disponer de licencia MIT y codigo abierto, investigadores pueden adaptar la columna vertebral compartida a otras tareas de generacion o reconstruccion.

## Benchmarks y rendimiento

Resultados reportados en el articulo sobre 50.000 muestras balanceadas por clase a 256x256 en ImageNet:

| Modelo | Epocas | Parametros | gFID sin guiado | gFID con guiado |
|---|---:|---:|---:|---:|
| DJT-XL | 800 | 870M | 1,29 | 0,97 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de comparativas con otros modelos generativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el repositorio ocupa 5,2 GB e incluye tres checkpoints (DJT-S ep-100, DJT-XL ep-800 y DJT-S ep-14); el tamano de cada checkpoint individual no se detalla.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; el dato de 870M de parametros en DJT-XL sugiere que podria caber en GPUs de consumo con memoria suficiente, pero no se confirma en la informacion disponible.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. El uso se realiza mediante los scripts del repositorio de GitHub (instalacion, preparacion de datos, entrenamiento, evaluacion y muestreo) y la descarga de checkpoints con la CLI de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DJT-XL | 870M | No disponible | gFID 1,29 (sin guiado) / 0,97 (con guiado) en ImageNet 256x256 | MIT | Checkpoints en Hugging Face y codigo en GitHub |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido textual, pero al ser un generador de imagenes puede producir contenidos visuales no fieles o artefactos propios de modelos generativos; no se ofrecen datos especificos.
- Limites de resolucion: los resultados publicados son a 256x256; no se indica soporte para resoluciones mayores.
- Idiomas: no disponible; al ser un modelo de generacion de imagenes no procesa texto.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el codigo de terceros (por ejemplo, DINOv2-B) puede tener sus propias condiciones que conviene revisar.
- Uso en produccion: no hay informacion sobre latencia, estabilidad ni soporte de frameworks de despliegue estandar, por lo que no se recomienda su integracion directa en produccion sin validacion propia.
- El repo registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion muy reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/untakenRoad/DJT
- Articulo (arXiv:2612.36551): https://huggingface.co/papers/2612.36551
- Pagina del proyecto: https://djt-gen.github.io/
- Codigo en GitHub: https://github.com/untakenRoad/DJT
