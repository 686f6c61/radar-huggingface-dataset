# simulacra-inc/chibi-llm

## Resumen

chibi-llm es un modelo de lenguaje conversacional en japones de 66,7 millones de parametros desarrollado por simulacra-inc. Se trata de un fine-tuning de llm-jp-3-150m-instruct3 (del proyecto LLM-jp) especializado en interpretar personajes: recibe una "character card" (una frase con nombre, edad, pronombre de primera persona, estilo de habla y gustos) junto con los ultimos cuatro intercambios de conversacion, y genera una respuesta coherente con ese personaje.

Su principal particularidad es que reduce el vocabulario original de 99.584 a 16.000 tokens, lo que permite empaquetar los pesos en formato int8 (71,3 MB) e int4 (42,1 MB) para ejecucion en navegador mediante el runtime propio chibi-runtime. El checkpoint completo en float32 ocupa 266,9 MB. Es relevante porque demuestra que un modelo conversacional de rol puede ejecutarse integramente en el cliente, sin servidor, con latencias de 16,1 ms por token en Chrome sobre un Apple M5.

La arquitectura subyacente es un transformer tipo Llama (herencia del modelo base), con licencia Apache 2.0 y soporte exclusivo del idioma japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (heredada de llm-jp-3-150m-instruct3) |
| Parametros totales | 66.728.448 (66,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el uso descrito contempla los ultimos cuatro intercambios |
| Tipos de cuantizacion | float32 (checkpoint), int8 (GGUF, 71,3 MB), int4 (GGUF, 42,1 MB) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), GGUF (int8 e int4, solo para chibi-runtime) |
| Vocabulario | 16.000 tokens (reducido desde 99.584 del modelo base) |
| Libreria | chibi-llm (Python), chibi-runtime (npm, navegador) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

chibi-llm parte de llm-jp-3-150m-instruct3, un transformer tipo Llama de 150 millones de parametros del proyecto LLM-jp. El fine-tuning reduce el vocabulario a 16.000 tokens, seleccionados parcialmente a partir de conteos de tokens sobre 200.000 frases de Wikipedia en japones (dataset wikimedia/wikipedia, version 20231101.ja, licencia CC BY-SA 4.0). Al recortar el vocabulario se conservan las filas de embedding y de salida correspondientes a los tokens mantenidos, lo que explica que el modelo final tenga 66,7 M de parametros frente a los 150 M del base.

El entrenamiento se realizo sobre conversaciones sinteticas de 40 personajes generadas por un LLM, ajustando el modelo para responder como cada personaje a partir de su character card y de los ultimos cuatro intercambios. No se menciona en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales. La innovacion tecnica destacable es la combinacion de vocabulario reducido y cuantizacion int8/int4 con un runtime propio para navegador (chibi-runtime), que permite ejecutar la inferencia en el cliente.

## Capacidades

- Generacion de texto conversacional en japones orientada a roleplay e interpretacion de personajes.
- Condicionamiento por character card: nombre, edad, pronombre de primera persona, estilo de habla y gustos se codifican en una frase que guia la respuesta.
- Gestion de contexto conversacional limitado a los ultimos cuatro intercambios.
- Generacion determinista (greedy) sin semilla y muestreo configurable con semilla: temperatura 0,7, top-k 50, top-p 0,9 y penalizacion de repeticion 1,1.
- Ejecucion en navegador mediante chibi-runtime (npm) con pesos int8 o int4, y en Python mediante el paquete chibi-llm.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Chatbots de personaje en navegador: el modelo puede cargarse con chibi-runtime (int8, 71,3 MB) y responder en el cliente sin backend, manteniendo la character card como contexto fijo y los ultimos cuatro turnos como historial.
- Prototipado rapido de experiencias de roleplay: el paquete Python chibi-llm incluye las tarjetas de los 40 personajes de entrenamiento y dos no vistos (H1, H2), lo que permite evaluar generalizacion a personajes nuevos sin reentrenar.
- Demos interactivas de bajo coste en webs estaticas: al ejecutarse en el navegador con cache local del archivo int8, no requiere infraestructura de servidor ni coste por token.
- Educacion y experimentacion con modelos pequenos: sirve como caso de estudio de reduccion de vocabulario (99.584 a 16.000 tokens) y cuantizacion agresiva en un transformer Llama.
- Aplicaciones offline o con requisitos de privacidad: al no enviar las conversaciones a un servidor, el modelo es adecuado para escenarios donde el dialogo no debe salir del dispositivo del usuario.
- Generacion de respuestas de personaje en japones para juegos o novelas visuales ligeras: el condicionamiento por tarjeta permite definir el tono y la personalidad de cada NPC con una sola frase.

