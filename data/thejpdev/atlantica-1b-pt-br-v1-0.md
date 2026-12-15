# thejpdev/atlantica-1b-pt-br-v1.0

## Resumen

Atlantica 1B PT-BR Instruct (identificador `thejpdev/atlantica-1b-pt-br-v1.0`) es un modelo de lenguaje instructivo de aproximadamente 1.000 millones de parametros, desarrollado por el usuario `thejpdev` mediante ajuste supervisado (SFT con LoRA/QLoRA) sobre `unsloth/llama-3.2-1b-instruct-bnb-4bit`. Su proposito es ofrecer un asistente conversacional especializado en portugues de Brasil, capaz de seguir instrucciones, responder preguntas abiertas y resolver tareas sencillas de clasificacion y educacion.

La relevancia del modelo reside en su orientacion a inferencia local ligera: al partir de una base de 1B y distribuirse tambien en formato GGUF, esta pensado para ejecutarse en equipos de consumo con LM Studio u otras herramientas compatibles con llama.cpp. El ajuste se realizo sobre un dataset propio de aproximadamente 572.000 ejemplos en portugues de Brasil (`thejpdev/atlantica-dts-572k-pt-br`), agregado y normalizado a partir de multiples conjuntos publicos.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y GGUF, y declara compatibilidad con `transformers`, text-generation-inference y endpoints. Su evaluacion publicada es muy limitada (un unico benchmark, ARC-Challenge, con 38,8 puntos), por lo que debe considerarse un modelo pequeno de proposito general y no un sistema de razonamiento avanzado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, derivado de `unsloth/llama-3.2-1b-instruct-bnb-4bit`) |
| Parametros totales | ~1.000 millones (aproximadamente 1B, segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens recomendados por el autor; no se especifica la ventana maxima nativa |
| Tipos de cuantizacion | Base cuantizada en 4 bits (bnb-4bit); versiones GGUF publicadas (niveles concretos no disponibles) |
| Idiomas soportados | Portugues de Brasil (pt-BR); el tag de idioma declarado es `pt` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Llama 3.2, heredada de la base `unsloth/llama-3.2-1b-instruct-bnb-4bit`. El entrenamiento consistio en ajuste supervisado (Supervised Fine-Tuning) con tecnicas LoRA/QLoRA, utilizando el framework Hugging Face Transformers junto con Unsloth para optimizar el proceso en memoria reducida. No se documenta el uso de RLHF, DPO ni otras etapas de alineacion adicionales mas alla del ajuste supervisado.

El dataset de ajuste, `thejpdev/atlantica-dts-572k-pt-br`, contiene aproximadamente 572.000 ejemplos en portugues de Brasil, construido mediante la agregacion, normalizacion y estandarizacion de multiples conjuntos publicos orientados a instrucciones y respuestas. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros del ajuste. El autor advierte explicitamente que, aunque el modelo deriva de la base indicada, su comportamiento final ha sido alterado de forma significativa por el fine-tuning y no debe considerarse equivalente al modelo base.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en portugues de Brasil.
- Respuesta a preguntas abiertas y contextuales.
- Clasificacion simple de texto (por ejemplo, analisis de sentimiento en tweets, segun los benchmarks mencionados).
- Tareas educativas y de estilo benchmark en PT-BR (el autor cita ENEM, TweetSentBR y Bluex como referencias de evaluacion).
- Conversacion multi-turno basica, con configuracion recomendada de temperatura 0,6-0,8 y contexto de hasta 2048 tokens.
- Inferencia local ligera mediante GGUF (LM Studio y herramientas compatibles).
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Asistente conversacional local en portugues de Brasil: el modelo puede gestionar conversaciones multi-turno sencillas con hasta 2048 tokens de contexto, ejecutandose en portatiles o equipos de sobremesa sin GPU dedicada mediante GGUF y LM Studio.
- Clasificacion de texto y analisis de sentimiento en redes sociales: el autor lo evalua en TweetSentBR, por lo que resulta adecuado para tareas de etiquetado de sentimiento en portugues dentro de pipelines de moderacion o monitorizacion de marca.
- Apoyo educativo en PT-BR: respuestas a preguntas de cultura general, matematicas basicas y materias escolares, orientado a entornos con recursos limitados donde no es viable un modelo de mayor tamano.
- Prototipado rapido de aplicaciones de chat en portugues: al ser compatible con `transformers`, text-generation-inference y endpoints, permite validar flujos conversacionales antes de migrar a modelos mayores.
- Generacion de texto auxiliar en aplicaciones ofimaticas o de correo: redaccion de borradores, resumenes breves y reformulaciones en portugues de Brasil con baja latencia en hardware de consumo.
- Filtrado y preprocesado de datos en portugues: uso como modelo de etiquetado o generacion de respuestas sinteticas en la construccion de datasets, aprovechando su licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

| Benchmark | Resultado | ± stderr | Configuracion |
|---|---:|---:|---|
| ARC-Challenge | 38,8 | 1,4 | lm-eval, temperature 0; ajustes de razonamiento no registrados |

El autor menciona ademas evaluaciones en ENEM (challenge), TweetSentBR y Bluex, pero no se publican puntuaciones numericas para esas pruebas en la informacion disponible. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~1B, la inferencia en FP16 requeriria aproximadamente 2-3 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1 GB o menos; estos valores son estimaciones genericas y no cifras publicadas por el autor.
- GPU recomendadas: no disponibles en la documentacion. El modelo esta disenado para inferencia local ligera, por lo que cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) seria suficiente en la practica.
- Cabe en GPU consumer: si, dado su tamano de ~1B y la disponibilidad de GGUF; tambien es viable en CPU.
- Opciones de despliegue: Hugging Face Transformers, text-generation-inference (TGI), endpoints compatibles, llama.cpp y LM Studio mediante GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atlantica 1B PT-BR Instruct | ~1B | 2048 recomendados | Apache 2.0 | Hugging Face (safetensors, GGUF) | Fine-tuning en PT-BR sobre Llama 3.2 1B |
| Llama 3.2 1B Instruct | ~1B | 128k (nativo de la familia) | Llama 3.2 Community License | Hugging Face | Modelo base de referencia; multilingue |
| Gemma 2 2B Instruct | ~2B | 8k | Gemma Terms of Use | Hugging Face | Alternativa de tamano similar con soporte multilingue |
| Qwen2.5 1.5B Instruct | ~1,5B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamano cercano con contexto amplio |

