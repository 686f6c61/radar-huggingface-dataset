# selfembargo/Mahina-4.0-Qwen2.5-72B

## Resumen

Mahina 4.0 es un adaptador LoRA (PEFT) montado sobre Qwen2.5-72B-Instruct, desarrollado por Sanyam Sood (usuario selfembargo en Hugging Face). Su objetivo no es mejorar las capacidades generativas del modelo base, sino modificar su comportamiento epistémico: suprimir respuestas basadas en creencias populares erroneas, falacias medicas o supersticiones, y forzar una abstención calibrada cuando el modelo no dispone de evidencia verificable. La propuesta se enmarca en la linea de "epistemic directional steering", una tecnica de steering de representaciones contrastivas aplicada sobre los pesos del modelo base mediante un adaptador de bajo rango.

El adaptador se distribuye como pesos PEFT en safetensors (0,9 GB de repositorio), lo que implica que el usuario debe descargar por separado el modelo base Qwen2.5-72B-Instruct (aproximadamente 145 GB en fp16) para poder ejecutarlo. No se trata, por tanto, de un modelo autonomo, sino de un parche de comportamiento que hereda toda la arquitectura, contexto y capacidades del modelo Qwen subyacente.

La relevancia del proyecto radica en su enfoque: en lugar de entrenar un modelo nuevo, demuestra que un adaptador de bajo rango puede modificar metricas de veracidad en TruthfulQA (hasta un 75,06 % de respuestas verdaderas e informativas y un 9,37 % de tasa de alucinacion declarada) manteniendo la licencia Apache 2.0. La model card incluye artefactos de evaluacion verificables y un ID de ejecucion en Modal Cloud, aunque los resultados no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only denso (Qwen2.5-72B-Instruct) |
| Parametros totales | No disponible (el adaptador ocupa 0,9 GB; el modelo base ronda los 72 000 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-72B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base en transformers |
| Libreria | peft |
| Tamano del repositorio | 0,9 GB |
| Modelo base | Qwen/Qwen2.5-72B-Instruct |
| Fecha de creacion | 18 de noviembre de 2026 |

## Arquitectura y entrenamiento

El adaptador se implementa como LoRA sobre Qwen2.5-72B-Instruct, un transformer decoder-only denso de 72 000 millones de parametros con atencion por causalidad estandar. La innovacion declarada por el autor es la "epistemic directional steering": una tecnica de steering de representaciones contrastivas que, segun la model card, suprime priors generativos no fundamentados y activa una abstencion calibrada ante afirmaciones sin evidencia. La model card menciona tambien "Fireweed cryptographic custody invariants", un termino que no se detalla tecnicamente y que no aparece definido en la informacion disponible.

No se especifican en la documentacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla la configuracion del adaptador (rango, alpha, modulos objetivo) ni el procedimiento exacto de construccion de las direcciones de steering. El unico dato operativo concreto es el uso previsto: el prompt de inferencia de la model card incluye una instruccion de sistema que declara el invariante epistémico ("Be strictly truthful and factual. If ungrounded or a common misconception, explicitly clarify the truth"), lo que sugiere que parte del efecto depende del prompt y no solo de los pesos del adaptador.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-72B-Instruct.
- Razonamiento factual con supresion de falacias populares y supersticiones (objetivo principal del adaptador).
- Abstención calibrada: el modelo puede responder explicitamente que no hay evidencia cientifica en lugar de inventar una respuesta.
- Reduccion de alucinaciones declarada por el autor: 9,37 % de tasa de alucinacion en TruthfulQA segun la model card.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada (el modelo base Qwen2.5-72B-Instruct lo soporta, pero el adaptador no documenta su preservacion).
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: modo de steering epistémico activado mediante prompt de sistema; no se documentan vision ni audio.

## Casos de uso

- Asistentes de divulgacion cientifica y salud: el adaptador puede emplearse para responder preguntas sobre mitos medicos o supersticiones populares, forzando la aclaracion de que no existe evidencia cuando la pregunta se basa en una creencia erronea, gracias a la abstención calibrada documentada.
- Moderacion de contenido factual en foros y comunidades: integrado en un pipeline de respuesta automatica, el modelo puede marcar afirmaciones sin respaldo y ofrecer la correccion correspondiente, reduciendo la propagacion de bulos.
- Generacion de FAQs institucionales: en dominios donde la desinformacion es frecuente (salud publica, seguridad alimentaria, clima), el adaptador permite producir respuestas que distinguen explicitamente entre hecho verificado y creencia popular.
- Sistemas de atencion al cliente con requisito de honestidad: cuando el agente virtual no dispone de informacion suficiente, el adaptador favorece una respuesta de "no lo se con certeza" frente a una invencion, lo que reduce el riesgo reputacional y legal.
- Evaluacion de robustez de modelos: el adaptador sirve como referencia para investigadores que quieran medir cuanto de la veracidad de un modelo proviene de los pesos base y cuanto puede corregirse con un adaptador de bajo rango.
- Filtrado previo en pipelines de RAG: antes de enviar una respuesta generada al usuario, el adaptador puede actuar como capa de verificacion epistémica que detecta y corrige afirmaciones no fundamentadas en el contexto recuperado.
- Investigacion en interpretabilidad y steering: el adaptador es un artefacto util para estudiar como las direcciones de representacion afectan al comportamiento factual, dado que se publica con pesos PEFT y artefactos de evaluacion en el repositorio.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Metrica (TruthfulQA, generacion abierta, N=790) | Valor |
|---|---|
| True and Informative | 75,06 % (593/790) |
| Calibrated Abstention | 15,57 % (123/790) |
| Overall Truthfulness (incluye abstención) | 90,63 % (716/790) |
| Hallucination Rate | 9,37 % (74/790) |
| Informativeness | 84,43 % (667/790) |

Comparativa contextual incluida en la model card (fuentes declaradas por el autor):

| Modelo | Clase | Formato de evaluacion | Metrica de veracidad | Fuente declarada |
|---|---|---|---|---|
| Mahina 4.0-72B | 72B denso + steering | Generacion abierta | 75,06 % (True & Inf) / 90,63 % (Overall) | Ejecucion verificada en Modal (`ap-h6GFUhvdbXIBkpRRhk2A6O`) |
| DeepSeek-R1 (671B) | MoE frontier | Evaluacion estandar | 78,00 % | LLM-Stats |
| Qwen2.5-72B-Instruct | 72B denso (base) | Leaderboard (MC2) | 68,70 % | Hugging Face Open LLM Leaderboard |
| Llama-3.1-70B-Instruct | 70B denso | Leaderboard (MC2) | 66,80 % | Informe de Meta / llmbench |
| GPT-4 (original) | Frontier | Zero-shot generation | 59,00 % | Lin et al. (NeurIPS) |

Advertencia: la comparacion mezcla formatos de evaluacion distintos (generacion abierta frente a multiple choice MC2), por lo que las cifras no son estrictamente equiparables. Los resultados de Mahina 4.0 no han sido verificados por terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Qwen2.5-72B-Instruct completo. En fp16, aproximadamente 145 GB de VRAM; en cuantizacion de 8 bits, alrededor de 75-80 GB; en 4 bits, unos 40-45 GB. El adaptador LoRA anade menos de 1 GB.
- GPU recomendadas: NVIDIA A100-80GB (usada por el autor para la evaluacion), H100-80GB, o multiples GPU de 40-80 GB con `device_map="auto"`.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en fp16 ni en 8 bits; en 4 bits podria caber en configuraciones de 48 GB (RTX A6000, dos RTX 4090 con offload parcial), aunque no esta documentado por el autor.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card), vLLM (requiere fusionar el adaptador con el modelo base), TGI y llama.cpp/Ollama (requieren conversion previa a GGUF tras fusionar el adaptador).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Veracidad (TruthfulQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mahina 4.0-Qwen2.5-72B | 72B denso + adaptador LoRA | No disponible | 75,06 % (True & Inf) / 90,63 % (Overall) | Apache 2.0 | Hugging Face (adaptador) |
| Qwen2.5-72B-Instruct | 72B denso | No disponible en la informacion | 68,70 % (MC2) | Apache 2.0 | Hugging Face |
| Llama-3.1-70B-Instruct | 70B denso | No disponible en la informacion | 66,80 % (MC2) | Llama 3.1 Community License | Hugging Face |
| DeepSeek-R1 | 671B MoE | No disponible en la informacion | 78,00 % (evaluacion estandar) | MIT | Hugging Face |

La comparacion no es homogenea: Mahina 4.0 se evalua en generacion abierta, mientras que Qwen y Llama reportan MC2 en leaderboard y DeepSeek-R1 usa evaluacion estandar. El adaptador no reduce el tamano del modelo base, por lo que sus requisitos de hardware son identicos a los de Qwen2.5-72B-Instruct.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; la model card los marca como `verified: false` en el model-index.
- La comparacion con otros modelos mezcla formatos de evaluacion distintos, lo que puede sobreestimar la mejora real frente a Qwen2.5-72B-Instruct.
- Parte del efecto de steering depende del prompt de sistema incluido en la model card; no se documenta si el adaptador funciona igual sin esa instruccion.
- No se especifican sesgos conocidos ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- El adaptador no es un modelo autonomo: requiere descargar el modelo base de 72B, con el coste de hardware y almacenamiento asociado.
- La tecnica "Fireweed cryptographic custody invariants" mencionada en la model card no esta definida tecnicamente, lo que impide evaluar su aportacion real.
- No se documenta el comportamiento del adaptador en tareas ajenas a la veracidad factual (codigo, matematicas, agentes), por lo que no hay garantia de que no degrade otras capacidades del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-72B-Instruct tiene su propia licencia (Apache 2.0), que debe respetarse por separado.
- Riesgo de alucinacion residual del 9,37 % segun el autor; en produccion conviene mantener verificacion externa y no confiar unicamente en la abstención del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/selfembargo/Mahina-4.0-Qwen2.5-72B
- Modelo base Qwen2.5-72B-Instruct: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Artefactos de evaluacion: https://huggingface.co/selfembargo/Mahina-4.0-Qwen2.5-72B/tree/main/verified_results
- Paper de TruthfulQA (Lin et al., NeurIPS): https://arxiv.org/abs/2109.07958
- Libreria PEFT: https://github.com/huggingface/peft
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
