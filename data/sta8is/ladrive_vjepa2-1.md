# Sta8is/LaDrive_vjepa2.1

## Resumen

LaDrive (V-JEPA 2.1-L) es un modelo world-action para conduccion autonoma end-to-end desarrollado por Efstathios Karypidis y colaboradores (repositorio Sta8is), presentado en el articulo arXiv:2612.25437. Su propuesta central es mantener congelado un modelo fundacional de vision (V-JEPA 2.1 ViT-L/16) y aprender sobre sus caracteristicas un espacio de prediccion compacto: un tokenizador comprime las features del VFM y un unico transformer world-action predice conjuntamente latentes futuros de la escena y acciones del ego mediante flow matching, planificando un horizonte de 4 segundos en un solo forward pass.

El modelo se entrena exclusivamente con demostraciones de conduccion (NAVSIM navtrain), usando una unica camara frontal, sin etiquetas de percepcion ni supervision de planning-score. Es relevante porque demuestra que un enfoque simplificado sobre un VFM congelado puede abordar la conduccion end-to-end, reduciendo la necesidad de anotaciones costosas y de arquitecturas complejas. El checkpoint publicado ocupa 2.8 GB e incluye los pesos del VFM congelado y las estadisticas de features.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2.1 ViT-L/16 congelado como encoder + tokenizador de features + transformer world-action con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de planificacion de 4 segundos en un forward pass) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun model card; el modelo procesa vision, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`model.ckpt`) y `.pth` para estadisticas de features |

## Arquitectura y entrenamiento

LaDrive combina un encoder de vision fundacional congelado (V-JEPA 2.1 ViT-L/16, con capas 5-11-17-23 segun el nombre del fichero de estadisticas) con un tokenizador que comprime las features del VFM y un transformer world-action que predice de forma conjunta los latentes futuros de la escena y las acciones del ego. La prediccion se realiza con flow matching sobre un horizonte de 4 segundos en un unico forward pass. El tokenizador se entrena end-to-end junto con el predictor, moldeado por supervision de forecasting de escena y de accion.

El entrenamiento utiliza unicamente demostraciones de conduccion del split navtrain de NAVSIM, con una sola camara frontal, sin etiquetas de percepcion ni supervision de planning-score. El checkpoint publicado incluye los pesos del VFM congelado y las estadisticas por canal (media/desviacion tipica) de las features, de modo que la evaluacion no requiere los pesos originales del VFM ni un fichero de estadisticas separado.

## Capacidades

- Prediccion de acciones de conduccion end-to-end (trayectoria del ego) a partir de una camara frontal.
- Prediccion conjunta de latentes futuros de la escena (world model) y acciones (world-action model).
- Planificacion de un horizonte de 4 segundos en un solo forward pass mediante flow matching.
- Aprendizaje a partir de demostraciones de conduccion sin etiquetas de percepcion ni planning-score.
- Evaluacion en NAVSIM con metricas PDMS y EPDMS.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto: es un modelo de vision y accion para robotics/conduccion.

## Casos de uso

- Investigacion en conduccion end-to-end: servir como baseline reproducible sobre NAVSIM para comparar enfoques de world-action models frente a pipelines con percepcion explicita, gracias a su evaluacion estandarizada con PDMS y EPDMS.
- Planificacion de trayectorias en simulacion: el modelo genera acciones del ego para un horizonte de 4 segundos en un forward pass, adecuado para bucles de simulacion cerrada en NAVSIM.
- Desarrollo de world models para robotics: la prediccion de latentes futuros de la escena permite estudiar forecasting visual como senal auxiliar en sistemas de conduccion.
- Fine-tuning sobre nuevos datasets de conduccion: el checkpoint incluye las estadisticas de features necesarias para iniciar un entrenamiento (`FEAT_STATS=<path> bash scripts/train_navsim.sh ladrive_vjepa`), lo que facilita adaptar el modelo a otros conjuntos de demostraciones.
- Prototipado de sistemas de camara unica: al requerir solo una camara frontal, es util para investigar configuraciones de bajo coste de sensores en vehiculos.
- Evaluacion comparativa de encoders de vision fundacionales: al mantener el VFM congelado, permite aislar el efecto del tokenizador y del predictor sobre el rendimiento final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona scripts de evaluacion en NAVSIM para PDMS y EPDMS (`eval_navtest.sh`), pero no incluye cifras numericas de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 2.8 GB, por lo que la inferencia en precision completa requeriria al menos esa cantidad mas el overhead de activaciones.
- GPU recomendadas: no disponible. Por el tamano del checkpoint (2.8 GB) es plausible que quepa en GPUs consumer de gama alta (por ejemplo, RTX 3090/4090 con 24 GB), aunque no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: el repositorio oficial en GitHub proporciona scripts de evaluacion con PyTorch (`eval_navtest.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de conduccion end-to-end o world-action models.

## Limitaciones y advertencias

- Entrenado unicamente en NAVSIM navtrain con una camara frontal; su generalizacion a otros entornos, sensores o paises no esta validada en la informacion disponible.
- No se han publicado cifras de benchmarks (PDMS/EPDMS) en la model card, por lo que no es posible verificar su rendimiento relativo.
- No dispone de etiquetas de percepcion ni supervision de planning-score: el modelo no produce salidas interpretables de percepcion (objetos, carriles, etc.).
- El modelo esta orientado a investigacion en conduccion y robotics; no hay evidencia de validacion en produccion ni certificaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el autor no ofrece garantias.
- El repositorio tiene muy pocas descargas (29) y ningun like, lo que sugiere una validacion comunitaria limitada.
- No soporta texto ni tareas de lenguaje; las etiquetas de idioma (`en`) de la model card no implican capacidades linguisticas.

## Enlaces

- Hugging Face: https://huggingface.co/Sta8is/LaDrive_vjepa2.1
- Paper: https://arxiv.org/abs/2612.25437
- GitHub: https://github.com/Sta8is/LaDrive
- Documentacion de checkpoints: https://github.com/Sta8is/LaDrive/blob/main/docs/checkpoints.md
