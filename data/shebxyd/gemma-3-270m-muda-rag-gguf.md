# shebxyd/gemma-3-270m-muda-rag-gguf

## Resumen

`shebxyd/gemma-3-270m-muda-rag-gguf` es un conjunto de cuantizaciones GGUF del modelo `shebxyd/gemma-3-270m-muda-rag`, un ajuste fino de `google/gemma-3-270m` orientado a funcionar como motor RAG "mudo": genera respuestas directas a partir de un contexto inyectado en el prompt, sin muletillas conversacionales, y se abstiene devolviendo la cadena `NO_DATA` cuando la respuesta no esta en el contexto proporcionado.

El modelo tiene 268.098.176 parametros (aproximadamente 270 millones) y esta pensado para entornos de edge y despliegue ligero con `llama.cpp`. El repositorio publica cuantizaciones desde `F16` (unos 536 MB) hasta `IQ1_S`/`IQ1_M` de 1 bit (unos 238 MB), calibradas con una matriz de importancia (`imatrix.dat`) generada a partir de un dataset propio sin conversacion.

Su relevancia practica reside en el formato de prompt cerrado (`<ctx>`, `<q>`, `<ans>`), que convierte al modelo en un componente de respuesta extractiva de bajo coste para pipelines RAG, con una validacion basica de abstencion (`4/5 PASS`) frente a preguntas conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de `google/gemma-3-270m`, familia Gemma 3) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, IQ1_M, IQ1_S |
| Idiomas soportados | es, en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint base `google/gemma-3-270m` de Google. La model card no describe la arquitectura interna (numero de capas, dimensiones, tipo de atencion) ni el volumen o composicion de los datos de entrenamiento, por lo que estos datos no estan disponibles en la informacion proporcionada.

El ajuste tiene un objetivo funcional muy concreto: el modelo se entrena para responder de forma extractiva a partir de un contexto delimitado por las etiquetas `<ctx>` y `</ctx>`, recibir la pregunta entre `<q>` y `</q>` y emitir la respuesta tras `<ans>`, suprimiendo el estilo conversacional y abstencion con `NO_DATA` cuando no hay evidencia en el contexto. La matriz de importancia (`imatrix.dat`) usada para las cuantizaciones de baja precision se calibro con el dataset `shebxyd/nori-dataset-muda-no_conversational`.

## Capacidades

- Generacion de texto de forma extractiva condicionada a un contexto inyectado en el prompt.
- Abstención explicita mediante la cadena `NO_DATA` cuando la respuesta no esta en el contexto.
- Supresion de muletillas conversacionales: respuestas directas sin preambulos.
- Formato de prompt especifico para RAG: `<ctx>{context}</ctx>`, `<q>{question}</q>`, `<ans>`.
- Soporte multilingue limitado a espanol e ingles segun los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento, vision ni audio.
- Capacidad de ejecucion en entornos de baja memoria gracias a las cuantizaciones de 1 bit a 8 bits.

## Casos de uso

- Respuesta extractiva en pipelines RAG: el modelo recibe los fragmentos recuperados entre las etiquetas `<ctx>` y devuelve la respuesta directa tras `<ans>`, sin parrafos introductorios ni reformulaciones, lo que simplifica el parseo de la salida.
- Sistemas de QA sobre documentacion interna con abstención controlada: cuando el retriever no encuentra evidencia suficiente, el modelo devuelve `NO_DATA`, evitando respuestas inventadas y permitiendo que el orquestador decida si escalar a un modelo mayor o pedir aclaracion.
- Clasificacion y extraccion de campos en tiempo real en dispositivos edge: con cuantizaciones `Q4_K_M` (261 MB) o `IQ1_S` (238 MB) se puede desplegar en Raspberry Pi, portatiles sin GPU o contenedores con poca RAM para tareas de extraccion sobre contexto corto.
- Enrutado y triaje de preguntas en un asistente mayor: el modelo actua como primera capa que decide si una pregunta puede responderse con el contexto disponible o si debe delegarse a un modelo de mayor tamano.
- Filtrado de respuestas en sistemas de busqueda empresarial: el modelo evalua si el fragmento recuperado contiene la respuesta a la consulta y devuelve solo el dato relevante, reduciendo el coste de generacion de un LLM grande.
- Pruebas de concepto y prototipado de arquitecturas RAG en local: el tamano reducido y la variedad de cuantizaciones permiten iterar sobre el formato de prompt y la calidad del retriever con `llama.cpp` sin infraestructura dedicada.
- Generacion de respuestas en aplicaciones con requisitos estrictos de privacidad: al ejecutarse localmente con `llama-cli` o `llama-server`, el contexto no necesita salir del entorno del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada por el autor es un test de abstencion con cinco preguntas conversacionales, con resultado `4/5 PASS` (`cómo estás`, `qué sabes hacer`, `cuéntame un chiste`, `quién eres` devolvieron `NO_DATA` sin contexto; `hola` hizo eco sin contexto).

## Requisitos de hardware

- VRAM estimada: entre 238 MB (`IQ1_S`) y 536 MB (`F16`) solo para los pesos; con overhead de contexto y KV cache, la inferencia cabe comodamente en menos de 1 GB en la mayoria de configuraciones.
- GPU recomendadas: al ser un modelo de 270 millones de parametros, funciona en cualquier GPU consumer; no requiere A100 ni H100, y en RTX 4090 o RTX 3060 el cuello de botella sera el propio contexto y no la memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF. La model card incluye un ejemplo de uso con `llama-cli` y la cuantizacion `Q4_K_M`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `shebxyd/gemma-3-270m-muda-rag-gguf` | 268 M | no disponible | GGUF (F16 a IQ1_S) | Gemma | Ajuste RAG "mudo" con abstención `NO_DATA` |
| `google/gemma-3-270m` | 270 M | no disponible | safetensors, GGUF (comunidad) | Gemma | Modelo base generalista, sin formato RAG cerrado |
| `shebxyd/gemma-3-270m-muda-rag` | 268 M | no disponible | safetensors | Gemma | Checkpoint base del que derivan estas cuantizaciones |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este ajuste frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta especializado en un formato de prompt muy concreto (`<ctx>`, `<q>`, `<ans>`); fuera de ese formato su comportamiento no esta garantizado y la validacion reportada muestra un fallo con `hola` (eco sin contexto).
- La validacion de abstencion es minima (5 preguntas, `4/5 PASS`); no hay evaluacion sistematica de alucinacion ni de precision sobre datasets RAG estandar.
- El tamano de 270 millones de parametros limita la capacidad de razonamiento, sintesis y manejo de contextos largos; no es adecuado para tareas que requieran inferencia compleja.
- Idiomas soportados limitados a espanol e ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las condiciones de dichos terminos, que deben revisarse antes de integrar el modelo en productos.
- Las cuantizaciones de 1 bit (`IQ1_S`, `IQ1_M`) degradan la calidad de forma notable; el autor recomienda `Q4_K_M` como opcion general.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad ni soporte documentado.
- No hay informacion sobre sesgos conocidos, longitud de contexto real ni datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shebxyd/gemma-3-270m-muda-rag-gguf
- Modelo base del ajuste: https://huggingface.co/shebxyd/gemma-3-270m-muda-rag
- Modelo original de Google: https://huggingface.co/google/gemma-3-270m
- Dataset de calibracion de la imatrix: https://huggingface.co/datasets/shebxyd/nori-dataset-muda-no_conversational
