# PolyAI/Dialog-DCN-1-30B-A3B-W4A16

## Resumen

Dialog-DCN-1-30B-A3B-W4A16 es la version cuantizada a 4 bits (GPTQ W4A16, group size 32) de Dialog-DCN-1-30B-A3B, un modelo de decision sobre audio desarrollado por PolyAI. A diferencia de un asistente conversacional generico, el modelo responde preguntas de opcion multiple sobre audio (por ejemplo, una llamada telefonica) directamente a partir de la senal de audio, tanto sobre grabaciones completas como en streaming sobre llamadas en vivo. Su pipeline declarado es `audio-classification`.

El modelo base deriva de Qwen3-Omni-30B-A3B-Instruct, una arquitectura MoE multimodal de Qwen, y se ha ajustado especificamente para tareas de decision con audio. La familia Dialog-DCN-1 se publica en cuatro tamanos (1.7B, 7B, E4B y 30B-A3B), con pesos bf16 y 4-bit en los tres mayores; PolyAI recomienda los pesos 4-bit sobre vLLM para inferencia en produccion.

La relevancia actual es doble: por un lado, cubre un nicho poco poblado de modelos open-weight orientados a voz y agentes de voz con decision en streaming; por otro, su licencia Apache 2.0 y su base Qwen3-Omni lo hacen desplegable en infraestructura propia sin restricciones comerciales adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal derivada de Qwen3-Omni-30B-A3B-Instruct (transformers, `qwen3_omni_moe`) |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A16, 4-bit, group size 32 (compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 20.5 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen3-Omni-30B-A3B-Instruct, por lo que hereda la arquitectura MoE multimodal de Qwen3-Omni: un transformer con mezcla de expertos y torre de audio, orientado a entrada de audio y salida de decisiones. La variante publicada aqui aplica cuantizacion GPTQ W4A16 con group size 32 mediante `compressed-tensors`, reduciendo los pesos a 4 bits con activaciones en 16 bits. El repositorio ocupa 20.5 GB, coherente con un checkpoint 4-bit de un modelo de 30B totales.

PolyAI no detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se indica que el modelo responde preguntas de opcion multiple sobre audio y que la respuesta se obtiene eligiendo la opcion con mayor probabilidad, lo que implica un enfoque de clasificacion sobre opciones mas que de generacion libre. La familia se evalua con EARS-bench, AudioDecisionBench, MMAU, MMSU y MMAR. Para el modelo E4B se documenta un detalle tecnico: al cargar bf16 en Transformers aparecen 54 pesos no usados (`k_proj`, `v_proj` y `k_norm` de las capas KV-shared 24 a 41), necesarios para vLLM pero no para Transformers, y el aviso es seguro de ignorar.

## Capacidades

- Decision sobre audio: responde preguntas de opcion multiple a partir del audio, eligiendo la opcion con mayor probabilidad.
- Procesamiento de audio en streaming: puede mantener preguntas mientras una llamada en vivo se transmite, segun la model card.
- Analisis de grabaciones: consultas sobre llamadas telefonicas o grabaciones ya almacenadas.
- Clasificacion de audio: pipeline declarado `audio-classification`.
- Integracion con agentes de voz: etiquetado como `voice-agents` y `decision-model`.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en Hugging Face.
- Capacidades de generacion de texto libre, codigo, matematicas o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutamiento de llamadas en atencion al cliente: el modelo escucha la llamada y decide, entre opciones predefinidas, a que departamento o flujo debe ir el cliente, usando la senal de audio directamente en lugar de una transcripcion intermedia.
- Control de calidad en centros de contacto: se pregunta al modelo si una llamada cumple criterios concretos (saludo, verificacion de identidad, resolucion) y se obtiene una opcion por probabilidad, lo que permite puntuar miles de grabaciones de forma automatica.
- Deteccion de intencion en agentes de voz en tiempo real: al operar sobre audio en streaming, el modelo puede alimentar la logica de un agente telefonico que necesita decidir el siguiente paso mientras la conversacion sigue en curso.
- Moderacion y compliance de audio: clasificar llamadas o mensajes de voz frente a un conjunto de categorias (fraude, abuso, solicitud sensible) eligiendo la opcion mas probable.
- Analisis de encuestas de voz: dado un audio con respuesta abierta y un conjunto de opciones de codificacion, asignar la categoria correspondiente sin pipeline ASR separado.
- Investigacion en evaluacion de audio: usar el modelo como evaluador de sistemas de voz o como referencia en benchmarks de decision sobre audio (EARS-bench, AudioDecisionBench).
- Despliegue en produccion con vLLM: al ser la variante 4-bit recomendada por el autor para vLLM, encaja en servicios de inferencia con requisitos de memoria contenidos frente al bf16.

## Benchmarks y rendimiento

Resultados publicados por el autor (accuracy, mayor es mejor). La respuesta del modelo es la opcion con mayor probabilidad. AudioDecisionBench se puntua sobre sus 1.989 preguntas publicas y MMAU sobre su conjunto test-mini de 1.000 preguntas.

| Modelo | Overall | EARS-bench | AudioDecisionBench | MMAU | MMSU | MMAR |
|---|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 0.786 | 0.911 | 0.817 | 0.727 | 0.814 | 0.662 |
| Dialog-DCN-1-7B | 0.754 | 0.890 | 0.813 | 0.695 | 0.760 | 0.614 |
| Dialog-DCN-1-1.7B | 0.711 | 0.881 | 0.784 | 0.642 | 0.693 | 0.556 |
| Dialog-DCN-1-E4B | 0.669 | 0.877 | 0.769 | 0.569 | 0.671 | 0.457 |

Los datos corresponden al modelo base 30B-A3B; la model card no publica una tabla separada para la variante W4A16, por lo que no se dispone de la degradacion exacta por cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio de pesos 4-bit ocupa 20.5 GB, por lo que se necesita al menos ese espacio mas overhead de KV cache y activaciones; el valor exacto no esta publicado.
- GPU recomendadas: no disponibles de forma explicita; el autor recomienda vLLM para los pesos 4-bit, lo que apunta a GPU de datacenter (A100, H100, L40S) como objetivo principal.
- Cabe en GPU de consumo: no disponible; 20.5 GB de pesos exceden la VRAM de tarjetas de 16 GB y de 24 GB si se anade overhead, aunque no hay confirmacion del autor.
- Opciones de despliegue: vLLM (recomendado por el autor), Transformers, y servidor de streaming propio publicado en el repositorio de GitHub. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (5 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B (esta variante W4A16) | 30B totales, 3B activos | no disponible | 0.786 | Apache 2.0 | Hugging Face, vLLM |
| Dialog-DCN-1-7B | 7B | no disponible | 0.754 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-1.7B | 1.7B | no disponible | 0.711 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-E4B | E4B (Gemma 4) | no disponible | 0.669 | Apache 2.0 | Hugging Face |

La comparativa interna muestra una ganancia de 0.032 en Overall del 30B-A3B frente al 7B, y de 0.075 frente al 1.7B, a cambio de un checkpoint 4-bit de 20.5 GB. No se dispone de comparativas con modelos de otras familias en la informacion proporcionada; la model page de PolyAI indica que alli se comparan con otros modelos, pero esos datos no estan incluidos.

## Limitaciones y advertencias

- El modelo esta disenado para responder preguntas de opcion multiple sobre audio; no es un generador de texto general ni un asistente conversacional.
- Riesgo de alucinacion: al elegir siempre la opcion mas probable, puede forzar una respuesta aunque ninguna opcion sea correcta; no hay mecanismo de abstenccion documentado.
- Sesgos conocidos: no disponibles; no se documenta composicion del dataset ni evaluacion de sesgos por acento, idioma o genero.
- Idiomas soportados: no disponibles en la model card.
- Longitud de contexto: no disponible, lo que impide planificar llamadas largas sin validacion empirica.
- Los benchmarks publicados corresponden al modelo base bf16; no hay tabla especifica para la cuantizacion W4A16, por lo que la perdida de precision real no esta cuantificada.
- Licencia Apache 2.0, permisiva para uso comercial; el modelo base (Qwen3-Omni-30B-A3B-Instruct) tambien es Apache 2.0 segun la model card.
- El recuento de parametros (30B totales, 3B activos) proviene del nombre del modelo y no ha sido verificado.
- Al cargar bf16 en Transformers aparecen 54 pesos no usados en las capas KV-shared 24 a 41 (documentado para E4B); el aviso es seguro de ignorar segun el autor, pero conviene verificarlo en la variante 30B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B-W4A16
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Modelo del que deriva el base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Codigo y servidor de streaming: https://github.com/PolyAI-LDN/dialog-dcn-1
- Pagina del modelo: https://poly.ai/dialog-dcn-1
- Coleccion de todos los tamanos: https://huggingface.co/collections/PolyAI/dialog-dcn-1-6b17202d7673b011a1c72912
- Benchmark EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
