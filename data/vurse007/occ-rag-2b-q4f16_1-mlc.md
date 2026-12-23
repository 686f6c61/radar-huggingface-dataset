# vurse007/OCC-RAG-2B-q4f16_1-MLC

## Resumen

OCC-RAG-2B-q4f16_1-MLC es una version cuantizada a 4 bits del modelo occ-ai/OCC-RAG-2B, empaquetada especificamente para su uso con WebLLM (el runtime de MLC AI que ejecuta modelos LLM en el navegador mediante WebGPU). El autor de la conversion es el usuario vurse007, y el modelo original pertenece a OCC AI. La cuantizacion emplea el esquema q4f16_1 de MLC, con pesos en 4 bits y activaciones/operaciones en fp16, y el repositorio ocupa 1,1 GB.

El modelo esta orientado a tareas de RAG (generacion aumentada por recuperacion) y se distribuye bajo licencia Apache 2.0. La model card indica que los pesos no se han modificado mas alla de la cuantizacion y que la inferencia utiliza el archivo de motor (engine file) de Qwen3.5-2B-q4f16_1-MLC, por lo que hereda el formato de prompt del modelo original.

Su relevancia radica en que permite desplegar un modelo de 2B parametros directamente en el navegador del cliente sin servidor backend, lo que resulta util para aplicaciones de RAG con privacidad local y para prototipos de bajo coste de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base occ-ai/OCC-RAG-2B) |
| Parametros totales | 2B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16_1 (4 bits, fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (WebLLM), compatible con engine file de Qwen3.5-2B-q4f16_1-MLC |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base occ-ai/OCC-RAG-2B en la informacion proporcionada. La model card de esta conversion unicamente indica que se trata de una cuantizacion a 4 bits con esquema q4f16_1 para WebLLM, que los pesos no se han alterado respecto al original y que el modelo se ejecuta sobre el engine file de Qwen3.5-2B-q4f16_1-MLC.

Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo tecnicas de RLHF o DPO. La unica innovacion tecnica documentada es el propio proceso de cuantizacion y empaquetado para MLC/WebLLM, que permite la ejecucion en navegador mediante WebGPU.

## Capacidades

- Generacion de texto en el navegador mediante WebLLM y WebGPU.
- Orientado a tareas de RAG (generacion aumentada por recuperacion), segun el nombre del modelo base.
- Espera el formato de prompt descrito en la model card del modelo original occ-ai/OCC-RAG-2B.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- RAG en el navegador con privacidad local: el modelo puede ejecutarse integramente en el cliente via WebLLM, de modo que los documentos y consultas del usuario no salen del dispositivo. Es adecuado para aplicaciones de consulta documental sensible donde no se desea enviar datos a un servidor.
- Asistentes de documentacion tecnica offline: al cargarse en el navegador, permite responder preguntas sobre manuales o documentacion interna sin conexion a un backend, util en entornos con conectividad limitada o requisitos de soberania de datos.
- Prototipado rapido de aplicaciones RAG: al no requerir infraestructura de servidor GPU, permite validar flujos de recuperacion y generacion en una fase temprana con coste de despliegue minimo.
- Extensiones de navegador para resumen y Q&A: el tamano de 1,1 GB y la ejecucion via WebGPU lo hacen viable como motor de una extension que resuma o responda sobre el contenido de la pagina.
- Educacion y demos interactivas: permite mostrar el funcionamiento de un LLM y de un pipeline RAG en una pagina web sin depender de APIs externas, lo que facilita la ensenanza de conceptos de IA generativa.
- Procesamiento de documentos en entornos air-gapped: en escenarios sin acceso a red, el modelo puede ejecutarse localmente en el navegador para tareas de extraccion y sintesis sobre textos cargados por el usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,1 GB en disco; la memoria necesaria en GPU para inferencia via WebGPU sera del orden de 1-2 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. Al ejecutarse en navegador mediante WebGPU, depende de la GPU del cliente y del soporte de WebGPU del navegador.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 2B en 4 bits, pero no se confirma en la documentacion.
- Opciones de despliegue: WebLLM (MLC AI) en navegador; no se documentan otras opciones como vLLM, llama.cpp u Ollama para este repositorio concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OCC-RAG-2B-q4f16_1-MLC | 2B | no disponible | MLC/WebLLM | Apache 2.0 | Conversion cuantizada del modelo base para navegador |
| occ-ai/OCC-RAG-2B | 2B | no disponible | no disponible | Apache 2.0 | Modelo base original |
| Qwen3.5-2B-q4f16_1-MLC | 2B | no disponible | MLC/WebLLM | no disponible | Comparte engine file con este modelo |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion a 4 bits (q4f16_1) introduce perdida de precision respecto al modelo base, lo que puede degradar la calidad de generacion.
- No se documentan sesgos conocidos, pero el modelo no incluye informacion sobre su dataset de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas RAG debe combinarse con recuperacion fiable y verificacion de fuentes.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; debe revisarse tambien la licencia del modelo base occ-ai/OCC-RAG-2B.
- Dependencia de WebGPU y del engine file de Qwen3.5-2B-q4f16_1-MLC: la ejecucion requiere un navegador y hardware compatibles con WebGPU, y el formato de prompt debe seguirse estrictamente.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vurse007/OCC-RAG-2B-q4f16_1-MLC
- Modelo base: https://huggingface.co/occ-ai/OCC-RAG-2B
- WebLLM: https://github.com/mlc-ai/web-llm
