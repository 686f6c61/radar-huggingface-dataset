# sharah/pocket-llama-qwen25-1.5b

## Resumen

Pocket Llama: Qwen2.5 1.5B es un paquete de inicio rapido para Windows que distribuye los pesos GGUF Q4_K_M sin modificar del modelo Qwen2.5-1.5B-Instruct, publicado por el equipo Qwen. No es un modelo entrenado desde cero ni un chatbot alojado: es una receta de despliegue local que combina el binario `llama.cpp` para Windows, un lanzador (Pocket Llama Portable) y el fichero GGUF cuantizado de 1,12 GB.

El modelo subyacente, Qwen2.5-1.5B-Instruct, es un transformer decoder-only de 1.777 millones de parametros (1,5B nominales) con licencia Apache 2.0, orientado a generacion de texto conversacional. Su relevancia radica en que permite ejecutar un asistente de chat completamente offline en un PC Windows sin token de Hugging Face, sin API de pago y sin conexion a Internet una vez instalados los ficheros.

El repositorio tiene 137 descargas y 0 likes en el momento de la consulta, y su model card describe explicitamente que las pruebas realizadas son un smoke test funcional (verificacion de que el servidor arranca y responde a una pregunta de recuperacion de un dato ficticio), no un benchmark de velocidad, calidad o multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en la configuracion del lanzador Pocket Llama (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens segun documentacion de Qwen; no verificado en este repositorio) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base Qwen ofrece otras cuantizaciones GGUF en su repositorio oficial |
| Idiomas soportados | no disponible en este repositorio (Qwen2.5 declara soporte multilingue en su model card oficial, no verificado aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `qwen2.5-1.5b-instruct-q4_k_m.gguf`, 1,12 GB) |

## Arquitectura y entrenamiento

Este repositorio no introduce entrenamiento nuevo: redistribuye los pesos Qwen2.5-1.5B-Instruct ya publicados por el equipo Qwen, cuantizados a Q4_K_M en formato GGUF para su uso con `llama.cpp`. La arquitectura subyacente es un transformer decoder-only de 1,5B parametros con atencion causal estandar, instruido mediante fine-tuning supervisado y alineacion por preferencias segun la documentacion oficial de Qwen2.5 (no se detallan en este repositorio el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO).

La innovacion practica de este paquete no es algoritmica, sino de empaquetado: un lanzador `Start Local AI.cmd` que arranca `llama-server.exe` con el GGUF colocado junto al binario y expone un chat local en `http://127.0.0.1:8080`, con el servidor ligado a loopback para uso personal. El autor documenta un hash SHA-256 esperado del fichero GGUF (`6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e`) para verificar la integridad de la descarga.

## Capacidades

- Generacion de texto conversacional en formato chat (etiquetas de rol de Qwen2.5).
- Recuperacion de informacion del prompt: el smoke test documentado demuestra que el modelo devuelve un codigo ficticio (`BIRCH42`) cuando se le proporciona en el contexto.
- Capacidad de abstenerse cuando falta el dato: el test pide responder `NOT GIVEN` si el hecho no esta en el contexto (el autor no reporta el resultado de esa variante).
- Ejecucion completamente offline una vez instalados los ficheros, sin cuenta ni token de Hugging Face.
- Servidor HTTP local compatible con endpoints de chat (`endpoints_compatible` en los tags del Hub).
- Soporte de notas personales mediante un companion opcional que anade notas en tiempo de respuesta, sin reentrenar el modelo.
- No se documentan en este repositorio capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; el modelo base Qwen2.5-1.5B-Instruct si declara soporte de function calling en su model card oficial.

## Casos de uso

