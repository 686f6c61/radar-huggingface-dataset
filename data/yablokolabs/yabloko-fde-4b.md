# yablokolabs/Yabloko-FDE-4B

## Resumen

Yabloko-FDE-4B es un adaptador LoRA experimental desarrollado por Yabloko Labs sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su propósito es convertir un brief de negocio en inglés en un primer borrador de arquitectura de software: extrae el grupo de usuarios principal, el nombre del producto y las capacidades solicitadas, y un renderizador en Python incluido en el repositorio transforma ese plan validado en diagramas Mermaid editables de contexto y contenedores del sistema, junto con supuestos de diseño y preguntas para revisión.

El adaptador se entrenó con 216 ejemplos sintéticos y añade 4.866.048 parámetros sobre el modelo base de 4.000 millones de parámetros, con rango 8 en las proyecciones query, value y output. El repositorio contiene únicamente los pesos del adaptador en formato safetensors y requiere descargar por separado los pesos base. Su relevancia actual radica en que demuestra un caso de uso muy acotado de ajuste fino con LoRA: extracción estructurada de requisitos y generación de documentación arquitectónica reproducible, con una mejora medible frente al modelo base en una prueba pequeña de 20 briefs.

La licencia es Apache 2.0 y el idioma soportado es únicamente inglés. El modelo no valida estándares en vivo ni certifica diseños; el renderizador aplica patrones fijos de protocolos, almacenamiento y conexiones que deben confirmarse con un ingeniero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8, proyecciones query, value y output) sobre Qwen3-4B-Instruct-2507, transformer decoder-only |
| Parametros totales | 4.866.048 parámetros del adaptador; pesos base de Qwen3-4B-Instruct-2507 de aproximadamente 4.000 millones (no disponibles en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | El CLI de referencia limita el prompt a 4.096 tokens y la generación a 128 tokens; la ventana nativa del modelo base no está indicada en la información disponible |
| Tipos de cuantizacion | No disponible (el entrenamiento y la inferencia de referencia usan BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere los pesos base de Qwen3-4B-Instruct-2507 en BF16 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado a las proyecciones query, value y output de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El adaptador añade 4.866.048 parámetros entrenables sobre los pesos base congelados en BF16. El entrenamiento se realizó en una única NVIDIA L40S durante tres épocas, con batch size 8, learning rate máximo de 0,00015 y semilla 410. Solo los tokens de respuesta y el token de fin contribuyeron a la pérdida.

Los datos de entrenamiento consistieron en 216 ejemplos sintéticos generados por el propio repositorio (el generador `fde.py` incluye la instrucción de tarea, los casos ficticios de entrenamiento y las etiquetas de evaluación); no se usaron registros de clientes. La tarea es una extracción estructurada en JSON: grupo de usuarios principal, nombre del sistema y lista ordenada de capacidades entre un conjunto cerrado (web, móvil, API pública, base de datos, ficheros, jobs en segundo plano, integración externa, aprobación y notificaciones). El renderizador incluido convierte el plan validado en diagramas Mermaid de contexto y contenedores siguiendo las guías del modelo C4, con patrones fijos de protocolos, almacenamiento y conexiones. No se documenta RLHF, DPO ni innovaciones técnicas adicionales como decodificación especulativa.

## Capacidades

- Extracción estructurada de requisitos a partir de briefs de negocio en inglés: identifica grupo de usuarios, nombre de producto y capacidades solicitadas.
- Generación de salida JSON validada: el CLI de referencia comprueba los nombres contra la entrada y rechaza características desconocidas o repetidas.
- Generación de diagramas Mermaid de contexto y contenedores del sistema mediante el renderizador Python incluido, con guías del modelo C4.
- Generación de supuestos de diseño y preguntas de revisión asociadas al plan extraído.
- Ejecución local reproducible con Python 3.12 y GPU CUDA con soporte BF16.
- Modo de salida Markdown y modo JSON (`--json`) en el CLI de referencia.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni razonamiento extendido (etiquetas think) en la información disponible.
- Capacidad multilingüe limitada al inglés: no se declaran otros idiomas.

## Casos de uso

- Borrador inicial de arquitectura en consultoría técnica: a partir de un brief de negocio en inglés, el modelo extrae grupo de usuarios, producto y capacidades, y el renderizador produce diagramas Mermaid de contexto y contenedores listos para editar en la primera reunión de diseño.
- Documentación de requisitos en pipelines internos: el CLI puede ejecutarse sobre un directorio de briefs en formato texto y generar ficheros Markdown versionables en un repositorio, lo que permite revisar la evolución de supuestos de diseño mediante pull requests.
- Generación de preguntas de revisión para equipos de arquitectura: el plan validado incluye supuestos y preguntas que el equipo puede usar como checklist en revisiones de diseño, dado que el renderizador aplica patrones fijos de protocolos y conexiones que requieren confirmación ingenieril.
- Prototipado de herramientas de análisis de requisitos: el generador de datos `fde.py` y el script de verificación `verify.py` permiten reproducir el procedimiento y puntuar predicciones sin GPU, útil para investigadores que quieran replicar o extender el experimento con otros conjuntos de briefs.
- Clasificación y normalización de features en formularios de producto: la extracción con conjunto cerrado de capacidades (web, móvil, API, base de datos, ficheros, jobs, integración, aprobación y notificaciones) puede integrarse como paso previo a un estimador de esfuerzo o a un pipeline de priorización.
- Educación en ingeniería de software: los diagramas C4 generados sirven como ejemplo didáctico de contexto y contenedores a partir de un caso ficticio, con la salvedad de que el diseño no está validado.
- No se recomienda para atención al cliente, generación de código en producción ni tareas generales de texto, porque el adaptador está especializado en una única tarea de extracción y el repositorio documenta evaluaciones solo sobre esa tarea.

## Benchmarks y rendimiento

La model card publica una evaluación con 216 ejemplos sintéticos de entrenamiento y 20 briefs de prueba escritos por separado con nombres de producto no vistos. Ambos modelos usaron la misma instrucción de tarea, decodificación greedy y sin ejemplos en contexto. El match exacto exige todos los campos, incluido el orden de las características; un fallo de validación cuenta como error en todos los campos.

| Comprobación | Qwen sin adaptador | Con adaptador |
|---|---:|---:|
| Pasa validación | 9/20 | 20/20 |
| Objeto JSON exacto | 0/20 | 12/20 |
| Actor (grupo de usuarios) | 9/20 | 20/20 |
| Nombre del sistema | 8/20 | 20/20 |
| Características ordenadas | 0/20 | 12/20 |

Un resultado adicional tuvo el conjunto correcto de características en distinto orden. Los errores comunes incluían almacenamiento o integraciones de terceros faltantes. La model card advierte que esta prueba mide la extracción bajo un único prompt y no establece que la arquitectura propuesta sea correcta, escalable, segura ni apta para producción.

## Requisitos de hardware

- VRAM estimada para el adaptador: despreciable (4,87 millones de parámetros en BF16, aproximadamente 10 MB); el requisito real lo marca el modelo base Qwen3-4B-Instruct-2507 de aproximadamente 4.000 millones de parámetros.
- GPU recomendadas para inferencia del conjunto base más adaptador: NVIDIA L40S (usada en el entrenamiento), A100, H100 o cualquier GPU CUDA con soporte BF16; el CLI de referencia exige una GPU CUDA compatible con BF16.
- Inferencia en GPU de consumo: el modelo base de 4.000 millones en BF16 ocupa del orden de 8 a 10 GB de VRAM, por lo que puede ejecutarse en tarjetas como RTX 4090 con holgura; en tarjetas de 8 GB sería necesario cuantizar el modelo base, cuantización que no está documentada en la información disponible.
- Opciones de despliegue: el repositorio aporta un CLI propio (`infer.py fde`) con salida Markdown o JSON y un script de verificación sin GPU (`verify.py fde`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el adaptador se carga PEFT sobre los pesos base descargados por separado con `hf download`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Límites prácticos del CLI: prompt limitado a 4.096 tokens y generación a 128 tokens.

## Comparativa con modelos similares

No hay modelos directamente comparables publicados en la información disponible: el adaptador está diseñado para una tarea muy concreta (extracción de briefs y generación de diagramas C4 en Mermaid) sobre un modelo base específico. La referencia más cercana es el propio modelo base sin adaptador.

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yabloko-FDE-4B (adaptador LoRA) | 4,87 M de adaptador sobre 4.000 M base | Prompt limitado a 4.096 tokens en el CLI de referencia; ventana nativa del base no disponible | 20/20 validación, 12/20 JSON exacto en 20 briefs | Apache 2.0 | Repositorio PEFT en Hugging Face; pesos base separados |
| Qwen/Qwen3-4B-Instruct-2507 (sin adaptador) | 4.000 M | No disponible en la información proporcionada | 9/20 validación, 0/20 JSON exacto, 0/20 características ordenadas | Apache 2.0 (según el modelo base citado) | Hugging Face |
| Otros adaptadores o modelos para extracción de requisitos y diagramas C4 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance muy reducido: el adaptador solo ha aprendido una tarea de extracción sobre 216 ejemplos sintéticos; no se documentan capacidades fuera de ese dominio.
- Evaluación pequeña: los resultados provienen de 20 briefs de prueba con un único prompt y decodificación greedy; no hay evaluación con otros prompts, temperaturas, longitudes ni dominios no vistos.
- Riesgo de alucinación en requisitos: el modelo puede omitir almacenamiento o integraciones de terceros, como muestran los errores comunes documentados; el CLI rechaza características desconocidas, pero no garantiza exhaustividad del brief.
- Validación arquitectónica no incluida: la model card advierte explícitamente de que el modelo no comprueba estándares en vivo ni certifica el diseño; el renderizador asume un único servicio principal y exige revisar flujos de datos, capacidad, límites de confianza, modos de fallo y despliegue por separado.
- Idioma: solo inglés; no hay soporte declarado para castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador debe cargarse con la versión fijada del modelo base Qwen3-4B-Instruct-2507 (commit cdbee75f17c01a7cc42f958dc650907174af0554) y se debe respetar la atribución indicada en NOTICE.
- Distribución: el repositorio contiene solo los pesos del adaptador; los pesos base se descargan por separado en el primer uso, y la documentación pide revisar el código fuente antes de ejecutarlo.
- Datos sensibles: la model card recomienda usar entradas sintéticas o aprobadas, dado que los briefs pueden contener información de negocio.
- Madurez: modelo experimental con 0 descargas y 0 likes en el momento de la consulta, creado el 29 de diciembre de 2026; conviene tratarlo como prototipo.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/yablokolabs/Yabloko-FDE-4B
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Sitio de Yabloko Labs: https://yablokolabs.com/
- Guía de diagramas de contenedores C4: https://c4model.com/diagrams/container
- Guía de notación C4: https://c4model.com/diagrams/notation
- Ejemplo generado (existe en el repositorio, ruta relativa): examples/fde.md
- Artefactos de evaluación en el repositorio (rutas relativas): base.json, adapter.json, results.json, LICENSE, NOTICE, infer.py, verify.py, train.py, fde.py, requirements.txt, examples/fde.txt, examples/workshop-flow.png
