# RedHatAI/NVIDIA-Nemotron-3.5-Decision-8B-BF16

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-BF16 es un modelo de decision de 8.490 millones de parametros desarrollado por NVIDIA Corporation y redistribuido en BF16 por RedHatAI. No es un modelo generativo al uso: recibe texto o JSON con evidencia, instrucciones y opciones candidatas, y devuelve decisiones estructuradas en JSON, probabilidades si/no o puntuaciones de rubrica. Su proposito es actuar como capa de enrutamiento y triaje dentro de sistemas de agentes, de modo que los modelos grandes solo se invoquen en los pasos que realmente los requieren.

La arquitectura es un transformer denso de la familia Ministral 3 con atencion bidireccional, derivado por fine-tuning de nvidia/Nemotron-Labs-Diffusion-8B. Admite hasta 131.072 tokens de entrada por lectura, incluyendo estado, instrucciones, opciones candidatas y tokens de plantilla. Se distribuye en BFloat16 con pesos safetensors y requiere codigo personalizado (custom_code) en Transformers 5.23.0 o superior.

Su relevancia actual radica en que cubre un hueco poco atendido: modelos pequenos, abiertos y reentrenables dedicados a tomar decisiones rapidas y verificables, con recetas de ajuste publicadas (NeMo AutoModel Decision) y soporte de despliegue en vLLM y SGLang sobre GPU NVIDIA Ampere o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 dense Transformer con atencion bidireccional |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) por lectura, para todos los layouts de atencion |
| Tipos de cuantizacion | BF16 (esta version); existe variante NVFP4 publicada por NVIDIA |
| Idiomas soportados | Ingles y multilingue |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (repo de 17,0 GB) |
| Precision | BFloat16 |
| Entradas / salidas | Texto o JSON / JSON de decisiones, probabilidades y puntuaciones |
| Inferencia | Un forward pass por lectura; por defecto cada pregunta tiene su propia lectura |
| Libreria | transformers (custom_code, trust_remote_code=True) |
| Modelo base | nvidia/Nemotron-Labs-Diffusion-8B (finetune) |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Nemotron-Labs-Diffusion-8B y se ajusta como modelo de decision. La arquitectura es un transformer denso Ministral 3 con atencion bidireccional, lo que permite que la evidencia, las instrucciones y las opciones candidatas se atiendan mutuamente en una sola pasada en lugar de generar tokens autoregresivamente. La salida es estructurada (JSON con eleccion, probabilidad o puntuacion), lo que elimina la necesidad de parsear texto libre.

El entrenamiento se realiza como fine-tuning del modelo base; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el proceso de post-entrenamiento: NVIDIA publica la receta NeMo AutoModel Decision fine-tuning para ajustar los pesos BF16 con ejemplos propios del flujo de trabajo del usuario y evaluar despues precision y latencia sobre la tarea real.

La innovacion tecnica destacable son los dos layouts de atencion. El modo de precision (por defecto) lee cada pregunta por separado, de modo que el estado atiende a la pregunta. El modo de rendimiento codifica el estado una sola vez por lectura compartida, de forma que el estado deja de atender a las preguntas; esto acelera el proceso cuando se hacen varias preguntas sobre el mismo estado, pero puede alterar las predicciones y reducir la precision segun la tarea.

## Capacidades

