# shebxyd/Nori-Gemma3-1B-Muda-RAG-litert-lm

## Resumen

Nori-Gemma3-1B-Muda-RAG-litert-lm es un artefacto de inferencia en formato LiteRT-LM con cuantizacion INT4, derivado del modelo ajustado `shebxyd/Nori-Gemma3-1B-Muda-RAG`, que a su vez parte de Gemma 3 de 1B parametros de Google. Lo publica el usuario shebxyd en Hugging Face y su proposito es ofrecer una version optimizada para despliegue en dispositivos moviles y entornos edge, manteniendo el enfoque RAG (generacion aumentada por recuperacion) del modelo base ajustado.

El artefacto se distribuye como un unico fichero `Nori-Gemma3-1B-Muda-INT4.litertlm` de 524,02 MB, pensado para ejecutarse con el runtime LiteRT-LM (el framework de Google para modelos en dispositivo). Al tratarse de una conversion de un modelo ya ajustado, no aporta un entrenamiento nuevo, sino un empaquetado y cuantizacion especificos para inferencia local con requisitos de memoria reducidos.

Su relevancia radica en que permite llevar un modelo de 1B parametros con soporte RAG a telefonos y dispositivos con recursos limitados, algo util para aplicaciones que necesitan privacidad de datos, funcionamiento sin conexion o baja latencia en el propio dispositivo. La informacion publicada por el autor es muy escasa: no hay detalles sobre el dataset de ajuste, hiperparametros, idiomas ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3 1B; detalles de la arquitectura base no disponibles en la model card) |
| Parametros totales | 1B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (artefacto LiteRT-LM); el repositorio base ofrece safetensors y GGUF |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | LiteRT-LM (`.litertlm`); el modelo base tambien se distribuye en safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 1B de Google, un transformer decoder-only de aproximadamente mil millones de parametros. Sobre esa base, el autor ha realizado un ajuste fino (finetune) cuyo resultado es `shebxyd/Nori-Gemma3-1B-Muda-RAG`, orientado a tareas de generacion aumentada por recuperacion. No se han publicado en la model card detalles sobre el dataset de ajuste, el numero de tokens de entrenamiento, la composicion de los datos ni si se emplearon tecnicas como RLHF o DPO.

