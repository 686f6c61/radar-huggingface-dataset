# StephenDev/GLM-4.7-Flash-mmproj

## Resumen

GLM-4.7-Flash-mmproj es un proyector de vision (mmproj) experimental desarrollado por StephenDev que aporta capacidades de imagen a texto al modelo de lenguaje zai-org/GLM-4.7-Flash. Se distribuye como GGUF compatible con llama.cpp y combina un codificador visual congelado google/siglip2-so400m-patch14-384 con un proyector lineal de dos capas que proyecta las caracteristicas visuales al espacio oculto del LLM (dimensión 2048).

El componente resulta relevante porque permite ejecutar inferencia multimodal local sobre un LLM MoE de 31.2 B parámetros (unos 3 B activos) usando llama-server con la bandera `--mmproj`, sin necesidad de infraestructura propietaria. El repositorio ocupa 10.4 GB e incluye el GGUF final, pesos del proyector en safetensors, la carpeta de exportacion para conversores y copias de hitos de entrenamiento.

El autor lo etiqueta explicitamente como experimental: se entreno solo con leyendas cortas, se vieron 16377 de 60000 muestras y no se ha realizado evaluacion con benchmarks. Por tanto, debe considerarse una prueba de concepto mas que un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector de vision (mmproj) tipo Janus-Pro sobre LLM MoE; codificador visual SigLIP2 congelado en fp16 y proyector Linear(1152->2048) -> GELU(tanh) -> Linear(2048->2048) en fp32 maestro |
| Parametros totales | No disponible para el proyector; LLM base zai-org/GLM-4.7-Flash: 31.2 B |
| Parametros activos | No disponible para el proyector; LLM base: ~3 B activos (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el projector se publica en f16 dentro del GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (mmproj), safetensors (proyector y exportacion) |

## Arquitectura y entrenamiento

El componente sigue un esquema clasico de vision-language adapter: el codificador google/siglip2-so400m-patch14-384 permanece congelado en fp16 y produce caracteristicas de 1152 dimensiones que se pasan por un proyector de dos capas lineales con activacion GELU(tanh), entrenado con pesos maestros en fp32, y se proyectan a la dimension oculta del LLM (2048). El tipo de proyector declarado en la configuracion es `clip.projector_type = janus_pro`. El preprocesado de imagen usa relleno gris-127 cuadrado, reescalado bicubico, normalizacion mean/std 0.5/0.5, sin token CLS y 729 parches por imagen.

El entrenamiento se realizo sobre un dataset en streaming que nunca se materializo en disco, combinando pixparse/cc3m-wds, Lin-Chen/ShareGPT4V, liuhaotian/LLaVA-Instruct-150K y StephenDev/GLM-4.7-Flash-mmproj-Dataset. Se procesaron 16377 de las 60000 muestras previstas, con una perdida final de 0.9740 y solo con leyendas cortas. El entorno de ejecucion verificado corresponde al commit d106dbe71754139eb02cee17317ee915e8ffc0cd de llama.cpp. No se indica el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de descripciones de imagen a texto (image-text-to-text) sobre el LLM base GLM-4.7-Flash.
- Entrada de imagenes en formato base64 dentro de peticiones OpenAI-compatible (`/v1/chat/completions`) a traves de llama-server.
- Integracion nativa en llama.cpp mediante la bandera `--mmproj`.
- Hereda las capacidades del LLM base (razonamiento y generacion de texto), aunque no se documentan en esta ficha.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada para el componente multimodal.
- Capacidad multilingue: limitada al ingles segun la tarjeta.
- Capacidades especiales como thinking mode, audio o vision de video: no disponibles en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en local: con llama-server cargando el LLM base y el mmproj se pueden generar leyendas de fotografias sin salida a servicios en la nube, util para etiquetar catalogos modestos en entornos aislados.
- Prototipado de asistentes visuales para investigacion: permite validar pipelines de vision-lenguaje usando la API OpenAI-compatible de llama.cpp antes de invertir en modelos comerciales.
- Extraccion de texto descriptivo en flujos de clasificacion: el modelo puede actuar como primera pasada generando una descripcion textual que alimente un clasificador posterior.
- Generacion de alt-text para accesibilidad: integrado en scripts de procesado de imagenes, produce descripciones en ingles utiles para articulos y documentacion.
- Evaluacion comparativa de proyectores: al publicarse los pesos del proyector en safetensors y la carpeta `export/`, sirve como base para experimentar con fine-tuning de proyectores sobre SigLIP2.
- Demostraciones academicas y docencia: al ser un GGUF con licencia MIT, es adecuado para talleres sobre modelos multimodales en local sin GPU de gama alta (dependiendo del LLM base).
- Pruebas de integracion continua de llama.cpp: sirve como caso de prueba real de la bandera `--mmproj` y del pipeline de conversion de proyectores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay evaluacion con benchmarks y que el entrenamiento solo cubrio leyendas cortas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El repositorio ocupa 10.4 GB, pero el peso en memoria depende del LLM base cuantizado (GLM-4.7-Flash, 31.2 B MoE) y del propio mmproj en f16.
- GPU recomendadas: no disponible. Para cargar el LLM base MoE de 31.2 B con la cuantizacion IQ4_XS indicada en el ejemplo, se requiere una GPU o sistema con memoria suficiente para el modelo cuantizado mas el proyector; no se dan cifras concretas.
- Cabe en GPU consumer: no disponible. Depende del LLM base elegido, no solo del mmproj.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj`), commit verificado d106dbe71754139eb02cee17317ee915e8ffc0cd. No se documentan otras (vLLM, Ollama, TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (LLM) | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-mmproj (este) | 31.2 B MoE, ~3 B activos | No disponible | Sin benchmarks | MIT | Hugging Face, GGUF |
| zai-org/GLM-4.7-Flash | 31.2 B MoE, ~3 B activos | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| google/siglip2-so400m-patch14-384 | Codificador visual (so400m) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros proyectores mmproj para llama.cpp | Variables | Variables | Variables | Variables | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas equivalentes (por ejemplo, LLaVA o Qwen2-VL en formato GGUF). La comparativa se limita a la relacion componente/LLM base.

## Limitaciones y advertencias

- Caracter experimental explicitamente declarado por el autor: no hay evaluacion de benchmarks ni validacion exhaustiva.
- Entrenado solo con leyendas cortas: no cubre razonamiento visual complejo, OCR ni preguntas de detalle.
- Dataset incompleto: 16377 de 60000 muestras previstas; perdida final de 0.9740 sin curva de validacion publicada.
- Idioma limitado al ingles; no se garantiza comportamiento en castellano.
- Preprocesado con relleno gris-127 y 729 parches: imagenes de relacion de aspecto extrema pueden degradar resultados por el redimensionado cuadrado.
- Riesgo de alucinacion propio de un proyector poco entrenado y de un LLM base generalista; las descripciones pueden inventar objetos o atributos.
- Licencia MIT para el componente, pero el uso debe respetar las licencias del LLM base (zai-org/GLM-4.7-Flash) y del codificador (google/siglip2-so400m-patch14-384), no detalladas en esta informacion.
- Dependencia de un commit especifico de llama.cpp; cambios en el formato mmproj o en la carga de proyectores pueden romper la compatibilidad.
- El repositorio ocupa 10.4 GB por la inclusion de checkpoints, export y hitos; no es un simple fichero GGUF ligero.

## Enlaces

- Hugging Face: https://huggingface.co/StephenDev/GLM-4.7-Flash-mmproj
- Modelo base LLM: https://huggingface.co/zai-org/GLM-4.7-Flash
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch14-384
- Dataset ShareGPT4V: https://huggingface.co/datasets/Lin-Chen/ShareGPT4V
- Commit de llama.cpp referenciado: d106dbe71754139eb02cee17317ee915e8ffc0cd
- Paper, blog, repositorio de llama.cpp y demos: no disponibles en la informacion proporcionada.
