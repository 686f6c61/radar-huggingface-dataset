# sophiamandryk/mamaylm-4b-ukr-math-pot-lora

## Resumen

mamaylm-4b-ukr-math-pot es un adaptador LoRA entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros derivado de la familia Gemma 3. Lo desarrolla sophiamandryk en el contexto de la asignatura Homework 4 del curso UCU AI 2026, y su proposito es resolver problemas de matematicas de quinto de primaria en ucraniano mediante la tecnica de program-of-thought: el modelo genera un plan breve y un programa Python que almacena el resultado en la variable `answer`, que se ejecuta fuera del modelo como herramienta.

El modelo no pretende competir en capacidades generales, sino especializarse en un dominio muy acotado: enunciados aritmeticos escolares en ucraniano. La innovacion principal es el uso de destilacion desde Qwen3-4B (con el modo thinking desactivado) para generar trazas de solucion verificadas por ejecucion del codigo y comparacion con la respuesta dorada, lo que filtra alucinaciones y errores de calculo en el conjunto de entrenamiento.

Es relevante como ejemplo de pipeline de destilacion verificada de bajo coste: se entreno con Unsloth en una unica GPU NVIDIA T4 (Kaggle), con cuantizacion de 4 bits del modelo base y un adaptador LoRA de rango 16. La model card no publica aun resultados de validacion (las celdas de accuracy aparecen como TODO), por lo que la evaluacion cuantitativa queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3 4B) con adaptador LoRA |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA no cuantificado en la ficha |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length 1536) |
| Tipos de cuantizacion | base entrenado en 4 bits; pesos publicados en safetensors (adaptador LoRA) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador LoRA sobre base Gemma 3 4B) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros, en su variante IT (instruction-tuned) y adaptada al ucraniano por INSAIT-Institute. Sobre el se aplica un adaptador LoRA de rango 16, alpha 16 y dropout 0, que cubre todas las proyecciones de atencion y MLP del modelo de lenguaje; la torre de vision del modelo base queda congelada. El entrenamiento se realizo con Unsloth sobre el modelo base cuantizado a 4 bits, durante 2 epocas, con learning rate 0,0002, schedule coseno, warmup del 5 %, batch efectivo de 16 y longitud maxima de 1536 tokens. La perdida se calcula unicamente sobre los tokens del asistente.

El conjunto de entrenamiento consta de 2219 conversaciones construidas por destilacion desde Qwen3-4B (modo thinking desactivado). La fuente principal son 1144 problemas del `train.csv` de la competicion, con 4 muestras a temperatura 0,7 por problema y filtrado por ejecucion del codigo Python y coincidencia con la respuesta dorada (maximo 2 soluciones validas por problema). Para los problemas sin ninguna muestra correcta se uso la variante `teacher_hint`: se mostraba la respuesta dorada a Qwen3-4B y se le pedia codigo que la calculara, rechazando respuestas codificadas de forma fija. Ademas se generaron problemas sinteticos nuevos a partir de ejemplos de entrenamiento, conservados solo si al menos 3 de 4 programas de Qwen3 coincidian y una cadena de pensamiento independiente del mismo modelo daba la misma respuesta; se eliminaron enunciados identicos a los de validacion o test. No se usaron modelos propietarios ni datos de test.

## Capacidades

- Resolucion de problemas aritmeticos escolares (nivel quinto de primaria) en ucraniano mediante program-of-thought.
- Generacion de un plan breve en lenguaje natural seguido de un programa Python que calcula el resultado y lo guarda en la variable `answer`.
- Ejecucion externa del codigo generado como herramienta (tool use), con el modelo limitado a producir el programa.
- Razonamiento multi-paso estructurado: descomposicion del enunciado, planteamiento de operaciones y calculo.
- Capacidades generales heredadas del modelo base Gemma 3 4B IT (conversacion, instrucciones), aunque el adaptador esta especializado y puede degradarlas.
- Capacidades multilingues limitadas al ucraniano en el dominio entrenado; el modelo base soporta otros idiomas, pero el adaptador no fue entrenado para ellos.
- No se documenta soporte de function calling nativo, agentes genericos, vision activa (torre congelada) ni modo thinking explicito.

## Casos de uso

