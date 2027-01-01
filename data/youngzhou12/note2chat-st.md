# youngzhou12/Note2Chat-ST

## Resumen

Note2Chat-ST es un adaptador LoRA de rango 16 sobre Qwen2.5-7B-Instruct, desarrollado por Yang Zhou y colaboradores (entre ellos Zhenting Sheng, autor del repositorio de codigo), que convierte el modelo base en un agente de entrevista clinica. El modelo realiza una pregunta por turno al paciente simulado, razonando en cada turno sobre un resumen acumulado y un plan antes de formular la siguiente pregunta, y al finalizar emite cinco posibles diagnosticos. Procede del articulo de AAAI-26 "Note2Chat: Improving LLMs for Multi-Turn Clinical History Taking Using Medical Notes" (arXiv:2601.21551).

La relevancia del modelo es metodologica: demuestra que un adaptador de bajo rango entrenado con notas de alta clinicas (MIMIC-IV, 4.472 notas de entrenamiento) permite a un modelo de 7.000 millones de parametros estructurar una anamnesis de forma iterativa. Existen dos variantes publicadas; Note2Chat-ST (esta) prioriza precision, F1 y exactitud diagnostica, mientras que Note2Chat-MT prioriza exhaustividad (recall).

El modelo se distribuye como adaptador PEFT (0,2 GB) y requiere el modelo base Qwen2.5-7B-Instruct para funcionar. Su uso previsto es la investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) + adaptador LoRA de rango 16 |
| Parametros totales | 7.000 millones (modelo base); adaptador LoRA: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-7B-Instruct, no explicitada en la ficha) |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene pesos safetensors del adaptador) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-7B-Instruct. El entrenamiento se realizo en dos fases secuenciales: primero una fase de ajuste supervisado (SFT) con LoRA de rango 8 y alpha 16, tasa de aprendizaje 5e-5, 3 epocas y planificador coseno con un 10 % de warm-up; despues una fase de DPO con perdida sigmoidea y beta 0,1, LoRA de rango 8 y alpha 32, tasa de aprendizaje 1e-5, 2 epocas y 100 pasos de warm-up. Los dos adaptadores resultantes se fusionaron en el adaptador unico publicado, de rango 16.

Los datos de entrenamiento son dialogos derivados de notas de alta de MIMIC-IV (4.472 notas en entrenamiento). El conjunto de datos se publicara en PhysioNet. La evaluacion se realizo sobre 500 notas reservadas, usando Qwen2.5-32B-Instruct como paciente simulado y juez. El modelo espera el prompt de sistema y el formato de entrada implementados en el repositorio (`src/prompts/doctor.py`, `src/simulator/doctor_agent.py`).

## Capacidades

- Generacion de texto conversacional en ingles con estructura de entrevista clinica.
- Razonamiento iterativo por turnos: en cada turno elabora un resumen acumulado y un plan antes de formular la siguiente pregunta.
- Formulacion de una unica pregunta por turno al paciente.
- Emision de cinco diagnosticos posibles al finalizar la entrevista.
- Uso orientado a dialogos multi-turno de historia clinica.
- Capacidades heredadas de Qwen2.5-7B-Instruct (generacion general, tool calling): no verificadas en esta ficha.
- No dispone de capacidades de vision ni de audio.
- No dispone de modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en anamnesis automatizada: el modelo sirve como agente entrevistador en entornos de evaluacion con pacientes simulados por un LLM, como en el protocolo del paper (Qwen2.5-32B-Instruct como paciente y juez).
- Generacion de dialogos clinicos sinteticos: a partir de notas de alta de MIMIC-IV se pueden generar conversaciones doctor-paciente coherentes para aumentar datos de entrenamiento de otros modelos.
- Evaluacion de sistemas de toma de historia clinica: permite comparar estrategias de preguntas (una por turno frente a multiples) mediante las metricas recall, precision, F1 y Top-1 del articulo.
- Prototipado de asistentes de triaje en investigacion: el modelo puede estructurar una entrevista inicial y proponer un conjunto corto de diagnosticos diferenciales, siempre bajo supervision y sin uso clinico real.
- Estudio de tecnicas de DPO aplicadas a dialogos medicos: la combinacion SFT + DPO documentada permite reproducir el pipeline con `scripts/reproduce_note2chat.sh`.
- Analisis de eficiencia de preguntas: las metricas de precision indican que proporciones de preguntas del modelo descubren hallazgos, lo que permite estudiar optimizacion del numero de turnos (el modelo usa unos 17,2 mensajes por dialogo).

