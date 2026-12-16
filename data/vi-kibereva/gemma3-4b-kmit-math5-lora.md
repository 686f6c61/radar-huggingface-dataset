# vi-kibereva/gemma3-4b-kmit-math5-lora

## Resumen

`vi-kibereva/gemma3-4b-kmit-math5-lora` es un adaptador LoRA (PEFT) entrenado sobre `google/gemma-3-4b-it` para resolver problemas de matematicas de quinto curso del sistema educativo ucraniano mediante Program-of-Thought (PoT): el modelo no devuelve el numero directamente, sino un bloque de codigo Python que usa `fractions.Fraction` y asigna el resultado a una variable llamada `answer`, que despues debe ejecutarse. Lo desarrolla el usuario de Hugging Face `vi-kibereva` en el contexto de la competicion de Kaggle `ukrainian-school-math-slm-hw4-ucu-ai-2026` (UCU AI 2026 HW4).

El adaptador se entrena con QLoRA sobre la version cuantizada en 4 bits de Unsloth del modelo base, con 1.117 ejemplos sinteticos verificados por ejecucion (rejection sampling con comprobacion exacta contra la respuesta gold) generados por el propio modelo base usado como profesor con pistas privilegiadas. El resultado principal reportado es un 90,85% de exact match sobre 306 problemas reservados, frente al 79,41% del mejor baseline de prompting con el mismo modelo base y el mismo prompt PoT sin ajuste fino.

Su relevancia es acotada pero clara: demuestra que un modelo de 4.000 millones de parametros, ajustado con un adaptador de 0,2 GB y entrenado en una unica GPU T4 de Colab, puede superar en mas de 11 puntos a su version sin ajustar en una tarea aritmetica escolar concreta, a coste de computo muy bajo. No es un modelo de proposito general: su alcance es el curriculo de matematicas de quinto curso en ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Gemma 3 4B IT) + adaptador LoRA (PEFT) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Gemma 3 4B; el adaptador ocupa 0,2 GB en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `max_seq_length=640`) |
| Tipos de cuantizacion | Base en 4-bit NF4 (bitsandbytes/Unsloth); evaluado tambien sobre `google/gemma-3-4b-it` cuantizado a NF4 |
| Idiomas soportados | Ucraniano (`uk`) para el enunciado; Python para el codigo generado |
| Licencia | Gemma Terms of Use (heredada de `google/gemma-3-4b-it`) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer causal multimodal del que aqui solo se ajustan los modulos de atencion y MLP del modelo de lenguaje; las capas de vision quedan congeladas. El entrenamiento se hizo con QLoRA (Unsloth + TRL `SFTTrainer`), con `r=16`, `lora_alpha=32`, `lora_dropout=0`, `bias=none`, perdida calculada solo sobre los tokens del asistente (`train_on_responses_only`), 3 epocas, batch efectivo de 16 (batch 2 x acumulacion 8, unos 210 pasos de optimizador), learning rate `2e-4` con schedule coseno, 10 pasos de warmup, `adamw_8bit`, `max_seq_length=640`, sin packing y semilla 42. Se ejecuto en una unica NVIDIA T4 de Google Colab en float32 (sin bfloat16), con Unsloth 2026.12.8, Transformers 5.18.0, PyTorch 2.14.1 (CUDA 13.0) y PEFT 0.22.0.

Los datos proceden de `train.csv` de la competicion: 1.526 problemas repartidos en 29 habilidades, divididos una sola vez de forma estratificada por habilidad 80/20 con `seed=42`, dando 1.220 problemas de entrenamiento y 306 de validacion. Para generar los objetivos se uso rejection sampling con verificacion por ejecucion: el propio `unsloth/gemma-3-4b-it` en 4 bits actuo como profesor con un prompt que incluia los `steps` y `hints` humanos de `train.csv`, muestreando 2 programas por problema (`temperature=0.7`, `top_p=0.9`, `max_new_tokens=160`); cada programa se ejecuto en un sandbox restringido y solo se conservo si el resultado coincidia exactamente con la respuesta gold, quedandose con el mas corto de los verificados. La tasa de exito fue del 91,6% (1.117 de 1.220 problemas), y los 103 restantes se descartaron. En el formato final de entrenamiento el prompt del estudiante no incluye `steps` ni `hints`, de modo que el adaptador aprende a resolver sin pistas.

