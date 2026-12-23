# Sta8is/LaDrive_plus

## Resumen

LaDrive+ es un modelo world-action para conduccion autonoma end-to-end desarrollado por Efstathios Karypidis y colaboradores (ValEO, Inria, Universidad de Creta y Universidad de Paris-Saclay, segun la autoria del paper). La propuesta mantiene congelado un modelo de vision de proposito general (V-JEPA 2.1 ViT-L/16) y aprende encima un espacio de prediccion compacto: un tokenizer comprime las caracteristicas del VFM y un unico transformer world-action predice conjuntamente latentes futuros de escena y acciones del ego mediante flow matching, planificando un horizonte de 4 segundos en un solo forward pass.

La relevancia del modelo reside en su simplicidad: usa una sola camara frontal y aprende unicamente de demostraciones de conduccion, sin etiquetas de percepcion ni supervision de planning scores. Esta version concreta, LaDrive+, es la variante de bucle cerrado (closed-loop) entrenada sobre NAVSIM navtrain mas un 25 por ciento de PhysicalAI-AV durante 60k pasos, y es la empleada para los resultados en simuladores HUGSIM, Odyssey y AlpaSim. El repositorio de Hugging Face ocupa 2.8 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action transformer sobre V-JEPA 2.1 ViT-L/16 congelado, con tokenizer de compresion de caracteristicas y prediccion conjunta de latentes futuros y acciones ego mediante flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de planificacion de 4 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`model.ckpt`) mas `config.json` y estadisticas de caracteristicas del VFM (`vjepa21_vitl_l5-11-17-23_navtrain.pth`) |

## Arquitectura y entrenamiento

LaDrive+ sigue un diseno de world-action model en dos etapas acopladas. Por un lado, un tokenizer aprende a comprimir las caracteristicas del VFM congelado (V-JEPA 2.1 ViT-L/16) y esta moldeado por supervision de prediccion de escena y de accion. Por otro, un unico transformer world-action predice de forma conjunta los latentes futuros de la escena y las acciones del ego, usando flow matching para generar la trayectoria completa de 4 segundos en un solo forward pass. El tokenizer y el predictor se entrenan de extremo a extremo, mientras el backbone de vision permanece congelado.

El entrenamiento se apoya exclusivamente en demostraciones de conduccion, sin etiquetas de percepcion ni supervision de planning scores, y utiliza una unica camara frontal como entrada. La variante LaDrive+ se entrena sobre NAVSIM navtrain junto con un 25 por ciento de PhysicalAI-AV durante 60k pasos, con la configuracion de agente `ladrive_vjepa`. El checkpoint incluye tanto los pesos del modelo como el VFM congelado y las estadisticas por canal (media y desviacion tipica) de las caracteristicas, de modo que la evaluacion no requiere descargar por separado los pesos originales del VFM.

## Capacidades

- Prediccion conjunta de latentes futuros de escena y acciones del ego para conduccion end-to-end.
- Planificacion de trayectoria en un horizonte de 4 segundos en un solo forward pass mediante flow matching.
- Aprendizaje desde demostraciones de conduccion sin etiquetas de percepcion ni supervision de planning scores.
- Inferencia con una unica camara frontal como entrada visual.
- Evaluacion en bucle cerrado en simuladores de conduccion (HUGSIM, Odyssey y AlpaSim).
- Extraccion de caracteristicas visuales de proposito general mediante el VFM congelado V-JEPA 2.1 ViT-L/16.
- Soporte de entrenamiento continuado: el repositorio incluye las estadisticas de caracteristicas necesarias para iniciar un nuevo entrenamiento con `scripts/train_navsim.sh`.
- No se documentan capacidades de generacion de texto, tool calling, agentes conversacionales, vision general ni audio.

## Casos de uso

- Investigacion en conduccion end-to-end: el modelo sirve como linea base reproducible para estudiar world-action models con VFM congelado, evaluando PDMS y EPDMS sobre NAVSIM navtest mediante los scripts proporcionados.
- Planificacion de trayectorias en simuladores closed-loop: LaDrive+ es el checkpoint empleado para los resultados en HUGSIM, Odyssey y AlpaSim, por lo que es adecuado para validar politicas de conduccion en entornos simulados antes de pasar a pruebas reales.
- Prototipado de sistemas de conduccion con una sola camara: al requerir unicamente una camara frontal y no necesitar etiquetas de percepcion, reduce el coste de sensores y de anotacion en fases tempranas de desarrollo.
- Aprendizaje por imitacion a partir de flotas de demostraciones: el entrenamiento solo con demostraciones permite reutilizar datos de conduccion existentes sin pipeline de etiquetado de percepcion ni de planning scores.
- Extraccion de representaciones visuales para tareas de conduccion: el VFM V-JEPA 2.1 ViT-L/16 congelado puede aprovecharse como extractor de caracteristicas en tareas auxiliares de percepcion dentro del mismo dominio.
- Evaluacion comparativa de arquitecturas world-action: el diseno de tokenizer mas transformer con flow matching sirve como referencia para comparar frente a enfoques con supervision de percepcion o backbones no congelados.
- Experimentacion academica y reproduccion de resultados: el codigo oficial en GitHub y el checkpoint publicado permiten reproducir PDMS y EPDMS y extender el entrenamiento con nuevas estadisticas de caracteristicas.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona evaluaciones de PDMS y EPDMS sobre NAVSIM navtest y resultados en bucle cerrado en HUGSIM, Odyssey y AlpaSim, pero no incluye las cifras asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2.8 GB, lo que da una cota inferior del peso en disco del checkpoint (VFM ViT-L/16 congelado incluido).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si el checkpoint cabe en tarjetas como RTX 4090.
- Opciones de despliegue: evaluacion mediante los scripts oficiales `scripts/eval_navtest.sh` (PDMS y EPDMS) y entrenamiento mediante `scripts/train_navsim.sh` con la configuracion `ladrive_vjepa`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de parametros, contexto, rendimiento o licencia de modelos comparables de conduccion end-to-end con world-action models, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaDrive+ (V-JEPA 2.1-L) | no disponible | no disponible (horizonte de 4 s) | PDMS/EPDMS sin cifras publicadas en la ficha | Apache 2.0 | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos de conduccion de NAVSIM y PhysicalAI-AV, el comportamiento puede estar sesgado hacia las condiciones de esos conjuntos.
- Riesgo de alucinacion: en un modelo de planificacion de trayectorias, el riesgo se traduce en predicciones de escena o acciones plausibles pero incorrectas; no se cuantifica en la ficha.
- Limitaciones de contexto e idioma: la model card solo declara ingles; no se especifica la longitud de contexto ni el comportamiento fuera de las condiciones de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; no se indican restricciones adicionales.
- Caveats para produccion: el modelo esta orientado a investigacion en conduccion end-to-end y se evalua en simuladores (HUGSIM, Odyssey, AlpaSim); no se documentan pruebas en vehiculo real, requisitos de seguridad funcional ni latencias de despliegue embarcado.
- El checkpoint incluye el VFM congelado y las estadisticas de caracteristicas, por lo que el tamano en disco (2.8 GB) es mayor que el de los pesos entrenables del predictor.
- No se proporcionan datos de cuantizacion ni de optimizacion para inferencia en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Sta8is/LaDrive_plus
- Paper (arXiv): https://arxiv.org/abs/2612.25437
- Codigo oficial en GitHub: https://github.com/Sta8is/LaDrive
- Documentacion de checkpoints: https://github.com/Sta8is/LaDrive/blob/main/docs/checkpoints.md