- Toma de decisiones estructurada: devuelve JSON con la opcion elegida, probabilidades si/no o puntuaciones de rubrica.
- Clasificacion y triaje de documentos, tickets y alertas.
- Seleccion de modelo y de herramienta dentro de un pipeline de agentes.
- Revision de acciones propuestas y decision de escalado a un modelo mayor o a una persona.
- Soporte de entradas en texto plano o JSON con estado, instrucciones y opciones candidatas.
- Ventana de 128K tokens por lectura, suficiente para incluir historial, contexto y candidatos en una sola pasada.
- Capacidades multilingues (etiquetado como en y multilingual).
- Reentrenamiento abierto: los pesos BF16 se pueden ajustar con la receta NeMo AutoModel Decision.
- Inferencia en un unico forward pass por lectura, sin generacion autoregresiva.
- Soporte de despliegue en vLLM y SGLang.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Enrutamiento de modelos en un agente: el modelo recibe el estado de la conversacion y la lista de modelos disponibles y devuelve cual invocar; al ser una decision en un solo forward pass, el coste por enrutamiento es minimo frente a consultar a un modelo grande.
- Seleccion de herramientas (tool calling): dada la peticion del usuario y el catalogo de herramientas con sus descripciones, el modelo devuelve la herramienta y los argumentos en JSON, integrable directamente en el bucle del agente.
- Triaje de tickets de soporte: clasifica cada ticket en categoria y prioridad, o decide si requiere escalado humano, aprovechando los 128K tokens para incluir el historial completo del cliente.
- Revision de acciones propuestas: antes de ejecutar una accion generada por otro modelo (un comando, una escritura en base de datos, un envio de correo), este modelo evalua el riesgo y devuelve una probabilidad de aprobacion o rechazo.
- Gating en pipelines de CI/CD: decide si un cambio de codigo o una salida de modelo supera un umbral de calidad, devolviendo una puntuacion de rubrica que el pipeline interpreta como condicion de bloqueo.
- Clasificacion de alertas de monitorizacion: recibe la alerta, las metricas relevantes y las reglas, y devuelve si es accionable, duplicada o falsa alarma, reduciendo el ruido que llega al equipo de guardia.
- Moderacion y filtrado previo: evalua contenido candidato contra una rubrica y devuelve puntuaciones por criterio, con el modo de rendimiento para procesar muchos elementos contra el mismo estado compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB para los pesos BF16 mas el overhead de inferencia.
- GPU recomendadas: NVIDIA Ampere o superiores (compute capability 8.0+), es decir, A100, H100, L40S o RTX 30/40 en adelante con memoria suficiente.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en tarjetas de 24 GB o mas; en tarjetas de 16 GB no cabe en BF16 sin cuantizacion adicional. Existe una variante NVFP4 de NVIDIA que reduce el requisito de memoria.
- Opciones de despliegue: Transformers 5.23.0 o superior con el pipeline `decision` y `trust_remote_code=True`; servido HTTP con SGLang; soporte declarado para vLLM.
- Latencia y throughput: no se publican cifras concretas. La model card indica que el modo de rendimiento (varias preguntas sobre el mismo estado en una pasada) mejora el throughput a costa de posible perdida de precision, y recomienda comparar ambos layouts sobre la carga real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8,49B | 128K | Decision estructurada (JSON, probabilidades, rubricas) | OpenMDW 1.1 | Hugging Face (RedHatAI y NVIDIA), NVIDIA API Catalog |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 | 8,49B | 128K | Igual, en cuantizacion NVFP4 | OpenMDW 1.1 | Hugging Face |
| nvidia/Nemotron-Labs-Diffusion-8B | no disponible | no disponible | Modelo base del que deriva este fine-tuning | no disponible | Hugging Face |
| Ministral-3-8B-Instruct-2512-BF16 | no disponible | no disponible | Modelo instructivo general de la misma familia arquitectonica | no disponible | Hugging Face (mistralai) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre si.

## Limitaciones y advertencias

- Es un modelo de decision, no un generador de texto: no debe usarse para redactar respuestas abiertas ni para tareas generativas.
- El modo de rendimiento puede degradar la precision, porque el estado deja de atender a las preguntas; hay que validar ambos layouts sobre la carga concreta antes de elegirlo.
- Riesgo de alucinacion en la eleccion: si las opciones candidatas no cubren la situacion, el modelo puede forzar una eleccion entre las disponibles; conviene incluir una opcion explicita de "ninguna" o "escalar".
- La model card no documenta sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de robustez.
- El soporte multilingue esta declarado en las etiquetas, pero no se detallan los idiomas cubiertos ni su calidad relativa frente al ingles.
- Requiere `trust_remote_code=True` y Transformers 5.23.0 o superior, lo que implica ejecutar codigo personalizado del repositorio.
- La licencia OpenMDW 1.1 permite uso comercial y no comercial segun la model card, pero conviene revisar el texto completo del acuerdo antes de integrarlo en un producto.
- Requiere GPU NVIDIA con compute capability 8.0 o superior; no hay soporte documentado para CPU ni para aceleradores de otros fabricantes.
- El repo ocupa 17,0 GB, por lo que el almacenamiento y el ancho de banda de carga son relevantes en despliegues con muchas instancias.

## Enlaces

- Hugging Face (RedHatAI): https://huggingface.co/RedHatAI/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Hugging Face (NVIDIA, BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Hugging Face (NVIDIA, NVFP4): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- NVIDIA API Catalog: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Receta de fine-tuning NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Referencia de licencia OpenMDW: https://openmdw.ai/license/1-1/
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Modelo de la familia Ministral 3 citado en la model card: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
