# sag-uniroma2/FrameQwen2.5-14B-Instruct-FN17-Multilingual

## Resumen

FrameQwen2.5-14B-Instruct-FN17-Multilingual es un ajuste fino (LoRA fusionado) de Qwen/Qwen2.5-14B-Instruct desarrollado por el grupo SAG de la Universita di Roma Tor Vergata. El modelo se entrena sobre datos de instrucciones derivados de FrameNet 1.7 en ingles, italiano y urdu, con el objetivo de estudiar como el idioma de los datos de entrenamiento con semantica de marcos afecta al razonamiento semantico entre lenguas. Es parte del estudio FrameLLaMA-Multilingual, publicado como Findings of EACL 2027.

Con 14.000 millones de parametros y una adaptacion LoRA de rango 8 sobre las proyecciones de self-attention, el modelo se evalua en inferencia de lenguaje natural (NLI) y respuesta a preguntas en las tres lenguas. Su relevancia radica en que demuestra que el ajuste con datos frame-semanticos multilingues mejora la precision media en NLI (de 0,61 a 0,67 en zero-shot) y, de forma notable, la recuperacion en urdu en SQuAD (Exact Match de 0,08 a 0,21), una lengua con recursos escasos.

El dataset de entrenamiento contiene 828.000 instancias (276.000 por idioma), cubriendo 1.221 marcos de FrameNet y 40 familias de tareas. El modelo se distribuye con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptacion LoRA fusionada en las proyecciones de self-attention |
| Parametros totales | 14B (heredados del modelo base Qwen/Qwen2.5-14B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso de vLLM fija `max_model_len=4096`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), italiano (it), urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer decoder-only de 14.000 millones de parametros, y se ajusta mediante LoRA con rango 8, alpha 8 y dropout 0,1 aplicado sobre las proyecciones de self-attention. El adaptador LoRA se fusiona con el modelo base para obtener un checkpoint unico de safetensors.

Los datos de entrenamiento provienen del dataset sag-uniroma2/FrameLLaMA-Multilingual-Instructions, con 827,7K instancias repartidas equilibradamente entre ingles, italiano y urdu (276K cada uno). Cada instancia contiene los campos Instruction, Question, Answer y Task Family. Los datos cubren 1.221 marcos de FrameNet 1.7 y 40 familias de tareas —definiciones de marcos, elementos de marco, unidades lexicas, ejemplos anotados y relaciones entre marcos— con preguntas abiertas, de si/no y de eleccion multiple. Los textos en italiano y urdu son traducciones automaticas en las que los nombres de FrameNet (por ejemplo, Killing, Victim) se mantienen sin cambios. La configuracion de entrenamiento esta disponible en el directorio `configs/adaptation/` del repositorio GitHub.

## Capacidades

- Generacion de texto y razonamiento en ingles, italiano y urdu.
- Inferencia de lenguaje natural (NLI) en tres clases (entailment, contradiction, neutral) con prompts especificos del paper.
- Respuesta a preguntas extractiva (QA) sobre contextos, evaluada en SQuAD.
- Razonamiento con semantica de marcos (FrameNet): identificacion de marcos, elementos de marco, unidades lexicas y relaciones entre marcos.
- Seguimiento de instrucciones y modo conversacional, heredados del modelo base Qwen2.5-14B-Instruct.
- Multilinguee limitado a en/it/ur en la adaptacion especifica; capacidades adicionales del base no verificadas para esta ficha.
- Compatible con text-generation-inference y endpoints_compatible segun los tags del repositorio.

## Casos de uso

- Inferencia de lenguaje natural multilingue: el modelo puede clasificar pares premisa-hipotesis en ingles, italiano y urdu en un unico paso (salida de una letra E/C/N), adecuado para pipelines de evaluacion de sistemas de NLI en castellano no incluido.
- Respuesta a preguntas extractiva sobre documentos en urdu: la mejora en Exact Match (0,08 a 0,21) lo hace util para sistemas de busqueda de respuestas en una lengua con recursos escasos.
- Analisis semantico con FrameNet: extraccion de marcos y elementos de marco a partir de textos anotados o sin anotar, aprovechando los 1.221 marcos vistos en entrenamiento.
- Prototipos de investigacion en linguistica computacional: comparacion de efectos de datos de entrenamiento en distintos idiomas sobre el razonamiento semantico, con checkpoints y configuracion reproducibles.
- Clasificacion de relaciones semanticas entre marcos (frame relations) en corpus especializados, con preguntas de eleccion multiple o abiertas.
- Evaluacion comparativa de modelos: punto de referencia multilingue frente al base Qwen2.5-14B-Instruct en tareas NLI y QA, usando el script `examples/nli_demo.py`.
- Asistencia en anotacion semantica: generacion de respuestas candidatas de definiciones de marcos y unidades lexicas para revision humana en proyectos FrameNet.