No se dispone de comparativas oficiales de rendimiento entre Atlantica 1B PT-BR y estos modelos en la informacion proporcionada; la tabla refleja solo caracteristicas declaradas.

## Limitaciones y advertencias

- Tamano reducido (~1B): capacidad de razonamiento, conocimiento factual y cobertura de tareas limitadas en comparacion con modelos de mayor escala; el resultado de 38,8 en ARC-Challenge es bajo en terminos absolutos.
- Riesgo de alucinacion: como todo modelo de 1B, puede generar afirmaciones incorrectas con aparente seguridad, especialmente en preguntas factuales o matematicas.
- Contexto limitado: el autor recomienda un maximo de 2048 tokens, lo que restringe conversaciones largas y documentos extensos.
- Idioma: el modelo esta orientado exclusivamente a portugues de Brasil; su rendimiento en otros idiomas, incluido el espanol, no esta documentado y previsiblemente sera deficiente.
- Evaluacion escasa: solo se publica un benchmark (ARC-Challenge); no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad.
- Dependencia del modelo base: el autor advierte que el comportamiento final difiere significativamente de la base y no debe asumirse equivalencia.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones heredadas del modelo base Llama 3.2 de Meta, ya que la cadena de licencias puede introducir restricciones adicionales.
- Sesgos: no se documentan analisis de sesgo; el dataset proviene de la agregacion de conjuntos publicos, por lo que puede heredar sesgos de esas fuentes.
- Uso en produccion: sin datos de latencia, throughput ni estabilidad, debe validarse internamente antes de desplegar en entornos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thejpdev/atlantica-1b-pt-br-v1.0
- Dataset de fine-tuning: https://huggingface.co/datasets/thejpdev/atlantica-dts-572k-pt-br
- Modelo base: https://huggingface.co/unsloth/llama-3.2-1b-instruct-bnb-4bit
- Modelos evaluados con TPN Workbench: https://huggingface.co/models?other=tpn-workbench
- Plataforma de evaluacion TPN Workbench: https://bench.trueperformancenetwork.com
