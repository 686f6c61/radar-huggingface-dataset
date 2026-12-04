# zaidwhys/deepseek-vl2-hf

## Resumen

DeepSeek-VL2 es un modelo de lenguaje y vision (VLM) desarrollado por DeepSeek, disenado para tareas de comprension de imagen y texto, incluyendo generacion de descripciones, respuesta a preguntas visuales y razonamiento multimodal. Este repositorio concreto (`zaidwhys/deepseek-vl2-hf`) es una conversion no oficial de los pesos originales al formato nativo de Transformers, realizada por un tercero (zaidwhys) para validar la integracion de DeepSeek-VL2 en la libreria Transformers (PR huggingface/transformers#51020). Los pesos son identicos a los originales salvo renombrado de claves y division de la proyeccion qkv fusionada del vision tower en q, k y v.

El modelo base pesa 27.464.895.896 parametros (aproximadamente 27,5 mil millones) en formato safetensors, con un repositorio de 54,9 GB. La arquitectura combina un vision encoder con un modelo de lenguaje basado en Mixture of Experts (MoE) de DeepSeek, lo que permite un equilibrio entre capacidad y coste de inferencia. La licencia es la DeepSeek Model License, con restricciones de uso descritas en el parrafo 5 y el Anexo A.

Este repositorio es relevante para desarrolladores que quieran probar DeepSeek-VL2 directamente con `transformers` (clase `AutoModelForImageTextToText`) sin depender del codigo original de DeepSeek, aunque al ser una conversion no oficial y con soporte pendiente de fusion en Transformers, no se recomienda para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder + modelo de lenguaje Mixture of Experts (MoE), segun el modelo base DeepSeek-VL2 |
| Parametros totales | 27.464.895.896 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | DeepSeek Model License (license: other, license_name: deepseek) |
| Formato de pesos | safetensors (formato nativo Transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base DeepSeek-VL2: un vision tower que procesa imagenes y un modelo de lenguaje de tipo Mixture of Experts que genera la respuesta textual. En esta conversion, la unica modificacion estructural respecto a los pesos originales es la division de la proyeccion qkv fusionada del vision tower en tres proyecciones separadas (q, k y v) y el renombrado de claves para encajar con la implementacion de Transformers. El chat template reproduce el formato de conversacion original de DeepSeek-VL2.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El paper asociado es arXiv:2412.10302. La validacion realizada por el autor de la conversion indica que una rebanada de dos capas de estos pesos produce los mismos tokens greedy que el codigo original de DeepSeek-VL2 en bf16 sobre CPU, y que el modelo completo responde correctamente a la imagen de demostracion `monday.jpg`.

## Capacidades

- Generacion de texto e image-text-to-text: descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Comprension de imagenes con texto incrustado (el ejemplo de la model card transcribe el texto "MONDAY. JUST...MONDAY." de la imagen).
- Conversacion multi-turno mediante chat template compatible con el formato original.
- Integracion con el ecosistema Transformers a traves de `AutoModelForImageTextToText` y `AutoProcessor`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling, agentes, modo thinking, audio o capacidades multilingues especificas: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes: el modelo puede generar descripciones en una frase o parrafos a partir de una imagen, como demuestra el ejemplo de la model card con `monday.jpg`; util para catalogacion de contenido o accesibilidad.
- Respuesta a preguntas visuales (VQA): integrado en un pipeline de Transformers, permite construir asistentes que respondan preguntas sobre capturas, documentos escaneados o fotografias.
- Extraccion de texto en imagenes: al transcribir texto incrustado en la imagen, sirve para digitalizar carteles, capturas o documentos simples en flujos de preprocesamiento.
- Prototipado e investigacion de VLMs: al ser una conversion a Transformers, facilita experimentar con DeepSeek-VL2 dentro de pipelines estandar de Hugging Face sin el codigo original.
- Validacion de la integracion en Transformers: util para revisar el PR huggingface/transformers#51020 y comprobar paridad de tokens con la implementacion original.
- Evaluacion comparativa de modelos multimodales: permite incluir DeepSeek-VL2 en benchmarks internos de image-text-to-text junto a otros VLMs disponibles en Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es cualitativa: una rebanada de dos capas reproduce los mismos tokens greedy que el codigo original en bf16 sobre CPU, y el modelo completo genera una descripcion correcta de la imagen de demostracion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 27,5 mil millones de parametros en bf16 los pesos ocupan aproximadamente 55 GB, por lo que se necesita al menos esa cantidad de VRAM (o descarga a CPU/offload) para cargar el modelo completo.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo completo en bf16 no cabe en GPUs de consumo de 24 GB sin cuantizacion u offload.
- Cabe en consumer GPU: no en bf16; se requeriria cuantizacion u offload, y el repositorio no documenta pesos cuantizados.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `device_map="auto"` (segun la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Conversion no oficial: realizada por un tercero para revisar un PR de Transformers; no es un artefacto publicado por DeepSeek.
- Requiere una build de Transformers que incluya soporte para DeepSeek-VL2; con versiones estandar puede no cargar.
- Los pesos son los originales salvo renombrado de claves y division de qkv; no se han realizado ajustes adicionales.
- Licencia DeepSeek Model License con restricciones de uso basadas en el parrafo 5 y el Anexo A; revisar antes de cualquier uso comercial.
- Idiomas soportados no documentados; riesgo de comportamiento degradado fuera de los idiomas del entrenamiento original.
- Riesgo de alucinacion inherente a los modelos generativos multimodales; no hay evaluaciones publicadas en este repositorio.
- Longitud de contexto no documentada en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zaidwhys/deepseek-vl2-hf
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-vl2
- Paper DeepSeek-VL2: https://huggingface.co/papers/2412.10302
- PR de Transformers (Add DeepSeek-VL2): https://github.com/huggingface/transformers/pull/51020
- Licencia del modelo: https://github.com/deepseek-ai/DeepSeek-VL2/blob/main/LICENSE-MODEL
