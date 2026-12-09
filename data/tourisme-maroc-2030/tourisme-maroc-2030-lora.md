# tourisme-maroc-2030/tourisme-maroc-2030-lora

## Resumen

El adaptador LoRA `tourisme-maroc-2030-lora` es un ajuste fino del modelo base Qwen2.5-3B-Instruct desarrollado por el equipo del proyecto de máster IGOV-TAM (FSR Rabat) para construir un asistente turístico multilingüe orientado al Mundial 2030 en Marruecos (Rabat, Casablanca y Marrakech). No se trata de un modelo independiente, sino de un adaptador PEFT que debe cargarse junto con los pesos del modelo base; el repositorio ocupa apenas 0,1 GB porque contiene exclusivamente los tensores LoRA.

El adaptador no memoriza hechos: aprende la forma de la respuesta, es decir, contestar a partir de pasajes recuperados, citar la fuente y rechazar la respuesta cuando la información no aparece en el contexto. Los hechos provienen de un sistema RAG externo basado en ChromaDB y el modelo de embeddings `paraphrase-multilingual-MiniLM-L12-v2`. Sin pasajes en el prompt, el modelo puede inventar, según advierte el propio autor.

Es relevante como ejemplo de adaptación ligera de un modelo de 3B parámetros para un dominio vertical con recursos limitados: se entrenó con QLoRA sobre una GPU T4 de Colab, con 179 ejemplos y 3 épocas. Su licencia es la Qwen Research License, de uso exclusivamente no comercial, lo que restringe su aplicación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; existe una version fusionada GGUF Q8_0 en otro repositorio |
| Idiomas soportados | Frances, ingles y espanol (la darija no esta soportada) |
| Licencia | Qwen Research License (uso no comercial, investigacion y evaluacion) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); GGUF Q8_0 en el repositorio fusionado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El ajuste se realiza con QLoRA, con rango r = 16, alpha = 32, learning rate 2e-4 y 3 epocas sobre una GPU T4 de Google Colab. Los modulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, se adaptan tanto las proyecciones de atencion como las del bloque feed-forward.

El conjunto de datos es muy reducido: 179 ejemplos (160 de entrenamiento y 19 de validacion) en frances, ingles y espanol, cada uno con pasajes RAG insertados en el prompt y ejemplos explicitos de rechazo. La perdida de validacion final fue de 0,467. No se emplearon tecnicas de RLHF ni DPO; el comportamiento de citacion y rechazo se aprende por imitacion supervisada. La darija no formo parte del entrenamiento en ningun momento.

## Capacidades

- Generacion de texto conversacional en frances, ingles y espanol.
- Respuesta fundamentada en pasajes RAG: el adaptador cita la fuente cuando la informacion aparece en el contexto.
- Rechazo explicito cuando la informacion solicitada no esta en los pasajes proporcionados (con falsos rechazos documentados).
- Formato de respuesta orientado a asistencia turistica (atracciones, recomendaciones, datos practicos).
- No soporta tool calling ni function calling de forma nativa mas alla de lo que ofrece el modelo base.
- No soporta razonamiento multi-paso ni modo thinking explicito.
- No soporta vision, audio ni modalidades adicionales.
- No soporta darija; ante entradas en ese idioma responde en frances.

## Casos de uso

- Asistente turistico para el Mundial 2030: desplegado junto con un RAG sobre documentos oficiales de Rabat, Casablanca y Marrakech, responde a turistas en frances, ingles o espanol citando la fuente de cada dato.
- Chatbot de atencion en oficinas de turismo: integrado en un backend con ChromaDB, gestiona consultas multi-turno sobre transporte, alojamiento y eventos, con rechazo controlado cuando la respuesta no esta en la base documental.
- Demo academica de pipelines RAG: sirve como ejemplo reproducible de QLoRA sobre un modelo de 3B con recursos de una sola GPU T4, util para docencia e investigacion.
- Prototipo de asistente multilingue para eventos deportivos: la misma receta (adaptador + RAG) puede replicarse para otras citas con documentacion acotada.
- Evaluacion de tecnicas de calibracion de rechazo: el adaptador permite estudiar el equilibrio entre errores afirmados y rechazos erroneos en asistentes fundamentados.
- Despliegue local en Ollama o llama.cpp: mediante la version fusionada GGUF Q8_0, puede ejecutarse en portatiles con GPU consumer para pruebas de concepto sin conexion.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre 30 preguntas, con puntuacion de 0 a 2 en tres criterios (exactitud, cita de fuente e idioma), maximo 6 por pregunta y 180 en total:

| Metrica | Modelo ajustado | Qwen2.5-3B base |
|---|---|---|
| Puntuacion total (sobre 180) | 105 | 103 |
| Errores afirmados | 4 | 8 |
| Rechazos erroneos | 11 | 8 |

El autor advierte de reservas metodologicas: una sola ejecucion, un unico evaluador y el modelo base evaluado en Q4_K_M frente al ajustado en Q8_0. La mejora se concentra en la fiabilidad (menos errores afirmados), no en la exactitud factual, que depende del RAG. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA anade un coste marginal; el modelo base de 3B en FP16 requiere aproximadamente 6-7 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2-3 GB.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3060/4060/4090 para inferencia en consumer, A100 o H100 para despliegues con concurrencia.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas en FP16 y en 4 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: transformers + peft, llama.cpp y Ollama mediante la version fusionada GGUF Q8_0, y vLLM o TGI si se fusionan los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tourisme-maroc-2030-lora | 3B (base) + LoRA | No disponible | Asistente turistico con RAG | Qwen Research (no comercial) | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | No disponible | Instruccion general | Qwen Research | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | No disponible | Instruccion general | Qwen Research | Hugging Face |
| Llama 3.2 3B Instruct | 3B | No disponible | Instruccion general | Llama 3.2 Community | Hugging Face |

La comparacion directa con modelos de proposito general no es significativa en exactitud turistica sin el mismo RAG; la ventaja del adaptador es el formato de citacion y rechazo, no el conocimiento factual.

## Limitaciones y advertencias

- Sin pasajes RAG en el prompt, el modelo puede inventar hechos; el autor lo desaconseja para uso aislado.
- La darija no esta soportada: ante entradas en ese idioma responde en frances.
- Rechaza en ocasiones informacion que si existe en los pasajes (11 rechazos erroneos frente a 8 del modelo base en la evaluacion).
- Los horarios de tren no son fiables segun el propio autor.
- Dataset de entrenamiento muy pequeno (179 ejemplos), lo que limita la generalizacion a dominios y estilos no vistos.
- Evaluacion con una sola ejecucion y un unico evaluador, con modelos comparados en cuantizaciones distintas (Q4_K_M frente a Q8_0).
- Licencia Qwen Research: uso exclusivamente no comercial, de investigacion y evaluacion; no apta para produccion comercial sin licencia adicional.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/tourisme-maroc-2030/tourisme-maroc-2030-lora
- Version fusionada GGUF Q8_0: https://huggingface.co/tourisme-maroc-2030/tourisme-maroc-2030-q8-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Modelo de embeddings del RAG: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
