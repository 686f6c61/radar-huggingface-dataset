# shi-rq/CaIR_SuperGPQA_Llama-3-8B-Instruct

## Resumen

CaIR_SuperGPQA_Llama-3-8B-Instruct es un ajuste fino de Meta-Llama-3-8B-Instruct publicado por el usuario shi-rq en Hugging Face. El modelo se ha entrenado sobre el conjunto de datos SuperGPQA, un benchmark de preguntas y respuestas de nivel experto que abarca multiples disciplinas academicas, y esta orientado a tareas de question answering profesional. La model card lo presenta como un modelo de QA profesional ajustado con una tecnica denominada CaIR, cuyo detalle metodologico no se especifica en la informacion disponible.

El modelo conserva la arquitectura y el tamano del modelo base: un transformer decoder-only de 8.030.261.248 parametros (aproximadamente 8 mil millones), con licencia Llama 3 y pesos en formato safetensors. El repositorio ocupa 16,1 GB, lo que corresponde a los pesos en precision de 16 bits sin cuantizar. No se han publicado datos sobre la longitud de contexto efectiva tras el ajuste, los idiomas soportados ni el proceso exacto de entrenamiento.

La relevancia de este modelo radica en su comparativa publicada frente a metodos de ajuste con refuerzo como GRPO, DAPO e i-MENTOR sobre SuperGPQA: CaIR alcanza un 35,5 % de Pass@1 y un 54,2 % de Pass@16, frente al 2,2 % y 17,9 % del modelo base. Es, por tanto, un modelo especializado y de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para evaluacion e investigacion en QA de dominio experto mas que para despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Meta-Llama-3-8B-Instruct) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo base soporta 8.192 tokens; el ajuste no documenta cambios) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible (se heredan los del modelo base, sin confirmacion del autor) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B-Instruct, un transformer decoder-only denso de 8 mil millones de parametros con atencion causal estandar, tokenizador BPE de 128.000 entradas y ventana de contexto de 8.192 tokens en el modelo base. Sobre esta base se aplica un ajuste fino supervisado utilizando el dataset m-a-p/SuperGPQA, un conjunto de preguntas de opcion multiple de nivel experto en disciplinas como matematicas, fisica, quimica, derecho, medicina e ingenieria.

La model card menciona que el ajuste se realiza con una tecnica llamada CaIR, pero no describe su funcionamiento, hiperparametros, numero de tokens de entrenamiento ni si se emplea RLHF, DPO o aprendizaje por refuerzo con recompensas verificables. La comparativa publicada sugiere que CaIR se situa en la misma familia de metodos que GRPO, DAPO e i-MENTOR (tecnicas de RL para razonamiento), pero no se aporta detalle tecnico adicional. Tampoco se documenta la composicion exacta del dataset de entrenamiento ni si se filtro o aumento respecto al SuperGPQA original.

## Capacidades

- Generacion de texto y respuesta a preguntas de opcion multiple en dominios academicos y profesionales (el objetivo declarado del ajuste).
- Razonamiento de nivel experto en disciplinas STEM y no STEM cubiertas por SuperGPQA.
- Conversacion multi-turno, heredada del modelo Instruct base.
- Generacion de codigo basica, heredada del modelo base, aunque no es el foco del ajuste.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Llama 3 Instruct lo soporta de forma nativa, pero no hay confirmacion de que se preserve tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas; el modelo base es predominantemente ingles con soporte limitado de otros idiomas.
- Modo thinking explicito: no disponible.

## Casos de uso

