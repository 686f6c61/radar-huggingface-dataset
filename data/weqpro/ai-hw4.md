# weqpro/ai-hw4

## Resumen

ai-hw4 es un adaptador LoRA desarrollado por el usuario weqpro sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros derivado de la familia Gemma 3 de Google. El adaptador esta especializado en la resolucion de problemas matematicos de quinto de primaria en ucraniano mediante una estrategia de program-of-thought: en lugar de calcular la aritmetica en texto, el modelo genera un pequeno programa Python que se ejecuta en un sandbox y cuyo valor impreso constituye la respuesta final.

El modelo surge como entrega para la tarea HW4 del curso UCU AI 2026, en el contexto de la competicion de Kaggle "Ukrainian School Math with Small LLMs". Su relevancia practica radica en que demuestra como un ajuste fino ligero (LoRA de rango 16, ~31 minutos en una unica GPU L4) sobre un modelo pequeno puede superar de forma notable a enfoques de prompting sobre el modelo base, especialmente en habilidades donde este comete errores aritmeticos (redondeo, simplificacion de fracciones, tests de divisibilidad).

El adaptador es deliberadamente estrecho: cubre los 29 tipos de habilidad del conjunto de datos de quinto grado y depende de un sandbox Python para funcionar. No esta pensado para conversacion libre ni para otras ramas de las matematicas. El repositorio ocupa 0,2 GB y la licencia heredada es la Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre proyecciones de atencion y MLP |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max_length 1536) |
| Tipos de cuantizacion | no disponible (entrenado en bf16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros. El ajuste fino emplea LoRA con r=16, alpha=32 y dropout 0,05 sobre las proyecciones de atencion y MLP del modelo de lenguaje. El entrenamiento duro 2 epocas con learning rate 2e-4 y schedule coseno, batch efectivo de 16, longitud maxima de 1536 tokens, precision bf16 y calculo de perdida unicamente sobre el turno del asistente, con semilla 42. El proceso completo requirio aproximadamente 31 minutos en una GPU L4 y la perdida de entrenamiento descendio de 0,60 a 0,19.

Los datos de entrenamiento consisten en 1.791 soluciones Python generadas por Qwen/Qwen3-4B (sin modo thinking) para 1.076 problemas del conjunto de entrenamiento de la competicion. Por cada problema se generaron 4 soluciones y solo se conservaron aquellas cuya ejecucion producia la respuesta dorada, con un maximo de 2 programas distintos por problema, lo que cubrio 979 de los 1.076 problemas. No se emplearon modelos propietarios. El autor probo ademas anadir 278 problemas sinteticos etiquetados por acuerdo de respuesta, pero la precision de validacion bajo a 96,7%, por lo que el adaptador final usa solo los datos del profesor. La innovacion tecnica central es el enfoque program-of-thought: el modelo emite codigo Python que se ejecuta en un sandbox con prelude que provee Fraction, Decimal y un round_half_up estilo escolar, tomando como respuesta la ultima linea impresa.

## Capacidades

- Resolucion de problemas matematicos de enunciado verbal de quinto de primaria en ucraniano mediante generacion de programas Python.
- Razonamiento aritmetico delegado a ejecucion de codigo, lo que elimina errores de calculo en texto.
- Cobertura de 29 tipos de habilidad del conjunto de datos de la competicion (redondeo, fracciones, divisibilidad, entre otros).
- Generacion de codigo Python restringido al dominio matematico escolar.
- Auto-consistencia mediante multiples muestras (6 muestras con temperatura 0,7) para mejorar la precision.
- No soporta tool calling generico ni function calling fuera del patron program-of-thought.
- No esta orientado a agentes multi-paso ni a conversacion libre.
- Capacidades multilingues limitadas al ucraniano en el dominio entrenado.

## Casos de uso

- Evaluacion academica automatizada de matematicas de primaria en ucraniano: el modelo genera un programa por problema y el sistema ejecuta el codigo en sandbox para obtener la respuesta canonica, permitiendo corregir lotes de ejercicios con precision cercana al 99% usando auto-consistencia.
- Tutoria escolar con verificacion aritmetica: al delegar el calculo en Python, el sistema puede mostrar al alumno tanto el resultado como el programa que lo produce, reduciendo explicaciones erroneas en redondeo y fracciones.
- Generacion de problemas resueltos para bancos de ejercicios: el adaptador sirve como motor de soluciones verificables en pipelines de creacion de contenido educativo en ucraniano.
- Investigacion sobre distillation y program-of-thought: el modelo es un caso reproducible de como destilar soluciones de un profesor (Qwen3-4B) filtradas por ejecucion correcta mejora a un modelo base pequeno.
- Benchmarking de adaptadores LoRA en dominios estrechos: util como referencia para comparar coste de entrenamiento (31 minutos en L4) frente a ganancias de precision en tareas acotadas.
- Prototipado de asistentes matematicos con sandbox: integrable en entornos donde se requiere ejecucion controlada de codigo generado, con prelude que aporta tipos numericos exactos.

## Benchmarks y rendimiento

Precision sobre una particion fija de validacion de 300 problemas del train.csv de la competicion, nunca usados para entrenamiento ni ajuste de prompts. Una respuesta cuenta solo si coincide exactamente en formato canonico.

| Configuracion | Precision (IC 95%) |
|---|---|
| MamayLM base, chain-of-thought | 86,0% (82,0-90,0) |
| Mejor prompting sobre base (Gemma-3-4B, few-shot program + self-consistency) | 95,0% (92,7-97,3) |
| Este adaptador, program, greedy | 97,0% (95,0-98,7) |
| Este adaptador, program + self-consistency (6 muestras, T=0,7) | 99,3% (98,3-100) |

Mejoras por habilidad frente al modelo base: redondeo (25% a 100%), simplificacion de fracciones (45% a 91%) y tests de divisibilidad (33% a 100%).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4.000 millones de parametros en bf16 requiere aproximadamente 8-9 GB; en cuantizacion de 8 bits unos 4-5 GB y en 4 bits unos 3 GB, mas el overhead del adaptador LoRA (minimo). Cifras estimadas, no publicadas por el autor.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA L4 (24 GB). Para inferencia son suficientes GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090; en A100/H100 el modelo ocupa una fraccion minima de memoria.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 y en 6 GB o mas con cuantizacion de 4 bits.
- Opciones de despliegue: transformers + peft (patron documentado por el autor), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, y TGI con adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada; el unico dato de computo es el entrenamiento de 31 minutos en L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-hw4 (este adaptador) | 4B + LoRA r=16 | no disponible | 97,0% greedy / 99,3% self-consistency | gemma | Hugging Face (0 descargas) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | 86,0% con chain-of-thought | gemma | Hugging Face (INSAIT-Institute) |
| Gemma-3-4B con prompting few-shot | 4B | no disponible | 95,0% con program + self-consistency | gemma | Hugging Face (google) |
| Qwen3-4B (profesor de los datos) | 4B | no disponible | no evaluado en esta tarea como solucion final | Apache 2.0 (segun el modelo original) | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Entrenado sobre una distribucion muy estrecha: los 29 tipos de habilidad del conjunto de matematicas de quinto grado en ucraniano; no rinde en otras ramas de las matematicas ni en conversacion libre.
- Requiere un sandbox Python para ser util; sin ejecucion del codigo generado, el modelo no produce la respuesta final.
- Depende de un prompt especifico de program-of-thought (src/hw4/prompts.py) y de un prelude concreto (src/hw4/sandbox.py); desviarse de ese formato degrada el rendimiento.
- Riesgo de alucinacion en la generacion de codigo: programas sintacticamente validos pero logicamente incorrectos pueden ejecutarse y devolver un valor erroneo sin senal de error.
- Sesgos conocidos: no documentados por el autor; el dominio acotado limita la exposicion pero tambien la generalizacion.
- Licencia gemma heredada del modelo base: conviene revisar los terminos de uso comercial de Gemma antes de desplegarlo en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.
- Fecha de creacion registrada en 2026-12-14, posterior a la consulta; tratar las metricas como resultados del autor no replicados de forma independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/weqpro/ai-hw4
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio GitHub con pipeline y evaluacion: https://github.com/weqpro/AI-HW4
- Prompt de program-of-thought: https://github.com/weqpro/AI-HW4/blob/main/src/hw4/prompts.py
- Sandbox de ejecucion: https://github.com/weqpro/AI-HW4/blob/main/src/hw4/sandbox.py
- Modelo profesor de los datos: https://huggingface.co/Qwen/Qwen3-4B
