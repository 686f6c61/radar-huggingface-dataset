# Spirit-AI-robotics/Spirit-v1.8-Franka

## Resumen

Spirit v1.8 Franka es un modelo Vision-Language-Action (VLA) para manipulacion robotica, desarrollado por Spirit AI Team (organizacion Spirit-AI-robotics). Este checkpoint concreto esta afinado sobre datos DROID para el robot Franka, es decir, esta especializado en el control de un brazo robotico Franka a partir de observaciones visuales e instrucciones en lenguaje natural. El modelo no es un LLM de proposito general, sino un sistema que combina percepcion visual, comprension del lenguaje y generacion de acciones motoras.

Tecnicamente, Spirit v1.8 se construye sobre un backbone VLM Qwen3-VL-4B-Instruct y anade un "action expert" basado en Mixture-of-Transformers (MoT) entrenado con flow matching. El checkpoint publicado contiene 5.321.724.056 parametros en formato safetensors (10,6 GB de repositorio) y se distribuye bajo licencia Apache 2.0. La inferencia se realiza mediante una API de politica en PyTorch llamada SpiritExecutor.

Su relevancia radica en que unifica en un unico modelo la comprension multimodal y la generacion de trayectorias de accion para robots, un patron que se ha consolidado en la investigacion de robotica de proposito general. El modelo tiene pocas descargas y likes en el momento de la consulta, y no se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA); backbone VLM Qwen3-VL-4B-Instruct + action expert Mixture-of-Transformers (MoT) con flow matching |
| Parametros totales | 5.321.724.056 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Spirit v1.8 combina dos componentes: un backbone vision-language basado en Qwen3-VL-4B-Instruct, que procesa imagenes y texto, y un action expert implementado como Mixture-of-Transformers (MoT) entrenado con flow matching. Este esquema de flow matching se emplea para generar trayectorias de accion continuas, en linea con las aproximaciones de difusion y flujo usadas en robotica de manipulacion. El checkpoint Franka esta afinado sobre datos DROID, un dataset de manipulacion robotica a gran escala, y esta orientado especificamente al robot Franka.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o mecanismos de atencion lineal. La model card remite al repositorio de GitHub para los detalles de implementacion, inferencia y fine-tuning.

## Capacidades

- Percepcion visual y comprension del lenguaje: procesa observaciones visuales junto con instrucciones en lenguaje natural gracias al backbone Qwen3-VL-4B-Instruct.
- Generacion de acciones roboticas: produce trayectorias de accion continuas mediante el action expert con flow matching, orientadas al control del robot Franka.
- Manipulacion robotica: especializado en tareas de manipulacion entrenadas sobre datos DROID.
- Integracion con un runtime de politica: la API SpiritExecutor permite ejecutar el modelo como politica de inferencia en PyTorch.
- Soporte de fine-tuning: el repositorio de codigo incluye utilidades para reentrenamiento e integracion con Franka.
- Capacidades de tool calling, agentes multi-paso, modo thinking o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas soportados no se especifican.

## Casos de uso

- Manipulacion robotica con Franka en laboratorio: el modelo actua como politica que traduce observaciones visuales e instrucciones en comandos de accion para el brazo Franka, adecuado por su fine-tuning especifico sobre datos DROID.
- Investigacion en VLA: sirve como punto de partida para experimentos de vision-language-action, gracias a su backbone Qwen3-VL y a la API SpiritExecutor para integrar la inferencia en pipelines de investigacion.
- Fine-tuning sobre dominios propios: el repositorio incluye instrucciones de fine-tuning, lo que permite adaptar el checkpoint a nuevas tareas de manipulacion o entornos distintos.
- Evaluacion comparativa de politicas: al estar construido sobre un VLM conocido, permite aislar el efecto del action expert frente a otras arquitecturas VLA en experimentos controlados.
- Prototipado de tareas pick-and-place: el modelo puede emplearse para generar trayectorias en tareas de recogida y colocacion en entornos simulados o reales con Franka.
- Despliegue en servidor-cliente robotico: la model card menciona comandos de servidor y cliente para Franka, lo que facilita montar una arquitectura de inferencia remota sobre el robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5.321.724.056 parametros en safetensors, en precision completa (fp32) se requeririan aproximadamente 21 GB solo para pesos, y en bf16/fp16 aproximadamente 10,6 GB, sin contar activaciones ni el coste del procesamiento visual.
- GPU recomendadas: no especificadas en la informacion; por tamano, se necesitarian GPU con al menos 16-24 GB de VRAM para pesos en media precision, como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en media precision segun el calculo anterior, aunque no esta confirmado por el autor.
- Opciones de despliegue: la model card solo documenta la API PyTorch SpiritExecutor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Spirit v1.8 Franka | 5.321.724.056 | no disponible | Apache 2.0 | VLA para manipulacion Franka |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el checkpoint esta afinado para el robot Franka y datos DROID, por lo que su uso fuera de ese hardware o dominio requiere fine-tuning.
- No es un LLM de proposito general: no debe emplearse para generacion de texto, codigo o tareas conversacionales.
- Sesgos: no disponibles; no se documentan sesgos conocidos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en robotica, los errores de politica pueden traducirse en acciones fisicas incorrectas.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de Qwen3-VL-4B-Instruct, cuya licencia conviene verificar por separado.
- Dependencias estrictas: requiere versiones concretas de torch (>=2.8,<2.9), transformers 4.57.1 y diffusers 0.35.2, lo que puede complicar la integracion en entornos existentes.
- Madurez: con cero descargas y cero likes en el momento de la consulta, no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Spirit-AI-robotics/Spirit-v1.8-Franka
- GitHub: https://github.com/Spirit-AI-Tech/spirit-v1.8
- Instalacion y setup: https://github.com/Spirit-AI-Tech/spirit-v1.8#installation--setup
- Ejecucion en Franka: https://github.com/Spirit-AI-Tech/spirit-v1.8#run-on-franka
