# ShaoqiDong/openvla-7b

## Resumen

OpenVLA 7B es un modelo vision-language-action (VLA) de codigo abierto entrenado sobre 970.000 episodios de manipulacion robotica del conjunto Open X-Embodiment. Lo desarrolla el equipo OpenVLA, formado por investigadores de Stanford, UC Berkeley, Google DeepMind y el Toyota Research Institute, y se publica con licencia MIT tanto para los pesos como para el codigo de entrenamiento.

El modelo recibe una instruccion en lenguaje natural y una imagen de camara del entorno de trabajo, y predice acciones robotizadas de 7 grados de libertad: deltas del efector final (x, y, z, roll, pitch, yaw, gripper). Puede controlar de forma zero-shot varias plataformas roboticas presentes en la mezcla de preentrenamiento y adaptarse con poco coste a nuevos dominios mediante fine-tuning parametro-eficiente.

Su relevancia actual radica en que demuestra que una arquitectura VLM estandar (vision DINOv2 + SigLIP, backbone de lenguaje Llama-2) puede convertirse en un controlador robotico generalista y abierto, frente a propuestas propietarias como RT-2 de Google. El checkpoint tiene 7.541.237.184 parametros (7,5B), un tamano de repo de 15,1 GB y se distribuye en formato safetensors bajo el pipeline `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) construida sobre el VLM `prism-dinosiglip-224px`: vision DINOv2 ViT-L/14 + SigLIP ViT-So400M/14 y backbone de lenguaje Llama-2 |
| Parametros totales | 7.541.237.184 (7,5B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

OpenVLA es un transformer multimodal de tipo encoder-decoder secuencial. La parte de vision combina dos backbones: DINOv2 ViT-L/14 y SigLIP ViT-So400M/14, cuyas representaciones se concatenan y proyectan al espacio del modelo de lenguaje, que es Llama-2. El checkpoint se finetunea a partir de `prism-dinosiglip-224px`, un VLM previo entrenado por TRI-ML dentro de la familia Prismatic.

El entrenamiento se realizo sobre 970.000 episodios de manipulacion robotica procedentes del mixto Open X-Embodiment. No se especifica en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni la aplicacion de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni attention lineal. La adaptacion a nuevas tareas y plataformas se plantea via fine-tuning (incluido parametro-eficiente) con datos de demostraciones, y el repositorio oficial incluye scripts para ello.

## Capacidades

- Generacion de acciones robotizadas de 7 DoF a partir de imagen y texto: el modelo predice deltas del efector final (x, y, z, roll, pitch, yaw, gripper) normalizados, que deben desnormalizarse con estadisticas por robot y dataset.
- Control zero-shot de multiples robots para combinaciones de embodimiento y dominio presentes en Open X-Embodiment (por ejemplo, entornos BridgeV2 con robot Widow-X).
- Adaptacion rapida a nuevos dominios mediante fine-tuning parametro-eficiente con pocas demostraciones.
- Comprension de instrucciones en lenguaje natural en ingles ligadas a la escena visual.
- Integracion con `transformers` mediante `AutoModelForVision2Seq` y `AutoProcessor` con `trust_remote_code=True`.
- Soporte de atencion optimizada con FlashAttention 2 (`attn_implementation="flash_attention_2"`).
- No se documentan en la informacion disponible capacidades de tool calling, modo thinking, audio ni vision de proposito general fuera del pipeline robotic.

## Casos de uso

- Manipulacion robotica en laboratorio: el modelo permite controlar brazos y efectores finales en entornos de investigacion con instrucciones en lenguaje natural, sin entrenar desde cero, gracias a su preentrenamiento sobre 970K episodios de Open X-Embodiment.
- Automatizacion de tareas pick-and-place en almacenes: se puede desplegar en robots con embodiment soportado (por ejemplo, Widow-X en BridgeV2) y usarse para tareas de recogida y colocacion mediante instrucciones textuales.
- Prototipado rapido en robotica de servicio: sirve para validar politicas de control generalistas en entornos controlados antes de invertir en un desarrollo especifico.
- Fine-tuning con pocas demos en nuevas plataformas: el repositorio oficial incluye scripts de fine-tuning parametro-eficiente para adaptar el modelo a un robot y una tarea concretos con un conjunto pequeno de demostraciones.
- Investigacion en aprendizaje por imitacion: el checkpoint y el codigo MIT permiten reproducir experimentos, comparar arquitecturas VLA y servir de baseline en publicaciones.
- Investigacion educativa en VLA: el pipeline simple (imagen + prompt -> accion) facilita que un grupo docente o de investigacion novel integre un VLA en su bucle de control sin infraestructura propietaria.
- Integracion en simuladores y gemelos digitales: el modelo puede ejecutarse en bucle de simulacion para evaluar politicas antes de transferirlas al robot fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15-16 GB solo para pesos (7,5B parametros), por lo que se recomienda al menos 16-24 GB de VRAM.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para throughput alto; RTX 4090 24 GB o RTX A6000 48 GB como opciones de gama alta consumer/prosumer.
- Cabe en consumer GPU: si, en GPUs con 24 GB o mas como la RTX 4090 en bf16 con cuidado del presupuesto de memoria; con cuantizacion no documentada en la informacion disponible no se puede afirmar que quepa en GPUs de 16 GB o menos.
- Opciones de despliegue: libreria `transformers` con `AutoModelForVision2Seq` y `trust_remote_code=True`, con soporte opcional de `flash_attention_2`. No se documentan en la informacion disponible despliegues con vLLM, llama.cpp, Ollama o TGI para este pipeline de acciones roboticas, que requiere un metodo `predict_action` propio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenVLA 7B | 7,5B | No disponible | MIT | Pesos abiertos en Hugging Face y codigo en GitHub | VLA abierto entrenado sobre Open X-Embodiment |
| RT-2 (Google DeepMind) | No disponible | No disponible | No abierta | Propietario | VLA cerrado, sin pesos publicos |
| RT-1-X | No disponible | No disponible | No disponible | Dataset y codigo asociado parcialmente abiertos | Modelo de politica robotica de la familia RT |
| Octo | No disponible | No disponible | No disponible | Repositorio abierto | Politica generalista de control robotico en la misma linea |

Nota: los datos de contexto, parametros y licencia de los modelos comparados no estan disponibles en la informacion proporcionada; la comparativa se apoya en la naturaleza abierta frente a cerrada de cada propuesta.

## Limitaciones y advertencias

- Out-of-scope explicito: OpenVLA no generaliza zero-shot a embodimientos o configuraciones de robot no representados en la mezcla de preentrenamiento; para esos casos el autor recomienda recoger un dataset de demostraciones y hacer fine-tuning.
- Las acciones predichas estan normalizadas; es imprescindible desnormalizarlas con estadisticas por robot y dataset (por ejemplo, `unnorm_key="bridge_orig"`) antes de ejecutarlas, o el robot se comportara de forma peligrosa.
- El modelo solo entiende ingles, segun la model card.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- Requiere `trust_remote_code=True` al cargar, lo que implica ejecutar codigo remoto en el entorno de despliegue.
- El pipeline `robotics` y el metodo `predict_action` no son estandar en el ecosistema `transformers`; hay que seguir el codigo del repositorio oficial para integrar el modelo.
- La licencia MIT permite uso comercial, pero el uso en robots fisicos introduce riesgos de seguridad que deben mitigarse con controles adicionales; la informacion disponible no incluye protocolos de seguridad.
- Descargas del repositorio de Hugging Face: 0, con 1 like, lo que sugiere un checkpoint poco contrastado por la comunidad en esa ubicacion (no confundir con el repo oficial `openvla/openvla-7b`).

## Enlaces

- Hugging Face (checkpoint consultado): https://huggingface.co/ShaoqiDong/openvla-7b
- Modelo de referencia del autor: https://huggingface.co/openvla/openvla-7b
- Paper: https://arxiv.org/abs/2406.09246
- Repositorio de entrenamiento: https://github.com/openvla/openvla
- Script de fine-tuning: https://github.com/openvla/openvla/blob/main/scripts/finetune.py
- Pagina del proyecto y videos: https://openvla.github.io/
- Dataset Open X-Embodiment: https://robotics-transformer-x.github.io/
- VLM base Prismatic: https://github.com/TRI-ML/prismatic-vlms
- BridgeV2 / BridgeData: https://rail-berkeley.github.io/bridgedata/
