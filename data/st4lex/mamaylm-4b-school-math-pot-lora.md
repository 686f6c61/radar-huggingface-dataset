# St4lex/mamaylm-4b-school-math-pot-lora

## Resumen

MamayLM 4B school math (program LoRA) es un adaptador LoRA de tipo PEFT publicado por el usuario St4lex sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante ajustada para ucraniano de Gemma 3 de 4.000 millones de parametros. El adaptador no genera la respuesta numerica directamente, sino que produce un programa corto en Python que almacena el resultado en la variable `answer`, de modo que el consumidor debe ejecutar el codigo (idealmente en un sandbox) para obtener la solucion final. Esta orientado exclusivamente a problemas de matematicas escolares de quinto grado redactados en ucraniano.

El modelo resuelve el problema del razonamiento aritmetico con enunciados verbales mediante la estrategia program-of-thought (PoT): en lugar de encadenar pasos en lenguaje natural, delega el calculo en un interprete de Python, lo que reduce errores aritmeticos y hace el resultado verificable. Es relevante como ejemplo de adaptacion eficiente y de bajo coste: el entrenamiento completo se ejecuto en 61 minutos sobre una GPU de portatil RTX 5060, con QLoRA de 4 bits y rango 16, y alcanza un 99,7% de acierto en el conjunto de validacion de 306 problemas.

Se trata de un artefacto academico vinculado a la Homework 4 del curso UCU AI 2026, con licencia Gemma heredada del modelo base y soporte declarado unicamente para ucraniano. No es un modelo generalista: espera un formato de prompt concreto definido en el repositorio del autor y no ha sido evaluado fuera de problemas de quinto grado con redaccion muy regular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3; adaptador aplicado a las proyecciones de atencion y MLP de las capas de texto |
| Parametros totales | No disponible para el adaptador; el modelo base MamayLM-Gemma-3-4B-IT-v1.0 tiene 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso max length 768 |
| Tipos de cuantizacion | El adaptador se entreno con QLoRA 4-bit NF4 y bf16; el adaptador en si se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (sujeta a los terminos de Gemma del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el repositorio ocupa 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo derivado de Gemma 3 de 4.000 millones de parametros ajustado para ucraniano por INSAIT-Institute. La intervencion consiste en un LoRA de rango 16 y alpha 32 con dropout 0,05, aplicado a todas las proyecciones de atencion y MLP de las capas de texto, entrenado en QLoRA con cuantizacion 4-bit NF4 y computo en bf16. El entrenamiento duro 2 epocas con tasa de aprendizaje 2e-4, tamano de lote 1 con 8 pasos de acumulacion, longitud maxima de 768 tokens, semilla 42 y funcion de perdida calculada unicamente sobre el programa generado, no sobre el enunciado. La perdida final de entrenamiento fue 0,103.

Los datos proceden de la parte textual de Kmit Math 5 (CC BY 4.0): 1.220 problemas para ajuste y 306 reservados para validacion, divididos por habilidad con semilla 42. Las soluciones son sinteticas: Qwen/Qwen3-4B sin modo thinking genero un programa Python para cada problema de ajuste y solo se conservo si su ejecucion producia la respuesta conocida, con hasta 3 reintentos muestreados, lo que dejo 1.194 programas validos. El profesor sintetico nunca vio los problemas de validacion ni de test. La innovacion principal es, por tanto, la destilacion de program-of-thought desde un modelo mayor hacia un adaptador pequeno sobre un modelo base multilingue ya ajustado, con un coste de computo minimo.

## Capacidades

- Generacion de programas Python para resolver problemas aritmeticos verbales de quinto grado en ucraniano, con el resultado almacenado en la variable `answer`.
- Razonamiento matematico delegado al interprete: la respuesta final requiere ejecutar el codigo generado.
- Formato de salida estructurado y verificable (codigo ejecutable en lugar de texto libre).
- Capacidad multilingue limitada al ucraniano en el dominio entrenado; el modelo base Gemma 3 es multilingue, pero el adaptador no fue evaluado en otros idiomas.
- No se documenta soporte de tool calling, function calling, uso agentico, vision ni modo thinking en la informacion disponible.
- No se documenta capacidad de conversacion multi-turno ni de contexto largo mas alla de la longitud de entrenamiento de 768 tokens.

## Casos de uso

- Correccion automatica de deberes de matematicas de quinto grado: el adaptador transforma cada enunciado en un programa Python cuya ejecucion produce la respuesta, lo que permite verificar el resultado de forma determinista y auditar el calculo paso a paso.
- Evaluacion educativa a escala en ucraniano: con 305/306 aciertos en validacion y un coste de inferencia bajo (modelo de 4B), es viable procesar lotes grandes de ejercicios con `--batch-size 16` como en el ejemplo del autor.
- Generacion de soluciones explicadas para plataformas de aprendizaje: el codigo intermedio sirve como explicacion ejecutable que el alumno puede inspeccionar, a diferencia de una respuesta numerica opaca.
- Pipeline de datos sinteticos: el patron de destilacion program-of-thought puede reutilizarse para generar soluciones verificadas en otros dominios matematicos o idiomas partiendo de un modelo profesor mayor.
- Prototipado de tutores automaticos en entornos con GPU de consumo: al caber en una RTX 5060 de portatil durante el entrenamiento y requerir recursos modestos en inferencia, es adecuado para experimentacion academica y demos.
- Filtrado y control de calidad de bancos de ejercicios: ejecutar el programa generado y comparar con la respuesta esperada permite detectar enunciados ambiguos o mal etiquetados en un corpus escolar.

## Benchmarks y rendimiento

Resultados de validacion sobre 306 problemas reservados, decodificacion greedy y 320 tokens nuevos:

| Modelo | Prompt | Precision |
|---|---|---|
| MamayLM | chain-of-thought | 270/306 (88,2%) |
| MamayLM | program | 251/306 (82,0%) |
| MamayLM | program + 4 ejemplos similares | 303/306 (99,0%) |
| MamayLM + este adaptador | program | 305/306 (99,7%) |

La puntuacion del adaptador incluye recortar programas que se repiten hasta el limite de tokens a la parte mas larga que compila; sin ese recorte el resultado es 301/306 (98,4%). El autor advierte que la correccion se diseno sobre errores de validacion, por lo que la cifra es ligeramente optimista. No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 4B en 4 bits requiere del orden de 3-4 GB para los pesos, mas overhead de activaciones y cache KV, aunque esta cifra no la proporciona el autor.
- GPU recomendadas: no especificadas. El entrenamiento se completo en una RTX 5060 Laptop, lo que indica que la inferencia cabe en GPUs de consumo de gama media.
- Cabe en GPU de consumo: si, segun la evidencia del entrenamiento en RTX 5060 Laptop; no se detallan otras GPU probadas.
- Opciones de despliegue: PEFT sobre el modelo base; el autor proporciona un comando de inferencia mediante `python -m homework.infer` con parametros `--model mamay --adapter adapter --prompt pot`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico dato de coste es el entrenamiento: 61 minutos en RTX 5060 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM 4B school math (program LoRA) | 4B (base) + adaptador LoRA | No disponible | Program-of-thought en ucraniano | Gemma | Hugging Face (PEFT) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base sin adaptador) | 4B | No disponible | Generacion directa y chain-of-thought | Gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor sintetico) | 4B | No disponible | Generacion de programas Python | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparacion directa con alternativas de la misma categoria (adaptadores PoT para matematicas escolares en ucraniano) no esta disponible en la informacion proporcionada. El unico contraste cuantitativo documentado es contra el modelo base sin adaptador y contra variantes de prompt sobre el mismo modelo, recogido en la tabla de benchmarks.

