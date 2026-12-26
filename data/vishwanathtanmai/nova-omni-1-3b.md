# vishwanathtanmai/nova-omni-1.3b

## Resumen

Nova Omni 1.3B es un modelo de lenguaje causal de tipo transformer, con 1.346.471.936 parametros, publicado por el usuario vishwanathtanmai y adaptado mediante ajuste fino LoRA desde deepseek-ai/deepseek-coder-1.3b-instruct. Su proposito es ofrecer respuestas detalladas y de formato largo (hasta aproximadamente 10 paginas, 4.500-6.500 palabras) de forma adaptativa a la consulta, abarcando dominios tecnicos como ML, desarrollo web, ciencias y sistemas.

El modelo se distribuye en transformers y ONNX con pesos safetensors, bajo licencia Apache-2.0 y con soporte exclusivo de ingles. Su relevancia radica en que, con solo 1,3B de parametros y sin necesidad de infraestructura grande, permite generar monografias tecnicas estructuradas en Markdown, ademas de respuestas estrictas en JSON, CSV o SQL cuando se solicita.

El autor declara un ajuste llamado nova-llm v0.7.2 ECAL (Energy-Constrained Adaptive Learning) con LoRA suave y condicionamiento para texto largo. No se detallan el dataset de entrenamiento ni el numero de tokens empleados, por lo que estos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Llama, derivado de deepseek-coder-1.3b-instruct) |
| Parametros totales | 1.346.471.936 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona version ONNX ademas de safetensors; cuantizaciones concretas no especificadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de tipo decoder-only (etiquetado como llama en los tags), heredado del checkpoint deepseek-ai/deepseek-coder-1.3b-instruct, con 1,346 mil millones de parametros. Sobre ese modelo base se aplico un ajuste fino mediante LoRA "suave, orientado a preservar la generalizacion", junto con condicionamiento para monografias de formato largo mediante el framework nova-llm v0.7.2 ECAL, que segun el autor cubre 26 tareas procedimentales y de texto largo.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre mecanismos tecnicos adicionales como decodificacion especulativa o atencion lineal. El README menciona un modulo auxiliar `nova_longform.py` con la funcion `generate_adaptive` para escalar la longitud de la respuesta hasta 10 paginas, pero no detalla el mecanismo interno.

## Capacidades

- Generacion de texto en ingles con respuestas detalladas y estructuradas en Markdown (secciones, codigo y matematicas).
- Ajuste adaptativo de profundidad: respuestas concisas o monografias de hasta ~10 paginas (4.500-6.500 palabras) segun la peticion.
- Cumplimiento de formatos estrictos: JSON, CSV, SQL y directivas concisas sin texto adicional.
- Codigo y explicaciones tecnicas en dominios como ML, APIs REST, Docker y maquinas virtuales, ciencias (fotosintesis).
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning, vision, audio ni modo de razonamiento con etiquetas think.
- Soporte multilingue no disponible: el modelo esta entrenado y etiquetado unicamente en ingles.

## Casos de uso

- Generacion de documentacion tecnica extensa: a partir de una pregunta como "Explain Machine Learning from scratch in 10 pages", el modelo produce capitulos estructurados en Markdown, adecuado para guias internas o borradores de documentacion.
- Asistente de FAQs y soporte tecnico en ingles: respuestas multi-seccion sobre conceptos como REST APIs o Docker, aprovechable en bases de conocimiento y chatbots de solo texto.
- Generacion de fragmentos de codigo y explicaciones asociadas: aunque no hay tool calling, puede producir ejemplos de codigo y su explicacion en un solo paso para tutoriales o documentacion de librerias.
- Produccion de salidas estructuradas: al obedecer directivas JSON, CSV o SQL, sirve para generar datos de prueba, plantillas de configuracion o consultas SQL en pipelines internos.
- Material educativo y resumenes largos: su capacidad de formato largo permite crear apuntes o monografias de estudio sobre temas tecnicos en ingles.
- Generacion de borradores para articulos de blog o informes: con salida de miles de palabras en un solo paso, reduce el trabajo inicial de redaccion en dominios tecnicos.
- Prototipado y evaluacion en entornos con recursos limitados: con 1,3B de parametros cabe en GPU de consumo, lo que facilita experimentar en local con transformers u ONNX Runtime.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la verificacion propia del autor en la model card (no son benchmarks estandar):

