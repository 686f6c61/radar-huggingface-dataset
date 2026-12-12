# ohinska/gemma-3-4b-it-ua-grade5-math-lora-tool

## Resumen

`ohinska/gemma-3-4b-it-ua-grade5-math-lora-tool` es un adaptador LoRA publicado por la autora ohinska sobre el modelo base `google/gemma-3-4b-it`. Su proposito concreto es resolver problemas de matematicas de quinto de primaria en ucraniano mediante un enfoque de tool calling: el modelo no calcula directamente, sino que genera una expresion Python que despues se ejecuta externamente. El adaptador se entrena con supervisión fina (SFT) sobre datos destilados de un modelo profesor.

El adaptador se desarrolla en el contexto del curso de IA de la UCU (Universidad Catolica Ucraniana) y de la competicion Kaggle sobre Kmit Math 5, como cuarta tarea del curso. La estrategia de entrenamiento combina destilacion con rejection sampling: el profesor `Qwen/Qwen3-4B-Instruct-2507` genera soluciones que solo se conservan si su evaluacion coincide con la respuesta de referencia.

Con solo 1.159 programas de entrenamiento y 35 minutos de entrenamiento en una unica NVIDIA L4, el adaptador alcanza un 95,4% de exactitud en el split de validacion con decodificacion greedy en formato GGUF q8_0, frente al 88,2% del modelo base sin entrenar. Es un ejemplo de adaptacion eficiente y de bajo coste para una tarea muy acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 |
| Parametros totales | no disponible (adaptador; el modelo base Gemma 3 4B tiene ~4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; entrenamiento con max length 1024) |
| Tipos de cuantizacion | evaluado como GGUF q8_0 con llama.cpp; entrenamiento en float32 |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); evaluado como GGUF q8_0 |
| Rango LoRA / alpha / dropout | 16 / 32 / 0.05 |
| Modulos adaptados | q, k, v, o, gate, up, down projections del modelo de lenguaje |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con dropout 0.05 aplicado a las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje de Gemma 3 4B IT. El entrenamiento se realiza con SFT durante 2 epocas, batch de 16, learning rate 0.0001 con scheduler coseno y 10 pasos de warmup, longitud maxima de 1024 tokens y precision float32 en una unica NVIDIA L4. La perdida se calcula unicamente sobre los tokens de la solucion. El entrenamiento completo dura 35 minutos.

Los datos de entrenamiento se obtienen por destilacion con rejection sampling: el profesor Qwen3-4B-Instruct-2507 resuelve 1.220 problemas del split de entrenamiento (4 muestras por problema a temperatura 0.7) y solo se conservan las soluciones cuya expresion Python, al ejecutarse, coincide con la respuesta de referencia. Se mantiene un programa por problema, resultando en 1.159 programas. El split de validacion nunca se utiliza en el entrenamiento. El prompt de entrenamiento e inferencia es identico y pide al modelo que explique brevemente que debe hallar y escriba la solucion como una unica expresion Python en la ultima linea con el formato `Вираз: <expresion>`, permitiendo operadores `+ - * / **`, parentesis, `//`, `%`, `gcd(a, b)`, `lcm(a, b)` y `round(x, n)`.

## Capacidades

- Resolucion de problemas de matematicas de quinto de primaria en ucraniano mediante generacion de expresiones Python.
- Tool calling implicito: el modelo produce una expresion que un interprete Python externo ejecuta para obtener el resultado numerico.
- Razonamiento breve: explica que se debe calcular antes de emitir la expresion final.
- Soporte de operaciones aritmeticas, division entera, resto, maximo comun divisor, minimo comun multiplo y redondeo.
- Manejo de decimales con punto (no coma) segun el formato solicitado.
- Capacidad multilingue limitada al ucraniano para esta tarea (el modelo base soporta mas idiomas, pero el adaptador esta especializado).
- No se documentan capacidades de vision, audio, agentes multi-paso ni function calling generico.

## Casos de uso

