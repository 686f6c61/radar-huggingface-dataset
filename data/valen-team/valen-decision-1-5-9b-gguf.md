# Valen-Team/Valen-Decision-1.5-9B-GGUF

## Resumen

Valen-Decision-1.5-9B es un modelo de decisión multimodal (texto e imagen) desarrollado por Valen-Team, derivado del modelo base Qwen/Qwen3.5-9B mediante cuantización y adaptación para tareas de clasificación estructurada. A diferencia de un LLM generativo convencional, su propósito es responder preguntas tipadas —`choice`, `score`, `predicate` y `bbox`— devolviendo probabilidades por candidato o cajas delimitadoras en una única pasada de inferencia.

El modelo resuelve un problema concreto: convertir la evaluación de mensajes de cliente, la verificación de requisitos sobre imágenes y la identificación de acciones en vídeo en salidas estructuradas y deterministas, sin generar texto libre. Incorpora atención bidireccional por bloques y una cabeza de grounding para bounding boxes, lo que lo hace adecuado para pipelines de enrutamiento, moderación y control de calidad.

Esta ficha corresponde a la variante GGUF del modelo, pensada para su despliegue con el runtime personalizado de Valen (llama.cpp 0.2.0) en CPU x86-64. El repositorio ocupa 59,0 GB e incluye ficheros de texto en F32 y Q8_0 más un fichero de visión compartido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional por bloques y cabeza de grounding bbox (derivada de Qwen3.5-9B) |
| Parámetros totales | 7.948.259.117 (~7,95 mil millones) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantización | F32 y Q8_0 (texto); F32 para el fichero de visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime Valen llama.cpp 0.2.0); el modelo nativo está en transformers |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamaño del repositorio | 59,0 GB |
| Descargas / likes | 3.527 / 2 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y añade dos modificaciones principales: atención bidireccional por bloques y una cabeza de grounding para bounding boxes. El resultado es un modelo que, en un único forward pass, devuelve probabilidades para preguntas de tipo `predicate`, `choice` y `score`, y una caja delimitadora para cada pregunta `bbox`. Esta formulación elimina la generación autoregresiva de texto y produce salidas numéricas directamente consumibles por sistemas downstream.

Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, según indica la model card. El código de entrenamiento sí está disponible en el repositorio GitHub de Valen-Team, lo que permite ajustar el modelo con datos propios. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La variante GGUF se distribuye con un runtime propio (`valen-gguf-runtime-0.2.0`) que expone los endpoints `/v1/systemone` y `/v1/decisions`. La model card reporta diferencias máximas absolutas frente al modelo nativo en FP32 de 0,00025 (probabilidad) y 0,0031 (box) para F32, y de 0,00862 (probabilidad) y 0,0032 (box) para Q8_0, con un umbral de aceptación de 0,08.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo `choice` con probabilidades por candidato.
- Evaluación de imágenes frente a requisitos, con salida estructurada.
- Identificación de acciones en vídeo.
- Preguntas de tipo `predicate` (verificación booleana), `score` (puntuación numérica), `choice` (selección entre candidatos) y `bbox` (localización con caja delimitadora).
- Salida estructurada tipada (`image-text-to-typed-output`) en una sola pasada de inferencia.
- Soporte multimodal texto-imagen a través del fichero de visión (`vision-native-limits-F32.gguf`).
- Estado compartido (`shared-state`) entre preguntas de una misma petición.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del usuario y responde con una pregunta `choice` cuyas probabilidades indican la categoría más probable, permitiendo asignar el ticket al equipo correspondiente sin generar texto.
- Moderación y clasificación de sentimiento: con una pregunta `choice` de dos o más clases, se obtiene la distribución de probabilidad sobre el sentimiento del mensaje, útil para priorizar colas de atención.
- Cribado de imágenes de producto: mediante preguntas `predicate` y `bbox`, el modelo verifica si una imagen cumple requisitos (fondo, presencia de objeto, encuadre) y localiza el elemento relevante con una caja delimitadora.
- Etiquetado de vídeo: el modelo identifica acciones presentes en fotogramas o clips y devuelve etiquetas estructuradas, integrable en pipelines de indexación de contenido.
- Control de calidad en producción: preguntas `score` permiten puntuar automáticamente imágenes o textos frente a criterios numéricos, con umbrales configurables aguas abajo.
- Extracción de regiones de interés: la cabeza `bbox` devuelve coordenadas para cada pregunta de localización, útil en flujos de recorte automático o verificación visual.
- Despliegue en CPU sin GPU: el runtime GGUF permite servir el modelo en servidores x86-64 con AVX2/FMA/F16C/BMI2, adecuado para entornos donde no hay acelerador disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la comparación de fidelidad entre la variante GGUF y el modelo nativo en FP32:

| Fichero | Diferencia máx. probabilidad | Diferencia máx. box | Diferencia máx. confianza bbox |
|---|---:|---:|---:|
| F32 | 0,00025 | 0,0031 | 0,0021 |
| Q8_0 | 0,00862 | 0,0032 | 0,0071 |

El umbral de aceptación del release es de 0,08 en diferencia de probabilidad, y ambos ficheros lo cumplen con margen amplio.

## Requisitos de hardware

- VRAM/RAM para inferencia en Q8_0: aproximadamente 7,91 GiB para el fichero de texto, más 1,70 GiB si se usa el fichero de visión (unos 9,6 GiB en total).
- VRAM/RAM para inferencia en F32: 29,62 GiB para el fichero de texto, más 1,70 GiB de visión (unos 31,3 GiB en total).
- El runtime distribuido es para CPU Linux x86-64 (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2); el ejemplo de la model card usa `-ngl 0`, es decir, inferencia en CPU.
- No se documentan GPU recomendadas ni soporte de aceleración por GPU en la información proporcionada.
- Opciones de despliegue: runtime Valen GGUF 0.2.0 (`serve` con endpoints `/v1/systemone` y `/v1/decisions`); el modelo nativo se sirve con `transformers` mediante `model.predict`.
- Latencia y throughput: no disponibles. El ejemplo de despliegue usa `-c 4096 -b 4096 -ub 4096 -t 4 --parallel 1 --no-warmup`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a modelos de la misma categoría en la información proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-9B como base, pero no se detallan métricas comparativas con alternativas de clasificación multimodal o modelos de decisión.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-9B-GGUF | ~7,95B | No disponible | Apache 2.0 | GGUF | Clasificación estructurada multimodal, runtime propio |
| Qwen/Qwen3.5-9B | No disponible | No disponible | No disponible | No disponible | Modelo base del que deriva |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | Sin datos comparativos publicados |

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que dificulta evaluar sesgos y cobertura del dominio.
- No se documentan idiomas soportados; la model card no ofrece información sobre capacidades multilingües.
- El modelo está diseñado para responder preguntas tipadas, no para generación de texto libre; usarlo fuera de ese esquema puede producir resultados no significativos.
- La variante GGUF requiere el runtime propio de Valen (llama.cpp 0.2.0) y no es directamente compatible con servidores llama.cpp estándar ni con Ollama o vLLM según la información disponible.
- El runtime distribuido es solo para Linux x86-64; no se documentan builds para Windows, macOS ni ARM.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-9B.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades de clasificación pueden ser poco calibradas en dominios alejados de los datos de entrenamiento; la model card menciona políticas de incertidumbre en el Cookbook.
- El fichero de visión es compartido entre las variantes de texto F32 y Q8_0; no se documentan otras cuantizaciones de visión.
