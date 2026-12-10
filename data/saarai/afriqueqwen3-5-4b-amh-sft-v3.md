# SaarAI/AfriqueQwen3.5-4B-amh-sft-v3

## Resumen

AfriqueQwen3.5-4B-amh-sft-v3 es un ajuste fino supervisado (SFT) del modelo McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1, desarrollado por SaarAI con el objetivo de mejorar el rendimiento en amárico (am), una lengua semítica hablada principalmente en Etiopía. El modelo parte de la familia Qwen3.5, una arquitectura transformer multimodal de tipo image-text-to-text, y conserva el soporte para inglés (en) heredado del modelo base. Con 4.539.265.536 parámetros totales, se posiciona en la gama de 4B, un tamano que permite despliegue en hardware consumer de gama alta.

El ajuste se realizo mediante full-finetune con la herramienta LLaMA-Factory, un pipeline ampliamente usado para SFT sobre modelos abiertos. El modelo resultante esta orientado a generacion de texto conversacional y tareas de instruccion, y mantiene la capacidad multimodal del modelo base (entrada de imagen y texto). Es relevante ahora por su enfoque en una lengua de bajos recursos como el amárico, donde existen pocos modelos ajustados de este tamano y con licencia permisiva.

La licencia CC-BY-4.0 permite uso comercial con atribucion, lo que lo hace atractivo para aplicaciones de traduccion, atencion al cliente y generacion de contenido en amárico. El acceso esta restringido (gated) en Hugging Face y requiere aceptar las condiciones del autor. Su tamano de repo (9,1 GB) sugiere pesos en safetensors en precision completa o bf16, sin cuantizaciones publicadas en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 4.539.265.536 (~4,54B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | am (amárico), en (ingles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Modelo base | McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 |
| Metodo de ajuste | Full fine-tune (SFT) con LLaMA-Factory |
| Pipeline | text-generation |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen3.5, un transformer multimodal disenado para entrada de imagen y texto (image-text-to-text). El modelo base, AfriqueQwen3.5-4B-50Langs-Instruct-v1 de McGill-NLP, es un ajuste de instruccion multilingue que cubre 50 lenguas, sobre el que SaarAI aplico un segundo ajuste supervisado especifico para amárico. El pipeline de entrenamiento uso LLaMA-Factory en modo full-finetune, es decir, se actualizaron todos los parametros del modelo, no solo adaptadores LoRA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de SFT ni si se aplicaron etapas de RLHF o DPO en este ajuste concreto. Tampoco se detalla si se congelaron las capas del encoder visual durante el SFT. La innovacion principal es la especializacion en una lengua de bajos recursos (amárico) manteniendo el soporte bilingue am/en, partiendo de un modelo base ya multilingue. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional e instruccional en amárico e ingles.
- Capacidad multimodal heredada del modelo base: entrada de imagen y texto (image-text-to-text).
- Razonamiento y respuesta a instrucciones en formato chat (conversacional).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a am y en segun los tags del modelo.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion amárico-ingles: el modelo puede usarse para traduccion bidireccional en entornos de documentacion, prensa o comunicacion institucional, aprovechando su entrenamiento bilingue sobre el modelo base de 50 lenguas.
- Atencion al cliente en amárico: gestion de conversaciones multi-turno en amárico para empresas que operan en Etiopía, con respuestas en el idioma local y escalado a ingles cuando sea necesario.
- Generacion de contenido local: redaccion de articulos, resumenes y publicaciones en amárico para medios digitales o redes sociales, con la posibilidad de procesar imagenes adjuntas gracias a la entrada multimodal.
- Asistentes educativos: tutoria y explicacion de conceptos en amárico para estudiantes, con capacidad de describir imagenes de libros de texto o diagramas.
- Procesamiento de documentos con imagenes: extraccion y descripcion de contenido visual (formularios, carteles, capturas) combinado con texto en amárico, util en digitalizacion de archivos.
- Chatbots de soporte interno: despliegue de asistentes para empleados en empresas etiopes que necesiten consultas en amárico sobre politicas o procedimientos, con fallback a ingles.
- Prototipado de aplicaciones multilingues: base para experimentos de NLP en amárico dado su tamano contenido (4,5B) y licencia permisiva, adecuado para equipos con presupuesto limitado de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 16-24 GB para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: ~5-6 GB de pesos; en 4 bits: ~3 GB de pesos (requiere cuantizacion propia, no publicada en el repo).
- GPU recomendadas: A100 40GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 con contexto limitado.
- Cabe en GPU consumer: si, en RTX 4090/3090 en bf16; en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) requiere cuantizacion.
- Opciones de despliegue: transformers (libreria nativa del repo), vLLM y TGI para serving; llama.cpp/Ollama requeririan conversion a GGUF no publicada; LLaMA-Factory para reentrenamiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| SaarAI/AfriqueQwen3.5-4B-amh-sft-v3 | ~4,54B | no disponible | am, en | CC-BY-4.0 | Gated |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 (base) | ~4,5B | no disponible | 50 lenguas | no disponible en la informacion | no disponible |
| Qwen3.5-4B (familia base) | ~4B | no disponible | multilingue | no disponible en la informacion | no disponible |

La comparativa se limita al modelo base y a la familia Qwen3.5 por falta de datos publicados sobre alternativas ajustadas especificamente para amárico en este rango de tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de un modelo multilingue, puede heredar sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinacion: presente como en cualquier LLM; mayor en amárico por menor volumen de datos de entrenamiento en lenguas de bajos recursos.
- Limitaciones de contexto: la longitud de contexto no esta documentada; conviene validarla empiricamente antes de desplegar en produccion.
- Limitaciones de idioma: solo se declaran am y en; el rendimiento en otras lenguas no esta garantizado aunque el modelo base cubra 50.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y mantener la licencia en obras derivadas.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de despliegues.
- Full-finetune sobre 4,5B puede haber provocado olvido catastrofico parcial de capacidades del modelo base; no hay evaluacion publicada que lo confirme o descarte.
- No hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) publicadas, lo que limita el despliegue en hardware de baja VRAM sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SaarAI/AfriqueQwen3.5-4B-amh-sft-v3
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1
- LLaMA-Factory (repositorio): https://github.com/hiyouga/LLaMA-Factory
- Perfil del autor en Hugging Face: https://huggingface.co/SaarAI
