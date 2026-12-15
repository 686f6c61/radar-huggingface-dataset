# TestDAM2/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario TestDAM2 como parte de una practica de Fundamentos de Inteligencia Artificial Generativa de 2º DAM. El modelo original lo desarrolla Alibaba Cloud (equipo Qwen) y es un transformer decoder-only de 0,5B parametros (494.032.768 pesos segun los metadatos del Hub) con instrucciones afinadas para conversacion.

El repositorio ofrece dos variantes cuantizadas (Q4_K_M y Q8_0) generadas con llama.cpp y llama-quantize a partir del modelo original en formato F16. Su relevancia es practica: permite ejecutar un modelo conversacional en hardware muy modesto (el autor lo valida en una GTX 1650 con 15,87 GB de RAM), lo que resulta util para prototipado local, docencia y despliegues en el borde.

No es un modelo nuevo ni un fine-tuning: es una redistribucion cuantizada de Qwen2.5-0.5B-Instruct bajo licencia Apache 2.0, con la plantilla de chat incluida en el archivo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (generadas con llama-quantize) |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de aproximadamente 0,5B parametros. La model card del repositorio no aporta detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original de Qwen y no estan recogidos en esta ficha.

El proceso de adaptacion documentado consiste en descargar el modelo original de Hugging Face, convertirlo a GGUF F16 mediante llama.cpp y cuantizarlo con llama-quantize para producir las variantes Q4_K_M y Q8_0. Las herramientas empleadas fueron Python 3.12.10 y LM Studio (build f2451dc). La plantilla de chat queda embebida en el propio archivo GGUF, por lo que no es necesario configurarla por separado al cargarlo.

## Capacidades

- Generacion de texto conversacional en espanol e ingles con formato de chat (rol system/user/assistant).
- Seguimiento de instrucciones basicas, con calidad limitada por el tamano del modelo.
- Razonamiento sencillo y calculos aritmeticos elementales (el autor advierte de errores frecuentes).
- Generacion de codigo basica, sin garantia de correccion.
- Conversacion multi-turno dentro de la ventana de contexto del modelo original.
- Ejecucion local en CPU y GPU de gama baja mediante llama.cpp y LM Studio.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: cargar el GGUF en LM Studio o llama.cpp y disponer de un chatbot que responde en espanol e ingles sin depender de la nube, adecuado para pruebas de concepto y entornos sin conexion.
- Docencia y aprendizaje de cuantizacion: el repositorio documenta paso a paso la conversion a GGUF y la generacion de Q4_K_M y Q8_0, por lo que sirve como ejemplo reproducible en asignaturas de IA generativa.
- Despliegue en el borde con hardware limitado: con 397 MB (Q4_K_M) o 531 MB (Q8_0) de pesos, cabe en equipos con GTX 1650 o incluso solo CPU, util para demos en aula o dispositivos embebidos.
- Clasificacion y etiquetado de texto corto: generar etiquetas, resumenes de una frase o reescrituras de mensajes en espanol, tareas donde un modelo de 0,5B suele ser suficiente y el coste de inferencia es minimo.
- Generacion de respuestas plantilla en formularios o correos: redactar borradores breves a partir de un prompt estructurado, con revision humana posterior.
- Filtrado previo en pipelines de atencion al cliente: primera capa que responde consultas frecuentes o deriva al modelo grande cuando la confianza es baja, reduciendo coste y latencia.
- Pruebas de integracion de servidores compatibles con la API de OpenAI: el tag `endpoints_compatible` indica que el GGUF puede servirse con backends que exponen esa interfaz, util para validar pipelines antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor incluye una tabla de medicion propia en su equipo de validacion (Intel Core i5-10400F, NVIDIA GeForce GTX 1650, 15,87 GB de RAM, Windows 11 Pro):

| Modelo | RAM (MB) | Tokens/s | Aciertos |
|---|---|---|---|
| Q4_K_M | 806 | 64 | 4 |
| Q8_0 | 810 | 58 | 4 |

La columna "Aciertos" corresponde a una prueba basica de 4 preguntas; el autor no detalla el conjunto de evaluacion ni el criterio de correccion.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa 397 MB en disco y el autor mide 806 MB de RAM en ejecucion; Q8_0 ocupa 531 MB en disco y 810 MB de RAM en ejecucion.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre, incluidas GTX 1650, RTX 3050, RTX 4060 o superiores. Tambien funciona en CPU sola.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de gama baja o media; el autor lo valida en una GTX 1650.
- Opciones de despliegue: llama.cpp, LM Studio (comando `lms import qwen05-Q4_K_M.gguf --copy`), Ollama (importando el GGUF), y servidores compatibles con la API de OpenAI gracias al tag `endpoints_compatible`.
- Latencia y throughput: 64 tokens/s con Q4_K_M y 58 tokens/s con Q8_0 en el equipo de validacion del autor. No hay datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TestDAM2/Qwen2.5-0.5B-Instruct-GGUF | ~0,5B | No disponible | Apache 2.0 | GGUF (Q4_K_M, Q8_0) | Cuantizacion de Qwen2.5-0.5B-Instruct; es/en |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | No disponible | Apache 2.0 | safetensors | Modelo original; requiere conversion para llama.cpp |
| Qwen2.5-1.5B-Instruct | ~1,5B | No disponible | Apache 2.0 | safetensors/GGUF | Misma familia, mayor calidad a cambio de mas recursos |
| Llama 3.2 1B Instruct | ~1,2B | No disponible | Llama 3.2 Community License | GGUF/safetensors | Alternativa de tamano similar; licencia con restricciones comerciales |

Los datos de contexto y benchmarks de los modelos comparados no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Modelo pequeno (0,5B): el propio autor advierte de errores en calculos, generacion de codigo y seguimiento de instrucciones; las pruebas realizadas son basicas y no garantizan respuestas correctas.
- Riesgo de alucinacion elevado en preguntas facticas o de conocimiento extenso.
- La ventana de contexto no se documenta en el repositorio; conviene consultar la model card del modelo original antes de usarlo con entradas largas.
- Soporte multilingue limitado a espanol e ingles segun los tags; el rendimiento real en espanol no esta medido en la informacion disponible.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking; no asumir su disponibilidad.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige mantener avisos de copyright y el texto de la licencia.
- Repositorio de practica academica con 0 likes y 345 descargas: no hay mantenimiento ni soporte garantizado.
- Las mediciones de rendimiento provienen de un unico equipo (GTX 1650, i5-10400F) y una prueba de 4 preguntas; no son representativas de cargas de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TestDAM2/Qwen2.5-0.5B-Instruct-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- llama.cpp (conversion y cuantizacion): https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai
