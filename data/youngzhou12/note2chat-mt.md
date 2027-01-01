# youngzhou12/Note2Chat-MT

## Resumen
Note2Chat-MT es un adaptador LoRA de rango 16 sobre Qwen2.5-7B-Instruct, desarrollado por youngzhou12 (Zhou et al.) en el marco del articulo AAAI-26 "Note2Chat: Improving LLMs for Multi-Turn Clinical History Taking Using Medical Notes". El modelo entrevista a un paciente turno a turno, condicionando cada pregunta a toda la conversacion previa, y al final propone cinco diagnosticos ordenados por probabilidad. Resuelve el problema de la toma de historial clinico automatica: el modelo debe decidir que pregunta hacer a continuacion para cubrir los hallazgos relevantes de una nota medica sin desperdiciar turnos.

Es relevante ahora porque se libera junto al codigo de inferencia (DoctorAgent, prompts version v1) y porque compara dos variantes: ST (mayor precision y F1) y MT (esta, con mayor recall). Usa un LoRA rank-16 SFT+DPO entrenado sobre 4.472 notas de alta de MIMIC-IV. El contexto heredado es el de la base Qwen2.5-7B-Instruct, no se especifica una ampliacion adicional. Su licencia Apache-2.0 permite reutilizacion, pero el autor restringe el uso a investigacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (rank 16) sobre Qwen2.5-7B-Instruct |
| Parametros totales | 7B (base) + adaptador LoRA (el repo pesa 0,2 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en precision completa) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (uso previsto: investigacion) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 16 combinado sobre Qwen2.5-7B-Instruct mediante PEFT. El entrenamiento fue en dos fases: primero SFT con LoRA rank 8, alpha 16, lr 5e-5, 3 epocas, scheduler coseno con 10% de warm-up; despues DPO (sigmoid loss, beta 0.1) con LoRA rank 8, alpha 32, lr 1e-5, 2 epocas, tambien con coseno y 10% de warm-up. Los dos adaptadores se fusionan en el adaptador final de rank 16.

Los datos son dialogos derivados de 4.472 notas de alta de MIMIC-IV (MIMIC-IV-Note), con 500 notas reservadas para evaluacion. El dataset se liberara en PhysioNet presumiblemente. La innovacion tecnica es el pipeline de historia clinica multi-turno: el modelo solo ve la conversacion, no la nota original, y debe inferir que preguntas maximizan los hallazgos cubiertos. La evaluacion se hizo con Qwen2.5-32B-Instruct como paciente simulado y juez, con muestreo a temperatura 0.7.

## Capacidades
- Generacion de texto en ingles y dialogo multi-turno.
- Recoleccion de historial clinico: formula una pregunta por turno condicionando al contexto.
- Propuesta de cinco diagnosticos al cierre de la conversacion.
- Razonamiento clinico guiado por el system prompt proporcionado (src/prompts/doctor.py).
- No se documentan capacidades de tool calling, function calling ni agentes.
- No se documentan capacidades de vision, audio ni thinking mode.
- Solo ingles; no multilingue.
- No apto como modelo generalista fuera del prompt y flujo esperados.

## Casos de uso
- Recoleccion automatizada de historial clinico para investigacion: se ejecuta con DoctorAgent(max_turn=30) y sirve para generar sinteticamente entrevistas que cubran los hallazgos de notas de alta, evaluando cobertura (recall) frente a concision (precision).
- Simulacion de pacientes en estudios de formacion medica: integrado como rol del entrevistador, comparece con el paciente simulado Qwen2.5-32B-Instruct para estudiar estrategias de preguntas.
- Evaluacion comparativa de politicas de anamnesis: permite medir si una estrategia de entrevista (preguntas en bloque vs turno a turno) mejora F1 o top-1; util en laboratorios de investigacion clinica.
- Generacion de dataset de dialogos medico-paciente: con el system prompt v1 se producen conversaciones estandarizadas para entrenar o validar otros modelos, partiendo de notas de MIMIC-IV.
- Estudio de sesgo y cobertura diagnostica: la salida de cinco diagnosticos ordenados permite analizar si el modelo recupera el diagnostico principal con top-1 60,2% y detectar sesgos en notas reales desidentificadas.
- Prototipo de asistente de anamnesis para investigacion sanitaria: puede integrarse en un entorno de desarrollo con llamadas a DoctorAgent.generate_responses_in_batches y probarse contra pacientes simulados antes de cualquier uso real.