- Chat local offline en Windows: el caso principal del repositorio; un usuario ejecuta `Start Local AI.cmd` y conversa con el modelo en `127.0.0.1:8080` sin conexion a Internet ni API de pago.
- Asistente personal con notas en USB: el companion opcional guarda notas en un dispositivo USB y las reinyecta en el prompt en sesiones posteriores, util para consultar recordatorios personales sin subir datos a la nube.
- Prototipado de aplicaciones conversacionales sin coste de API: el servidor local expone endpoints compatibles que permiten desarrollar clientes de chat contra `127.0.0.1` antes de migrar a un modelo mayor.
- Pruebas de integracion de `llama.cpp` en entornos Windows: el repositorio sirve como caso de referencia para validar que un binario `llama-server.exe` arranca, carga un GGUF Q4_K_M y responde correctamente.
- Educacion y demos de IA local: permite mostrar en un aula o taller como funciona un LLM cuantizado en hardware de consumo, con verificacion de integridad por SHA-256.
- Verificacion de alucinacion en prompts cortos: el test de 30 segundos con `BIRCH42` y la variante `NOT GIVEN` sirven como comprobacion rapida de fidelidad al contexto antes de usar el modelo en tareas sensibles.
- Procesamiento de texto breve en equipos sin GPU dedicada: con 1,12 GB de pesos Q4_K_M, el modelo cabe en RAM y puede ejecutarse en CPU en portatiles Windows convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las pruebas realizadas son un smoke test funcional y no un benchmark de velocidad, calidad o multilingue.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,2-1,5 GB para el fichero Q4_K_M de 1,12 GB mas overhead de contexto (2.048 tokens configurados por el lanzador).
- GPU recomendadas: no disponible; el repositorio no especifica GPU objetivo y esta orientado a ejecucion en Windows con `llama.cpp`, que permite inferencia en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM libres (por ejemplo, GTX 1650, RTX 3050 o superiores); tambien funciona en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server.exe` en Windows), lanzador Pocket Llama Portable; el formato GGUF es compatible con Ollama y otras herramientas basadas en `llama.cpp`, aunque el repositorio solo documenta `llama-server.exe`.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Pocket Llama: Qwen2.5 1.5B (este repo) | 1,777B | 2.048 tokens (lanzador) | Apache 2.0 | GGUF Q4_K_M | Paquete de despliegue Windows offline; pesos sin modificar |
| Qwen/Qwen2.5-1.5B-Instruct-GGUF | 1,777B | hasta 32.768 tokens (segun Qwen) | Apache 2.0 | GGUF (varias cuantizaciones) | Fuente oficial de los pesos; sin lanzador Windows |
| Qwen/Qwen2.5-1.5B-Instruct | 1,777B | hasta 32.768 tokens (segun Qwen) | Apache 2.0 | safetensors | Pesos completos para vLLM/TGI/transformers |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens (segun Meta) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con licencia no Apache |

## Limitaciones y advertencias

- El autor advierte que las pruebas son un smoke test y no un benchmark; no hay garantia de calidad, velocidad ni multilingue.
- La configuracion del lanzador limita el contexto a 2.048 tokens, muy por debajo de los 32.768 tokens que declara el modelo base; los prompts deben ser cortos.
- Riesgo de alucinacion: el propio test propuesto trata cualquier codigo inventado como fallo, lo que indica que el modelo puede fabricar datos si no estan en el contexto.
- No se documentan sesgos conocidos en este repositorio; deben consultarse los de Qwen2.5-1.5B-Instruct en su model card oficial.
- Idiomas soportados no disponibles en este repositorio; el autor no verifico capacidades multilingues.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el modelo base Qwen2.5-1.5B-Instruct debe citarse segun los terminos de Apache 2.0.
- El servidor debe mantenerse ligado a `127.0.0.1`; exponerlo en red sin autenticacion no esta recomendado por el autor.
- Nunca deben incluirse tokens de Hugging Face en el model card, el lanzador ni el repositorio, segun advierte el autor.
- El companion de notas anade informacion en tiempo de respuesta, no reentrena el modelo; las notas personales no se incluyen en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sharah/pocket-llama-qwen25-1.5b
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Fichero Q4_K_M oficial: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/blob/main/qwen2.5-1.5b-instruct-q4_k_m.gguf
- Lanzador Pocket Llama Portable: https://github.com/Shahal806/pocket-llama-portable
- Licencia Apache 2.0: https://huggingface.co/sharah/pocket-llama-qwen25-1.5b/blob/main/LICENSE
