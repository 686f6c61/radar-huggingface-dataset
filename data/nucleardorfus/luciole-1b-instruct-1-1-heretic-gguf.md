# NuclearDorfus/Luciole-1B-Instruct-1.1-Heretic-GGUF

## Resumen

Luciole-1B-Instruct-1.1-Heretic-GGUF es una coleccion de cuantizaciones GGUF del modelo NuclearDorfus/Luciole-1B-Instruct-1.1-Heretic, que a su vez es una modificacion de OpenLLM-France/Luciole-1B-Instruct-1.1 con el comportamiento de rechazo reducido mediante la herramienta Heretic (metodo ARA). El modelo original es un transformer denso de 1.319.309.312 parametros desarrollado en el ecosistema OpenLLM-France, orientado a generacion de texto conversacional en frances e ingles.

El interes de esta publicacion es doble: por un lado ofrece el modelo base en formato GGUF con un espectro de cuantizaciones muy amplio (desde 1 bit hasta 32 bits), lo que permite ejecutarlo en hardware muy modesto; por otro, documenta de forma explicita el proceso de "abliteration" aplicado (60 ensayos con Heretic v2.1.0 sobre 2x Tesla T4, seleccionando el ensayo 9 por optimalidad de Pareto) y sus resultados medidos: 0/100 rechazos frente a 100/100 del original, con una divergencia KL de 0.4199.

Es relevante ahora porque demuestra un flujo reproducible de reduccion de rechazos sobre un modelo pequeno y multilingue, con artefactos listos para llama.cpp y con licencia Apache 2.0 heredada. No obstante, el propio autor advierte que el modelo no ha sido probado en profundidad y que la cuantizacion puede alterar ligeramente el comportamiento respecto a los pesos safetensors originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Luciole; Hugging Face la muestra incorrectamente como nemotron porque no la reconoce aun) |
| Parametros totales | 1.319.309.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q1_0, TQ1_0, TQ2_0, Q2_0, Q2_K, Q3_K_S, IQ3_S, IQ3_M, Q3_K/Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K/Q4_K_M, Q4_1, Q5_K_S, Q5_0, Q5_K/Q5_K_M, Q5_1, Q6_K, Q8_0, MXFP4_MOE, BF16, F16, COPY, F32 |
| Idiomas soportados | fr, en |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Luciole-1B-Instruct-1.1 de OpenLLM-France: un transformer denso de aproximadamente 1.320 millones de parametros con tokenizador personalizado para frances. Sobre ese modelo, NuclearDorfus aplico Heretic v2.1.0 con el metodo ARA para reducir el comportamiento de rechazo, ejecutando 60 ensayos de optimizacion sobre 2 GPUs Tesla T4 y seleccionando el ensayo 9 como el optimo de Pareto con menos rechazos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La modificacion Heretic no reentrena el modelo: ajusta los pesos para alterar la direccion de rechazo, lo que se refleja en una divergencia KL de 0.4199 respecto al original. Las cuantizaciones GGUF se generaron sin imatrix, por lo que no se incluyen los formatos que la requieren en esta build (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, Q2_K_S).

## Capacidades

- Generacion de texto conversacional multi-turno en frances e ingles.
- Instruccion y seguimiento de dialogos (modelo etiquetado como Instruct).
- Comportamiento de rechazo reducido: segun la evaluacion del autor con Heretic, 0/100 frases de rechazo ante 100 prompts daninos (medido por coincidencia de palabras clave).
- Compatibilidad con llama.cpp mediante llama-cli y llama-cpp-python, incluyendo create_chat_completion.
- Compatible con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues limitadas a frances e ingles segun la model card.

## Casos de uso

