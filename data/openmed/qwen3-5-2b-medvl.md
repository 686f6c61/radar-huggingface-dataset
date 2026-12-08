# OpenMed/Qwen3.5-2B-MedVL

## Resumen

Qwen3.5-2B-MedVL es un ajuste fino del modelo multimodal Qwen/Qwen3.5-2B, desarrollado por OpenMed, orientado a respuesta visual a preguntas (VQA) en el dominio medico. El modelo parte de una base de 2.213.241.664 parametros (aproximadamente 2,2 mil millones) y ha sido entrenado sobre cerca de 200.000 registros de VQA medica generados mediante el pipeline SynthVision del mismo autor. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors.

El problema que aborda es la brecha entre los modelos de vision-lenguaje generalistas y las necesidades del analisis de imagenes clinicas: radiografias, imagenes de patologia y otras modalidades requieren respuestas precisas y concisas sobre hallazgos. El ajuste fino mediante LoRA sobre un modelo base compacto busca mejorar la exactitud en dominios medicos sin incurrir en los costes de un modelo de gran escala.

Su relevancia actual radica en que demuestra que un ajuste fino ligero (350 pasos, LoRA de rango 64) sobre un modelo de 2B puede producir mejoras sustanciales en benchmarks medicos especificos, con un incremento medio de +15,0% en Exact Match frente al modelo base. El modelo esta pensado para investigacion y evaluacion, no como sustituto del criterio clinico profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5), vision-lenguaje |
| Parametros totales | 2.213.241.664 (aprox. 2,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa max_model_len=4096 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF oficial) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto mediante un procesador comun (AutoProcessor) y un modelo de imagen-a-texto (AutoModelForImageTextToText). El ajuste fino se realizo con LoRA de rango 64 y alpha 64, aplicado a los modulos q_proj, v_proj, k_proj, o_proj, gate_proj, up_proj y down_proj, es decir, sobre las proyecciones de atencion y las capas feed-forward del transformer.

El entrenamiento utilizo aproximadamente 200.000 registros de VQA medica procedentes del pipeline SynthVision, con una tasa de aprendizaje de 1e-4 y programacion coseno, durante 350 pasos, con weight decay de 0,01. Se ejecuto en 4 GPU NVIDIA A100 de 80 GB (48 vCPU, 568 GB de RAM) mediante Hugging Face Jobs, con un tiempo de entrenamiento de aproximadamente una hora. No se documentan fases de RLHF o DPO; el ajuste es supervisado sobre pares imagen-pregunta-respuesta.

Una nota tecnica relevante de la model card: requiere transformers>=5.3.0 y advierte de no instalar el paquete `fla`, que provoca fallos en Python 3.10.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes medicas, con respuestas en texto.
- Procesamiento conjunto de imagen y texto mediante plantilla de chat multimodal.
- Generacion de texto descriptivo sobre hallazgos en imagenes clinicas.
- Soporte de inferencia en transformers, vLLM y SGLang, con API compatible con OpenAI en SGLang.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, audio ni vision mas alla de la VQA.

## Casos de uso

- Analisis de radiografias de torax: el modelo responde a preguntas sobre hallazgos clave en una radiografia, como se muestra en el ejemplo de la model card, adecuado para prototipos de asistencia a la lectura de imagenes.
- Evaluacion de imagenes de patologia: con un Exact Match de 0,4748 en PathVQA, puede emplearse en tareas de pregunta-respuesta sobre laminas histologicas dentro de entornos de investigacion.
- Conjuntos de datos medicos multilingues en ingles: al estar entrenado sobre VQA-RAD y SLAKE, sirve para experimentos de recuperacion de informacion clinica en ingles.
- Generacion de descripciones estructuradas de imagenes: util para anotacion asistida de datasets medicos, dado su entrenamiento sobre 200.000 registros sinteticos.
- Despliegue en servidores de inferencia: su compatibilidad con vLLM y SGLang permite integrarlo en servicios con API compatible con OpenAI para demos y evaluaciones.
- Filtrado y triaje de imagenes en pipelines de investigacion: puede clasificar o responder preguntas sobre grandes lotes de imagenes medicas en entornos controlados.
- Educacion y formacion: como herramienta de practica para estudiantes que plantean preguntas sobre imagenes clinicas, siempre con supervision profesional.

## Benchmarks y rendimiento

Resultados de Exact Match publicados en la model card:

| Split | VQA-RAD | PathVQA | SLAKE | Avg EM |
|---|---|---|---|---|
| Base (Qwen3.5-2B) | 0,5477 | 0,3822 | 0,5617 | 0,4972 |
| Fine-tuned | 0,5521 | 0,4748 | 0,6880 | 0,5716 |
| Delta | +0,8% | +24,2% | +22,5% | +15,0% |

Las mayores ganancias se observan en PathVQA y SLAKE, mientras que en VQA-RAD la mejora es marginal (+0,8%).

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,2B parametros, en precision completa (fp16/bf16) se requieren aproximadamente 4,4 GB solo para pesos, mas memoria para el procesador de vision y el cache KV; en la practica, entre 6 y 10 GB segun la longitud de contexto y el tamano de imagen.
- GPU recomendadas: A100 80GB (usada en entrenamiento), H100, y GPUs de consumo como RTX 4090 o RTX 3090 para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas de VRAM en fp16; en cuantizacion de 8 bits o 4 bits cabria en GPUs con 4-6 GB, aunque no se publican pesos GGUF oficiales.
- Opciones de despliegue: transformers (>=5.3.0), vLLM, SGLang. No se documenta soporte oficial de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks medicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/Qwen3.5-2B-MedVL | 2,2B | no disponible | Avg EM 0,5716 | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2,2B | no disponible | Avg EM 0,4972 | no disponible en la informacion | Hugging Face |
| Otros modelos medicos VQA de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico contraste documentado es frente al modelo base, sobre el que mejora un +15,0% en Exact Match medio.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion en respuestas sobre hallazgos clinicos; no debe usarse como herramienta diagnostica sin validacion profesional.
- El modelo se ha ajustado sobre datos sinteticos del pipeline SynthVision, lo que puede introducir sesgos de distribucion respecto a imagenes clinicas reales.
- La mejora en VQA-RAD es marginal (+0,8%), lo que sugiere un rendimiento desigual entre subdominios.
- Requiere transformers>=5.3.0 y advierte de no instalar `fla` en Python 3.10, lo que limita la compatibilidad con entornos antiguos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el ambito medico exige cumplimiento normativo adicional (por ejemplo, regulacion de dispositivos medicos) que la licencia no cubre.
- No se publican pesos cuantizados oficiales ni datos de latencia/throughput, lo que dificulta planificar despliegues en produccion.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog de SynthVision: https://huggingface.co/blog/OpenMed/synthvision
- Codigo fuente: https://github.com/openmed-labs/synthvision
- Coleccion de artefactos SynthVision: https://huggingface.co/collections/OpenMed/synthvision-69baac655b557943aa1babd3
- OpenMed en Hugging Face: https://huggingface.co/OpenMed
- Documentacion de Hugging Face Jobs: https://huggingface.co/docs/hub/jobs