La innovacion principal de este repositorio concreto es el empaquetado: se ha convertido el modelo ajustado a formato LiteRT-LM con cuantizacion INT4, un formato disenado para ejecucion en dispositivo (movil y edge) mediante el runtime LiteRT-LM de Google. La cuantizacion INT4 reduce el peso del fichero a 524,02 MB, lo que facilita su despliegue en hardware con memoria limitada. No hay informacion sobre si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en espanol e ingles (idiomas no confirmados en la model card; se asume la herencia de Gemma 3, pero no esta verificado).
- Enfoque especifico en RAG: el ajuste "Muda-RAG" sugiere capacidad para responder preguntas apoyandose en contexto recuperado.
- Inferencia en dispositivo (edge/mobile) mediante LiteRT-LM.
- Razonamiento basico y generacion de codigo, heredados de Gemma 3 1B (no verificado en este artefacto).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de preguntas y respuestas sin conexion en movil: el modelo, al estar en formato LiteRT-LM INT4 de 524 MB, puede integrarse en una app Android o iOS para responder preguntas sobre documentos locales sin enviar datos a la nube. Su ajuste RAG encaja con flujos de recuperacion de fragmentos y generacion de respuestas.
- Chatbot de atencion al cliente en dispositivo: en escenarios de kiosco o app movil, el modelo puede gestionar conversaciones de dominio acotado con baja latencia y sin coste de API, siempre que el contexto de la conversacion se mantenga dentro de la ventana del modelo (no disponible).
- Resumen y extraccion de informacion en documentos privados: procesar contratos, informes o notas personales en el propio dispositivo, aprovechando la cuantizacion INT4 para reducir el consumo de memoria y preservar la privacidad.
- Prototipado rapido de aplicaciones RAG en edge: desarrolladores que quieran probar pipelines de recuperacion y generacion en hardware limitado pueden usar este artefacto como sustituto ligero de modelos mayores durante el desarrollo.
- Soporte de accesibilidad en aplicaciones moviles: generacion de respuestas o resumenes en tiempo real para usuarios con discapacidad visual o cognitiva, ejecutandose localmente.
- Filtrado y clasificacion de contenido en el dispositivo: usar el modelo para etiquetar o moderar texto antes de enviarlo a un servidor, reduciendo el trafico y mejorando la privacidad.
- Educacion y tutoria offline: aplicaciones de aprendizaje que necesitan un asistente de preguntas y respuestas sin conexion en zonas con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero INT4 ocupa 524,02 MB; se estima un consumo de memoria en torno a 0,6-1 GB incluyendo overhead del runtime, aunque no hay cifras oficiales.
- GPU recomendadas: no disponible. El formato LiteRT-LM esta orientado a aceleradores en dispositivo (CPU, GPU movil, NPU) mas que a GPU de servidor.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo RTX 3060 o superiores) y en la mayoria de moviles de gama media-alta, aunque no hay requisitos oficiales publicados.
- Opciones de despliegue: LiteRT-LM (runtime nativo del formato); el modelo base tambien esta disponible en GGUF para llama.cpp/Ollama y en safetensors para vLLM/TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato edge | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nori-Gemma3-1B-Muda-RAG-litert-lm | ~1B | No disponible | LiteRT-LM INT4 (524 MB) | Gemma Terms of Use | Hugging Face |
| Gemma 3 1B (Google) | 1B | No disponible en la informacion | GGUF, safetensors; conversiones LiteRT comunitarias | Gemma Terms of Use | Hugging Face, Google AI |
| Llama 3.2 1B | 1B | 128K (segun documentacion publica de Meta) | GGUF, LiteRT via conversiones | Llama 3.2 Community License | Hugging Face, Meta |
| Qwen2.5 1.5B | 1.5B | 32K (segun documentacion publica de Alibaba) | GGUF, safetensors | Apache 2.0 | Hugging Face |

Nota: los datos de contexto de los modelos comparados provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen solo como referencia orientativa. El rendimiento comparado no esta disponible porque no hay benchmarks publicados para este artefacto.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no hay informacion sobre dataset de ajuste, evaluaciones, idiomas ni contexto, lo que dificulta validar su calidad en produccion.
- Riesgo de alucinacion: al ser un modelo de 1B parametros ajustado para RAG, es probable que genere respuestas incorrectas o inventadas cuando el contexto recuperado es insuficiente; no hay evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no disponibles; se heredan los de Gemma 3 1B, pero no se documentan.
- Limitaciones de contexto o idioma: no disponibles; el ajuste "Muda-RAG" podria estar orientado a un dominio o idioma concreto (posiblemente espanol, por el nombre "Muda"), pero no se confirma.
- Restricciones de licencia: Gemma Terms of Use impone obligaciones de uso (prohibicion de usos daninos, requisitos de atribucion y politica de uso aceptable); es necesario revisarlas antes de un despliegue comercial.
- El artefacto es una conversion de un modelo ya ajustado; no se garantiza que la cuantizacion INT4 preserve el rendimiento del modelo original en safetensors.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Formato LiteRT-LM: requiere el runtime especifico de Google; no es directamente compatible con vLLM, llama.cpp u Ollama sin conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shebxyd/Nori-Gemma3-1B-Muda-RAG-litert-lm
- Modelo base (safetensors): https://huggingface.co/shebxyd/Nori-Gemma3-1B-Muda-RAG
- Version GGUF: https://huggingface.co/shebxyd/Nori-Gemma3-1B-Muda-RAG-GGUF
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
