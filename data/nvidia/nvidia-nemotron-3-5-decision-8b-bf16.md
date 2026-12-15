# nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-BF16 es un modelo de decision de 8.490 millones de parametros desarrollado por NVIDIA Corporation, disenado especificamente para que agentes de IA tomen decisiones rapidas y precisas (seleccion de modelos y herramientas, revision de acciones propuestas, triaje de documentos, tickets y alertas, o escalado a modelos mayores o a personas). A diferencia de un LLM generativo convencional, el modelo lee evidencia suministrada y devuelve decisiones en JSON, probabilidades si/no o puntuaciones de rubrica que el agente puede consumir directamente.

Se trata de un fine-tuning de `nvidia/Nemotron-Labs-Diffusion-8B` con arquitectura Ministral 3 dense Transformer y atencion bidireccional, publicado en precision BFloat16 (BF16) con un tamano de repositorio de 17,0 GB. Su relevancia actual radica en el patron de "modelo pequeno de decision + modelo grande solo cuando hace falta": al resolver la mayoria de decisiones con un modelo de 8B en una unica pasada forward, se reduce coste y latencia en pipelines de agentes, y ademas es post-entrenable con recetas abiertas (NeMo AutoModel Decision fine-tuning recipe) sobre ejemplos propios del flujo de trabajo.

El modelo admite hasta 131.072 tokens (128K) de longitud de entrada por lectura, incluyendo estado, instrucciones, opciones candidatas y tokens de plantilla, y esta publicado bajo licencia OpenMDW 1.1, apto para uso comercial y no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 dense Transformer con atencion bidireccional |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) por lectura |
| Tipos de cuantizacion | BF16 (checkpoint publicado); existe variante NVFP4 publicada por NVIDIA |
| Idiomas soportados | ingles y multilingue |
| Licencia | OpenMDW License Agreement, version 1.1 |
| Formato de pesos | safetensors (BF16), con `custom_code` y soporte transformers |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Ministral 3 dense Transformer con atencion bidireccional, derivada mediante fine-tuning del modelo base `nvidia/Nemotron-Labs-Diffusion-8B`. La entrada puede ser texto o JSON y la salida son decisiones JSON, probabilidades y puntuaciones. El modelo opera con una unica pasada forward por lectura y, por defecto, cada pregunta tiene su propia lectura (modo de precision o "accuracy mode").

Existe un modo de rendimiento ("throughput mode") en el que varias preguntas sobre el mismo estado se responden en una sola pasada, codificando el estado una vez por lectura compartida; sin embargo, la model card advierte de que en ese modo el estado deja de atender a las preguntas, por lo que las predicciones pueden cambiar y la precision puede degradarse segun la tarea. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Toma de decisiones estructuradas: devuelve decisiones en JSON, probabilidades si/no y puntuaciones de rubrica.
- Clasificacion y triaje: documentos, tickets y alertas.
- Seleccion de modelos y herramientas dentro de un agente.
- Revision de acciones propuestas y gating (control de paso) en flujos de agentes.
- Decision sobre cuando escalar a un modelo mayor o a una persona.
- Procesamiento de contexto largo: hasta 128K tokens por lectura, incluyendo estado, instrucciones, opciones candidatas y tokens de plantilla.
- Soporte multilingue (ingles y multilingue).
- Post-entrenamiento abierto con la receta NeMo AutoModel Decision fine-tuning.
- Despliegue con transformers (pipeline `decision`, `trust_remote_code=True`), SGLang y vLLM.

## Casos de uso

