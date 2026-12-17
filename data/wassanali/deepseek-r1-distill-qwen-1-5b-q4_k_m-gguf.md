# Wassanali/DeepSeek-R1-Distill-Qwen-1.5B-Q4_K_M-GGUF

## Resumen

Wassanali/DeepSeek-R1-Distill-Qwen-1.5B-Q4_K_M-GGUF es una version cuantizada en formato GGUF (Q4_K_M) del modelo DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario Wassanali en Hugging Face. El modelo base fue desarrollado por DeepSeek y consiste en un Qwen-1.5B destilado a partir de DeepSeek-R1, orientado a tareas de razonamiento con cadenas de pensamiento explicitas. Esta version concreta ha sido convertida a GGUF mediante el espacio GGUF-my-repo de ggml.ai y llama.cpp, lo que permite ejecutar inferencia local en CPU y GPU con herramientas del ecosistema llama.cpp.

La relevancia de esta ficha radica en que ofrece una variante ligera (1.777 millones de parametros) y cuantizada a 4 bits, con un tamano de repositorio de 1,1 GB, pensada para entornos con recursos limitados: portatiles, equipos de sobremesa sin GPU dedicada o despliegues en el borde. La licencia MIT facilita su uso comercial y su integracion en productos, aunque el modelo hereda las limitaciones propias de un modelo de 1.5B destilado.

Conviene senalar que esta publicacion es una conversion de terceros y no una release oficial de DeepSeek; para detalles de entrenamiento, datos y evaluacion debe consultarse la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen-1.5B, destilado de DeepSeek-R1) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite otras cuantizaciones GGUF no listadas aqui |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (tambien disponible el base en safetensors) |

## Arquitectura y entrenamiento

El modelo base es un Qwen-1.5B de arquitectura transformer decoder-only, destilado por DeepSeek a partir de DeepSeek-R1. La destilacion consiste en entrenar un modelo pequeno para imitar las trazas de razonamiento del modelo grande, de modo que el modelo resultante produzca cadenas de pensamiento antes de responder. La model card de esta conversion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos deberian consultarse en la model card del modelo base.

La innovacion tecnica de esta publicacion concreta no esta en la arquitectura, sino en el empaquetado: la conversion a GGUF Q4_K_M mediante llama.cpp y el espacio GGUF-my-repo de ggml.ai permite ejecutar el modelo con llama-cli y llama-server, con soporte para aceleracion por CPU y por GPU (CUDA, Metal, etc. segun la compilacion). El modelo base incorpora etiquetas think para delimitar el razonamiento interno, lo que facilita separar la traza de pensamiento de la respuesta final en pipelines de produccion.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Razonamiento paso a paso mediante cadenas de pensamiento delimitadas por etiquetas think.
- Resolucion de problemas matematicos y logicos de complejidad moderada, gracias a la destilacion desde DeepSeek-R1.
- Generacion y explicacion de codigo en lenguajes habituales, con calidad limitada por el tamano de 1.5B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado a la cadena de pensamiento interna del modelo; no hay confirmacion de integracion con frameworks de agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el modelo base Qwen tiene soporte multilingue, pero no se detalla aqui.
- Capacidades especiales: modo de razonamiento con etiquetas think; sin vision ni audio.

## Casos de uso

- Asistente local de razonamiento en portatil: ejecutando el GGUF Q4_K_M con llama-cli o llama-server en un equipo sin GPU dedicada, el modelo puede resolver problemas de logica y matematicas basicas con trazas de pensamiento visibles, utiles para depuracion y aprendizaje.
- Prototipado rapido de chatbots conversacionales: el formato GGUF y la licencia MIT permiten integrar el modelo en un servidor llama-server y exponer una API compatible con OpenAI para pruebas de concepto sin coste de infraestructura en la nube.
- Generacion de codigo asistida en entornos con restricciones de privacidad: al ejecutarse en local, el modelo puede sugerir fragmentos de codigo y explicar errores sin enviar datos a servicios externos, adecuado para entornos con requisitos de confidencialidad.
- Educacion y tutoria automatizada: el modo de razonamiento con etiquetas think permite mostrar al estudiante el proceso de resolucion de un problema, no solo la respuesta, lo que resulta util en plataformas de aprendizaje.
- Clasificacion y extraccion de informacion en el borde: con 1,1 GB de pesos, el modelo cabe en dispositivos con poca memoria y puede realizar tareas de resumen, extraccion de entidades o clasificacion de texto en aplicaciones de bajo consumo.
- Evaluacion comparativa de cuantizaciones: este repositorio sirve como referencia para medir la perdida de calidad de Q4_K_M frente al modelo base en safetensors, util en estudios de eficiencia de inferencia.
- Filtrado y preprocesado en pipelines de datos: el modelo puede generar etiquetas o resumenes de documentos antes de pasarlos a un modelo mayor, reduciendo el coste computacional total.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas y remite a la model card del modelo base para detalles adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB en Q4_K_M, segun el contexto configurado y el overhead de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, como GTX 1050 Ti, RTX 3050 o superiores; en GPUs de gama alta (RTX 4090, A100, H100) el modelo queda sobradamente cubierto y el cuello de botella pasa a ser el contexto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF como llama-cpp-python; vLLM y TGI no soportan GGUF de forma nativa, por lo que para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Wassanali/DeepSeek-R1-Distill-Qwen-1.5B-Q4_K_M-GGUF | 1.777M | no disponible | MIT | GGUF Q4_K_M | Conversion de terceros, orientada a inferencia local |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.777M | no disponible | MIT | safetensors | Modelo base oficial, requiere transformers o vLLM/TGI |
| Qwen2.5-1.5B-Instruct | 1.5B aprox. | no disponible | Apache 2.0 | safetensors, GGUF | Alternativa generalista sin destilacion de razonamiento |
| Llama-3.2-1B-Instruct | 1.2B aprox. | no disponible | Llama 3.2 Community License | safetensors, GGUF | Alternativa de Meta, con licencia mas restrictiva |

La comparativa se limita a datos de parametros, licencia y formato disponibles; no se dispone de resultados de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo destilado de un modelo mayor, puede heredar sesgos del dataset de entrenamiento original.
- Riesgo de alucinacion: presente, como en cualquier modelo de 1.5B; el modo de razonamiento con etiquetas think no elimina la posibilidad de generar trazas plausibles pero incorrectas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en esta ficha; el modelo base Qwen tiene soporte multilingue, pero no se garantiza en esta conversion.
- Restricciones de licencia: MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright y la licencia.
- Caveat para produccion: al ser una conversion de terceros, no existe garantia de que la cuantizacion Q4_K_M preserve fielmente el comportamiento del modelo base; conviene validar en el caso de uso concreto antes de desplegar.
- El modelo base esta orientado a razonamiento y puede generar respuestas mas largas de lo habitual por las trazas de pensamiento, lo que afecta al consumo de tokens y a la latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wassanali/DeepSeek-R1-Distill-Qwen-1.5B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
