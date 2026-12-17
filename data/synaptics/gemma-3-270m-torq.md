# Synaptics/gemma-3-270m-torq

## Resumen

`Synaptics/gemma-3-270m-torq` es una versión cuantizada y compilada del modelo Gemma 3 270M de Google, preparada por Synaptics para su despliegue sobre los procesadores de la serie Astra SL2610 con acelerador NPU Torq. El modelo original es un transformer de 270 millones de parámetros diseñado por Google para tareas acotadas (clasificación de texto, extracción de datos) con un coste computacional muy bajo y gran facilidad de ajuste fino.

La relevancia de esta variante radica en que no es un checkpoint entrenado desde cero, sino una conversión al formato y toolchain `torq` de Synaptics para inferencia en el borde (edge AI), lo que permite ejecutar el modelo en hardware embebido sin GPU dedicada. El repositorio ocupa 3,4 GB y declara relación `quantized` respecto a `Synaptics/gemma-3-270m`.

Conviene señalar que la model card contiene información parcial y algunas contradicciones (menciona "multimodal" en la descripción pero declara entrada y salida solo de texto, y cita licencia MIT en el cuerpo frente a `apache-2.0` en los metadatos), por lo que los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, variante `gemma3_text`) |
| Parametros totales | 270 millones (según nombre del modelo y model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizado para Torq NPU (esquema exacto no disponible) |
| Idiomas soportados | No disponible |
| Licencia | `apache-2.0` en metadatos; la model card cita MIT (contradicción) |
| Formato de pesos | Formato compilado `torq` para NPU (repositorio de 3,4 GB) |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 270M, un transformer denso de 270 millones de parámetros de Google. La model card describe la arquitectura como "ligera" y optimizada para ajuste fino rápido, orientada a tareas bien definidas como clasificación de texto y extracción de datos. No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO.

La innovación de esta variante concreta no está en el entrenamiento, sino en la compilación: Synaptics ha convertido los pesos al formato `torq` para ejecutarlos sobre el NPU de los procesadores Astra SL2610 (serie SL2600). No se detalla en la información disponible si se aplicó decodificación especulativa, atención lineal u otras optimizaciones de inferencia.

## Capacidades

- Generación de texto en entrada/salida textual (la model card declara Input: Text, Output: Text).
- Clasificación de texto y extracción de datos estructurados, tareas para las que el modelo está explícitamente diseñado.
- Ajuste fino rápido sobre tareas concretas, gracias a su tamaño reducido.
- Ejecución en hardware embebido con NPU Torq (procesadores Astra SL2610).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta soporte multilingüe ni capacidades de visión, audio o multimodalidad efectiva (pese a la mención aislada de "multimodal" en la descripción, la ficha técnica declara solo texto).

## Casos de uso

- Clasificación de texto en el borde: el modelo puede etiquetar documentos, correos o mensajes directamente en un dispositivo con procesador Astra SL2610, sin enviar datos a la nube, aprovechando su tamaño de 270M parámetros para inferencia de baja latencia.
- Extracción de datos estructurados: útil para convertir texto libre (formularios, tickets, facturas) en campos JSON o tablas en un flujo local de IoT industrial, donde el modelo se ajusta fino a un esquema concreto.
- Filtrado y enrutado de consultas: en un asistente embebido, el modelo puede decidir la intención del usuario y enrutar la petición a un servicio mayor o a una respuesta local, reduciendo llamadas a modelos grandes.
- Automatización de dispositivos IoT: integración en firmware de dispositivos conectados para interpretar comandos en lenguaje natural y clasificarlos en acciones predefinidas.
- Preprocesado en pipelines de datos: limpieza, etiquetado y normalización de registros en un gateway industrial antes de su envío a un sistema central.
- Prototipado rápido de tareas NLP: por su reducido tamaño y facilidad de ajuste, sirve para validar enfoques de clasificación o extracción antes de escalar a modelos mayores.
- Moderation local de contenido: clasificación de mensajes en aplicaciones de mensajería o foros ejecutada en el propio dispositivo para preservar la privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: procesadores Synaptics Astra SL2610 (serie SL2600) con NPU Torq, según la model card.
- VRAM estimada para inferencia: no disponible; el despliegue previsto es en NPU embebida, no en GPU.
- GPU recomendadas: no aplica para el formato `torq`; para el modelo Gemma 3 270M base en GPU, un modelo de 270M parámetros cabe holgadamente en cualquier GPU consumer (por debajo de 1 GB en FP16), aunque este dato no está confirmado en la información proporcionada.
- Cabe en consumer GPU: sí para el modelo base (estimación por tamaño), no aplica para la variante `torq`.
- Opciones de despliegue: toolchain Torq de Synaptics para NPU Astra; para el modelo base, frameworks estándar (llama.cpp, Ollama, vLLM) no están documentados en la información disponible para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Synaptics/gemma-3-270m-torq | 270M | No disponible | apache-2.0 / MIT (contradicción) | Hugging Face, formato torq |
| Gemma 3 270M (Google) | 270M | No disponible en esta ficha | Gemma Terms (no confirmado aquí) | Hugging Face |
| Qwen2.5-0.5B | 500M | No disponible en esta ficha | Apache 2.0 (no confirmado aquí) | Hugging Face |
| SmolLM2-135M | 135M | No disponible en esta ficha | Apache 2.0 (no confirmado aquí) | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a tamaño y disponibilidad.

## Limitaciones y advertencias

- Contradicción de licencia: los metadatos declaran `apache-2.0` mientras que la model card cita MIT. Verificar antes de uso comercial.
- Contradicción de modalidad: la descripción menciona "multimodal" pero la ficha técnica declara entrada y salida solo de texto.
- Riesgo de alucinación: inherente a modelos de 270M parámetros; su uso previsto es clasificación y extracción, no generación abierta fiable.
- Capacidad de contexto e idiomas no documentados; no asumir soporte multilingüe amplio.
- Dependencia de hardware: el formato `torq` está atado a los procesadores Astra SL2610; no es portable a GPU o CPU convencionales sin reconversión.
- Documentación incompleta: el tutorial de uso está anunciado como "futuro" en la model card.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en la información disponible.
- Repositorio con muy poca tracción (14 descargas, 0 likes) en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Synaptics/gemma-3-270m-torq
- Modelo compilado relacionado: https://huggingface.co/Synaptics/gemma-3-270m-it
- Synaptics AI Developer Zone: https://developer.synaptics.com/docs/sl/sl2600/introduction
- Synaptics (web corporativa): https://www.synaptics.com/
- Astra Support Portal: https://synacsm.atlassian.net/servicedesk/customer/portal/543
- Licencia MIT referenciada: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/mit.md
