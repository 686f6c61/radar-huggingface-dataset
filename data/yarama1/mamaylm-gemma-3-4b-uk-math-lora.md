# Yarama1/MamayLM-Gemma-3-4B-uk-math-lora

## Resumen

MamayLM-Gemma-3-4B-uk-math-lora es un adaptador LoRA desarrollado por Yarama1 sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un ajuste de Gemma 3 de 4.000 millones de parametros orientado a ucraniano. El adaptador esta especializado en la resolucion de problemas matematicos de enunciado verbal de quinto de primaria en ucraniano, incluyendo un modo de cadena de pensamiento (CoT) y un modo en el que el modelo genera codigo Python ejecutable que calcula la respuesta.

El adaptador se entreno como parte de la tarea "Ukrainian School Math with Small LLMs" de la asignatura UCU AI 2026, con un conjunto de 4.800 ejemplos que combina soluciones destiladas de Qwen3-4B-Instruct-2507 filtradas por rejection sampling y problemas sinteticos generados con verificacion exacta de respuesta. El resultado es un adaptador pequeno (repositorio de 0,3 GB) que eleva la precision del modelo base del 88,8 % al 98,8 % en modo codigo sobre el split de validacion de 500 problemas, y hasta el 99,6 % con auto-consistencia adaptativa.

Su relevancia practica es doble: demuestra que un ajuste LoRA ligero sobre un modelo de 4B puede alcanzar precisiones cercanas al techo en una tarea de razonamiento matematico acotada, y sirve como referencia metodologica para pipelines de destilacion con verificacion de respuestas y problemas sinteticos con generadores que calculan la solucion exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | no disponible para el adaptador; el modelo base es de 4B (no disponible el desglose exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens durante entrenamiento; contexto del modelo base no disponible |
| Tipos de cuantizacion | base cuantizado a 4 bits durante el entrenamiento (QLoRA); cuantizaciones del adaptador no especificadas |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las proyecciones de atencion y MLP de la torre del lenguaje del modelo base Gemma 3 de 4B. El entrenamiento se realizo con QLoRA (base en 4 bits) mediante Unsloth sobre una unica GPU T4, con rango r = 16, alpha = 16, dropout 0, dos epocas, learning rate 2e-4 con schedule coseno, batch efectivo de 16, longitud maxima de 1024 tokens y calculo de perdida unicamente sobre los tokens de respuesta. El entrenamiento duro 167 minutos y termino con una perdida final de 0,207.

Los datos de entrenamiento suman 4.800 ejemplos. El pool de entrenamiento contiene 3.086 ejemplos para 1.026 de los 1.526 problemas de train.csv (los otros 500 forman el split de validacion): 1.975 en formato CoT y 1.111 en formato pot (codigo Python). Las soluciones las genero el profesor Qwen3-4B-Instruct-2507 y solo se conservaron si la respuesta final coincidia con la de referencia (rejection sampling; en el caso del codigo, si el resultado ejecutado coincidia). Ademas se anadieron 1.714 ejemplos sinteticos para 880 problemas generados por el propio autor con 22 habilidades, deduplicados contra train y test: 871 pot y 843 CoT. En este caso el generador calcula la respuesta exacta y solo se conserva la solucion del profesor si coincide; se descartaron las habilidades en las que profesor y generador coincidian en menos de la mitad de las muestras en ambos formatos. El formato CoT es una solucion paso a paso en ucraniano que termina con "Відповідь: <numero>"; el formato pot es codigo Python que almacena el resultado en la variable `answer`. No se uso ningun dato de test.

## Capacidades

- Razonamiento matematico en ucraniano sobre problemas de enunciado verbal de quinto de primaria.
- Generacion de cadenas de pensamiento paso a paso en ucraniano con formato de respuesta controlado.
- Generacion de codigo Python ejecutable que resuelve el problema y almacena el resultado en la variable `answer`.
- Fallback de codigo a CoT cuando la ejecucion del programa falla.
- Auto-consistencia adaptativa: muestreo multiple con voto por mayoria (5 muestras de codigo a T = 0,7; si no hay unanimidad, 5 muestras CoT adicionales y voto sobre las 10).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Correccion automatica de ejercicios de matematicas de primaria en ucraniano: el adaptador resuelve el enunciado y devuelve la respuesta numerica en formato fijo, lo que permite comparacion directa con la solucion de referencia.
- Generacion de soluciones paso a paso para plataformas educativas: el modo CoT produce explicaciones en ucraniano terminadas en "Відповідь: <numero>", utiles como contenido de refuerzo para alumnos.
- Pipeline de verificacion por ejecucion de codigo: el modo pot genera un programa Python que se ejecuta y cuyo resultado se usa como respuesta, lo que reduce el riesgo de error aritmetico frente a la generacion directa.
- Evaluacion comparativa de modelos pequenos en tareas matematicas: el adaptador sirve como referencia de techo de rendimiento (99,6 % en validacion con auto-consistencia) para experimentos con modelos de 4B en ucraniano.
- Prototipado de asistentes educativos con recursos limitados: al ser un adaptador de 0,3 GB sobre un base de 4B, se puede desplegar en una unica GPU consumer con cuantizacion.
- Investigacion en destilacion y datos sinteticos: la metodologia de rejection sampling con verificacion de respuesta y generadores con solucion exacta es reutilizable para otras lenguas y dominios.
- Generacion de problemas sinteticos de matematicas con respuesta verificada: los generadores descritos (22 habilidades) pueden adaptarse para crear bancos de ejercicios con solucion garantizada.

## Benchmarks y rendimiento

Resultados sobre el split de validacion de 500 problemas, decodificacion greedy:

| Modelo | CoT | Codigo | Codigo -> CoT |
|---|---|---|---|
| MamayLM base | 88,8 % | 90,6 % | 93,8 % |
| LoRA sft_mix (sin datos sinteticos) | 93,0 % | 97,6 % | 97,8 % |
| LoRA sft_mix_syn (este adaptador) | 92,4 % | 98,8 % | 98,8 % |

Con inferencia final mediante auto-consistencia adaptativa (5 muestras de codigo a T = 0,7 con voto por mayoria; si no hay unanimidad, 5 muestras CoT adicionales y voto sobre las 10, aproximadamente 5,2 generaciones por problema): 99,6 % en validacion y 0,99719 en el leaderboard publico de Kaggle. Tras una correccion en la lectura de la salida de los programas (un resultado flotante igual a una fraccion pequena, como 0,666... -> 2/3, se lee ahora como esa fraccion), el codigo greedy de sft_mix_syn alcanza el 99,4 % en validacion.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,3 GB; el modelo base de 4B requiere aproximadamente 8-9 GB en FP16 y 3-4 GB en cuantizacion de 4 bits, mas overhead de contexto.
- GPU de entrenamiento utilizada: una unica T4 (16 GB) con QLoRA a 4 bits.
- GPU recomendadas para inferencia: T4, RTX 3060 12 GB, RTX 4090, A100 o H100; cabe en GPU consumer con cuantizacion de 4 bits.
- Opciones de despliegue: Unsloth (FastModel.from_pretrained), PEFT sobre el modelo base; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles; el entrenamiento completo duro 167 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sft_mix_syn) | 4B (base) + LoRA | 1024 en entrenamiento | 99,6 % validacion (auto-consistencia); 98,8 % codigo greedy | gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | 88,8 % CoT; 90,6 % codigo greedy | gemma | Hugging Face |
| LoRA sft_mix (sin sinteticos) | 4B (base) + LoRA | 1024 en entrenamiento | 93,0 % CoT; 97,6 % codigo greedy | gemma | Rama del mismo repositorio |
| Qwen3-4B-Instruct-2507 (profesor) | 4B | no disponible | no evaluado en esta tarea | no disponible | Hugging Face |