## Benchmarks y rendimiento

Evaluacion sobre 500 notas reservadas, con Qwen2.5-32B-Instruct como paciente y juez, muestreo con temperatura 0,7:

| Metrica | Articulo | Este adaptador |
|---|---|---|
| Recall (%) | 46,2 | 46,2 |
| Precision (%) | 54,5 | 54,3 |
| F1 (%) | 46,1 | 46,2 |
| Top-1 (%) | 70,0 | 69,0 |
| Turnos | 17,3 | 17,2 |

Definiciones segun la model card: recall es la proporcion de hallazgos de la nota descubiertos por el modelo; precision, la proporcion de preguntas que descubren un hallazgo; F1, la media armonica de recall y precision promediada por caso; Top-1, los casos en que el primer diagnostico listado es correcto; turnos, el numero medio de mensajes por dialogo contando ambos lados. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; el adaptador ocupa 0,2 GB y el modelo base Qwen2.5-7B-Instruct en FP16 ronda los 14-15 GB, aunque este dato no se indica en la informacion proporcionada.
- GPU recomendadas: no especificadas. Se requiere una GPU capaz de ejecutar Qwen2.5-7B-Instruct.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: articulo sin mencion; el ejemplo de uso del repositorio carga el modelo base y el adaptador mediante PEFT en Python. vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados | Licencia | Notas |
|---|---|---|---|---|---|
| Note2Chat-ST | 7B (LoRA r16 sobre Qwen2.5-7B-Instruct) | No disponible | Recall 46,2 % / Precision 54,3 % / F1 46,2 % / Top-1 69,0 % | Apache-2.0 | Mayor precision, F1 y Top-1 en el paper |
| Note2Chat-MT | 7B (adaptador sobre Qwen2.5-7B-Instruct) | No disponible | Recall superior segun el paper (valores numericos no disponibles) | Apache-2.0 | Mayor recall en el paper |
| Qwen2.5-7B-Instruct | 7B | No disponible | No disponible | Apache-2.0 | Modelo base sin ajuste clinico |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion; no es un dispositivo medico ni se ha validado para uso clinico real.
- Entrenado solo en ingles; no hay soporte documentado para otros idiomas.
- Riesgo de alucinacion: los diagnosticos propuestos y las preguntas se generan por muestreo (temperatura 0,7) y no estan verificados por un medico.
- Sesgos derivados de MIMIC-IV: los pacientes y notas de origen proceden de un centro concreto, lo que puede limitar la generalizacion a otras poblaciones.
- Dependencia del formato: el modelo espera el prompt de sistema y el esquema de entrada del repositorio; fuera de ese formato el comportamiento puede degradarse.
- Restricciones de licencia: el adaptador es Apache-2.0, pero el uso de datos derivados de MIMIC-IV requiere cumplir las condiciones de PhysioNet.
- El adaptador requiere cargar el modelo base Qwen2.5-7B-Instruct; su rendimiento depende de las capacidades y limitaciones de este.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youngzhou12/Note2Chat-ST
- Modelo hermano Note2Chat-MT: https://huggingface.co/youngzhou12/Note2Chat-MT
- Articulo arXiv: https://arxiv.org/abs/2601.21551
- Repositorio de codigo: https://github.com/zhentingsheng/Note2Chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- MIMIC-IV (Scientific Data): https://doi.org/10.1038/s41597-022-01899-x
- MIMIC-IV-Note (PhysioNet): https://doi.org/10.13026/1n74-ne17
- Qwen2.5 blog: https://qwenlm.github.io/blog/qwen2.5/
