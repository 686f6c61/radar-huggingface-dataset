# sc420/SmolLM2-360M-smasher-onnx

## Resumen

SmolLM2 360M Instruct smasher ONNX es una exportación a formato ONNX del modelo SmolLM2-360M-Instruct de HuggingFaceTB, preparada por el usuario sc420 para su ejecución en navegador mediante WebGPU. Se trata de una cuantización de 4 bits que introduce "smash inputs" empaquetados, un mecanismo propietario que agrupa en las entradas del grafo las escalas por capa, los saltos de RMSNorm y las desconexiones de residuales.

El modelo resuelve el problema de desplegar un LLM conversacional de 360 millones de parámetros directamente en el cliente, sin servidor, gracias a ONNX Runtime Web con aceleración WebGPU. El repositorio ocupa 0,2 GB e incluye el grafo `model.onnx`, los pesos externos `model.onnx.data`, el tokenizador para navegador y la plantilla de chat.

Es relevante porque demuestra una vía práctica de inferencia local en el navegador con un modelo pequeño pero instruido, bajo licencia Apache 2.0 y con una huella de memoria muy reducida, lo que facilita aplicaciones interactivas sin coste de servidor. No obstante, la documentación publicada es mínima y no incluye benchmarks ni detalles de entrenamiento propios de la exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, exportado a ONNX con inputs "smashed" (escalas por capa, saltos de RMSNorm y desconexiones de residuales empaquetados) |
| Parametros totales | 360 millones (modelo base SmolLM2-360M-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4 bits (cuantización WebGPU ONNX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + pesos externos `model.onnx.data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de 360 millones de parámetros, correspondiente a SmolLM2-360M-Instruct de HuggingFaceTB. Sobre ese modelo base, sc420 ha realizado una exportación a ONNX Runtime orientada a WebGPU con cuantización de 4 bits. La innovación de esta variante es el uso de "smash inputs": en lugar de exponer escalas de cuantización, parámetros de RMSNorm y conexiones residuales como tensores independientes, estos se empaquetan en las entradas del grafo, lo que simplifica la ejecución en el runtime web y reduce el número de operaciones gestionadas por el motor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos pertenecen a la model card del modelo original de HuggingFaceTB, que no se incluye en el repositorio. Tampoco se documenta el procedimiento exacto de cuantización ni la calibración aplicada.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla jinja incluida en el repositorio.
- Razonamiento básico y respuesta a instrucciones, heredados de SmolLM2-360M-Instruct.
- Generación de código y matemáticas elementales, limitada por el tamaño de 360 millones de parámetros.
- Ejecución en navegador con WebGPU mediante ONNX Runtime Web.
- Tokenización en cliente gracias a `tokenizer.json` y `tokenizer_config.json`.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- No se documentan capacidades de visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional embebido en una web: el modelo se ejecuta en el navegador del usuario con WebGPU, evitando enviar datos a un servidor y eliminando costes de inferencia en la nube.
- Prototipado rápido de chatbots en entornos sin backend: el repositorio de 0,2 GB se sirve como activos estáticos y el grafo ONNX se carga directamente en el cliente.
- Educación y demostraciones de IA en el navegador: permite mostrar el funcionamiento de un LLM cuantizado a 4 bits sin infraestructura GPU dedicada.
- Autocompletado o sugerencias de texto en formularios web: el modelo puede generar continuaciones cortas en local con baja latencia percibida al no haber salto de red.
- Filtrado y clasificación ligera de texto en cliente: con la plantilla de chat se pueden formular instrucciones cerradas para etiquetar contenido antes de enviarlo al servidor.
- Aplicaciones offline o de privacidad reforzada: al no requerir conexión con un servicio externo, encaja en escenarios donde el texto no debe salir del dispositivo.
- Evaluación de pipelines ONNX Runtime Web: sirve como referencia para medir rendimiento de WebGPU con un modelo pequeño antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de una cuantización de 4 bits de un modelo de 360 millones de parámetros, la huella de pesos ronda los 0,2 GB (tamaño del repositorio); la memoria adicional para el contexto y el runtime depende de la longitud de secuencia, no disponible.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (integrada o dedicada); no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, por tamaño; la viabilidad real depende del soporte WebGPU del navegador y del dispositivo.
- Opciones de despliegue: ONNX Runtime Web con WebGPU; también puede ejecutarse con ONNX Runtime en otros entornos, aunque el export está orientado a WebGPU.
- Latencia y throughput: no disponibles en la información proporcionada.
- Restricción de despliegue: mantener `model.onnx` y `model.onnx.data` juntos y no renombrar `.data` a `.onnx_data`, ya que el grafo exige ese nombre exacto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-smasher-onnx (este) | 360 M | No disponible | ONNX 4 bits | Apache 2.0 | Hugging Face (sc420) |
| SmolLM2-360M-Instruct | 360 M | No disponible | Safetensors | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| SmolLM2-135M-Instruct | 135 M | No disponible | Safetensors | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| SmolLM2-1.7B-Instruct | 1.7 B | No disponible | Safetensors | Apache 2.0 | Hugging Face (HuggingFaceTB) |

La diferencia principal frente al modelo base es el formato ONNX cuantizado a 4 bits con inputs empaquetados para WebGPU; frente a las variantes de 135 M y 1,7 B, este modelo mantiene el equilibrio de tamaño del 360 M con despliegue en navegador.

## Limitaciones y advertencias

- Modelo de 360 millones de parámetros: capacidad de razonamiento, código y matemáticas limitada en comparación con modelos de varios miles de millones.
- Riesgo de alucinación elevado en preguntas factuales, propio del tamaño y de la cuantización a 4 bits.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base en tareas sensibles a precisión.
- No se documentan los idiomas soportados; no hay garantía de buen rendimiento en castellano.
- No se documenta la longitud de contexto máxima; no debe asumirse una ventana larga.
- Requiere un navegador y dispositivo con soporte WebGPU; en entornos sin WebGPU la ejecución puede no ser viable.
- La documentación del repositorio es mínima y no incluye benchmarks ni detalles de calibración.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; no obstante, el autor no ofrece garantías sobre el modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Hugging Face: https://huggingface.co/sc420/SmolLM2-360M-smasher-onnx
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