## Limitaciones y advertencias

- Dominio muy restringido: solo se probo con problemas de quinto grado y redaccion muy regular; no hay evidencia de generalizacion a otros niveles, estilos o idiomas.
- Dependencia estricta del prompt: espera el formato exacto definido en `homework/prompts.py`; variaciones en el enunciado pueden degradar el resultado.
- Requiere ejecutar codigo generado: el consumidor debe correr el programa Python, preferiblemente en un sandbox, lo que introduce riesgos de seguridad si no se aisla la ejecucion.
- Tendencia a repetir codigo hasta el limite de tokens; el autor aplica un recorte al fragmento mas largo que compila, y sin ese postproceso la precision baja del 99,7% al 98,4%.
- Posible optimismo en la metrica: la correccion del bucle de repeticion se diseno sobre errores de validacion, por lo que la cifra reportada no es una estimacion limpia en test.
- Riesgo de alucinacion en el codigo: programas sintacticamente validos pero logicamente incorrectos pueden producir respuestas erroneas sin senal de error; la verificacion por ejecucion no garantiza correccion semantica.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los terminos de Gemma del modelo base, que imponen restricciones y obligaciones de atribucion.
- Sesgos: no documentados por el autor; al entrenarse sobre un unico corpus escolar (Kmit Math 5) y con soluciones generadas por Qwen3-4B, puede heredar sesgos de ese corpus y del modelo profesor.
- Sin mantenimiento ni adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y es un artefacto de curso sin garantias de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/St4lex/mamaylm-4b-school-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Codigo y memoria del proyecto: https://github.com/Stalex575/hw4-ai-school-math
- Modelo profesor sintetico: https://huggingface.co/Qwen/Qwen3-4B