- Evaluacion de metodos de ajuste con refuerzo: el modelo sirve como referencia reproducible para comparar CaIR con GRPO, DAPO e i-MENTOR sobre SuperGPQA, dado que la model card publica resultados Pass@1 y Pass@16 de cada metodo.
- Investigacion en QA de dominio experto: util para estudiar como el ajuste fino sobre preguntas de nivel universitario y profesional afecta al rendimiento en razonamiento especializado.
- Generacion de bancos de preguntas de opcion multiple: el modelo puede producir preguntas y distractores en disciplinas academicas, aprovechando el estilo del dataset de entrenamiento.
- Tutoria academica asistida: respuesta razonada a preguntas de examen en areas como fisica, quimica o derecho, con la salvedad de que requiere validacion humana por el riesgo de alucinacion.
- Baseline en pipelines de evaluacion de LLMs: al ser un ajuste conocido sobre un dataset publico, puede integrarse como punto de comparacion en suites de evaluacion internas.
- Prototipado de asistentes especializados: punto de partida para ajustes posteriores en dominios concretos, ya que parte de un modelo Instruct con contexto de 8.192 tokens y licencia Llama 3.
- Experimentacion con decodificacion multiple (Pass@16): el modelo muestra una mejora considerable entre Pass@1 y Pass@16, lo que lo hace adecuado para sistemas de muestreo multiple con verificacion posterior.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SuperGPQA:

| Metodo | Pass@1 | Pass@16 |
|---|---|---|
| Base Model (Llama-3-8B-Instruct) | 2,2 % | 17,9 % |
| GRPO | 32,8 % | 52,0 % |
| DAPO | 34,1 % | 49,3 % |
| i-MENTOR | 33,0 % | 52,6 % |
| CaIR (este modelo) | 35,5 % | 54,2 % |

No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 20-24 GB para contexto completo.
- Cuantizacion a 8 bits: unos 8-9 GB de VRAM; a 4 bits: unos 5-6 GB, aunque el repositorio no incluye versiones cuantizadas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para produccion con contexto largo y batching; RTX 4090 (24 GB) para inferencia en FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16, y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits (requiere generar los pesos cuantizados, no incluidos en el repo).
- Opciones de despliegue: transformers, text-generation-inference (el repo esta marcado como compatible con TGI y endpoints_compatible), vLLM; llama.cpp y Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SuperGPQA Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaIR_SuperGPQA_Llama-3-8B-Instruct | 8,0 B | no disponible | 35,5 % | llama3 | Hugging Face (0 descargas) |
| Llama-3-8B-Instruct (base) | 8,0 B | 8.192 | 2,2 % | llama3 | Hugging Face (ampliamente usado) |
| Variante con GRPO sobre SuperGPQA | 8,0 B | no disponible | 32,8 % | no disponible | no disponible como checkpoint publico en la informacion consultada |
| Variante con DAPO sobre SuperGPQA | 8,0 B | no disponible | 34,1 % | no disponible | no disponible como checkpoint publico en la informacion consultada |

La comparativa se limita a los metodos reportados en la propia model card; no se dispone de datos de otros modelos de 8B especializados en QA experto para contrastar.

## Limitaciones y advertencias

- El modelo esta especializado en QA de opcion multiple sobre SuperGPQA; su rendimiento fuera de ese formato o dominio no esta documentado y podria degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en preguntas de nivel experto donde el modelo puede generar razonamientos plausibles pero incorrectos.
- Sesgos conocidos: no documentados por el autor; se heredan los del modelo base Llama 3, que no han sido evaluados tras el ajuste.
- Idiomas: no se especifican; el ajuste se realiza sobre un dataset predominantemente en ingles, lo que puede reducir el rendimiento en castellano respecto al modelo base.
- Licencia Llama 3: permite uso comercial con condiciones (atribucion, limite de 700 millones de usuarios mensuales, politica de uso aceptable); es necesario revisar los terminos completos antes de desplegar en produccion.
- El repositorio tiene cero descargas y cero likes, y fue creado en diciembre de 2026 segun los metadatos; no hay evidencia de validacion independiente de los resultados publicados.
- No se incluyen pesos cuantizados (GGUF, AWQ, GPTQ) ni instrucciones de despliegue, lo que anade trabajo de conversion para produccion.
- El metodo CaIR no esta descrito tecnicamente en la model card, lo que dificulta reproducir el entrenamiento o auditar su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shi-rq/CaIR_SuperGPQA_Llama-3-8B-Instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Dataset SuperGPQA: https://huggingface.co/datasets/m-a-p/SuperGPQA
