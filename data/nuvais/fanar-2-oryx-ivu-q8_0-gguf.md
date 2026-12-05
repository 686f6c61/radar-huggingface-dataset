# nuvais/Fanar-2-Oryx-IVU-Q8_0-GGUF

## Resumen

Fanar-2-Oryx-IVU es un modelo de comprensión de imágenes y vídeo con enfoque prioritario en árabe, desarrollado por QCRI (Qatar Computing Research Institute) y construido sobre Qwen2.5-VL 7B. Esta ficha describe concretamente la cuantización Q8_0 en formato GGUF publicada por el usuario nuvais, que empaqueta en un único repositorio el archivo de pesos cuantizado y el proyector visual (mmproj) en f16, de modo que un Inference Endpoint de Hugging Face descargue únicamente dos archivos en lugar de todas las variantes del repositorio original.

El modelo resuelve el problema de interpretar contenido visual (capturas de pantalla, diapositivas, correos, vídeo) y explicarlo en árabe del Golfo, un caso de uso poco cubierto por los modelos multimodales genéricos. Su aplicación de referencia es Darbi, una app que enseña a egresados de las escuelas Mostaqila de Catar a leer pantallas en inglés y comprenderlas en árabe.

La relevancia de esta publicación es práctica: ofrece una ruta de despliegue lista para llama.cpp con soporte de visión y API compatible con OpenAI, sobre una licencia Apache 2.0 que permite uso comercial. El modelo cuenta con 7.615.616.512 parámetros y un repositorio de 9,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen2.5-VL 7B) con proyector visual |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (pesos) + proyector visual f16 |
| Idiomas soportados | ar, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos) y mmproj f16 en `.bin` (proyector visual) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-VL 7B, un transformer multimodal que combina un codificador visual con el modelo de lenguaje y un proyector que alinea ambos espacios. Sobre esa base, QCRI ha entrenado el modelo Fanar-2-Oryx-IVU con orientación "Arabic-first" para tareas de comprensión de imagen y vídeo. Esta publicación no modifica los pesos: es una copia sin cambios de la cuantización Q8_0 realizada por mradermacher (revisión `3dbf1c82aa4298aff7ddc41862e5315dcdd8d0b2`) junto con el proyector visual f16.

No se dispone en la información proporcionada de datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO. El proyector se renombra a `.bin` porque un endpoint de llama.cpp descarga solo el `.gguf` seleccionado más los archivos que no son GGUF; llama.cpp lo interpreta por su contenido, no por la extensión.

## Capacidades

- Comprensión de imagen y texto (image-text-to-text): descripción, lectura e interpretación de capturas de pantalla, diapositivas, correos y fotografías.
- Comprensión de vídeo, según la model card del modelo base.
- Generación de texto conversacional multi-turno (pipeline `conversational`).
- Explicación y traducción de contenido visual del inglés al árabe del Golfo.
- Soporte de idiomas árabe e inglés.
- Compatibilidad con la API de chat completions de OpenAI mediante llama.cpp, incluyendo contenido `image_url`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Explicación de pantallas en árabe: un usuario fotografía una interfaz, diapositiva o correo en inglés y el modelo lo lee y lo explica en árabe del Golfo, que es exactamente el flujo de la app Darbi.
- Traducción asistida de documentación visual: interpretar capturas de manuales técnicos o paneles de administración en inglés y producir una explicación en árabe para equipos locales.
- Soporte al cliente en árabe con imágenes: el usuario envía una captura de un error o de una factura y el modelo identifica el contenido y responde en árabe, aprovechando el pipeline conversacional.
- Accesibilidad y formación: convertir material visual en inglés (presentaciones, formularios) en explicaciones en árabe para programas de alfabetización digital, como el caso de las escuelas Mostaqila.
- Análisis de vídeo divulgativo: resumir o describir contenido de vídeo en árabe para medios o plataformas educativas.
- Despliegue en endpoint con scale-to-zero: servir el modelo en una única NVIDIA L4 con llama.cpp y `LLAMA_ARG_MMPROJ` apuntando al proyector, adecuado para cargas intermitentes y bajo coste.
- Prototipado local con llama.cpp: validar flujos multimodales en árabe antes de invertir en infraestructura mayor, gracias al formato GGUF y a la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos Q8_0 ocupan 8,1 GB y el proyector f16 1,4 GB, es decir, unos 9,5 GB solo de archivos; hay que añadir la memoria para el contexto KV, por lo que en la práctica se recomienda un margen por encima de 10-12 GB de VRAM.
- GPU recomendadas: NVIDIA L4 (16 GB), que es la configuración documentada por el autor en un Inference Endpoint; también encaja en A100, H100 o RTX 4090 por capacidad.
- GPU de consumo: cabe en tarjetas con 16 GB o más (RTX 4080, RTX 4090, RTX 4060 Ti de 16 GB); en tarjetas de 12 GB el margen es muy ajustado y puede requerir reducir el contexto.
- Opciones de despliegue: llama.cpp (servidor con `LLAMA_ARG_MMPROJ`), Hugging Face Inference Endpoints con API compatible con OpenAI; vLLM, TGI u Ollama no están documentados para esta publicación concreta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Fanar-2-Oryx-IVU Q8_0 (esta ficha) | 7,6 B | no disponible | ar, en | Apache 2.0 | GGUF |
| QCRI/Fanar-2-Oryx-IVU (original) | 7,6 B | no disponible | ar, en | Apache 2.0 | safetensors |
| Qwen2.5-VL 7B (base) | ~7 B | no disponible | multilingue | no disponible en esta ficha | safetensors |

La comparación con alternativas de la misma categoría (modelos multimodales de ~7 B con foco en árabe) no está disponible en la información proporcionada; no se aportan datos de rendimiento comparado.

## Limitaciones y advertencias

- Sesgos: no se documentan en la información proporcionada; al estar orientado a árabe del Golfo, el registro y el vocabulario pueden no cubrir otras variantes del árabe.
- Alucinación: riesgo inherente a los modelos de lenguaje y multimodal; no hay evaluación publicada en esta ficha.
- Contexto e idioma: la longitud de contexto no está indicada y los idiomas declarados son solo árabe e inglés; el rendimiento en otras lenguas no está garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base QCRI/Fanar-2-Oryx-IVU y de Qwen2.5-VL 7B antes de producción.
- Formato: es una copia sin cambios de una cuantización de terceros (mradermacher); la calidad depende de esa conversión y no de un entrenamiento propio.
- Despliegue: el proyector se distribuye como `.bin` por una limitación de descarga de los endpoints de llama.cpp; si se sirve por otra vía hay que asegurarse de cargarlo explícitamente.
- Repositorio con 0 likes y 309 descargas: poca validación comunitaria; conviene probar el modelo en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/nuvais/Fanar-2-Oryx-IVU-Q8_0-GGUF
- Modelo base: https://huggingface.co/QCRI/Fanar-2-Oryx-IVU
- Cuantizaciones de origen: https://huggingface.co/mradermacher/Fanar-2-Oryx-IVU-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- App Darbi: no disponible en la información proporcionada.
