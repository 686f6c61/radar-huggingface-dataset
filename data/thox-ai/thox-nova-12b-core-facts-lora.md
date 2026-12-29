# Thox-ai/thox-nova-12b-core-facts-lora

## Resumen

thox-nova-12b-core-facts-lora es un adaptador LoRA (PEFT) desarrollado por Thox-ai sobre el modelo base google/gemma-4-12b-it, orientado a la generacion de texto conversacional con un conjunto de hechos internos ("Nova Core"). Se distribuye como adaptador de bajo rango (r=16, α=32) en formato safetensors, con un tamano de repositorio de 1,7 GB, y esta etiquetado por el propio autor como "not-for-release" (no apto para publicacion).

El adaptador fue entrenado mediante SFT sobre un conjunto de datos denominado THOX-facts. Segun las evaluaciones registradas en la propia model card, no supera los umbrales de factualidad definidos por el autor: obtiene una puntuacion media de 0,666 sobre un umbral de 3,0 en el conjunto de producto (12 prompts) y de 0,513 sobre 3,0 en el conjunto de empresa (13 prompts), con veredicto FAIL en ambos casos. Su relevancia actual es limitada: es un artefacto interno de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (base: google/gemma-4-12b-it) |
| Parametros totales | No disponible (adaptador LoRA r=16, α=32; el modelo base tiene 12B segun su denominacion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 y α=32 que se aplica sobre el modelo base google/gemma-4-12b-it mediante la libreria PEFT. No se trata de un modelo completo, sino de un conjunto de matrices de bajo rango que modifican los pesos del modelo base. El entrenamiento se realizo mediante SFT (supervised fine-tuning) sobre el conjunto de datos THOX-facts (Nova Core), cuyo contenido, tamano y composicion no estan detallados en la informacion disponible.

No se documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La unica informacion de evaluacion disponible son las puertas de factualidad THOX, con resultados por debajo del umbral en ambos conjuntos.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base gemma-4-12b-it.
- Ajuste especifico sobre hechos internos de THOX ("Nova Core"), aunque las evaluaciones indican que no alcanza los umbrales de factualidad definidos por el autor.
- Capacidades de razonamiento, codigo o matematicas: no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado interno de asistentes conversacionales en ingles: el adaptador puede cargarse sobre gemma-4-12b-it con PEFT para experimentar con respuestas ajustadas a hechos internos de THOX, aunque los resultados de las puertas de factualidad indican que no es fiable para respuestas factuales en produccion.
- Investigacion sobre tecnicas de SFT con LoRA: sirve como caso de estudio de un adaptador de bajo rango (r=16, α=32) entrenado sobre un dataset de hechos acotado, con metricas de evaluacion publicadas (aunque fallidas).
- Evaluacion de pipelines de factualidad: los ficheros de puerta (thox_factuality_gate.json, thox_gate_company.json) permiten reproducir el esquema de evaluacion por prompt y puntuacion media para comparar con otros adaptadores.
- Experimentos de ajuste sobre modelos base Gemma: al ser un adaptador PEFT, puede combinarse o compararse con otros adaptadores sobre el mismo base para estudiar el efecto del ajuste en dominios especificos.
- Docencia y formacion en PEFT: ejemplo practico de carga de un adaptador LoRA con PeftModel.from_pretrained y evaluacion con umbrales definidos por el autor.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes autonomos ni cualquier escenario que requiera fiabilidad factual, dado el veredicto FAIL en ambas puertas de evaluacion y la etiqueta "not-for-release".

## Benchmarks y rendimiento

| Gate file | Suite | Prompts | Mean score | Threshold | Prompts with a fabricated answer | Verdict |
|---|---|---:|---:|---:|---:|---|
| thox_factuality_gate.json | product | 12 | 0.666 | 3.0 | 0 | FAIL |
| thox_gate_company.json | company | 13 | 0.513 | 3.0 | 0 | FAIL |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son las puertas de factualidad THOX, ambas con veredicto FAIL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base gemma-4-12b-it (12B parametros). El adaptador en si ocupa 1,7 GB en disco.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para un modelo base de 12B en precision completa se requeririan GPUs de gama alta (A100, H100) o cuantizacion para GPUs de consumo.
- Cabe en consumer GPU: no disponible; depende de la cuantizacion del modelo base, no documentada.
- Opciones de despliegue: carga mediante PEFT + transformers (PeftModel.from_pretrained con device_map="auto"), segun el ejemplo de la model card. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-nova-12b-core-facts-lora | Adaptador LoRA sobre 12B | No disponible | FAIL en puertas THOX (0,666 y 0,513 sobre umbral 3,0) | gemma | Publico en HF, etiquetado not-for-release |
| google/gemma-4-12b-it (base) | 12B | No disponible | No disponible en esta ficha | gemma | Publico en HF |
| Otros adaptadores LoRA sobre Gemma | No disponible | No disponible | No disponible | gemma | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la informacion proporcionada solo cubre el adaptador y su modelo base.

## Limitaciones y advertencias

- El autor etiqueta el adaptador como "not-for-release" y advierte explicitamente de que no debe publicarse ni promocionarse; la model card indica que falla la puerta de hechos de la empresa.
- Ambas puertas de factualidad THOX tienen veredicto FAIL (puntuaciones medias de 0,666 y 0,513 frente a un umbral de 3,0), lo que indica un riesgo alto de respuestas incorrectas en el dominio para el que fue entrenado.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base Gemma, podria presentar los sesgos del mismo, no evaluados aqui.
- Riesgo de alucinacion: las metricas de factualidad muestran un rendimiento bajo; no se recomienda su uso en escenarios que exijan precision factual.
- Limitaciones de idioma: solo ingles (en).
- Restricciones de licencia: licencia "gemma"; deben respetarse los terminos de la licencia Gemma para cualquier uso, incluido el comercial.
- Caveat de visibilidad: la model card indica que el repositorio es publico en Hugging Face Hub aunque el texto original lo describia como privado o interno; las limitaciones de uso y la licencia siguen aplicando.
- No se documentan requisitos de hardware, contexto, cuantizacion ni benchmarks estandar, lo que dificulta su evaluacion para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-nova-12b-core-facts-lora
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Documentacion del autor: https://docs.thox.ai