## Benchmarks y rendimiento
Evaluados en 500 notas reservadas, con Qwen2.5-32B-Instruct como paciente y juez.

| Metrica | Articulo | Este adaptador |
|---|---|---|
| Recall (%) | 55,4 | 53,9 |
| Precision (%) | 41,8 | 42,3 |
| F1 (%) | 43,8 | 43,5 |
| Top-1 (%) | 62,0 | 60,2 |
| Turns | 27,5 | 26,4 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: alrededor de 14-16 GB (7B de base + adaptador); con cuantizacion 4 bits se puede aproximar a 5-6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40GB u H100 para lotes grandes; RTX 4090 24GB o A6000 para inferencia en bf16.
- Cabe en GPU de consumer: si, en RTX 4090 (bf16) y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: PEFT + transformers con el codigo del repositorio; vLLM y TGI para servir el adaptador; llama.cpp/Ollama solo si se fusiona y convierte el adaptador a GGUF, no soportado oficialmente.
- Latencia y throughput: no disponible. El limite practico es de 30 turnos maximos por dialogo (max_turn=30) y 26,4 turnos medios en evaluacion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Note2Chat-MT (este) | 7B + LoRA | no disponible | Recall 53,9 / F1 43,5 / Top-1 60,2 | Apache-2.0 (investigacion) | HF |
| Note2Chat-ST | 7B + LoRA | no disponible | Mayor precision, F1 y top-1 que MT (segun articulo; valores no disponibles) | Apache-2.0 | HF |
| Qwen2.5-7B-Instruct (base) | 7B | 128K (segun Qwen, no en informacion del adaptador) | No evaluado en esta tarea | Apache-2.0 | HF |

No hay comparativas publicadas con otros sistemas de anamnesis clinica en la informacion disponible.

## Limitaciones y advertencias
- Sesgos: entrenado con MIMIC-IV, datos de un sistema hospitalario concreto; puede no trasladarse a otras poblaciones o sistemas sanitarios.
- Riesgo de alucinacion: alto en un modelo de 7B sin RLHF general; las preguntas y diagnosticos pueden inventar hallazgos no soportados por el paciente simulado.
- Contexto e idioma: solo ingles y sin informacion sobre ventana efectiva; dialogos de hasta 30 turnos pueden exigir contexto largo.
- Licencia: Apache-2.0, pero "Intended use: for research use"; el autor no garantiza uso clinico y no debe emplearse para decision medica real.
- Dependencia de prompts: requiere src/prompts/doctor.py y DoctorAgent; fuera de ese formato el rendimiento no esta validado.
- Evaluacion con paciente y juez simulados (Qwen2.5-32B-Instruct), no con pacientes reales; las metricas reflejan un entorno artificial.
- Top-1 de 60,2% implica que casi cuatro de cada diez casos fallan en el primer diagnostico.
- Datos de MIMIC-IV: su uso esta sujeto a los requisitos de acceso y privacidad de PhysioNet.

## Enlaces
- Hugging Face: https://huggingface.co/youngzhou12/Note2Chat-MT
- Variante ST: https://huggingface.co/youngzhou12/Note2Chat-ST
- Articulo: https://arxiv.org/abs/2601.21551
- Codigo: https://github.com/zhentingsheng/Note2Chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- MIMIC-IV: https://doi.org/10.1038/s41597-022-01899-x
- MIMIC-IV-Note (PhysioNet): https://doi.org/10.13026/1n74-ne17