- Correccion automatica de deberes de matematicas de quinto de primaria en ucraniano: el modelo genera la expresion Python y un interprete externo calcula la respuesta, permitiendo verificar la solucion del alumno de forma determinista.
- Generacion de explicaciones paso a paso para plataformas educativas: el modelo produce una breve justificacion y la expresion final, util para mostrar al estudiante como plantear el problema.
- Evaluacion de modelos en competiciones tipo Kaggle: el adaptador sirve como baseline reproducible para la tarea Kmit Math 5 con un coste de entrenamiento minimo (35 minutos en una L4).
- Prototipado rapido de asistentes matematicos en ucraniano: al ser un adaptador LoRA de 0,2 GB, se puede cargar y descargar rapidamente para experimentar con distintas variantes.
- Integracion en pipelines de evaluacion educativa: el modelo puede procesar lotes de problemas y delegar el calculo a Python, reduciendo errores aritmeticos frente a la generacion directa.
- Investigacion sobre destilacion y rejection sampling: el adaptador documenta un flujo completo (profesor, filtrado por ejecucion, SFT) reutilizable para otras tareas de razonamiento acotadas.
- Despliegue en entornos con recursos limitados: al evaluarse como GGUF q8_0 con llama.cpp, puede ejecutarse en hardware modesto para inferencia de la tarea especifica.

## Benchmarks y rendimiento

Exactitud exact-match en el split de validacion (estratificado por habilidad, semilla 42), decodificacion greedy:

| Configuracion | Exactitud |
|---|---|
| Gemma tool sin entrenar (03) | 88,2% |
| SFT v1 sobre CoT, llama.cpp | 94,4% |
| Gemma tool + SFT (este adaptador) | 95,4% |
| SFT v1 sobre CoT, float32 transformers (06) | 96,4% |

No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,2 GB; el modelo base Gemma 3 4B en float32 requiere aproximadamente 16 GB, en q8_0 unos 4-5 GB y en q4 unos 3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100 para float32; RTX 4090, RTX 3090 o superiores para cuantizaciones q8_0 o q4.
- Cabe en GPU de consumo: si, en cuantizacion q8_0 o inferior (por ejemplo RTX 3060 de 12 GB o superior).
- Opciones de despliegue: llama.cpp (formato GGUF q8_0, usado por el autor), transformers con PEFT (float32 recomendado; Gemma 3 desborda en float16), vLLM y TGI no documentados para este adaptador.
- Latencia y throughput: no disponibles. El entrenamiento completo tarda 35 minutos en una L4 con 2 epocas y 1.159 ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-ua-grade5-math-lora-tool | ~4B (base) + LoRA | no disponible (max 1024 en entrenamiento) | 95,4% (GGUF q8_0) / 96,4% (float32) | gemma | Hugging Face |
| google/gemma-3-4b-it (base, sin entrenar) | ~4B | no disponible | 88,2% | gemma | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (profesor) | ~4B | no disponible | no evaluado en esta tarea | no disponible | Hugging Face |

No se dispone de comparaciones con otros adaptadores especializados en matematicas de primaria en ucraniano.

## Limitaciones y advertencias

- Especializado exclusivamente en problemas de matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese dominio no esta documentado.
- Depende de un interprete Python externo para calcular el resultado; el modelo no realiza la aritmetica directamente.
- Entrenado con solo 1.159 programas, lo que limita la cobertura de tipos de problema no representados en el split de entrenamiento.
- El modelo base Gemma 3 desborda en float16; se recomienda float32 en transformers, lo que incrementa los requisitos de VRAM.
- Riesgo de alucinacion en la generacion de expresiones Python mal formadas o con semantica incorrecta; el filtrado por ejecucion en produccion es imprescindible.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma, que incluyen restricciones de uso aceptable.
- Solo se documenta el idioma ucraniano; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- No se han publicado resultados en benchmarks estandar, por lo que la comparacion con otros modelos se limita a la tarea especifica.

## Enlaces

- Hugging Face: https://huggingface.co/ohinska/gemma-3-4b-it-ua-grade5-math-lora-tool
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo (notebook de entrenamiento): https://github.com/mohinska/ai-hw4-ua-school-math/blob/main/notebooks/10_sft_tool.ipynb
