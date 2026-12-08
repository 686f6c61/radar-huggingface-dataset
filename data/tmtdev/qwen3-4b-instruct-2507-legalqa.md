# tmtdev/Qwen3-4B-Instruct-2507-LegalQA

## Resumen

Qwen3-4B-Instruct-2507-LegalQA es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario tmtdev y publicado en Hugging Face. Se trata de una variante especializada en preguntas y respuestas de ambito legal, construida a partir de la version cuantizada en 4 bits del modelo base distribuida por Unsloth (unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit). El modelo hereda la arquitectura transformer densa de la familia Qwen3, con aproximadamente 4 mil millones de parametros, y esta pensado para tareas de generacion de texto y respuesta a consultas juridicas en ingles.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial y modificacion, y se distribuye en formato safetensors compatible con transformers y text-generation-inference. El entrenamiento se realizo con la libreria Unsloth, que acelera el proceso de ajuste fino, segun indica la propia model card. La informacion publicada por el autor es muy escasa: no se detallan el dataset de entrenamiento, los hiperparametros, la longitud de contexto efectiva tras el ajuste ni resultados de evaluacion.

Por su tamano (4B) y su especializacion, el modelo resulta relevante para desarrolladores que necesitan un asistente legal ligero que pueda desplegarse en hardware modesto, aunque la ausencia de documentacion tecnica y de benchmarks publicados limita seriamente su evaluacion rigurosa antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4 mil millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base de partida es bnb-4bit; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con aproximadamente 4 mil millones de parametros. El punto de partida es la version cuantizada en 4 bits (bnb-4bit) publicada por Unsloth, sobre la que se aplico un entrenamiento con la libreria Unsloth y el framework TRL, segun las etiquetas del repositorio. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset legal utilizado, ni si se aplicaron tecnicas de RLHF o DPO posteriores al ajuste supervisado.

No se documentan innovaciones tecnicas adicionales ni detalles sobre la receta de entrenamiento (learning rate, epochs, tamano de lote, etc.). Tampoco se indica si el ajuste preserva la ventana de contexto original del modelo base ni si se modifico la tokenizacion o el chat template. Esta falta de informacion impide reproducir el entrenamiento o auditar su calidad.

## Capacidades

- Generacion de texto y respuesta a preguntas de ambito legal en ingles.
- Razonamiento basico y respuesta a consultas multi-turno (heredado del modelo base Qwen3-Instruct).
- Soporte de tool calling y function calling (heredado del modelo base, no verificado tras el ajuste).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base, no verificadas).
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en esta variante.

## Casos de uso

- Asistente de consultas legales basicas: el modelo puede responder preguntas frecuentes sobre contratos, normativa o procedimientos en ingles, aprovechando su ajuste especifico en dominio legal.
- Clasificacion y resumen de documentos juridicos: util para resumir contratos o extraer clausulas relevantes en pipelines de procesamiento documental.
- Generacion de borradores de textos legales: redaccion asistida de clausulas, avisos o correspondencia formal en ingles.
- Soporte a equipos de compliance: respuesta a preguntas internas sobre politicas y normativa, con supervision humana obligatoria.
- Prototipado rapido de chatbots legales: su tamano de 4B permite desplegarlo en una unica GPU consumer para demos y pruebas de concepto.
- Filtrado y triaje de consultas juridicas: clasificacion inicial de tickets o consultas entrantes antes de derivarlas a un especialista.
- Investigacion academica sobre ajuste fino en dominios especializados: como caso de estudio de fine-tuning con Unsloth sobre un modelo Qwen3 cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en FP16 para 4B parametros; unos 3-4 GB en cuantizacion 4 bits (GGUF Q4).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10G, L4 o superiores para FP16; GPUs con 8 GB o mas para cuantizaciones de 4 bits.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores) usando cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF), entre otras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| tmtdev/Qwen3-4B-Instruct-2507-LegalQA | ~4B | no disponible | Apache 2.0 | Legal (ingles) |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Apache 2.0 | Generalista |
| Modelos legales de 7B-13B (p. ej. variantes de Llama ajustadas) | 7B-13B | variable | variable | Legal |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion tecnica practicamente inexistente: no se detallan dataset, hiperparametros ni evaluacion, lo que impide auditar la calidad del ajuste.
- Riesgo elevado de alucinacion en materia legal: un modelo de 4B ajustado con datos no documentados puede generar referencias normativas o jurisprudencia inexactas; requiere siempre supervision de un profesional.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos de entrenamiento.
- Limitacion de idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no especificada tras el ajuste; se desconoce si se preserva la del modelo base.
- Uso comercial permitido por la licencia Apache 2.0, pero la responsabilidad sobre la exactitud del contenido legal recae en el integrador.
- Sin descargas ni validacion comunitaria (0 descargas, 0 likes en el momento de la consulta), lo que reduce la confianza en su robustez.
- No apto como sustituto de asesoramiento juridico profesional en ningun caso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tmtdev/Qwen3-4B-Instruct-2507-LegalQA
- Modelo base (Unsloth, bnb-4bit): https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
