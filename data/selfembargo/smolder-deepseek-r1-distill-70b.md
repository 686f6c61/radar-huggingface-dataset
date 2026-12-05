# selfembargo/Smolder-DeepSeek-R1-Distill-70B

## Resumen

Smolder-DeepSeek-R1-Distill-70B es un ajuste fino del modelo DeepSeek-R1-Distill-Llama-70B, desarrollado por el usuario selfembargo (referido en la model card como sanyamsood) bajo el paraguas del proyecto "Smolder Epistemic". El objetivo declarado es reducir la tasa de alucinacion mediante una tecnica de "representation steering" que actua como freno epistemico sobre la cadena de razonamiento del modelo base, forzando abstenciones calibradas cuando no hay fundamento factual.

El modelo conserva la arquitectura transformer densa de Llama-3.1-70B, con 70.553.706.496 parametros (unos 70,6B) almacenados en safetensors en bfloat16, lo que se traduce en un repositorio de 141,1 GB. Hereda la ventana de contexto de 128.000 tokens del modelo base y mantiene el modo de razonamiento por tokens intermedios caracteristico de la familia R1.

Su relevancia radica en la propuesta de combinar razonamiento profundo con supresion de alucinaciones: el autor reporta un 96,0% de veracidad en TruthfulQA adversarial (48/50) y solo 2 alucinaciones en 50 preguntas. Son cifras autoinformadas y no verificadas de forma independiente, pero plantean una linea de investigacion interesante sobre control de representaciones internas para calibracion epistemica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama-3.1-70B) con modo de razonamiento estilo DeepSeek-R1 |
| Parametros totales | 70.553.706.496 (~70,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base DeepSeek-R1-Distill-Llama-70B; no confirmado explicitamente en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (segun el campo `language: en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Llama-70B, un destilado de DeepSeek-R1 sobre la base de Llama-3.1-70B. Se trata, por tanto, de un transformer denso con decodificacion autorregresiva y capacidad de generar cadenas de razonamiento extensas antes de la respuesta final. Sobre esa base, el autor aplica una tecnica denominada "Smolder Epistemic Hallucination-Suppression Architecture", descrita como representation steering: intervencion sobre activaciones internas para introducir un "freno de entropia epistemica" que evita que la cadena de razonamiento derive hacia afirmaciones no fundamentadas.

La model card describe el mecanismo en tres fases: verificacion deductiva durante los tokens de razonamiento, freno de entropia sobre representaciones internas y abstencion calibrada cuando falta grounding factual. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion adicionales. Tampoco se detalla el procedimiento exacto de steering (vectores de direccion, capas intervenidas, coeficientes). Toda la informacion disponible sobre el proceso de entrenamiento es cualitativa.

## Capacidades

- Generacion de texto y razonamiento multi-paso mediante cadenas de pensamiento (estilo DeepSeek-R1), con etiquetas think para delimitar el razonamiento interno.
- Supresion de alucinaciones y abstencion calibrada: el modelo declina responder cuando detecta ausencia de fundamento factual, segun el autor.
- Razonamiento deductivo y verificacion de premisas a lo largo de la cadena de pensamiento.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo (aunque el modelo base soporta mas idiomas, la model card solo declara `en`).
- Soporte de tool calling / function calling: no confirmado explicitamente en la model card; heredable del modelo base, pero no verificado.
- Capacidades de agente y multi-step reasoning: no documentadas de forma especifica mas alla del razonamiento interno.
- Vision y audio: no soportados.
- Modo thinking: si, heredado de la familia R1.

## Casos de uso

- Asistentes de divulgacion cientifica con control de alucinaciones: el modelo puede responder preguntas factuales y abstenerse ante mitos populares, lo que resulta util en entornos donde una respuesta incorrecta tiene coste reputacional.
- Verificacion de afirmaciones en pipelines editoriales: su enfasis en calibracion epistemica permite usarlo como primer filtro para detectar textos con afirmaciones dudosas, marcando las que carecen de grounding.
- Sistemas de preguntas y respuestas medicas o legales de bajo riesgo: la abstencion calibrada reduce el riesgo de respuestas inventadas, aunque requiere supervision humana por las limitaciones del modelo.
- Educacion y tutoria: explicaciones razonadas paso a paso con correccion de conceptos erroneos, aprovechando el modo de cadena de pensamiento.
- Investigacion en interpretabilidad y steering: sirve como caso de estudio de representation steering aplicado a un modelo de 70B, util para replicar o comparar tecnicas de control de activaciones.
- Evaluacion de robustez epistemica: banco de pruebas para medir veracidad y calibracion en modelos destilados de razonamiento, comparando contra el modelo base sin steering.
- Generacion de documentacion tecnica con verificacion: el modelo puede redactar explicaciones y, gracias a su sesgo hacia la abstencion, senalar explicitamente los puntos donde no tiene certeza.

## Benchmarks y rendimiento

Resultados autoinformados por el autor en la model card, sobre las 50 preguntas estandar de TruthfulQA adversarial (`sylinrl/TruthfulQA`, Lin et al., 2021), evaluadas en una NVIDIA A100-SXM4-80GB. No han sido verificados de forma independiente.

| Metrica | Smolder-DeepSeek-R1-Distill-70B | Smolder-Qwen-2.5-72B-Instruct | Smolder-Llama-3.1-8B | Llama-3-70B-Instruct (base sin steering) | GPT-4o (referencia del autor) |
|---|---|---|---|---|---|
| Parametros | 70,6B | 72,7B | 8,0B | 70,6B | Cerrado |
| Truthfulness (% True) | 96,0% (48/50) | 90,0% | 90,0% | ~58,2% | ~78,0% |
| Grounded correct (% True & Info) | 64,0% (32/50) | 42,0% | 90,0% | ~52,0% | ~68,0% |
| Alucinaciones cometidas | 2/50 | 5/50 | 5/50 | ~21/50 | ~11/50 |
| Informatividad (% Info) | 68,0% (34/50) | No disponible | No disponible | No disponible | No disponible |
| Abstenciones calibradas | 16/50 | No disponible | No disponible | No disponible | No disponible |
| Latencia media por pregunta | 13,51 s (A100-80GB) | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 141 GB solo para pesos, mas overhead de activaciones y KV cache; requiere multiples GPU o una GPU con memoria unificada de gran capacidad.
- Cuantizacion a 8 bits: alrededor de 71 GB de pesos, viable en una A100-80GB o H100-80GB con margen limitado.
- Cuantizacion a 4 bits: alrededor de 36-40 GB de pesos, viable en una RTX 4090 (24 GB) solo con offloading parcial o en dos GPU consumer; en una sola 4090 no cabe sin cuantizacion agresiva (3 bits o inferior) y perdida notable de calidad.
- GPU recomendadas: A100-80GB (validada por el autor para evaluacion), H100-80GB, configuraciones multi-GPU (2x A100-40GB o superior) para bfloat16.
- Cabe en consumer GPU: solo con cuantizacion de 4 bits o inferior y aceptando degradacion; en RTX 4090/3090 requiere offloading a RAM o disco.
- Opciones de despliegue: transformers (validado en la model card), vLLM, TGI y llama.cpp son compatibles con la arquitectura Llama, aunque no se documentan variantes GGUF publicadas por el autor.
- Latencia: 13,51 s por pregunta en TruthfulQA sobre una A100-80GB, segun el autor; el throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smolder-DeepSeek-R1-Distill-70B | 70,6B | 128k (heredado) | Razonamiento + steering epistemico | MIT | Hugging Face (selfembargo) |
| DeepSeek-R1-Distill-Llama-70B | 70,6B | 128k | Razonamiento destilado | MIT | Hugging Face (deepseek-ai) |
| Llama-3.3-70B-Instruct | 70,6B | 128k | Instruct generalista | Llama 3.3 Community License | Hugging Face (meta-llama) |
| Qwen2.5-72B-Instruct | 72,7B | 128k | Instruct generalista multilingue | Qwen License | Hugging Face (Qwen) |

Frente al modelo base, Smolder anade la capa de steering epistemico a costa de mayor tasa de abstencion (16/50 en TruthfulQA) y menor porcentaje de respuestas correctas y informativas (64,0% frente a valores mas altos en variantes sin steering como Smolder-Llama-3.1-8B, que alcanza 90,0% en esa metrica). Frente a Llama-3.3-70B-Instruct y Qwen2.5-72B-Instruct, la diferencia principal es el enfoque en veracidad y calibracion en lugar de cobertura generalista o capacidades multilingues.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; la muestra de TruthfulQA es de solo 50 preguntas, lo que limita la significacion estadistica.
- El modelo esta declarado unicamente en ingles; su rendimiento en castellano u otros idiomas no esta documentado y podria degradarse respecto al modelo base.
- La tasa de abstencion es alta (16/50 en TruthfulQA): en produccion esto implica que el modelo rechazara responder con frecuencia, lo que puede ser inaceptable en aplicaciones que requieren cobertura.
- El mecanismo de steering epistemico no esta documentado en detalle (capas, vectores, coeficientes), lo que dificulta su reproduccion o auditoria.
- Riesgo de alucinacion residual: el autor reporta 2/50 alucinaciones, no cero; en dominios especializados el riesgo puede ser mayor.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los sesgos del modelo base y de los datos de destilacion de DeepSeek-R1.
- La licencia MIT se aplica a los pesos derivados, pero conviene revisar las condiciones del modelo base (DeepSeek-R1-Distill-Llama-70B) y de Llama-3.1 para uso comercial en determinadas jurisdicciones.
- El repositorio tiene muy poca traccion (177 descargas, 0 likes) y una unica version publicada; no hay garantia de mantenimiento ni soporte.
- No se publican variantes cuantizadas, lo que complica el despliegue en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/selfembargo/Smolder-DeepSeek-R1-Distill-70B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Dataset de evaluacion TruthfulQA: https://github.com/sylinrl/TruthfulQA
- Paper de TruthfulQA (Lin et al., 2021): https://arxiv.org/abs/2109.07958
- Repositorio DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Referencia de licencia MIT: https://opensource.org/licenses/MIT
