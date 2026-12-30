# saddam213/FLUX.3-image-klein-base-NPU2

## Resumen

FLUX.3-image-klein-base-NPU2 es una conversión del modelo de generación de imágenes por texto FLUX.3 Klein Base 6B de Black Forest Labs, adaptada para ejecutarse en las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. El autor de la conversión es el usuario saddam213, y el paquete de ejecución asociado es `TensorStack.FastFlowLM`, una biblioteca .NET.

No se trata de un modelo nuevo ni reentrenado: los pesos originales se han reempaquetado en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que se ejecutan en paralelo. El modelo resuelve la generación de imágenes a partir de texto en hardware de consumo con aceleración NPU, un nicho que hasta ahora dependía de GPU dedicadas o de ejecución en CPU con latencias altas.

Su relevancia es acotada pero clara: permite desplegar un modelo de difusión de 6.000 millones de parámetros en portátiles y equipos con Ryzen AI sin GPU discreta, a costa de quedar atado a un único runtime (.NET con `TensorStack.FastFlowLM`) y a una licencia comunitaria con restricciones geográficas y comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto a imagen (arquitectura exacta no disponible) |
| Parámetros totales | 6B (según el nombre del modelo base, FLUX.3 Klein Base 6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Repackaging a formatos de bloque para kernels NPU XDNA2 (tipos concretos no disponibles) |
| Idiomas soportados | No disponibles (el prompt de texto depende del codificador incluido) |
| Licencia | FLUX Kommunity License (licencia comunitaria de Black Forest Labs) |
| Formato de pesos | Formatos de bloque propietarios del runtime `TensorStack.FastFlowLM`; 11 archivos, 10,5 GB en total |

## Arquitectura y entrenamiento

El modelo base es FLUX.3 Klein Base 6B de Black Forest Labs, un modelo de difusión de 6.000 millones de parámetros para generación de imágenes a partir de texto. Esta ficha corresponde a una conversión: los pesos se han reempaquetado en los formatos de bloque que consumen los kernels de la NPU AMD XDNA2, e incluye los pesos del codificador de texto y del decodificador necesarios para la inferencia. No hay información disponible sobre la arquitectura interna detallada (tipo de transformer de difusión, mecanismo de atención, número de pasos de muestreo) ni sobre los datos de entrenamiento del modelo original (tokens, composición del dataset, uso de RLHF o DPO).

La innovación técnica de esta versión es exclusivamente de despliegue: la conversión permite ejecutar el modelo en las NPU integradas en los Ryzen AI 300 series y posteriores mediante el paquete .NET `TensorStack.FastFlowLM`, que lee directamente los archivos del repositorio configurando `FastFlowLMOptions.ModelPath`. No se ha añadido decodificación especulativa, atención lineal ni otras optimizaciones algorítmicas; el cambio es de formato y de backend de ejecución.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image), la única tarea declarada en la model card.
- Ejecución en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante `TensorStack.FastFlowLM`.
- Inferencia autocontenida: el repositorio incluye codificador de texto, decodificador, tokenizer y `model.config`.
- No se documentan capacidades de edición de imagen, inpainting, control por imagen de referencia ni generación de vídeo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe explícita; los idiomas soportados figuran como no disponibles.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Generación de ilustraciones en portátiles con Ryzen AI: el modelo se carga desde una carpeta local configurando `FastFlowLMOptions.ModelPath` y se ejecuta en la NPU integrada, sin necesidad de GPU discreta. Es adecuado porque el repackaging está hecho específicamente para los kernels XDNA2.
- Prototipado de ideas visuales en equipos de oficina: un desarrollador puede generar bocetos a partir de descripciones de texto en un equipo con Ryzen AI 300, aprovechando que el repositorio es autocontenido (11 archivos, 10,5 GB) y no requiere descargar componentes adicionales.
- Pruebas de integración en aplicaciones .NET: al ser un paquete `TensorStack.FastFlowLM`, encaja en aplicaciones de escritorio Windows en C# o F# que necesiten generación de imágenes sin depender de servicios en la nube.
- Evaluación de rendimiento de NPU frente a GPU: permite comparar latencias de un modelo de difusión de 6B en XDNA2 frente a la misma tarea en GPU, útil para decidir arquitecturas de despliegue en flotas de portátiles.
- Generación de recursos gráficos internos no comerciales: para equipos que cumplan la FLUX Kommunity License, se pueden generar fondos, iconos o ilustraciones de apoyo en local, evitando enviar prompts a servicios externos.
- Docencia y experimentación con runtimes .NET: sirve como ejemplo práctico de cómo un modelo de difusión se reempaqueta para un backend NPU y se consume desde código gestionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad de imagen (FID, CLIP score), ni latencias, ni throughput de generación por imagen.