## Benchmarks y rendimiento

La model card reporta la perdida (loss) en bits por caracter sobre las respuestas de 289 conversaciones reservadas del entrenamiento. Segun el autor, esta metrica mide la fidelidad al estilo de las conversaciones aprendidas, no la calidad de las respuestas.

| Modelo | 40 personajes | Mio (C01) | Otros 39 |
|---|---:|---:|---:|
| chibi-llm, vocabulario 16k | 1,67 | 1,65 | 1,68 |
| chibi-llm, vocabulario completo | 1,67 | 1,65 | 1,68 |
| llm-jp-3-150m-instruct3 (base) | 4,13 | 4,15 | 4,13 |

Rendimiento de inferencia: en Chrome sobre un Apple M5, el archivo int8 tarda 16,1 ms por token generado.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint float32 ocupa 266,9 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer; las versiones cuantizadas int8 (71,3 MB) e int4 (42,1 MB) reducen aun mas el requisito.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente, y el modelo esta pensado para ejecucion en CPU/navegador.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: paquete Python chibi-llm para inferencia local; chibi-runtime (npm) para navegador con los GGUF int8/int4. Los GGUF solo funcionan con chibi-runtime, no con llama.cpp ni Ollama.
- Latencia y throughput estimados: 16,1 ms por token en Chrome sobre Apple M5 con pesos int8 (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chibi-llm | 66,7 M | no disponible (4 intercambios en uso) | loss 1,67 bpc en conversaciones de personaje | Apache 2.0 | Hugging Face, npm, Python |
| llm-jp-3-150m-instruct3 | 150 M | no disponible | loss 4,13 bpc en la misma evaluacion | Apache 2.0 | Hugging Face |
| Otros modelos japoneses pequenos de chat | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa solo es posible con el modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria y tamano.

## Limitaciones y advertencias

- El modelo solo soporta japones; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- El contexto efectivo se limita a los ultimos cuatro intercambios, segun la descripcion de uso; no se especifica una longitud de contexto mayor.
- La evaluacion publicada mide fidelidad al estilo de las conversaciones de entrenamiento, no calidad, coherencia factual ni seguridad de las respuestas.
- Riesgo de alucinacion: al ser un modelo de 66,7 M de parametros entrenado para roleplay, no es fiable para tareas factuales, matematicas o de codigo.
- Sesgos: el entrenamiento usa conversaciones sinteticas de 40 personajes generadas por un LLM, lo que puede heredar sesgos del generador y de Wikipedia en japones; no se documenta analisis de sesgos.
- Los archivos GGUF solo funcionan con chibi-runtime; no son compatibles con llama.cpp, Ollama ni vLLM.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base llm-jp-3-150m-instruct3 tambien es Apache 2.0 y el dataset de Wikipedia es CC BY-SA 4.0, cuya atribucion debe tenerse en cuenta si se redistribuye.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simulacra-inc/chibi-llm
- Repositorio GitHub (codigo, entrenamiento y benchmarks): https://github.com/simulacra-inc/chibi-llm
- Runtime de navegador (GitHub): https://github.com/simulacra-inc/chibi-runtime
- Paquete npm chibi-runtime: https://www.npmjs.com/package/chibi-runtime
- Modelo base llm-jp-3-150m-instruct3: https://huggingface.co/llm-jp/llm-jp-3-150m-instruct3
- Dataset Wikipedia en japones: https://huggingface.co/datasets/wikimedia/wikipedia
