# zxAi/GAPromptPlus

## Resumen

GAPrompt++ es un metodo de prompting geometrico multi-granular para modelos de vision 3D, presentado como extension de revista (IEEE TPAMI 2026) del trabajo original GAPrompt. Lo desarrollan Zixiang Ai y colaboradores del laboratorio PKU-OV3-LAB (Universidad de Pekin), y aborda un problema concreto: un unico prompt de nube de puntos compartido no puede seleccionar una region saliente distinta para cada objeto. La propuesta introduce un Keypoint Prompter, desplazamientos multi-granulares y propagacion de features.

El trabajo se evalua sobre dos conjuntos publicos, GSModel60 (objetos reconstruidos con Gaussian splatting) y uCO3D80 (reconstruidos con multi-view stereo), en tareas de clasificacion y segmentacion de nubes de puntos. Es relevante ahora porque conecta la linea de "point cloud prompting" con representaciones 3D generadas por Gaussian splatting, un pipeline cada vez mas comun para reconstruccion de objetos.

Es importante senalar que la ficha de Hugging Face no aloja ningun binario de pesos: documenta la implementacion y su estado de publicacion. Los pesos de GAPrompt++ no aparecen en el inventario oficial de modelos preentrenados del repositorio; solo se listan por separado los pesos upstream de PointGPT-L, ReCon y Point-FEMAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (prompting geometrico multi-granular sobre backbones de vision 3D; incluye Keypoint Prompter, desplazamientos multi-granulares y propagacion) |
| Parametros totales | no disponible (depende del backbone; el inventario upstream menciona PointGPT-L, ReCon y Point-FEMAE) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en nubes de puntos, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma de la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible; no se aloja ningun binario de pesos en el repositorio de la ficha |
| Libreria / framework | PyTorch |
| Datasets de evaluacion | zxAi/GSModel60, zxAi/uCO3D80 |

## Arquitectura y entrenamiento

GAPrompt++ es un modulo de prompting para modelos de vision 3D que opera sobre nubes de puntos. Frente al prompt compartido de GAPrompt, introduce un Keypoint Prompter para seleccionar regiones salientes dependientes del objeto, junto con desplazamientos multi-granulares y propagacion de la informacion entre granularidades. La evaluacion se realiza sobre backbones como PointGPT-L, ReCon y Point-FEMAE, cuyos pesos upstream se distribuyen por separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO, que son tecnicas de alineacion propias de modelos de lenguaje y no aplican a este dominio. Sus dos conjuntos de evaluacion cubren dos fuentes de reconstruccion distintas: Gaussian splatting (GSModel60) y multi-view stereo (uCO3D80). El articulo se publico en IEEE TPAMI, volumen 48, numero 12, paginas 17707-17724 (2026).

## Capacidades

- Clasificacion de nubes de puntos a nivel de objeto (point cloud classification).
- Segmentacion de nubes de puntos (point cloud segmentation).
- Aprendizaje por prompts geometricos: seleccion de regiones salientes dependientes del objeto mediante Keypoint Prompter.
- Razonamiento multi-granular mediante desplazamientos y propagacion entre granularidades.
- Operacion con representaciones reconstruidas con Gaussian splatting (GSModel60) y con multi-view stereo (uCO3D80).
- Evaluacion con protocolo de voting: los resultados publicados incluyen variantes con y sin votacion.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision en imagenes 2D, audio ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de objetos 3D reconstruidos con Gaussian splatting: el modelo ha sido evaluado especificamente en GSModel60, por lo que es adecuado para pipelines que generan activos 3D por splatting y necesitan etiquetarlos sin reentrenamiento completo.
- Segmentacion de partes de objetos en nubes de puntos: la combinacion de Keypoint Prompter y propagacion multi-granular permite separar regiones salientes, util para catalogacion de activos en 3D.
- Reconstruccion 3D desde multi-view stereo: con resultados medidos en uCO3D80, encaja en flujos de fotogrametria y captura mediante varias vistas que producen mallas o nubes de puntos ruidosas.
- Investigacion en prompting para vision 3D: sirve como base reproducible para estudiar como los prompts geometricos afectan a distintos backbones (PointGPT-L, ReCon, Point-FEMAE).
- Integracion como modulo sobre backbones preentrenados: al reutilizar pesos upstream de terceros, puede insertarse en pipelines existentes de clasificacion de nubes de puntos.
- Evaluacion comparativa controlada: el articulo incluye una comparacion de arquitectura controlada (Table IX) util para decidir entre variantes de prompting antes de desplegar en produccion.
- Prototipado academico de representaciones 3D: los datasets publicos y el codigo del repositorio permiten reproducir los numeros de las tablas del articulo.

