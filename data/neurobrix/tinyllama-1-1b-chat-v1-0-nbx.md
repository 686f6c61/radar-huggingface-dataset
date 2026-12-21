# Neurobrix/TinyLlama-1.1B-Chat-v1.0-nbx

## Resumen

TinyLlama-1.1B-Chat-v1.0-nbx es una adaptacion del modelo TinyLlama-1.1B-Chat-v1.0 publicada por Neurobrix bajo el formato propietario NBX, orientado a inferencia local mediante kernels Triton. Se trata de un modelo de generacion de texto de 1.100 millones de parametros derivado del TinyLlama original de TinyLlama, disenado para ejecutarse en hardware modesto con un consumo de memoria reducido.

El modelo hereda la arquitectura transformer decoder-only de TinyLlama, con 1,1B parametros y una ventana de contexto de 2.048 tokens. La contribucion de Neurobrix no es el entrenamiento de un modelo nuevo, sino el empaquetado en el formato NBX con soporte para Triton, lo que permite ejecutar inferencia local sin depender de los formatos habituales (safetensors, GGUF). El repositorio ocupa 6,6 GB, lo que sugiere que incluye pesos en multiples precisiones o artefactos adicionales.

Su relevancia actual es limitada pero concreta: sirve como caso de estudio de un formato de distribucion alternativo para modelos pequenos, y como alternativa de inferencia local para tareas ligeras de generacion de texto en entornos con recursos restringidos. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de TinyLlama-1.1B-Chat-v1.0) |
| Parametros totales | 1.100 millones (1,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (segun modelo base) |
| Tipos de cuantizacion | no disponible (formato NBX propietario) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NBX (formato propietario de Neurobrix); libreria `neurobrix` |

## Arquitectura y entrenamiento

El modelo es un fine-tune del TinyLlama-1.1B-Chat-v1.0, que a su vez deriva de Llama 2 y fue entrenado por el proyecto TinyLlama sobre aproximadamente 3 billones de tokens. La arquitectura es un transformer decoder-only estandar con atencion causal, normalizacion RMSNorm y activacion SwiGLU, con 22 capas y dimension de modelo de 2.048. El ajuste conversacional del modelo base se realizo mediante tecnicas de instruction tuning y alineacion (SFT y DPO, segun la documentacion publica de TinyLlama).

La innovacion especifica de esta version es el empaquetado en formato NBX y su integracion con la libreria `neurobrix`, que utiliza kernels Triton para acelerar la inferencia en GPU. No se dispone de informacion sobre si Neurobrix realizo entrenamiento adicional, ajuste fino o solo conversion de formato; la model card no detalla el proceso. El tamano del repositorio (6,6 GB) es considerablemente mayor que el de un checkpoint de 1,1B en fp16 (aproximadamente 2,2 GB), lo que sugiere la inclusion de artefactos de compilacion, multiples precisiones o metadatos del runtime.

## Capacidades

- Generacion de texto en ingles principalmente, con capacidades multilingues limitadas heredadas de TinyLlama.
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Generacion de codigo sencillo y explicaciones tecnicas breves.
- Soporte de conversacion multi-turno en formato chat (heredado del modelo base).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso avanzado.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).
- Inferencia local acelerada mediante Triton, segun las etiquetas del repositorio.

## Casos de uso

- Prototipado de pipelines de generacion de texto en local: el modelo puede ejecutarse en una GPU de consumo gracias a sus 1,1B parametros y al runtime Triton, lo que permite iterar sobre prompts y flujos sin coste de API.
- Asistentes conversacionales ligeros para entornos con recursos limitados: con 2.048 tokens de contexto, es adecuado para turnos cortos en aplicaciones de chat interno o herramientas de soporte simples.
- Generacion de resumenes breves y extraccion de informacion de documentos cortos: el modelo puede procesar fragmentos de texto de hasta 2.048 tokens y producir resumenes concisos.
- Clasificacion y etiquetado de texto mediante prompts: util para tareas de moderacion o categorizacion en lotes pequenos donde no se requiere un modelo grande.
- Evaluacion de formatos de distribucion alternativos: como caso de estudio del formato NBX frente a GGUF o safetensors, relevante para equipos que investigan runtimes de inferencia.
- Educacion y experimentacion con LLMs: el tamano reducido y la licencia Apache 2.0 permiten usarlo en cursos, talleres y entornos de aprendizaje sin restricciones comerciales.
- Generacion de codigo asistida en editores locales: aunque limitado, puede ofrecer autocompletado basico en entornos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2-2,5 GB en fp16; alrededor de 1-1,5 GB en cuantizacion de 8 bits (estimacion basada en el tamano de 1,1B parametros, no confirmada para el formato NBX).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque el modelo es demasiado pequeno para aprovechar GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: libreria `neurobrix` con kernels Triton (segun las etiquetas del repositorio). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| TinyLlama-1.1B-Chat-v1.0-nbx | 1,1B | 2.048 | Apache 2.0 | NBX | Gated en HF |
| TinyLlama-1.1B-Chat-v1.0 (original) | 1,1B | 2.048 | Apache 2.0 | safetensors | Publico en HF |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Publico en HF |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Apache 2.0 | safetensors, GGUF | Publico en HF |

El modelo de Neurobrix comparte arquitectura y rendimiento base con el TinyLlama original, pero se diferencia por el formato NBX y el runtime Triton. Frente a alternativas mas recientes como Qwen2.5-1.5B-Instruct o SmolLM2-1.7B-Instruct, ofrece un contexto mucho menor (2.048 frente a 8.192-32.768 tokens) y una disponibilidad mas restringida (gated). Su ventaja principal es la integracion con el runtime `neurobrix`, no el rendimiento del modelo en si.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de TinyLlama y de los datos de entrenamiento de Llama 2, con posible sesgo de genero, etnia y religion en respuestas abiertas.
- Riesgo de alucinacion: alto en un modelo de 1,1B parametros; no es fiable para tareas que requieran precision factual.
- Limitaciones de contexto: 2.048 tokens es una ventana muy reducida para tareas modernas; no admite documentos largos ni conversaciones extensas.
- Limitaciones de idioma: el modelo base esta optimizado para ingles; el rendimiento en castellano es limitado y no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveat de produccion: el formato NBX es propietario y depende de la libreria `neurobrix`; no hay garantia de soporte a largo plazo ni de compatibilidad con herramientas estandar del ecosistema (vLLM, llama.cpp, Ollama).
- No se documenta el proceso de conversion ni si los pesos son equivalentes al modelo base; conviene validar el comportamiento antes de usar en produccion.
- El tamano del repositorio (6,6 GB) es desproporcionado para un modelo de 1,1B, lo que puede indicar artefactos redundantes o precisiones no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/TinyLlama-1.1B-Chat-v1.0-nbx
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Paper de TinyLlama: https://arxiv.org/abs/2401.02385
