# Synaptics/gemma-3-270m-it-torq

## Resumen

Synaptics/gemma-3-270m-it-torq es una version cuantizada y compilada del modelo Gemma 3 270M instruct de Google, publicada por Synaptics para su despliegue en los procesadores de la serie Astra SL2610 (SL2600) con NPU Torq. El modelo base es un transformer de 270 millones de parametros disenado por Google para tareas acotadas y bien definidas, como clasificacion de texto y extraccion de datos, con un enfoque en eficiencia extrema y facilidad de fine-tuning.

La relevancia de esta variante radica en que no es un checkpoint generico de PyTorch o safetensors, sino un artefacto compilado para el runtime Torq y la NPU integrada en los SoC de Synaptics, lo que permite ejecutar inferencia en el borde (edge) sin GPU dedicada. El repositorio ocupa 4,9 GB, un tamano considerable para un modelo de 270M de parametros, lo que sugiere que incluye multiples artefactos compilados o precisiones empaquetadas para el hardware objetivo.

Se trata de una ficha orientada a desarrolladores que evaluan si este modelo encaja en despliegues embebidos con aceleracion NPU de Synaptics, no en servidores con GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text) |
| Parametros totales | 270 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefacto compilado para runtime Torq) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | formato propietario Torq para NPU (libreria `torq`) |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-3-270m-it, un transformer denso de 270 millones de parametros de la familia Gemma 3 de Google. La model card describe el modelo base como multimodal, aunque la variante de Synaptics declara explicitamente entrada y salida solo de texto. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion no esta en la arquitectura, sino en el proceso de compilacion y cuantizacion para el runtime Torq y la NPU de los procesadores Astra SL2610/SL2600. Synaptics ha optimizado los pesos para ejecutarse en su unidad de procesamiento neuronal, lo que implica transformaciones de grafo y cuantizacion especificas del hardware que no se detallan en la model card. No se indica si el modelo conserva capacidades multimodales del base o si se ha recortado a texto puro durante la conversion.

## Capacidades

- Generacion de texto en modo instruct (derivado de `gemma-3-270m-it`).
- Clasificacion de texto y extraccion de datos estructurados, tareas para las que el modelo base fue explicitamente disenado.
- Fine-tuning rapido gracias a su tamano reducido (270M de parametros).
- Entrada y salida de texto unicamente segun la model card.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; la model card declara solo texto.

## Casos de uso

- Clasificacion de texto en el borde: el modelo puede ejecutarse en la NPU Torq de un SoC Astra SL2610 para categorizar tickets, correos o mensajes sin enviar datos a la nube, aprovechando su tamano de 270M para latencias bajas y consumo reducido.
- Extraccion de campos estructurados en dispositivos IoT: con un prompt de extraccion, el modelo puede convertir texto libre (formularios, notas, transcripciones) en JSON o pares clave-valor localmente en el dispositivo.
- Filtrado y enrutado de consultas en gateways edge: el modelo puede actuar como primer clasificador que decide si una peticion requiere un modelo mayor en la nube o puede resolverse localmente, reduciendo costes de inferencia remota.
- Fine-tuning especifico de dominio: al ser un modelo de 270M, es viable reentrenarlo con datasets pequenos para tareas verticales (soporte tecnico, normativa interna) y recompilarlo despues para Torq.
- Asistentes embebidos en dispositivos industriales: en entornos sin conectividad o con requisitos de privacidad, el modelo puede ofrecer respuestas guiadas y comandos estructurados sobre documentacion local.
- Prototipado rapido de pipelines de NLP en hardware Synaptics: los desarrolladores pueden validar la integracion con el runtime Torq y la NPU antes de escalar a modelos mayores o a productos en produccion.
- Moderacion o etiquetado previo en camaras y sensores: combinado con un pipeline de OCR o ASR en el mismo SoC, el modelo puede etiquetar el texto resultante antes de transmitirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo esta compilado para ejecutarse en la NPU Torq de los procesadores Synaptics Astra SL2610/SL2600, no en GPU.
- GPU recomendadas: no disponible. El artefacto Torq no esta pensado para GPUs NVIDIA/AMD; para ejecutar el modelo base en GPU habria que usar google/gemma-3-270m-it en su formato original.
- Compatibilidad con GPU de consumo: no disponible para este artefacto. El modelo base de 270M cabe holgadamente en cualquier GPU de consumo (incluso en CPU), pero esta variante concreta requiere el runtime Torq.
- Opciones de despliegue: runtime Torq sobre NPU Synaptics Astra SL2610/SL2600. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Synaptics/gemma-3-270m-it-torq | 270M | no disponible | gemma | Hugging Face (runtime Torq, NPU Synaptics) |
| google/gemma-3-270m-it | 270M | no disponible | gemma | Hugging Face (formato estandar) |
| Synaptics/gemma-3-270m-it | 270M | no disponible | gemma | Hugging Face (artefacto Synaptics) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones de contexto para contrastar con alternativas de otros fabricantes. La diferencia clave entre las tres entradas es el formato de despliegue: la variante `-torq` esta compilada para la NPU de Synaptics, mientras que el checkpoint de Google es el modelo original en formato estandar.

## Limitaciones y advertencias

- El artefacto esta ligado al runtime Torq y a la NPU de los procesadores Astra SL2610/SL2600; no es portable a GPU, CPU generica ni a otros aceleradores sin reconversion.
- La model card declara entrada y salida solo de texto, aunque el modelo base de Google se describe como multimodal; no queda claro si las capacidades multimodales se han recortado o simplemente no se exponen.
- No se especifican la longitud de contexto, los idiomas soportados ni los tipos de cuantizacion aplicados, lo que dificulta evaluar el impacto en calidad frente al modelo base.
- Al ser un modelo de 270M de parametros, la capacidad de razonamiento complejo, generacion larga y seguimiento de instrucciones es limitada en comparacion con modelos de mayor tamano; es adecuado para tareas acotadas, no para conversacion abierta de alta calidad.
- Riesgo de alucinacion inherente a modelos pequenos, especialmente en tareas de extraccion o clasificacion con entradas ambiguas; se recomienda validacion posterior en produccion.
- La licencia `gemma` impone las condiciones de uso de Google Gemma; es necesario revisar los terminos de la licencia Gemma antes de un uso comercial.
- El repositorio ocupa 4,9 GB para un modelo de 270M de parametros, lo que sugiere artefactos compilados de gran tamano o multiples variantes; conviene revisar el contenido del repo antes de integrarlo en un pipeline de despliegue.
- No hay benchmarks publicados en la informacion disponible, por lo que no se puede verificar el impacto de la cuantizacion en la calidad de salida.

## Enlaces

- Hugging Face: https://huggingface.co/Synaptics/gemma-3-270m-it-torq
- Modelo base (Synaptics): https://huggingface.co/Synaptics/gemma-3-270m-it
- Modelo base original (Google): https://huggingface.co/google/gemma-3-270m-it
- Synaptics AI Developer Zone: https://developer.synaptics.com/docs/sl/sl2600/introduction
- Synaptics AI Developer Zone (principal): https://developer.synaptics.com
- Astra Support Portal: https://synacsm.atlassian.net/servicedesk/customer/portal/543
- Synaptics (web corporativa): https://www.synaptics.com/