- Correccion automatica de deberes de matematicas: el modelo genera el programa de resolucion y un ejecutor externo calcula la respuesta, lo que permite comparar con la solucion del alumno y detectar errores de planteamiento frente a errores de calculo.
- Tutoria educativa en ucraniano: dado un enunciado, el modelo produce un plan comprensible y el codigo que lo resuelve, material reutilizable para explicar el razonamiento paso a paso al estudiante.
- Generacion de bancos de ejercicios resueltos: integrado en un pipeline que ejecuta el codigo y valida la salida, se pueden producir soluciones verificadas a gran escala para plataformas de aprendizaje.
- Evaluacion de modelos matematicos: sirve como referencia especializada para comparar estrategias de prompting (greedy frente a self-consistency) en un dominio acotado y con verificacion objetiva por ejecucion.
- Prototipo de pipeline de destilacion verificada: el codigo del repositorio y la metodologia (filtrado por ejecucion, teacher_hint, sinteticos con consenso) son reutilizables para construir adaptadores similares en otros idiomas o niveles educativos.
- Investigacion sobre program-of-thought: permite estudiar como un modelo de 4B aprende a delegar el calculo en codigo ejecutable y que errores persisten (sintaxis, unidades, interpretacion del enunciado).
- Despliegue de bajo coste en entornos educativos: al ser un adaptador LoRA sobre un base de 4B, puede servirse en una GPU consumer con cuantizacion, lo que facilita su uso en aulas o entornos con recursos limitados.

## Benchmarks y rendimiento

La model card incluye una tabla de accuracy de validacion (382 filas del `train.csv`, estratificadas por habilidad) con tres configuraciones, pero las tres celdas aparecen como TODO (base MamayLM con mejor prompting, este modelo en greedy y este modelo con self-consistency). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es ligero (repo de 0,2 GB), pero requiere cargar el modelo base Gemma 3 4B. En cuantizacion de 4 bits el conjunto ronda los 3-4 GB de VRAM; en bf16/fp16, en torno a 8-9 GB.
- GPU recomendadas: NVIDIA T4 (fue la usada para entrenar), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB en cuantizacion de 4 bits (RTX 3060, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers con peft para cargar el adaptador; vLLM y TGI para servir el modelo fusionado; llama.cpp u Ollama si se convierte a GGUF. El adaptador debe fusionarse con el base o cargarse como modulo PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La longitud maxima de entrenamiento (1536 tokens) sugiere respuestas cortas y por tanto latencias bajas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mamaylm-4b-ukr-math-pot | 4B (base) + LoRA | no disponible | Matematicas escolares en ucraniano, program-of-thought | gemma | Hugging Face (adaptador) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Modelo general IT en bulgaro/ucraniano y otros idiomas | gemma | Hugging Face |
| Qwen3-4B | 4B | no disponible | Modelo general con modo thinking, usado como teacher | Apache 2.0 (segun el modelo original) | Hugging Face |
| Gemma 3 4B IT | 4B | no disponible | Modelo general instruction-tuned | gemma | Hugging Face |

La comparativa es cualitativa: no hay datos de benchmarks publicados para este adaptador que permitan contrastar rendimiento numerico con las alternativas.

## Limitaciones y advertencias

- La tabla de accuracy de validacion esta sin completar (TODO), por lo que no hay evidencia cuantitativa publicada del rendimiento del adaptador.
- Dominio muy restringido: problemas aritmeticos de quinto de primaria en ucraniano; fuera de ese ambito el comportamiento puede degradarse respecto al modelo base.
- Dependencia de un ejecutor externo de Python: el modelo no calcula el resultado por si mismo, sino que genera codigo que debe ejecutarse en un entorno controlado. Esto introduce riesgos de seguridad (ejecucion de codigo generado) y requiere sandboxing.
- Riesgo de alucinacion en el plan y en el codigo: aunque el entrenamiento filtro por ejecucion correcta, el modelo puede producir programas con errores de sintaxis, unidades o interpretacion del enunciado en problemas no vistos.
- Sesgos: no documentados, pero hereda los del modelo base y los del teacher Qwen3-4B, incluidos posibles sesgos idiomaticos y de estilo en ucraniano.
- Limitaciones de idioma: solo se entreno en ucraniano; no hay garantias en otros idiomas ni en variantes dialectales.
- Restricciones de licencia: la licencia gemma impone condiciones de uso (Gemma Terms of Use), con obligaciones de atribucion y restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El adaptador se entreno en una unica GPU T4 con 2 epocas y un dataset pequeno (2219 conversaciones), lo que limita la robustez y la cobertura de casos limite.
- La torre de vision del modelo base esta congelada y no se entreno; no debe asumirse capacidad multimodal en este adaptador.
- Fecha de creacion y actualizacion del repositorio (2026) y ausencia de descargas o likes: el modelo es muy reciente y no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sophiamandryk/mamaylm-4b-ukr-math-pot
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio de codigo: https://github.com/Sophiamandryk/hw4-ukr-math
