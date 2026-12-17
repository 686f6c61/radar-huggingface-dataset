# RuFlect/LIBERO-CF-InternW0-Delta-LDS

## Resumen

LIBERO-CF-InternW0-Delta-LDS es un checkpoint de politica robotica (policy) para el benchmark LIBERO-CF, publicado por RuFlect y entrenado sobre el modelo base InternRobotics/InternW0-Delta-Libero. Se trata de un ajuste fino (fine-tune) en el paso 1473 que incorpora Linear Decodability Supervision (LDS), una tecnica de supervision auxiliar descrita en el paper "Beyond Linear Decodability: Understanding and Improving Instruction Following in World Action Models" (arXiv:2611.27401).

El modelo resuelve el problema de seguimiento de instrucciones en "world action models" (modelos que combinan representacion del mundo y generacion de acciones para robots). La relevancia de esta release es que corresponde a la politica "all-train" empleada en la evaluacion principal del benchmark LIBERO-CF, lo que permite reproducir los resultados del paper. No es un modelo de lenguaje: es un modulo de accion que consume observaciones de camara, memoria y un codec de acciones nativo de LIBERO, y produce comandos motores.

El repositorio ocupa 12,4 GB e incluye pesos (`internw0_delta_libero.pt`), estadisticas de dataset (`dataset_stats.json`), configuracion nativa (`native_config.yaml`), sumas de verificacion (`SHA256SUMS`) y metadatos de procedencia (`model-release.json`). No se publican datos de parametros, contexto ni idiomas porque la tarea no es de procesamiento de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World action model (no disponible en detalle; basado en InternW0-Delta con assets congelados Wan2.2-TI2V-5B y RynnBrain1.1-2B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de memoria nativa de LIBERO, sin cifra publicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El checkpoint se construye como fine-tune de InternRobotics/InternW0-Delta-Libero, que a su vez se apoya en dos assets congelados durante el entrenamiento: Wan-AI/Wan2.2-TI2V-5B (modelo de generacion video-imagen, probablemente usado como backbone de representacion del mundo) y Alibaba-DAMO-Academy/RynnBrain1.1-2B (backbone de razonamiento/planificacion). La arquitectura exacta de InternW0 no se detalla en la informacion disponible, mas alla de su naturaleza de world action model con codec de acciones nativo de LIBERO.

El entrenamiento corresponde al paso 1473 de un ajuste fino con Linear Decodability Supervision (LDS). Segun la model card, esta release usa todas las escenas de supervision de localizacion disponibles ("all-train"), por lo que no representa un split de entrenamiento con escenas retenidas (held-out). Las cabezas auxiliares de LDS se descartan en inferencia; el release incluye parametros de inferencia y ficheros de soporte, pero no estado del optimizador ni caches de entrenamiento. No se especifican numero de tokens, composicion del dataset ni si hubo RLHF/DPO (no aplica a un modelo de accion).

## Capacidades

- Generacion de acciones roboticas para tareas manipulativas del benchmark LIBERO-CF.
- Seguimiento de instrucciones en el contexto de world action models, mejorado mediante LDS.
- Consumo de observaciones de camara y memoria nativa de LIBERO.
- Integracion con el codec de acciones nativo de LIBERO (sin cambios en la configuracion original).
- Evaluacion reproducible del benchmark principal (politica all-train del paper).
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes conversacionales.

## Casos de uso

- Reproduccion de resultados del paper: cargar `internw0_delta_libero.pt` en el runtime upstream de InternW0-Delta LIBERO con `dataset_stats.json` y `native_config.yaml` para replicar la evaluacion principal de LIBERO-CF.
- Investigacion en seguimiento de instrucciones roboticas: usar este checkpoint como referencia "all-train" al comparar variantes de supervision LDS frente a politicas sin LDS.
- Baseline para experimentos de generalizacion: al ser un split all-train, sirve como punto de partida para medir la brecha frente a politicas con escenas retenidas (scene-holdout).
- Desarrollo de pipelines de evaluacion LIBERO: integrar el checkpoint en scripts de evaluacion estandarizados del benchmark para obtener metricas comparables entre metodos.
- Estudio de ablaciones de LDS: las cabezas auxiliares se descartan en inferencia, lo que permite aislar el efecto de la supervision en el comportamiento final de la politica.
- Prototipado de politicas de manipulacion: emplear el modelo como policy preentrenada sobre LIBERO-CF para tareas de pick-and-place y manipulacion de objetos en simulacion, respetando el codec de acciones nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que este checkpoint es el usado en la evaluacion principal del paper (arXiv:2611.27401), pero no incluye cifras de exito ni metricas numericas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 12,4 GB, lo que da una cota inferior del orden de 12-16 GB en precision nativa, sin contar los assets congelados (Wan2.2-TI2V-5B y RynnBrain1.1-2B) que deben cargarse adicionalmente.
- GPU recomendadas: no disponible; por el tamano de los backbones congelados (5B y 2B), se requiere una GPU con al menos 24 GB de VRAM para cargar todo el stack en precision nativa.
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) solo si los backbones se cargan en precision reducida; no confirmado en la informacion disponible.
- Opciones de despliegue: runtime upstream de InternW0 (https://github.com/InternRobotics/InternW0); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LIBERO-CF-InternW0-Delta-LDS (este) | World action model (fine-tune LDS) | no disponible | no disponible | Apache 2.0 | Hugging Face (RuFlect) |
| InternRobotics/InternW0-Delta-Libero | World action model (base) | no disponible | no disponible | no disponible | Hugging Face |
| Politica RoboTwin-IF de RuFlect | World action model (variante) | no disponible | no disponible | no disponible | Mencionada en la model card, sin enlace |
| Politica scene-holdout de RuFlect | World action model (variante) | no disponible | no disponible | no disponible | Mencionada en la model card, sin enlace |

No se dispone de datos numericos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de accion en simulacion, hereda los sesgos de distribucion de LIBERO-CF.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en el sentido de acciones erroneas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural como tarea principal.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los assets congelados (Wan2.2-TI2V-5B y RynnBrain1.1-2B) tienen sus propias licencias que deben revisarse por separado.
- Este release usa todas las escenas de supervision disponibles; no es un split con escenas retenidas, por lo que no debe usarse para medir generalizacion a escenas no vistas.
- Es un checkpoint especifico del paso 1473 y de la tarea LIBERO-CF; no es una politica generalista.
- Requiere el runtime upstream de InternW0 y los assets congelados; no es autocontenido.
- Las cabezas auxiliares de LDS se descartan en inferencia, por lo que el modelo final no expone esa supervision como salida.

## Enlaces

- Hugging Face: https://huggingface.co/RuFlect/LIBERO-CF-InternW0-Delta-LDS
- Modelo base: https://huggingface.co/InternRobotics/InternW0-Delta-Libero
- Implementacion upstream: https://github.com/InternRobotics/InternW0
- Codigo LDS: https://github.com/RuFlect-Intelligence/Linear-Decodability-Supervision
- Paper: https://arxiv.org/abs/2611.27401
- Asset congelado Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Asset congelado RynnBrain1.1-2B: https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain1.1-2B