| Metrica | Checkpoint base | Modelo final |
|---|---:|---:|
| Precision de tokens multi-dominio y texto largo | 62,52 % | 94,33 % |
| Loss de evaluacion / perplejidad | 2,1046 / 8,20 | 0,2394 / 1,27 |
| Suite de verificacion ejecutable en vivo | — | 20/20 (100 %) |
| Suite Q&A detallada con preguntas no vistas | — | 4/4 (100 %) |
| Prueba de escalado a multiples paginas (hasta 10) | — | PASS (596 palabras / 2 capitulos) |
| Rondas de reparacion | — | 1 |

No se han publicado resultados de benchmarks en la informacion disponible para pruebas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: en bfloat16, aproximadamente 2,7 GB solo para pesos (1,346B x 2 bytes), mas cache KV y overhead; en float32, unos 5,4 GB. En cuantizacion de 8 bits rondaria 1,4 GB y en 4 bits unos 0,7-1 GB, aunque el autor no publica variantes cuantizadas concretas.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM para bfloat16/float32, como RTX 3060, RTX 4060 o RTX 4090; en entornos profesionales puede ejecutarse en A100, H100 o L4 sin necesidad de tensor parallelism.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4-6 GB de VRAM en bfloat16; con cuantizacion cabe en GPUs de 2-4 GB.
- Opciones de despliegue: transformers (TextStreamer, pipeline), Text Generation Inference (tag text-generation-inference), endpoints compatibles segun metadatos del Hub, y ONNX Runtime por la presencia de artefactos ONNX. No se menciona soporte explicito en llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| nova-omni-1.3b | 1,346B | no disponible | Respuestas largas adaptativas sobre base deepseek-coder-1.3b-instruct | Apache-2.0 | Hugging Face (324 descargas) |
| deepseek-ai/deepseek-coder-1.3b-instruct (base) | ~1,346B | no disponible en la informacion | Codigo e instrucciones generales en ingles | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | ~1,1B | no disponible en la informacion | Chat general multilingue (ingles mayoritario) | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5B | no disponible en la informacion | Instrucciones generales, soporte multilinguismo | Apache-2.0 | Hugging Face |

Los modelos alternativos se incluyen por categoria (modelos de ~1-1,5B orientados a instrucciones), pero no hay datos de rendimiento comparables publicados en la informacion disponible para contrastar.

## Limitaciones y advertencias

- Solo ingles: no ofrece capacidades multilingues, por lo que su uso en castellano u otros idiomas no esta soportado.
- Riesgo de alucinacion: como modelo pequeno de 1,3B, puede generar afirmaciones incorrectas o codigo no verificado; las metricas de la model card son autoinformadas y no provienen de benchmarks independientes.
- Sesgos conocidos: no disponibles, pero hereda los sesgos del checkpoint base deepseek-coder-1.3b-instruct y del corpus de entrenamiento no documentado.
- Longitud de contexto no disponible: puede limitar conversaciones multi-turno largas y condicionar el escalado a 10 paginas, cuyo mecanismo real no se detalla.
- Licencia: Apache-2.0 permite uso comercial con atribucion y avisos, pero el modelo se distribuye como trabajo derivado con un modulo auxiliar (`nova_longform.py`) no documentado en detalle.
- En produccion: la procedencia del ajuste (nova-llm v0.7.2 ECAL) y el dataset no estan verificados de forma externa; conviene validar las salidas antes de desplegarlo en tareas criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishwanathtanmai/nova-omni-1.3b
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct
