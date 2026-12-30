# Tuwhy/Qwen3-VL-4B-Instruct-OPSD-Safety-FKL

## Resumen

Qwen3-VL-4B-Instruct-OPSD-Safety-FKL es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicado por el usuario Tuwhy en Hugging Face. El modelo resultante mantiene la arquitectura Qwen3-VL y el pipeline image-text-to-text del modelo base, pero ha sido especializado en evaluacion de seguridad multimodal mediante un proceso de destilacion auto-dirigida on-policy (OPSD) con divergencia KL forward sobre el vocabulario completo (FKL).

El ajuste se ha realizado sobre pares de imagenes y preguntas del dataset MIS (Tuwhy/MIS_Train), orientado a evaluacion de seguridad multimodal. El proceso de entrenamiento utiliza un modelo profesor congelado (copia del modelo inicial) que puntua las respuestas generadas por el estudiante con acceso a una respuesta de referencia, lo que permite alinear el comportamiento del modelo hacia respuestas seguras sin necesidad de un reward model externo.

El modelo es relevante para desarrolladores e investigadores que necesitan un modelo de vision-lenguaje de 4.4 mil millones de parametros con comportamiento alineado en seguridad multimodal, ejecutable en hardware de consumo y compatible con el ecosistema transformers y endpoints de Hugging Face. El repositorio ocupa 17.8 GB e incluye pesos completos en formato Safetensors junto con la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-lenguaje, transformer multimodal) |
| Parametros totales | 4.437.815.808 (4.44 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en Safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | Safetensors |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 17.8 GB |
| Metodo de ajuste | OPSD (on-policy self-distillation) con KL forward sobre vocabulario completo (FKL) |
| Dataset de ajuste | Tuwhy/MIS_Train (pares imagen-pregunta para seguridad multimodal) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL del modelo base Qwen/Qwen3-VL-4B-Instruct, un transformer multimodal disenado para tareas image-text-to-text (entrada conjunta de imagen y texto, salida de texto). El modelo base tiene 4.44 mil millones de parametros, lo que lo situa en la categoria de modelos de vision-lenguaje de tamano medio, aptos para despliegue en GPU de consumo.

El ajuste fino se realizo mediante on-policy self-distillation (OPSD) con divergencia KL forward sobre el vocabulario completo (FKL). En este esquema, el estudiante (el modelo que se entrena) genera respuestas a las peticiones originales del dataset MIS; una copia congelada del modelo de partida actua como profesor y puntua esas respuestas con acceso a una respuesta de referencia. La perdida FKL empuja la distribucion de probabilidad del estudiante hacia la del profesor en cada token, lo que permite alinear el comportamiento hacia respuestas seguras sin un reward model separado ni RLHF clasico. El entrenamiento se realizo sobre pares de imagenes y preguntas del dataset Tuwhy/MIS_Train, orientado a evaluacion de seguridad multimodal.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): el modelo recibe una imagen y una pregunta o instruccion textual y produce una respuesta textual.
- Evaluacion de seguridad multimodal: el ajuste OPSD/FKL esta orientado a que el modelo responda de forma alineada ante peticiones que combinan imagen y texto potencialmente sensibles.
- Conversacion multi-turno: la model card indica el uso de la plantilla de chat incluida en el repositorio para inferencia, lo que habilita dialogos multi-turno.
- Razonamiento visual y descripcion de imagenes: capacidades heredadas del modelo base Qwen3-VL-4B-Instruct.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende de las capacidades del modelo base; no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no documentados en la model card).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion de contenido multimodal en plataformas: el modelo puede evaluar pares imagen-texto de usuarios y clasificar o describir riesgos de seguridad, aprovechando el ajuste especifico sobre el dataset MIS para respuestas alineadas ante contenido sensible.
- Evaluacion automatica de seguridad de modelos VLM: investigadores pueden usar este modelo como evaluador o juez en pipelines de red-teaming multimodal, generando respuestas seguras de referencia frente a prompts adversarios con imagen.
- Filtrado previo de imagenes en pipelines de ingesta: integrado en un servicio de moderacion, el modelo analiza imagenes acompanadas de texto (titulos, descripciones, comentarios) para detectar contenido no permitido antes de su publicacion.
- Asistentes visuales con requisitos de seguridad: aplicaciones de asistencia sobre imagenes (accesibilidad, descripcion de escenas) donde se necesita un comportamiento conservador ante peticiones ambiguas o sensibles.
- Investigacion en alineacion y destilacion: el modelo sirve como caso de estudio reproducible de OPSD con KL forward sobre vocabulario completo, util para comparar con RLHF, DPO u otros esquemas de alineacion en modelos multimodales pequenos.
- Despliegue en entornos con recursos limitados: con 4.44 B de parametros, el modelo puede servirse en una unica GPU de consumo (por ejemplo, RTX 4090) mediante transformers o motores compatibles, lo que facilita prototipos de moderacion multimodal en local.
- Generacion de respuestas seguras en cuadros de mando internos: integrado como endpoint compatible con la API de Hugging Face (tag endpoints_compatible), puede conectarse a flujos internos de revision de contenido con la plantilla de chat incluida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 9 GB solo para pesos (4.44 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, del orden de 10-12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4.5-5 GB para pesos, mas overhead; en torno a 6-8 GB en total.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2.5-3 GB para pesos, mas overhead; en torno a 4-6 GB en total. El autor no publica versiones cuantizadas, por lo que habria que generarlas a partir de los Safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en BF16 con margen; GPUs de 8-12 GB (RTX 4070, RTX 3060 12 GB) viables con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en BF16 y en GPUs de 8-12 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada en la model card), endpoints de Hugging Face (tag endpoints_compatible), y motores compatibles con Safetensors y arquitectura Qwen3-VL como vLLM o TGI (no confirmado explicitamente en la model card). Para llama.cpp/Ollama seria necesario convertir los pesos a GGUF, no publicado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-OPSD-Safety-FKL | 4.44 B | no disponible | Seguridad multimodal (OPSD + FKL) | no disponible | Hugging Face (Tuwhy) |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | 4.44 B | no disponible | Vision-lenguaje generalista | no disponible en la informacion proporcionada | Hugging Face (Qwen) |
| Otros VLM de ~4 B (por ejemplo, familias Qwen2.5-VL o Gemma 3 Vision) | ~3-4 B | no disponible | Vision-lenguaje generalista | no disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita al modelo base y a la categoria general de VLM de ~4 B; no se dispone de datos de benchmarks ni de licencias de los alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el modelo base Qwen3-VL-4B-Instruct, es previsible que arrastre los sesgos de su dataset de preentrenamiento y ajuste, pero no hay informacion especifica.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo VLM de 4 B, puede generar descripciones o respuestas plausibles pero incorrectas sobre el contenido de la imagen.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la model card; no se puede garantizar cobertura multilingue ni contextos largos.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada; antes de uso comercial debe verificarse la licencia del modelo base Qwen/Qwen3-VL-4B-Instruct y la del propio repositorio.
- Caveat de produccion: el modelo es un ajuste de seguridad sobre un dataset especifico (MIS); su comportamiento fuera de esa distribucion de prompts no esta validado. No se han publicado benchmarks ni evaluaciones de seguridad independientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un modelo reciente sin validacion comunitaria.
- El ajuste OPSD/FKL puede inducir respuestas excesivamente conservadoras o rechazos ante peticiones benignas que se parezcan a las del dataset de seguridad; conviene evaluar la tasa de falsos positivos en el caso de uso concreto.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ); el despliegue en GPUs pequenas requiere cuantizar los Safetensors manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tuwhy/Qwen3-VL-4B-Instruct-OPSD-Safety-FKL
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Tuwhy/MIS_Train