## Benchmarks y rendimiento

Precision media en NLI sobre los cuatro conjuntos de test del paper (XNLI-EN, XNLI-UR, MT-MNLI-IT, MT-MNLI-UR):

| Configuracion | Base | Este modelo |
|---|---:|---:|
| Zero-shot | 0,61 | 0,67 |
| Three-shot | 0,64 | 0,69 |

Respuesta a preguntas en SQuAD (Exact Match / F1):

| Modelo | Ingles | Italiano | Urdu |
|---|---|---|---|
| Base | 0,44 / 0,57 | 0,39 / 0,51 | 0,08 / 0,40 |
| Este modelo | 0,45 / 0,64 | 0,34 / 0,53 | 0,21 / 0,42 |

Resultados de las tablas 3 y 5 del paper, con decodificacion greedy y vLLM. Segun la model card, los cambios dependen del modelo y no se ejecuto un control de igual tamano para Qwen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato verificado. Como referencia orientativa para un transformer de 14B, se requieren aproximadamente 28 GB en fp16/bf16, 14 GB en 8 bits y 8-9 GB en 4 bits; estos calculos no provienen de la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Una A100 40 GB o H100 encajan en bf16 para un modelo de 14B; una RTX 4090 (24 GB) requeriria cuantizacion.
- Cabe en consumer GPU?: probablemente con cuantizacion, no confirmado por el autor; la model card solo muestra ejecucion con vLLM y `max_model_len=4096`.
- Opciones de despliegue: vLLM (usado en el ejemplo oficial y en los benchmarks) y text-generation-inference (tag text-generation-inference). No se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 29,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FrameQwen2.5-14B-Instruct-FN17-Multilingual | 14B | no disponible | Apache 2.0 | Hugging Face, vLLM, TGI | Ajuste LoRA sobre Qwen2.5-14B-Instruct con datos FrameNet en en/it/ur |
| Qwen/Qwen2.5-14B-Instruct | 14B | no disponible | Apache 2.0 | Hugging Face, vLLM, TGI | Modelo base; precision NLI media 0,61 zero-shot, 0,64 three-shot |
| FrameLLaMA (trabajo previo, solo ingles, ACL 2026) | no disponible | no disponible | no disponible | GitHub y paper | Version anterior centrada en ingles; no comparable en tamano |
| Otros modelos Qwen2.5-14B ajustados con LoRA | 14B | no disponible | depende del autor | Hugging Face | No se ejecuto control de igual tamano para Qwen segun la model card |

## Limitaciones y advertencias

- Los textos en italiano y urdu son traducciones automaticas; los errores de traduccion pueden afectar al rendimiento y a la cobertura de matices.
- Los nombres de FrameNet se mantienen en ingles en los textos traducidos, lo que puede introducir artefactos en la evaluacion y en la inferencia en italiano y urdu.
- En italiano el Exact Match en SQuAD empeora respecto al base (0,34 frente a 0,39), mostrando un deterioro especifico por tarea.
- El modelo esta ajustado para tareas frame-semanticas y NLI/QA; su uso general fuera de ese dominio no esta evaluado.
- El idioma castellano no forma parte del conjunto de entrenamiento ni de evaluacion.
- No se ejecuto un control de igual tamano para Qwen, segun la model card, lo que limita la atribucion de mejoras al ajuste.
- Riesgo de alucinacion y sesgos propios del modelo base Qwen2.5-14B-Instruct; no se documentan analisis especificos de sesgo.
- Licencia Apache 2.0, compatible con uso comercial, pero se recomienda revisar los terminos del modelo base.
- Las evaluaciones se hicieron con decodificacion greedy y vLLM; otros parametros de muestreo pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sag-uniroma2/FrameQwen2.5-14B-Instruct-FN17-Multilingual
- Repositorio GitHub: https://github.com/crux82/FrameLLaMA-Multilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/sag-uniroma2/FrameLLaMA-Multilingual-Instructions
- Paper (Findings of EACL 2027): Multilingual Frame-Semantic Adaptation for Cross-Lingual Semantic Reasoning, Shahid Iqbal Rai, Roberto Basili, Danilo Croce (enlace no disponible en la informacion proporcionada)
- Trabajo previo solo en ingles (ACL 2026), paper: https://aclanthology.org/2026.acl-short.55/
- Trabajo previo solo en ingles (ACL 2026), codigo: https://github.com/crux82/FrameLLaMA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Configuracion de adaptacion: https://github.com/crux82/FrameLLaMA-Multilingual/tree/main/configs/adaptation
- Script de demostracion NLI: https://github.com/crux82/FrameLLaMA-Multilingual (archivo `examples/nli_demo.py`)
- vLLM: https://github.com/vllm-project/vllm