- Enrutado de modelos en un agente: el modelo recibe el estado de la conversacion y la lista de modelos candidatos y devuelve que modelo debe atender el siguiente paso, evitando invocar modelos grandes innecesariamente.
- Seleccion de herramientas (tool selection): dado el contexto y el catalogo de herramientas disponibles, el modelo devuelve la herramienta adecuada y una puntuacion de confianza para el orquestador.
- Triaje de tickets de soporte: clasificacion de incidencias por categoria y prioridad en una unica pasada forward, aprovechando la ventana de 128K tokens para incluir el historial completo del ticket.
- Revision de acciones propuestas por agentes: gating que evalua si una accion (por ejemplo, una llamada a API o un cambio en produccion) cumple la politica antes de ejecutarla, devolviendo probabilidad si/no.
- Escalado a humano o a modelo mayor: decision binaria o con puntuacion de rubrica sobre si el caso requiere escalado, integrable como paso previo en el pipeline del agente.
- Clasificacion de alertas de monitorizacion: triaje de alertas de infraestructura con salida JSON estructurada que alimenta el sistema de incidentes.
- Fine-tuning especifico de dominio: ajuste del checkpoint BF16 con ejemplos propios del flujo de trabajo mediante la receta NeMo AutoModel Decision y evaluacion posterior de precision y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB para los pesos BF16 mas el overhead de inferencia.
- GPU recomendadas: NVIDIA Ampere y posteriores (compute capability 8.0+), por ejemplo A100, H100 y GPUs de la serie RTX con capacidad suficiente para 17 GB mas overhead.
- Cabe en GPU de consumo: si, en GPUs consumer con al menos ~20 GB de VRAM disponibles (por ejemplo RTX 4090 de 24 GB); no cabe en GPUs de 16 GB o menos en BF16.
- Opciones de despliegue: transformers 5.23.0 o posterior con pipeline `decision` y `trust_remote_code=True`; SGLang (con instrucciones de serving en la model card); vLLM (etiqueta `vllm` en el repositorio); variante NVFP4 para reducir huella de memoria.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que el modo de precision lee cada pregunta por separado y el modo de throughput agrupa varias preguntas sobre el mismo estado en una pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8,49B | 128K | Modelo de decision (Ministral 3 dense, atencion bidireccional) | OpenMDW 1.1 | Hugging Face, NVIDIA API Catalog |
| NVIDIA-Nemotron-3.5-Decision-8B-NVFP4 | 8,49B | 128K | Modelo de decision, cuantizado NVFP4 | OpenMDW 1.1 | Hugging Face |
| nvidia/Nemotron-Labs-Diffusion-8B (modelo base) | no disponible | no disponible | Modelo base del que deriva este fine-tuning | no disponible | Hugging Face |
| Ministral-3-8B-Instruct-2512-BF16 | no disponible | no disponible | LLM instructivo de Mistral AI, referenciado en la model card | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modo de throughput puede degradar la precision: al codificar el estado una sola vez por lectura compartida, el estado deja de atender a las preguntas y las predicciones pueden cambiar. La model card recomienda comparar ambos modos en la carga de trabajo propia.
- Es un modelo de decision, no un generador de texto general: su salida son decisiones JSON, probabilidades y puntuaciones, no respuestas conversacionales.
- Riesgo de alucinacion en las decisiones: no se han publicado evaluaciones de calibracion ni tasas de error en la informacion disponible.
- Requiere `trust_remote_code=True` y transformers 5.23.0 o posterior, lo que implica ejecutar codigo personalizado del repositorio.
- Restriccion de hardware: requiere GPU NVIDIA Ampere o posterior (compute capability 8.0+) y aproximadamente 17 GB de VRAM en BF16.
- Idiomas: la model card declara ingles y multilingue, pero no se detalla la cobertura ni la calidad por idioma.
- Licencia: OpenMDW 1.1 permite uso comercial y no comercial segun la model card, pero conviene revisar los terminos completos del acuerdo antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- NVIDIA API Catalog: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Receta de fine-tuning NeMo AutoModel Decision: https://docs.nvidia.com/nemo/automodel/recipes-e2e-examples/nemotron-3-5-decision
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Licencia OpenMDW (pagina informativa): https://openmdw.ai/license/1-1/
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Ministral-3-8B-Instruct-2512-BF16 (referenciado en la model card): https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