## Requisitos de hardware

- Hardware obligatorio: NPU AMD XDNA2, presente en procesadores Ryzen AI 300 series y posteriores.
- VRAM estimada: no disponible. El modelo se ejecuta en NPU, no en GPU, y la model card no indica el consumo de memoria del sistema ni de la NPU.
- GPU recomendadas: no aplica; el modelo no está pensado para ejecutarse en GPU y no funciona en otros runtimes según la propia model card.
- Cabe en GPU de consumo: no, porque el formato de pesos es específico de los kernels NPU de `TensorStack.FastFlowLM`.
- Opciones de despliegue: únicamente `TensorStack.FastFlowLM` (.NET), configurando `FastFlowLMOptions.ModelPath` con la carpeta del repositorio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.3-image-klein-base-NPU2 (esta conversión) | 6B | No disponible | Sin benchmarks publicados | FLUX Kommunity License | Hugging Face, 0 descargas, 0 likes |
| black-forest-labs/flux-3-image-klein-base (original) | 6B | No disponible | No disponible en esta ficha | FLUX Kommunity License | Hugging Face (repositorio oficial) |
| FLUX.3 Klein Base 6B en formato GGUF o safetensors para GPU | 6B | No disponible | No disponible en esta ficha | FLUX Kommunity License | No disponible en la información proporcionada |

La comparativa se limita al modelo original y a su conversión, porque la información disponible no incluye otros modelos de la misma categoría con datos verificables. La diferencia práctica entre el original y esta conversión es el backend de ejecución: el original está pensado para runtimes de difusión convencionales, mientras que esta versión solo funciona en NPU XDNA2 con `TensorStack.FastFlowLM`.

## Limitaciones y advertencias

- Restricción geográfica explícita: la model card prohíbe la descarga, acceso o uso por parte de personas ubicadas o residentes en el Estado de California (Estados Unidos) o en el Reino Unido, citando la California Assembly Bill 853 y la Senate Bill 1000. Es una restricción del autor de la conversión que debe verificarse antes de cualquier despliegue.
- Licencia FLUX Kommunity License: el uso comercial está limitado por la licencia; hay que leer el texto incluido en el repositorio y en `model.config` antes de usar el modelo en producción.
- Dependencia total del runtime: el modelo no funciona en otros runtimes distintos de `TensorStack.FastFlowLM`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de hardware: requiere NPU AMD XDNA2 (Ryzen AI 300 series o posteriores); no se ejecuta en GPU ni en CPU según la documentación.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria y de informes de fallos.
- Sin benchmarks ni métricas de calidad: no hay datos publicados de fidelidad de imagen, latencia ni consumo de memoria.
- Riesgo de alucinación visual: al ser un modelo de difusión de texto a imagen, puede generar contenido incoherente o no solicitado; no hay datos sobre filtros de seguridad en esta conversión.
- Idiomas no documentados: no se especifica qué idiomas entiende el codificador de texto incluido.
- Conversión no oficial: el autor declara que es una conversión de pesos y que todos los derechos quedan en manos de los autores originales; no hay garantía de soporte ni de actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saddam213/FLUX.3-image-klein-base-NPU2
- Modelo base original: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Licencia FLUX Kommunity License: https://huggingface.co/black-forest-labs/flux-3-image-klein-base/blob/main/LICENSE.md