## Limitaciones y advertencias

- Especializado exclusivamente en problemas matematicos de quinto de primaria en ucraniano; no es un modelo de proposito general.
- El idioma de trabajo es unicamente el ucraniano; no se documenta soporte de castellano ni de otras lenguas.
- La longitud de contexto usada en entrenamiento es de 1024 tokens, lo que limita enunciados y soluciones largas.
- Riesgo de alucinacion en la respuesta numerica si se usa decodificacion greedy sin verificacion por ejecucion de codigo o auto-consistencia.
- El rendimiento del 99,6 % depende del pipeline de auto-consistencia adaptativa (unas 5,2 generaciones por problema), lo que multiplica el coste de inferencia.
- Los datos sinteticos se generaron con generadores propios; pueden no cubrir la distribucion real de examenes fuera del conjunto de entrenamiento.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion que deben revisarse antes de produccion.
- El adaptador requiere cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0 y usar su plantilla de chat; no es un modelo autonomo.
- No se han publicado evaluaciones fuera del split de validacion y del leaderboard publico de Kaggle.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Yarama1/MamayLM-Gemma-3-4B-uk-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Rama sin datos sinteticos: rama `sft_mix` del repositorio del adaptador
- Repositorio de la tarea (notebooks con prompts `pot_short` y `cot`): no disponible como URL en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