## Benchmarks y rendimiento

Resultados publicados en la model card (Table II, precision global en porcentaje, protocolo de resumen):

| Metodo | Voting | PB_T50_RS | GSModel60 | uCO3D80 |
|---|---|---|---|---|
| GAPrompt | no | 94.31 | 91.2 | 75.3 |
| GAPrompt++ | no | 95.07 | 91.61 | 76.47 |
| GAPrompt++ | si | 95.14 | 92.55 | 78.06 |

Advertencia del propio autor: la precision a nivel de objeto, el mIoU de segmentacion y las metricas de deteccion no son intercambiables; la fuente de datos, el backbone y la votacion afectan materialmente a las comparaciones. Las tablas III y IX del articulo desglosan por backbone y con comparacion de arquitectura controlada, respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del backbone (PointGPT-L, ReCon, Point-FEMAE) y del tamano de la nube de puntos de entrada, datos no publicados en la ficha.
- GPU recomendadas: no disponible; el repositorio no publica especificaciones de hardware.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: framework PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican aqui).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Voting | PB_T50_RS | GSModel60 | uCO3D80 | Licencia |
|---|---|---|---|---|---|---|
| GAPrompt (predecesor) | Prompting geometrico | no | 94.31 | 91.2 | 75.3 | no disponible |
| GAPrompt++ | Prompting geometrico multi-granular | no | 95.07 | 91.61 | 76.47 | no disponible |
| GAPrompt++ | Prompting geometrico multi-granular | si | 95.14 | 92.55 | 78.06 | no disponible |

Como componentes upstream el articulo cita los backbones PointGPT-L, ReCon y Point-FEMAE, cuyos pesos se listan por separado en el inventario del repositorio. No hay datos comparativos con otros modelos de prompting 3D en la informacion disponible.

## Limitaciones y advertencias

- No se aloja ningun binario de pesos de GAPrompt++ en el repositorio de la ficha; los pesos downstream no aparecen en el inventario oficial de modelos preentrenados. El repositorio es documental y no ejecutable de forma directa.
- La licencia no figura en la model card (licencia: no disponible), por lo que no puede confirmarse el uso comercial ni las condiciones de redistribucion.
- Los resultados estan condicionados por el backbone, la fuente de datos (Gaussian splatting frente a multi-view stereo) y el uso de voting; comparar cifras sin ese contexto induce a error.
- Metricas no comparables: precision de objeto, mIoU de segmentacion y metricas de deteccion miden cosas distintas.
- Dominio restringido a vision 3D en lengua inglesa de documentacion; no hay soporte de texto generativo, tool calling ni agentes.
- Riesgo de sobreajuste a los conjuntos de evaluacion (GSModel60 y uCO3D80) no cuantificado en la informacion disponible.
- No hay datos de sesgos, latencia, consumo de VRAM ni requisitos de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zxAi/GAPromptPlus
- Articulo IEEE TPAMI 2026: https://doi.org/10.1109/TPAMI.2026.3729984
- arXiv (2609.19716): https://arxiv.org/abs/2609.19716
- Pagina del proyecto: https://azx030512.github.io/papers/gaprompt-plus/
- Codigo en GitHub: https://github.com/PKU-OV3-LAB/GAPromptPlus
- Quick start y configuracion: https://github.com/PKU-OV3-LAB/GAPromptPlus#quick-start
- Resultados en formato legible por maquina: https://github.com/PKU-OV3-LAB/GAPromptPlus/blob/main/docs/data/results.json
- Inventario de pesos preentrenados: https://github.com/PKU-OV3-LAB/GAPromptPlus/blob/main/docs/PRETRAINED_MODELS.md
- Dataset GSModel60: https://huggingface.co/datasets/zxAi/GSModel60
- Dataset uCO3D80: https://huggingface.co/datasets/zxAi/uCO3D80