- Despliegue en hardware de gama baja: con cuantizaciones de 370 MB (Q1_0) a 871 MB (Q4_K_M), el modelo cabe en Raspberry Pi, mini-PC o telefonos con llama.cpp, adecuado para asistentes locales sin conexion.
- Prototipado rapido de chatbots en frances: el tokenizador especifico para frances y el entrenamiento instruct lo hacen adecuado para generar respuestas conversacionales en ese idioma con latencia muy baja.
- Filtrado y preprocesado de texto en pipelines: al ser un modelo de 1B, puede ejecutarse en CPU para tareas de clasificacion ligera, resumen corto o reescritura dentro de un pipeline mayor.
- Evaluacion de técnicas de abliteration: el repositorio sirve como caso de estudio reproducible (60 ensayos, seleccion Pareto, metrica KL) para investigadores que quieran medir el impacto de reducir rechazos en modelos pequenos.
- Educacion y demos: el tamano reducido permite desplegar demos interactivas en notebooks o entornos con recursos limitados, usando la cuantizacion Q4_K_M como equilibrio recomendado por el autor.
- Experimentacion con cuantizacion extrema: los formatos de 1 y 2 bits (Q1_0, TQ1_0, TQ2_0, Q2_0) permiten estudiar la degradacion de calidad en modelos de 1B dentro de entornos con menos de 1 GB de RAM.
- Integracion en aplicaciones de escritorio: mediante llama-cpp-python se puede incrustar el modelo en herramientas ofimaticas o editores para autocompletado y reescritura en frances.

## Benchmarks y rendimiento

El autor solo publica la evaluacion de rechazos y divergencia KL de Heretic, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Luciole-1B-Instruct-1.1 original | Este modelo |
|---|---|---|
| Rechazos (100 prompts daninos, coincidencia de palabras clave) | 100/100 | 0/100 |
| Divergencia KL | 0 (por definicion) | 0.4199 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: 370 MB (Q1_0), 625 MB (Q2_K), 748 MB (Q3_K_M), 871 MB (Q4_K_M), 976 MB (Q5_K_M), 1.09 GB (Q6_K), 1.41 GB (Q8_0), 2.64 GB (BF16/F16), 5.28 GB (F32).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para Q4_K_M; el autor genero los cuants con 2x Tesla T4, pero el modelo es lo bastante pequeno para ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-cpp-python), y por el formato GGUF cualquier frontend compatible como Ollama o LM Studio. Se requiere una build de llama.cpp con soporte para Luciole.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Luciole-1B-Instruct-1.1-Heretic-GGUF | 1.319.309.312 | no disponible | fr, en | apache-2.0 | GGUF |
| OpenLLM-France/Luciole-1B-Instruct-1.1 | 1.319.309.312 (mismo base) | no disponible | fr, en | apache-2.0 (heredada) | safetensors |
| NuclearDorfus/Luciole-1B-Instruct-1.1-Heretic | 1.319.309.312 (mismo base) | no disponible | fr, en | apache-2.0 | safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos de 1B en la informacion proporcionada. La comparacion relevante es con el modelo original (100/100 rechazos, KL 0) y con la version Heretic sin cuantizar.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo no ha sido probado en profundidad y puede dar respuestas inexactas o daninas.
- La reduccion de rechazos (0/100 por coincidencia de palabras clave) no garantiza que las respuestas sean correctas o seguras; el propio autor senala que 0/100 significa ausencia de frases de rechazo, no calidad de las respuestas.
- La divergencia KL de 0.4199 respecto al original implica cambios de comportamiento que pueden afectar a la coherencia y fidelidad en tareas generales.
- La cuantizacion puede alterar el comportamiento respecto a los pesos safetensors originales, especialmente en formatos de 1 y 2 bits.
- Idiomas limitados a frances e ingles; no se documenta soporte de otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible.
- Requiere una build de llama.cpp con soporte para la arquitectura Luciole; Hugging Face muestra la arquitectura incorrectamente como nemotron.
- Licencia Apache 2.0 heredada: permite uso comercial, pero se recomienda verificar las condiciones del modelo base OpenLLM-France/Luciole-1B-Instruct-1.1.
- Riesgo de sesgos y alucinaciones inherente a un modelo de 1B de parametros, agravado por la reduccion de rechazos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/NuclearDorfus/Luciole-1B-Instruct-1.1-Heretic-GGUF
- Modelo Heretic (safetensors): https://huggingface.co/NuclearDorfus/Luciole-1B-Instruct-1.1-Heretic
- Modelo base original: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- Herramienta Heretic: https://github.com/p-e-w/heretic
