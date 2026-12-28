# SlawekLn/PLLuM-12B-chat-2512-Q6_K-GGUF

## Resumen

PLLuM-12B-chat-2512-Q6_K-GGUF es una cuantizacion en formato GGUF del modelo CYFRAGOVPL/PLLuM-12B-chat-2512, un modelo de lenguaje de ~12.250 millones de parametros orientado a generacion de texto en polaco. La conversion la ha publicado el usuario SlawekLn el 28 de diciembre de 2026 mediante el espacio GGUF-my-repo de ggml.ai, que ejecuta llama.cpp para producir el fichero `pllum-12b-chat-2512-q6_k.gguf`.

El modelo base pertenece a la familia PLLuM (Polish Large Language Model), un proyecto polaco de modelos abiertos de gran escala. Esta variante emplea cuantizacion Q6_K, lo que reduce el repositorio a 10,1 GB y permite ejecutar inferencia en CPU o GPU consumer sin necesidad de infraestructura de datacenter. Es relevante porque facilita el despliegue local y en entornos con recursos limitados de un modelo conversacional especificamente entrenado para polaco, con licencia Apache 2.0.

Al tratarse de un derivado cuantizado, no aporta cambios arquitectonicos propios: hereda la arquitectura del modelo base, y su interes practico reside en la portabilidad del formato GGUF y en la compatibilidad con llama.cpp, llama-server y herramientas derivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base CYFRAGOVPL/PLLuM-12B-chat-2512) |
| Parametros totales | 12.247.782.400 (12,25 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de model card usa `-c 2048`) |
| Tipos de cuantizacion | Q6_K (GGUF) |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La ficha disponible no describe la arquitectura interna del modelo: se trata de una conversion de pesos a GGUF mediante llama.cpp y el espacio GGUF-my-repo, sin informacion sobre tipo de transformer, atencion, datos de entrenamiento, numero de tokens ni fases de RLHF/DPO. Todos esos detalles corresponden al modelo base `CYFRAGOVPL/PLLuM-12B-chat-2512`, cuya model card no se incluye en la informacion proporcionada.

La unica transformacion aplicada es la cuantizacion a Q6_K, un esquema de 6 bits con cuantizacion de los tensores de atencion y FFN que conserva aproximadamente el 82-84 % del peso original en bits y reduce considerablemente el tamano frente a FP16. El fichero resultante ocupa 10,1 GB en el repositorio.

## Capacidades

- Generacion de texto en polaco orientada a conversacion (variante `chat`).
- Razonamiento y respuestas a instrucciones, segun la naturaleza del modelo base conversacional.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo polaco declarado en los metadatos; no se confirma otros idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Atencion al cliente en polaco: el modelo puede gestionar conversaciones multi-turno para empresas que operen en Polonia y necesiten desplegar un asistente local sin enviar datos a terceros, ejecutandolo con llama-server.
- Generacion de contenido editorial: redaccion de articulos, resúmenes y borradores en polaco para redacciones o equipos de marketing que prioricen privacidad y ejecucion on-premise.
- Procesamiento de documentos internos: clasificacion y extraccion de informacion de textos administrativos en polaco en entornos con restricciones de soberania de datos, gracias a la licencia Apache 2.0 y al formato GGUF portable.
- Integracion en aplicaciones de escritorio: distribucion de un asistente textual empaquetado con llama.cpp en herramientas de escritorio para usuarios polacos, con un fichero de 10,1 GB.
- Prototipado de investigacion en PLN: evaluacion de modelos polacos en entornos academicos con CPU o GPUs consumer, sin depender de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: uso de esta variante Q6_K para medir la perdida de calidad frente a pesos FP16 del modelo base en tareas de generacion en polaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 10-11 GB para el fichero Q6_K (10,1 GB de pesos) mas la memoria de contexto y KV cache (con `-c 2048` el peso adicional es modesto).
- GPU recomendadas: RTX 4080/4090 (16-24 GB), A100 40/80 GB, H100, L40S; tambien cabe en GPUs de 12 GB ajustando el contexto.
- GPU consumer: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en Apple Silicon con memoria unificada de 16 GB o superior.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y otros runtimes compatibles con GGUF; vLLM y TGI no consumen GGUF de forma nativa sin conversion adicional.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: no se proporcionan datos de otros modelos polacos comparables n this fuente. La comparativa mas directa es frente al propio modelo base `CYFRAGOVPL/PLLuM-12B-chat-2512` en FP16 (mayor precision, mayor tamano) y frente a otras cuantizaciones (Q4_K_M, Q5_K_M, Q8_0) del mismo base, cuya existencia no se confirma en los datos.

## Limitaciones y advertencias

- Solo se declara soporte de polaco; las respuestas en castellano u otros idiomas pueden ser deficientes.
- Al ser una cuantizacion Q6_K, existe perdida de precision frente a los pesos originales, con posible degradacion en tareas sensibles (matematicas, razonamiento largo).
- La model card no documenta sesgos, alucinaciones ni evaluaciones de seguridad; debe evaluarse antes de uso en produccion.
- El contexto maximo no se especifica; el ejemplo de la model card usa `-c 2048`, por lo que conviene verificar la ventana real en el modelo base.
- La fecha de creacion y actualizacion es del 28 de diciembre de 2026, con 0 descargas y 0 likes: no hay evidencia publica de uso o validacion comunitaria.
- La licencia Apache 2.0 consta en los metadatos; conviene verificar que coincide con la del modelo base y con cualquier restriccion adicional del proyecto PLLuM.
- No se especifica el tipo de cuantizacion de los tensores de atencion o si se uso imatrix; no se garantiza compatibilidad con todas las versiones de llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlawekLn/PLLuM-12B-chat-2512-Q6_K-GGUF
- Modelo base: https://huggingface.co/CYFRAGOVPL/PLLuM-12B-chat-2512
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
