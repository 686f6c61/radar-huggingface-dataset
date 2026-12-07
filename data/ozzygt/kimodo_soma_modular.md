# OzzyGT/Kimodo_SOMA_Modular

## Resumen

Kimodo SOMA Modular Diffusers es un conjunto de bloques modulares para la librería diffusers que implementa el pipeline de generación de movimiento humano a partir de texto del modelo NVIDIA Kimodo SOMA RP v1.2. Lo publica el usuario OzzyGT como adaptación del repositorio oficial de NVIDIA (nv-tlabs/kimodo) al sistema de bloques modulares introducido en diffusers 0.41.0. No contiene pesos: es una capa de código que orquesta los componentes del modelo base alojado en un repositorio separado (OzzyGT/Kimodo_SOMA_RP_v1_2).

El problema que resuelve es la integración limpia de un modelo text-to-motion en el ecosistema diffusers estándar, con soporte para condicionamiento por movimiento fuente (source_motions), lo que permite anclar clips existentes en la línea temporal de salida y generar el resto alrededor de ellos, de forma análoga al image-to-video o al inpainting temporal en modelos de vídeo.

Es relevante para desarrolladores que ya trabajan con diffusers y quieren incorporar generación de movimiento sin adoptar un stack a medida. La salida es de 30 FPS en metros, con convención +Y arriba y +Z adelante, en formato SOMA77 (77 articulaciones), preservando el movimiento de la raíz. La licencia del código es Apache-2.0, mientras que los pesos del modelo base quedan sujetos a la NVIDIA Open Model License y el codificador de texto a la Meta Llama 3 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular diffusers sobre modelo de difusion text-to-motion (Kimodo SOMA RP v1.2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por prompt de texto y por clips de movimiento fuente) |
| Tipos de cuantizacion | no disponible (el codigo carga text_encoder en bfloat16 y el resto en float32) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 para los bloques; pesos bajo NVIDIA Open Model License; text encoder bajo Meta Llama 3 Community License |
| Formato de pesos | no disponible en este repositorio (no contiene pesos); salida en NPZ con arrays SOMA77 |

## Arquitectura y entrenamiento

El repositorio no incluye pesos ni código de entrenamiento: es una implementación de bloques modulares (`ModularPipelineBlocks`) que orquesta el pipeline de difusión del modelo base NVIDIA Kimodo SOMA RP v1.2. El codigo y los pesos viven en OzzyGT/Kimodo_SOMA_RP_v1_2, y los mismos bloques sirven para la version v1.1 cambiando el parametro `components_repo`. La generacion se realiza con un scheduler de difusion controlado por `num_inference_steps` (100 en el ejemplo de la model card) y una semilla (`seed`) para reproducibilidad.

La innovacion tecnica principal es el soporte de `source_motions`: se pueden pasar uno o varios clips de movimiento SOMA77 que se colocan en la linea temporal de salida y el modelo genera el resto alrededor de ellos. Cada clip admite anclaje (`start`, `end`, `between`), recorte por frames (`source_start`, `source_end`), margen de mezcla (`blend`), alineacion (`origin`, `previous`, `world`) y desplazamiento adicional en metros y grados de giro (`x`, `z`, `yaw`). Las restricciones son guias, no exactas: los frames condicionados suelen desviarse unos centimetros y hasta unos 30 cm al final de la salida. El codigo adapta helpers de LLM2Vec (MIT) para el codificador de texto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de movimiento humano a partir de un prompt de texto en ingles, con salida a 30 FPS en metros, +Y arriba, +Z adelante inicial, esqueleto SOMA77 y movimiento de raiz preservado.
- Condicionamiento por movimiento fuente: colocar clips existentes al inicio, al final o entre medias de la salida, rellenar huecos entre dos clips o construir bucles.
- Control de alineacion espacial de los clips (origen, continuacion del clip previo o coordenadas de mundo) y offsets de traslacion y giro.
- Margen de mezcla (`blend`) en los bordes de cada clip para que el modelo transicione suavemente hacia y desde el movimiento generado.
- Salida opcional de `motion_conditions` con los clips ya alineados y desplazados (`placed`) para pegar los frames originales sobre el resultado.
- Reproducibilidad mediante `seed`.
- Integracion con el ecosistema diffusers modular y carga selectiva de componentes en bfloat16 o float32.
- No soporta prompts negativos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking; el modelo es exclusivamente text-to-motion.

## Casos de uso

- Previsualizacion de animaciones en produccion de videojuegos: generar un clip de cuatro segundos desde un prompt como "A person runs forward at a steady pace" para validar timing y pose antes de pasar a captura de movimiento real.
- Relleno de huecos en capturas de movimiento (motion in-betweening): usar dos clips existentes como ancla `start` y `end` y dejar que el modelo genere la transicion intermedia, util en pipelines de limpieza de datos mocap.
- Continuacion de una animacion existente: tomar el ultimo segundo de un clip previo y pedir al modelo que lo lleve a una parada o a otro estado, como en el ejemplo de la model card con "A person slows down and stops".
- Creacion de bucles de animacion: combinar un clip `start` y un clip `end` con la misma zancada y desplazar el final en `z` para fijar la velocidad, adecuado para animaciones ciclicas de personajes.
- Prototipado rapido en investigacion de text-to-motion: al estar integrado en diffusers modular, permite iterar sobre prompts y semillas con el mismo stack que el resto de pipelines de difusion del equipo.
- Generacion de datasets sinteticos de movimiento para entrenar clasificadores o modelos de prediccion de pose, con control de condiciones iniciales y finales mediante `source_motions`.
- Integracion en herramientas de animacion basadas en Python: la salida NPZ con arrays SOMA77 y movimiento de raiz se puede postprocesar y volcar a motores como Blender o Unity mediante scripts propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Kimodo SOMA RP v1.2, cuyos pesos no se detallan en este repositorio.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `pipe.to("cuda")` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el pipeline modular de diffusers (`ModularPipelineBlocks`), con dependencias PyTorch, diffusers 0.41.0, transformers 5.20.2, peft 0.21.2, accelerate >=1.15, safetensors >=0.8 y numpy. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo text-to-motion.
- Latencia y throughput: no disponibles. La model card solo indica 100 pasos de inferencia en el ejemplo y salida a 30 FPS.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimodo SOMA Modular (este) | Bloques diffusers para text-to-motion | no disponible (sin pesos) | no disponible | Apache-2.0 (codigo) | Hugging Face, 55 descargas |
| NVIDIA Kimodo SOMA RP v1.2 | Modelo text-to-motion base | no disponible | no disponible | NVIDIA Open Model License (pesos) | Hugging Face (nvidia/Kimodo-SOMA-RP-v1.2) |
| Kimodo SOMA RP v1.1 | Version anterior del modelo base | no disponible | no disponible | no disponible | Hugging Face (OzzyGT/Kimodo_SOMA_RP_v1_1) |

No se dispone de datos de benchmarks ni de especificaciones de parametros para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es solo codigo. Sin el repositorio OzzyGT/Kimodo_SOMA_RP_v1_2 (o el v1.1) no se puede ejecutar.
- Solo admite prompts en ingles; no se documenta soporte multilingue.
- No soporta prompts negativos, lo que limita el control fino sobre lo que se quiere evitar en la generacion.
- Las restricciones de `source_motions` son aproximadas: los frames condicionados se desvian tipicamente unos centimetros y hasta unos 30 cm al final de la salida. El pegado de los frames originales y cualquier limpieza posterior corren a cargo del usuario.
- Los clips fuente no pueden solaparse, deben dejar al menos un frame generado entre ellos y en conjunto no pueden cubrir toda la salida.
- El condicionamiento por `source_motions` requiere el `transformer.py` del repositorio de pesos, que acepta las restricciones de movimiento; la generacion solo por texto funciona igualmente.
- Riesgo de alucinacion en el sentido de movimientos fisicamente implausibles o que no correspondan al prompt: no se documentan metricas de fidelidad ni de realismo.
- Restricciones de licencia: el codigo es Apache-2.0, pero los pesos estan bajo NVIDIA Open Model License y el codificador de texto bajo Meta Llama 3 Community License. Hay que revisar ambas antes de uso comercial. Los helpers de LLM2Vec son MIT.
- Dependencias muy especificas y recientes (diffusers 0.41.0, transformers 5.20.2, peft 0.21.2) que pueden romper la compatibilidad con entornos existentes.
- No se documentan sesgos demograficos ni de representacion del movimiento; al ser un modelo entrenado con datos de movimiento humano, es esperable que herede los sesgos del dataset, pero no hay informacion al respecto.
- Proyecto con muy poca traccion (55 descargas, 1 like) y mantenido por un autor individual sobre un modelo de NVIDIA; el soporte y la longevidad no estan garantizados.

## Enlaces

- Repositorio de bloques modulares: https://huggingface.co/OzzyGT/Kimodo_SOMA_Modular
- Repositorio de codigo y pesos v1.2: https://huggingface.co/OzzyGT/Kimodo_SOMA_RP_v1_2
- Repositorio de codigo y pesos v1.1: https://huggingface.co/OzzyGT/Kimodo_SOMA_RP_v1_1
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2
- Codigo original Kimodo (NVIDIA): https://github.com/nv-tlabs/kimodo
- Helpers LLM2Vec: https://github.com/McGill-NLP/llm2vec
- Video de ejemplo: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/Kimodo_SOMA_Modular/Kimodo_SOMA_RP_v1_2_run_seed42.mp4
