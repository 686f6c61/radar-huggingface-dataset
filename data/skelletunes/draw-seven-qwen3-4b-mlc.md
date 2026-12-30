# Skelletunes/draw-seven-qwen3-4b-MLC

## Resumen

draw-seven-qwen3-4b-MLC es una conversion a formato MLC-LLM (cuantizacion q4f16_1) del modelo Skelletunes/draw-seven-qwen3-4b, un fine-tuning de Qwen3-4B orientado a Magic: The Gathering y publicado bajo licencia Apache 2.0. El modelo lo mantiene el usuario Skelletunes y su proposito es ejecutarse en el navegador mediante WebLLM, lo que permite inferencia local en cliente sin servidor.

Se trata de un transformer denso de aproximadamente 4.000 millones de parametros derivado de la familia Qwen3, aunque la model card del repositorio no detalla la arquitectura, el contexto ni los datos de entrenamiento especificos del fine-tuning. Su relevancia practica radica en que los pesos empaquetados con la libreria de modelos de mlc-ai/Qwen3-4B-q4f16_1-MLC permiten desplegar un asistente especializado en reglas y cartas de Magic en entornos web y edge con solo 2,3 GB de pesos en disco.

El repositorio fue creado el 30 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes, por lo que se trata de un artefacto recien publicado y sin validacion comunitaria aparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B; detalles de la model card no disponibles) |
| Parametros totales | Aproximadamente 4.000 millones (segun nombre del modelo base Qwen3-4B); no disponible en la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16_1 (4 bits con activaciones en fp16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC-LLM (compilado para WebLLM / mlc-llm); tamano del repo 2,3 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del fine-tuning original ni la composicion de sus datos de entrenamiento. La unica informacion tecnica disponible es que los pesos se han cuantizado a q4f16_1 siguiendo el formato de MLC-LLM y que reutilizan la libreria de modelos de mlc-ai/Qwen3-4B-q4f16_1-MLC para su carga en WebLLM. Esto implica que el grafo computacional y los metadatos de ejecucion corresponden a la arquitectura Qwen3-4B, que es un transformer denso con atencion de tipo grouped-query y soporte de razonamiento segun la familia Qwen3.

Al ser un derivado cuantizado de un modelo ya ajustado, no se ha publicado informacion sobre el corpus de preentrenamiento, el volumen de tokens, el numero de tokens del fine-tuning especifico ni si se aplico RLHF, DPO u otro metodo de alineacion. Tampoco hay documentacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal en este repositorio.

## Capacidades

- Generacion de texto en general, heredada de la base Qwen3-4B.
- Especializacion tematica en Magic: The Gathering, indicada por el tag `magic-the-gathering` y por el nombre del modelo base draw-seven-qwen3-4b (la model card no detalla que tareas concretas cubre).
- Puede ejecutarse en el navegador via WebLLM sobre mlc-llm.
- Razonamiento y etiquetas think: Qwen3 admite modo de razonamiento, aunque la model card de este repositorio no documenta si el fine-tuning lo conserva.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado en Hugging Face).
- Vision o audio: no disponibles.

## Casos de uso

- Asistente web de reglas de Magic: integrado en una aplicacion de navegador con WebLLM, el modelo puede responder consultas sobre reglas, turno y fases sin enviar datos a servidores externos, gracias a su cuantizacion q4f16_1 y al formato MLC.
- Construccion y consejo de mazos: podria usarse para sugerir cartas sinergicas y explicar decisiones de eleccion en una interfaz offline, aprovechando que los pesos ocupan 2,3 GB y se cargan en el navegador.
- Fichas y resumenes de cartas: como base para generar explicaciones de texto de cartas extraidas de una API externa, con la limitacion de que el contexto maximo no esta documentado.
- Demos educativas de IA en el cliente: es un ejemplo didactico de fine-tuning tematico desplegado en el navegador sin backend, util para talleres y experimentos de inferencia local.
- Prototipos de evaluacion de WebLLM: sirve para medir latencia y comportamiento de un modelo de 4B cuantizado en equipos de usuario con GPU integrada o discreta.
- Experimentacion en investigacion sobre robotics de modelos cuantizados: permite comparar el comportamiento de un fine-tuning antes y despues de cuantizar a q4f16_1 frente a los pesos en precision alta del modelo base.
- Chat de acompanamiento para partidas: integrarlo en una aplicacion de mesa virtual para responder preguntas durante una partida, siempre que se valide su fiabilidad en reglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,3 a 3 GB para la carga de los pesos q4f16_1 de 2,3 GB, mas el espacio de contexto; no se dispone de cifras oficiales del autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, caben en GPU consumer de gama media (segun la documentacion generica de WebLLM para modelos de ~4B q4f16_1, requiere WebGPU).
- Cabe en GPU consumer: si, en tarjetas con WebGPU y al menos 4 GB de VRAM o memoria grafica compartida; no hay validacion publicada para modelos concretos.
- Opciones de despliegue: WebLLM en navegador via mlc-llm; para servidor, el runtime MLC-LLM; no se documenta soporte GGUF, vLLM, TGI ni Ollama en esta ficha.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Skelletunes/draw-seven-qwen3-4b-MLC | ~4B (no confirmado en model card) | No disponible | q4f16_1 (MLC) | Apache 2.0 | Fine-tuning tematico Magic, 0 descargas |
| Skelletunes/draw-seven-qwen3-4b | ~4B (no confirmado en model card) | No disponible | Pesos originales (formato no disponible) | Apache 2.0 | Modelo base del que deriva esta version |
| mlc-ai/Qwen3-4B-q4f16_1-MLC | ~4B | Segun Qwen3-4B (no disponible en esta ficha) | q4f16_1 (MLC) | Apache 2.0 segun Qwen3 | Libreria de modelos reutilizada |
| Qwen3-4B (modelo base general) | ~4B | No disponible en la informacion dada | Varios (no disponible) | Apache 2.0 segun Qwen3 | Base original de la familia |

## Limitaciones y advertencias

- La model card es minima: no documenta idiomas, contexto, datos de entrenamiento ni capacidades del fine-tuning. Cualquier uso en produccion requiere evaluacion propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- Riesgo de alucinacion alto en un modelo tematico de 4B: puede inventar reglas, nombres de cartas o interacciones no existentes en Magic.
- Sesgos: no documentados; se heredan los de Qwen3-4B y los del corpus de fine-tuning, que no se detalla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero es recomendable revisar las condiciones del modelo base Qwen3-4B y del dataset de fine-tuning (no disponibles en esta ficha).
- Al estar cuantizado a 4 bits, puede degradarse la precision en tareas de razonamiento o de reglas complejas frente a los pesos originales.
- No se especifica el maximo de contexto en esta version MLC; los prompts largos pueden fallar o truncarse segun el runtime.
- El formato MLC-LLM limita su uso a runtimes compatibles (WebLLM/MLC); no es directamente interoperable con vLLM, llama.cpp u Ollama sin reconversion.

## Enlaces

- Hugging Face: https://huggingface.co/Skelletunes/draw-seven-qwen3-4b-MLC
- Modelo base: https://huggingface.co/Skelletunes/draw-seven-qwen3-4b
- Libreria de modelos referenciada: https://huggingface.co/mlc-ai/Qwen3-4B-q4f16_1-MLC
- WebLLM: https://github.com/mlc-ai/web-llm (referencia mencionada en la model card)
- MLC-LLM: https://github.com/mlc-ai/mlc-llm (referencia mencionada en la model card)