## Capacidades

- Generacion de codigo Python para aritmetica escolar: el modelo emite un bloque de codigo que asigna el resultado a `answer`, usando `fractions.Fraction` para fracciones exactas.
- Resolucion de problemas de matematicas de quinto curso en ucraniano: aritmetica elemental, fracciones, decimales, conversion de unidades, ecuaciones, porcentajes, problemas de movimiento y problemas de enunciado verbal.
- Razonamiento program-of-thought: el razonamiento se externaliza en codigo ejecutable, lo que permite verificar la respuesta ejecutando el programa en lugar de confiar en el texto generado.
- Formato conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`), heredado del modelo base instruct.
- Capacidad multilingue: limitada en la practica al ucraniano para los enunciados y a Python para el codigo; no hay evidencia de un rendimiento multilingue general en la informacion disponible.
- No se reporta soporte de tool calling, function calling, agentes, modo thinking explicito, vision operativa (las capas de vision estan congeladas) ni audio.

## Casos de uso

- Evaluacion automatica de ejercicios escolares ucranianos: el adaptador genera un programa Python a partir del enunciado y el sistema ejecuta el codigo para obtener la respuesta exacta, lo que permite corregir ejercicios de fracciones y decimales sin ambiguedad de formato.
- Generacion de bancos de problemas resueltos: dado un enunciado de quinto curso, el modelo produce la solucion ejecutable, que puede almacenarse como explicacion paso a paso verificada por ejecucion.
- Tutoria de matematicas con verificacion: en una aplicacion educativa, el codigo generado se ejecuta en un sandbox y se muestra al alumno el resultado junto con el programa, de modo que el estudiante ve el metodo ademas de la respuesta.
- Prototipado de pipelines PoT a bajo coste: con un adaptador de 0,2 GB sobre un modelo de 4B cuantizado a 4 bits, es viable desplegar el sistema en una GPU de consumo o en una T4 para experimentar con la tecnica de program-of-thought en un dominio acotado.
- Investigacion sobre rejection sampling con verificacion por ejecucion: el repositorio documenta el procedimiento completo (profesor con pistas privilegiadas, filtrado por ejecucion, seleccion del programa mas corto), reutilizable para otras tareas aritmeticas con respuesta verificable.
- Benchmark interno de ajuste fino eficiente: sirve como referencia reproducible de QLoRA con Unsloth sobre Gemma 3 4B con un presupuesto de una sola T4 y unas 210 iteraciones de optimizador.
- Deteccion de errores de formato en evaluacion matematica: el analisis por habilidad del autor muestra que los fallos dominantes son de formato (devolver la fraccion completa cuando se pide numerador o denominador), lo que permite disenar formateadores de respuesta especificos por tarea.

## Benchmarks y rendimiento

Los resultados se miden como exact match sobre 306 problemas de validacion reservados, ejecutando el codigo generado y leyendo la variable `answer`; el error estandar a n = 306 es de aproximadamente 2,4 puntos, por lo que diferencias de 1 a 3 puntos estan dentro del ruido.

| Metodo | Gemma-3-4B | MamayLM-4B |
|---|---|---|
| Zero-shot chain-of-thought | 72,22% | 71,24% |
| Skill-matched 3-shot CoT | 78,10% | 76,14% |
| PoT prompting (sin ajuste fino) | 79,41% (243/306) | 73,20% |
| Este adaptador, PoT greedy | 90,85% (278/306) | no ajustado |
| Este adaptador + formateador de respuesta consciente de la tarea | 95,42% (292/306) | no ajustado |

El autor advierte que el 95,42% es optimista: el formateador consciente de la tarea (respuestas a "cual es el numerador/denominador", salida decimal frente a fraccion, division `a : b`, manejo de funciones `solve()`) se escribio despues de leer los errores de validacion. La cifra limpia es 90,85%, obtenida con el mismo prompt y extractor que el baseline PoT. MamayLM corresponde a `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`.

Por habilidad (ejecucion greedy limpia frente al baseline PoT): 12 de 29 habilidades estan al 100% en ambas ejecuciones. Mayores ganancias: D-ADD de 0% a 100%, G-AREA de 0% a 100% (n = 3), D-SUB de 16,7% a 100%, N-ROUND de 41,7% a 91,7%, N-DIV-MULTI de 66,7% a 100%. Regresiones: F-REDUCE de 18,2% a 0% (problema de formato: la pregunta pide numerador o denominador y el programa devuelve la fraccion completa; el formateador la sube a 81,8%), EQ-MUL de 100% a 63,6%, MOTION de 100% a 83,3%, D-MUL10 de 83,3% a 75,0%, U-TIME de 100% a 90,0%. El n por habilidad es de 3 a 12, por lo que las cifras por habilidad son ruidosas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El modelo base es de 4B parametros y el adaptador ocupa 0,2 GB; con cuantizacion 4-bit NF4 el peso del modelo base cabe holgadamente en GPUs de consumo, y el autor evaluo el adaptador sobre `google/gemma-3-4b-it` cuantizado a NF4 con bitsandbytes.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA T4 de Google Colab, lo que indica que el ajuste cabe en GPUs de gama media con 16 GB de VRAM. Para inferencia no se especifican modelos recomendados.
- Cabe en GPU de consumo: si, segun la evidencia del entrenamiento en T4 y la evaluacion en NF4; no se detallan cuales en concreto.
- Opciones de despliegue: el modelo se distribuye como adaptador PEFT con `library_name: peft`, cargable con Transformers y PEFT; el autor menciona el uso de Unsloth y bitsandbytes para la carga cuantizada. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma-3-4B + LoRA PoT) | Base 4B + adaptador de 0,2 GB | No disponible | 90,85% exact match (306 problemas) | Gemma Terms of Use | Hugging Face, 28 descargas, 0 likes |
| Gemma-3-4B sin ajustar con PoT prompting | 4B | No disponible | 79,41% exact match | Gemma Terms of Use | Hugging Face (`google/gemma-3-4b-it`) |
| MamayLM-4B (`INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`) | 4B | No disponible | 73,20% con PoT prompting; 76,14% con 3-shot CoT | No disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita al mismo modelo base y a un modelo ucraniano de 4B de la misma familia; no hay datos de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no devuelve la respuesta numerica: emite codigo Python que debe ejecutarse para obtener el valor de `answer`. Usar el numero sin ejecutar el codigo no es valido.
- Fuera de alcance: matematicas por encima del curriculo de quinto curso, demostraciones, chat general y cualquier tarea ajena a la aritmetica escolar ucraniana.
- Los errores estan dominados por el formato y la lectura de la pregunta; ejemplo citado por el autor: devolver la fraccion completa cuando se pide solo el numerador o el denominador.
- El 95,42% reportado con formateador consciente de la tarea es optimista porque el formateador se diseno tras inspeccionar los errores de validacion; la cifra limpia es 90,85%.
- Regresiones por habilidad frente al baseline PoT en EQ-MUL (100% a 63,6%), MOTION (100% a 83,3%), D-MUL10 (83,3% a 75,0%), U-TIME (100% a 90,0%) y F-REDUCE (18,2% a 0% sin formateador).
- El n por habilidad es de 3 a 12, por lo que las cifras desagregadas son ruidosas; el error estandar global a n = 306 es de unos 2,4 puntos.
- Los datos de entrenamiento son sinteticos y generados por el propio modelo base en 4 bits con pistas privilegiadas; 103 de 1.220 problemas no produjeron ninguna solucion verificada y se descartaron.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo hereda los del base Gemma 3.
- Riesgo de alucinacion: presente en forma de programas Python que se ejecutan sin error pero calculan mal, o que devuelven un formato distinto del solicitado; la verificacion por ejecucion mitiga el primer caso solo si se compara contra una respuesta gold.
- Restricciones de licencia: Gemma Terms of Use, heredadas de `google/gemma-3-4b-it`; es necesario revisar sus condiciones para uso comercial.
- Caveat de produccion: el adaptador esta pensado para un unico dominio y un unico idioma; no hay datos de latencia, throughput ni de despliegue en servidores de inferencia de alta concurrencia.
- El repositorio tiene 28 descargas y 0 likes, y fue creado y actualizado el mismo dia (13 de diciembre de 2026), lo que indica que no ha pasado por una validacion amplia de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/vi-kibereva/gemma3-4b-kmit-math5-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Build 4-bit de Unsloth usado en entrenamiento: https://huggingface.co/unsloth/gemma-3-4b-it-unsloth-bnb-4bit
- Modelo comparado MamayLM-4B: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
