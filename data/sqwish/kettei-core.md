# Sqwish/Kettei-Core

## Resumen

Kettei Core es un modelo de decisión (decision model) desarrollado por Sqwish, afinado a partir del modelo base IFM/K2-Horizon-3.7B. A diferencia de un modelo generativo convencional, su función es puntuar un conjunto de alternativas frente a una pregunta y un contexto, devolviendo la opción seleccionada junto con puntuaciones normalizadas para todas las opciones. Está pensado para tareas de enrutamiento, comprobación explícita de reglas y selección de herramientas, no para generación libre de texto.

El modelo cuenta con 5.058.255.360 parámetros (aproximadamente 5,06 mil millones) y utiliza la arquitectura propietaria K2HorizonForCausalLM, lo que exige ejecución de código personalizado mediante `trust_remote_code=True`. Se distribuye bajo la licencia kettei-community-model-license-1.0, con pesos en safetensors y un tamaño de repositorio de 10,1 GB (aproximadamente 10,12 GB en BF16). Su ventana de entrada de referencia está limitada a 4096 tokens por defecto, rechazando entradas más largas.

Su relevancia actual radica en que ofrece una interfaz de decisión estructurada y reproducible (con commit fijado y paquete de referencia `kettei`), orientada a integrarse en pipelines donde se necesita elegir entre opciones discretas con puntuaciones interpretables. No obstante, el propio autor advierte de que las puntuaciones son preferencias normalizadas entre las opciones ofrecidas, no probabilidades calibradas de corrección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (custom_code) |
| Parametros totales | 5.058.255.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens de entrada por defecto; entradas mas largas rechazadas |
| Tipos de cuantizacion | no disponible (referencia probada en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | kettei-community-model-license-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es K2HorizonForCausalLM, una implementación personalizada derivada del modelo base IFM/K2-Horizon-3.7B mediante fine-tuning. El modelo requiere ejecución de código propio (`trust_remote_code=True`) y no emplea una plantilla de chat genérica: el paquete de referencia `kettei` proporciona el renderizador de decisión específico, que no puede sustituirse por una plantilla conversacional estándar. La ruta de referencia CUDA/BF16 fue probada con PyTorch 2.8.0+cu129 y Transformers 5.17.0 sobre una NVIDIA RTX 6000 Ada.

En cuanto al entrenamiento, el autor indica explícitamente que no se incluye un informe completo de datos ni de procedimiento de entrenamiento. El corpus asociado a ambos checkpoints aparece mencionado pero la información proporcionada queda truncada, por lo que no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Puntuación de alternativas: recibe un contexto, una pregunta y una lista de opciones, y devuelve la opción elegida, su índice, las puntuaciones normalizadas de todas las opciones, los logits y el recuento de tokens de entrada.
- Selección de opciones discreta: diseñado para elegir entre un conjunto cerrado de alternativas (por ejemplo, colas de soporte, herramientas o reglas).
- Enrutamiento y comprobación de reglas: aplicable a routing de soporte y verificación explícita de reglas.
- Selección de herramientas (tool selection): puede usarse para decidir qué herramienta invocar en un flujo dado.
- Salida estructurada: el resultado se serializa a diccionario (`to_dict()`) con campos `choice`, `index`, `options`, `scores`, `logits` e `input_tokens`.
- Idioma: cobertura limitada al inglés según la model card.
- No genera explicaciones: la interfaz no produce justificaciones del razonamiento.
- No se documentan capacidades de visión, audio, modo thinking ni agentes multi-paso.

## Casos de uso

- Enrutamiento de tickets de soporte: dada una descripción de incidencia y una lista de colas (facturación, soporte técnico, envío), el modelo devuelve la cola más probable con puntuaciones. El ejemplo de la model card ilustra este caso con una entrada de 69 tokens y una puntuación de 0,973 para "Billing".
- Comprobación explícita de reglas: verificar si una solicitud cumple una condición frente a alternativas predefinidas (cumple/no cumple, categoría A/B/C), usando las puntuaciones como señal de preferencia.
- Selección de herramientas en pipelines: elegir entre un conjunto de funciones o APIs disponibles antes de ejecutar una acción, integrándose en un orquestador que consume la opción seleccionada.
- Clasificación de intenciones con contexto corto: al limitarse a 4096 tokens de entrada, encaja en flujos donde el contexto relevante es breve y el conjunto de etiquetas es fijo.
- Triaje previo a modelos generativos: usar Kettei Core como primera etapa de decisión para derivar la consulta a un modelo mayor o a un humano según la opción elegida.
- Evaluación de candidatos en sistemas de recomendación de acciones: puntuar alternativas de respuesta o siguientes pasos en un asistente, aprovechando los logits y las puntuaciones normalizadas como ranking.
- Control de calidad con revisión humana: aplicar umbrales sobre las puntuaciones para derivar casos ambiguos a revisión, dado que el autor recomienda evaluar reglas de abstención sobre datos reservados.

## Benchmarks y rendimiento

Resultados medidos por el autor en el corpus público Jev231 (231 casos, ejecución en M4 de 24 GiB, cuerpos en BF16 y readout en FP32):

| Modelo | Correctos / 231 | Precision | NLL (nats) | Brier | ECE10 |
|---|---:|---:|---:|---:|---:|
| Kettei Dot | 156 | 67,53 % | 0,7524 | 0,4118 | 0,0681 |
| Kettei Core | 198 | 85,71 % | 0,3711 | 0,2035 | 0,0496 |
| D3 Mini | 189 | 81,82 % | 0,4162 | 0,2402 | 0,0678 |

La diferencia de precisión entre Core y Mini es de +3,90 puntos, con un intervalo de confianza pareado exploratorio del 95 % de -1,30 a +9,09; los intervalos de NLL y Brier también incluyen el cero.

Resultados de la reconstrucción local del componente AA (5.588 peticiones / 7.227 preguntas por modelo, A100-SXM4-40GB, cero errores):

| Componente local AA y denominador | Dot | Core | D3 Mini |
|---|---:|---:|---:|
| Precision Omni, 600 | 11,50 % | 24,17 % | 34,50 % |
| Precision HLE, 513 | 18,13 % | 15,59 % | 11,89 % |
| Precision When2Call, 3.423 | 57,64 % | 62,02 % | 77,30 % |
| F1 macro WildGuard, 2.396 campos / 801 peticiones | 84,96 % | 91,74 % | 95,21 % |

En la muestra original fija DI-S12k (12.000 peticiones / 88.789 preguntas), Dot y Core obtuvieron 27,98 y 46,28 puntos bajo la fórmula histórica de skill-index 0.2.1; son puntos de índice, no porcentajes de precisión. El NLL macro por tarea / Brier / ECE10 fue de 1,1464 / 0,5513 / 0,1281 para Dot y 0,9476 / 0,4544 / 0,1023 para Core sobre 41 tareas elegibles. La reconstrucción local del AA difiere del benchmark AA oficial y no se reclama ningún índice AA.

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan aproximadamente 10,12 GB; el autor advierte de que el tamaño de los pesos no equivale al requisito de memoria en tiempo de ejecución, por lo que la VRAM real será superior (no se proporciona una cifra concreta).
- GPU de referencia: NVIDIA RTX 6000 Ada para la ruta CUDA/BF16; A100-SXM4-40GB para la reconstrucción del componente AA.
- GPU de consumo: la evaluación en M4 de 24 GiB completó todos los casos con BF16 y FP32, lo que sugiere que cabe en GPUs de consumo con al menos 24 GB, aunque no se detalla el hardware exacto de esa prueba.
- Despliegue: paquete de referencia `kettei` (wheel `kettei-0.1.0rc5-py3-none-any.whl` con extra `[torch]`), cargando el checkpoint por etiqueta de release (`v1.0`) o snapshot local verificado. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; el autor no realiza afirmaciones de latencia ni de calidad por tarea basadas en estas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision Jev231 | NLL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kettei Core | 5.058.255.360 | 4096 tokens | 85,71 % | 0,3711 | kettei-community-model-license-1.0 | Hugging Face |
| Kettei Dot | no disponible | no disponible | 67,53 % | 0,7524 | no disponible | Hugging Face (mismo autor) |
| D3 Mini | no disponible | no disponible | 81,82 % | 0,4162 | no disponible | no disponible |

No se dispone de datos de arquitectura, contexto ni licencia de Kettei Dot y D3 Mini más allá de los resultados de benchmark recogidos en la model card.

## Limitaciones y advertencias

- Las puntuaciones son preferencias normalizadas entre las opciones ofrecidas, no probabilidades calibradas de corrección ni de éxito de la acción.
- Cambiar el conjunto de opciones puede alterar todas las puntuaciones.
- La respuesta correcta puede no estar presente en la lista de opciones.
- La interfaz no genera explicaciones del razonamiento.
- El orden y la redacción de los candidatos, las entradas ambiguas y los ejemplos fuera de dominio deben evaluarse antes de usar el modelo en producción.
- Las reglas de abstención o revisión específicas de la aplicación requieren evaluación sobre datos reservados.
- La cobertura general de idiomas, la calibración universal y el rendimiento en hardware no probado no están establecidos; el modelo declara únicamente inglés.
- La ventana de entrada está limitada a 4096 tokens por defecto y rechaza entradas más largas.
- La licencia kettei-community-model-license-1.0 es de tipo "other"; deben revisarse sus términos para uso comercial.
- Requiere `trust_remote_code=True` por su arquitectura personalizada; conviene revisar el código suministrado antes de habilitarlo.
- Para reproducibilidad debe usarse el commit inmutable del checkpoint o un snapshot local verificado.
- No se incluye un informe completo de datos y procedimiento de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sqwish/Kettei-Core
- Licencia: https://huggingface.co/Sqwish/Kettei-Core/blob/main/LICENSE
- Wheel de referencia: https://huggingface.co/Sqwish/Kettei-Core/tree/main/artifacts
- Modelo base: IFM/K2-Horizon-3.7B (referenciado en la model card; no se proporciona URL directa)
