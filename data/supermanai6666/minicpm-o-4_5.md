# supermanai6666/MiniCPM-o-4_5

## Resumen

MiniCPM-o 4.5 es un modelo multimodal omni-modal de extremo a extremo desarrollado en el marco del proyecto MiniCPM de OpenBMB. Se presenta en un repositorio de Hugging Face gestionado por el usuario `supermanai6666`, con el identificador `supermanai6666/MiniCPM-o-4_5`. El modelo integra visión, voz, texto y vídeo en una única arquitectura con un total de unos 9,4 mil millones de parámetros (9B según la model card), construida sobre Qwen3-8B como columna vertebral del lenguaje, junto con SigLip2 para visión, Whisper-medium para audio y CosyVoice2 para síntesis de voz.

El modelo resuelve un problema concreto: ofrecer un sistema multimodal "any-to-any" que procesa flujos continuos de vídeo y audio en tiempo real mientras genera texto y voz de forma simultánea (full-duplex), sin bloqueos mutuos entre entrada y salida. Es relevante porque introduce capacidades de interacción proactiva, clonación de voz y streaming multimodal en directo con un tamaño que la documentación del autor afirma que puede ejecutarse en dispositivos locales como portátiles con GPU o Mac, y porque compite en evaluación visual con modelos propietarios como GPT-4o y Gemini 2.0 Pro según los datos de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal omni-modal de extremo a extremo (Qwen3-8B + SigLip2 + Whisper-medium + CosyVoice2) |
| Parametros totales | 9.371.787.666 (9,4B; la model card indica 9B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 y GGUF (16 tamaños segun la model card) |
| Idiomas soportados | Mas de 30 idiomas segun la model card; conversacion de voz en ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

La arquitectura es omni-modal de extremo a extremo: los codificadores y decodificadores de cada modalidad se conectan densamente mediante estados ocultos con el LLM base (Qwen3-8B), lo que permite un flujo de informacion directo entre modalidades. El componente de vision es SigLip2, el de audio Whisper-medium y el de sintesis de voz CosyVoice2, integrados todos en un unico sistema entrenable.

La innovacion tecnica principal es el mecanismo full-duplex de streaming multimodal en directo. Los codificadores y decodificadores fuera de linea se convierten en componentes online y full-duplex, y un multiplexado por division temporal (TDM) sincroniza todos los flujos de entrada y salida a escala de milisegundos, dividiendo los flujos paralelos en grupos secuenciales dentro de pequenos intervalos periodicos. El decodificador de tokens de voz modela tokens de texto y de habla de forma intercalada para generar voz full-duplex y mantener generaciones largas estables (mas de un minuto). Ademas, el modelo incorpora un mecanismo de interaccion proactiva que monitoriza los flujos de entrada y decide a 1 Hz si hablar o no. La model card no proporciona cifras de tokens de entrenamiento ni detalles de RLHF/DPO.

## Capacidades

- Generacion de texto, razonamiento y modos instruct y thinking en un mismo modelo.
- Comprension de vision: imagenes de alta resolucion (hasta 1,8 millones de pixeles) y video de alta tasa de fotogramas (hasta 10 fps) en cualquier relacion de aspecto.
- OCR y parsing de documentos en ingles de extremo a extremo; la model card reporta rendimiento SOTA en OmniDocBench.
- Conversacion de voz en tiempo real bilingue (ingles y chino) con voces configurables.
- Clonacion de voz y role play mediante un clip de audio de referencia.
- Streaming multimodal full-duplex: procesamiento simultaneo de video y audio en directo con generacion concurrente de texto y voz.
- Interaccion proactiva: el modelo inicia recordatorios o comentarios segun la escena en vivo.
- Capacidades multilingues en mas de 30 idiomas.
- Soporte de despliegue en llama.cpp, Ollama, vLLM, SGLang y FlagOS, segun la model card.

## Casos de uso

- Asistente de videollamadas en tiempo real: el modelo puede ver y escuchar un flujo continuo de video y audio mientras responde con texto o voz sin bloquearse, gracias al mecanismo full-duplex y al multiplexado temporal (TDM).
- Soporte tecnico con voz natural: la conversacion bilingue ingles/chino y la clonacion de voz permiten atender llamadas con una identidad vocal configurable, reduciendo la friccion de un agente automatizado.
- Accesibilidad para personas con discapacidad visual: el modelo describe escenas de video en directo a 10 fps y responde por voz, con la interaccion proactiva añadiendo avisos espontaneos sobre lo que ocurre en la escena.
- Digitalizacion y extraccion de documentos: el OCR de alta resolucion (hasta 1,8 millones de pixeles) y el parsing de documentos en ingles permiten procesar facturas, formularios o libros escaneados para alimentar pipelines de datos.
- Analisis de contenido audiovisual: el procesamiento de video a 10 fps y audio simultaneo sirve para resumir, etiquetar o moderar material grabado y transmitido en directo.
- Educacion y demostraciones interactivas: el modo thinking y la interaccion proactiva permiten crear tutores que comentan lo que ven en pantalla o en camara sin esperar a que el usuario pregunte.
- Prototipado en dispositivos locales: la disponibilidad de cuantizaciones int4 y GGUF en 16 tamaños, junto con soporte en Ollama y llama.cpp, posibilita ejecutar demos de streaming multimodal en un MacBook o una GPU de consumo.

## Benchmarks y rendimiento

La model card cita una puntuacion media de 77,6 en OpenCompass (evaluacion de 8 benchmarks) y afirma superar a GPT-4o y Gemini 2.0 Pro en vision-lenguaje, acercandose a Gemini 2.5 Flash. Tambien menciona rendimiento SOTA en OmniDocBench y paridad con Gemini 2.5 Flash en MMHal-Bench. No se publican en la informacion disponible las tablas detalladas por benchmark (MMLU, HumanEval, GSM8K u otros) con cifras comparativas.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| OpenCompass (media de 8 benchmarks) | 77,6 | Supera a GPT-4o y Gemini 2.0 Pro; se acerca a Gemini 2.5 Flash (segun la model card) |
| OmniDocBench | SOTA en parsing de documentos en ingles | Supera a Gemini-3 Flash, GPT-5 y DeepSeek-OCR 2 (segun la model card) |
| MMHal-Bench | Paridad con Gemini 2.5 Flash | Segun la model card |
| MMLU / HumanEval / GSM8K | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 18-20 GB en FP16/BF16 para los 9,4B de parametros; aproximadamente 5-6 GB en int4 y 6-8 GB en GGUF Q4, segun la cuantizacion (estimacion a partir del numero de parametros; no confirmada en la model card).
- GPU recomendadas: A100 y H100 para despliegue de alta concurrencia con vLLM o SGLang; RTX 4090 para inferencia interactiva en precision completa.
- GPU de consumo: es plausible ejecutar cuantizaciones int4 o GGUF en tarjetas de 8-12 GB, aunque la documentacion no lo verifica; la model card menciona demos ejecutables en GPUs, PCs y MacBook.
- Opciones de despliegue: PyTorch con GPU Nvidia (recomendado para maxima precision), llama.cpp y Ollama para CPU local, vLLM y SGLang para alto rendimiento, FlagOS para backends multi-chip.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona procesamiento de video de hasta 10 fps y sincronizacion a escala de milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 4.5 | 9,4B | no disponible | 77,6 en OpenCompass; SOTA en OmniDocBench | Apache-2.0 | Hugging Face, GitHub, demos web |
| GPT-4o | no disponible | no disponible | Inferior a MiniCPM-o 4.5 en OpenCompass segun la model card | Propietaria | API |
| Gemini 2.0 Pro | no disponible | no disponible | Inferior a MiniCPM-o 4.5 en OpenCompass segun la model card | Propietaria | API |
| Gemini 2.5 Flash | no disponible | no disponible | Referencia cercana en vision-lenguaje y paridad en MMHal-Bench | Propietaria | API |
| MiniCPM-o 2.6 (version anterior) | no disponible | no disponible | Base del diseno de prompt multimodal heredado | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; todo modelo entrenado con datos web y de habla presenta sesgos de idioma, genero y cultura que deberian evaluarse antes de produccion.
- Riesgo de alucinacion: como LLM de 9B, puede generar contenido inexacto, especialmente en tareas de razonamiento complejo sin verificar; la model card no publica tasas de alucinacion.
- Limitaciones de idioma y contexto: la conversacion de voz solo cubre ingles y chino; la longitud de contexto no esta especificada, lo que impide estimar el maximo de turnos o fotogramas sostenibles.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta y lo mantiene un usuario tercero (`supermanai6666`), no la organizacion OpenBMB; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y redistribucion de la licencia; no obstante, las dependencias subyacentes (Qwen3, Whisper, CosyVoice2) pueden tener condiciones propias que deben revisarse.
- Despliegue: la model card recomendada PyTorch con GPU Nvidia para “100% de precision”; las rutas mediante int4, GGUF, llama.cpp u Ollama pueden degradar la calidad de las modalidades de voz y vision.

## Enlaces

- Hugging Face: https://huggingface.co/supermanai6666/MiniCPM-o-4_5
- GitHub: https://github.com/OpenBMB/MiniCPM-o
- CookBook: https://github.com/OpenSQZ/MiniCPM-V-CookBook
- Demo omni-modal: https://minicpmo45.modelbest.cn/
- Demo vision-lenguaje: http://211.93.21.133:18121/
- Informe tecnico: https://huggingface.co/papers/2604.27393
- Articulo adicional citado en tags: https://arxiv.org/abs/2408.01800
- WeChat: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/wechat.md
- Discord: https://discord.gg/N2RnxGdJ
- MiniCPM Wiki (chino): https://openbmb.cn/docs/
- CaseBook audio: https://openbmb.github.io/minicpm-o-4_5/
- CaseBook omni full-duplex: https://openbmb.github.io/minicpm-o-4_5-omni/
