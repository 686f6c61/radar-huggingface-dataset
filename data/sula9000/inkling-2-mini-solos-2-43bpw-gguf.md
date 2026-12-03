# Sula9000/Inkling-2-Mini-SOLOS-2.43bpw-GGUF

## Resumen

Inkling-2-Mini-SOLOS-2.43bpw-GGUF es una cuantizacion extrema del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario Sula9000. El modelo original es un MoE con bucle (looped MoE) de 26.400 millones de parametros desarrollado por Thinking Machines, y esta version lo comprime a 2,43 bits por peso mediante la herramienta SOLOS, un cuantizador post-entrenamiento orientado a regimenes por debajo de 3 bits y 2 bits, sin entrenamiento consciente de cuantizacion (QAT).

La relevancia de esta ficha radica en que el artefacto ocupa 8,01 GB, es decir, 11 MB menos que el UD-IQ1_M de Unsloth, pero con una divergencia KL media de 0,0376 frente a 0,0673 del citado UD-IQ1_M en una bateria de siete pruebas, lo que supone 0,56x la divergencia del competidor. Esto permite ejecutar un modelo de 26,4B parametros en una unica GPU de consumo o de gama profesional con VRAM moderada, a costa de requerir un fork especifico de llama.cpp.

El paquete incluye el modelo de texto en GGUF y una torre de vision aparte en F16 (mmproj) para entrada multimodal, aunque el autor advierte que la entrada de imagen no esta probada en el fork. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE), transformer con capas recurrentes; modelo base thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26.400 millones (26,4B) en el modelo base; el badge de Hugging Face muestra ~4B porque cuenta palabras de almacenamiento empaquetadas del GGUF |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evalua con contexto largo de 16k en la bateria de calidad) |
| Tipos de cuantizacion | SOLOS a 2,43 bits por peso (sub-3-bit), sin pesos densos de respaldo en ningun punto del modelo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo de texto `inkling2_mini_2.43bpw.solos.gguf`, 8.013.426.022 B; torre de vision `mmproj-inkling2_mini-F16.gguf`, 639.348.192 B) |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucle: un transformer en el que determinadas capas se reutilizan iterativamente (tag `inkling2_loop`), lo que incrementa la profundidad efectiva sin aumentar linealmente el numero de parametros. El autor no detalla en la model card el numero de expertos, la proporcion de parametros activos por token ni la composicion del dataset de entrenamiento, por lo que estos datos deben consultarse en la model card del modelo base.

El proceso de esta publicacion es exclusivamente de cuantizacion post-entrenamiento: SOLOS comprime el modelo BF16 a 2,43 bits por peso sin QAT y sin fallback a pesos densos. El autor declara que el artefacto GGUF transporta exactamente los mismos bytes de tiles que el artefacto empaquetado medido con el runtime SOLOS (round trip exacto), de modo que las metricas de calidad reportadas corresponden al fichero publicado. No se documentan etapas de RLHF o DPO adicionales en esta version; las del modelo base aplican sin cambios segun el autor.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat propia de Inkling que requiere `--jinja` en llama-server.
- Razonamiento y matemáticas: la bateria de calidad incluye una prueba especifica de matematicas con KL de 0,0244 frente al BF16.
- Generacion de codigo: se evalua con una prueba de codigo, aunque en ese dominio Unsloth queda por delante (KL 0,0240 frente a 0,0307).
- Capacidad multimodal de vision: el repositorio incluye torre de vision en F16 para usar con `--mmproj`, pero el autor indica que la entrada de imagen no esta probada en el fork.
- Contexto largo: se evalua con 16k tokens (KL 0,0323), lo que sugiere soporte funcional al menos hasta esa longitud.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` y el servidor compatible con OpenAI (`/v1`) permiten integrarlo en aplicaciones existentes.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica GPU de gama profesional: el autor reporta inferencia en una NVIDIA L4 con 37 tokens/s de generacion y perplejidad WikiText-2 de 7,142 +/- 0,561, lo que permite servir un modelo de 26,4B en entornos con 24 GB de VRAM o menos.
- Estaciones de trabajo con GPU de consumo: con 8,01 GB de pesos, el modelo cabe en tarjetas de 12-16 GB dejando margen para cache KV y contexto, algo inviable con el BF16 original.
- Prototipado de asistentes conversacionales: la plantilla de chat de Inkling y el servidor compatible con OpenAI permiten conectar cualquier cliente tipo ChatGPT al endpoint local sin adaptadores adicionales.
- Evaluacion de tecnicas de cuantizacion sub-3-bit: el repositorio publica una bateria reproducible de siete pruebas de KL, util para investigadores que comparen SOLOS con otros esquemas como IQ1_M.
- Procesamiento de documentos largos: la prueba de contexto largo a 16k con KL 0,0323 respalda tareas de resumen o extraccion sobre textos extensos, siempre que se valide el limite real de contexto del modelo base.
- Experimentacion multimodal en local: la torre de vision F16 permite probar entrada de imagen mediante `--mmproj`, aunque con la advertencia de que el autor no la ha validado en el fork.
- Investigacion sobre arquitecturas con bucle: al conservar la estructura looped MoE del modelo base, sirve para estudiar el comportamiento de modelos recurrentes en regimen de baja precision.

## Benchmarks y rendimiento

Calidad medida por el autor frente al BF16 del modelo base (KL, menor es mejor) y comparacion con Unsloth UD-IQ1_M:

| Prueba | SOLOS 2.43 | Unsloth UD-IQ1_M | Ratio SOLOS/Unsloth |
|---|---|---|---|
| Texto web (C4), KL | 0,0364 | 0,0920 | 0,40x |
| Acuerdo top-1 con BF16 | 92,1 % | 87,4 % | +4,7 puntos |
| Entropia cruzada C4 (BF16 2,3603) | 2,3800 | 2,4218 | no disponible |
| WikiText-2, KL | 0,0410 | 0,0949 | 0,43x |
| Matematicas, KL | 0,0244 | 0,0547 | 0,45x |
| Chat, KL | 0,0275 | 0,0738 | 0,37x |
| Contexto largo (16k), KL | 0,0323 | 0,0573 | 0,56x |
| Respuestas propias del modelo, KL | 0,0709 | 0,0742 | 0,96x |
| Codigo, KL | 0,0307 | 0,0240 | 1,28x (Unsloth mejor) |
| Media de las 7 pruebas | 0,0376 | 0,0673 | 0,56x |

Rendimiento en hardware (NVIDIA L4, mediante el fork SOLOS de llama.cpp): perplejidad WikiText-2 de 7,142 +/- 0,561 sobre 4 secuencias de 512 tokens y 37 tokens/s de generacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8,01 GB solo para los pesos de texto; hay que sumar cache KV para el contexto elegido (el modelo se evalua a 16k). La torre de vision anade 639 MB si se usa `--mmproj`.
- GPU recomendadas: NVIDIA L4 (validada por el autor), A100, H100 y GPUs profesionales con 16 GB o mas. El autor no publica pruebas en otras tarjetas.
- GPU de consumo: cabe en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) siempre que se ajuste el contexto para no desbordar la VRAM; no hay validacion oficial en estas tarjetas.
- Opciones de despliegue: exclusivamente el fork SOLOS de llama.cpp (https://github.com/SulimanAbdulrazzaq/solos-llama.cpp), con binarios precompilados para Linux y Windows en CUDA y CPU. llama.cpp mainline no puede cargar los tiles SOLOS. No hay soporte documentado para vLLM, TGI, Ollama ni llama-cpp-python estandar.
- Latencia y throughput: 37 tokens/s de generacion en una NVIDIA L4 con el fork; no se publican datos de prefill ni de latencia por token en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / tamano | Calidad (KL medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini SOLOS 2.43bpw (este) | 26,4B (MoE con bucle) | SOLOS 2,43 bpw, 8,01 GB | 0,0376 | Apache-2.0 | GGUF en HF, requiere fork SOLOS de llama.cpp |
| Inkling-2-Mini Unsloth UD-IQ1_M | 26,4B | IQ1_M, 8,02 GB | 0,0673 | Apache-2.0 (segun modelo base) | GGUF en HF (unsloth/Inkling-2-Mini-GGUF), llama.cpp mainline |
| Inkling-2-Mini BF16 (referencia) | 26,4B | BF16 | 0 (referencia) | Apache-2.0 | Pesos originales en HF |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un fork no oficial de llama.cpp; cualquier actualizacion de llama.cpp mainline no es aplicable y el mantenimiento del fork depende de un unico autor.
- La entrada de imagen mediante `--mmproj` no esta probada por el autor, por lo que el uso multimodal no debe asumirse en produccion.
- La cuantizacion a 2,43 bpw introduce degradacion medible: KL de 0,0364 en texto web y 0,0307 en codigo, con perdida de 7,9 puntos de acuerdo top-1 frente al BF16.
- En generacion de codigo el modelo queda por detras de Unsloth UD-IQ1_M (KL 0,0307 frente a 0,0240), por lo que no es la mejor opcion para ese dominio a igual presupuesto de bytes.
- Riesgo de alucinacion inherente a un modelo comprimido a menos de 3 bits; no se han publicado evaluaciones de veracidad ni de sesgos en la informacion disponible.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento aceptable fuera de los idiomas del modelo base.
- Longitud de contexto oficial no disponible; la evaluacion a 16k no garantiza que el modelo soporte ventanas mayores sin degradacion.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a los terminos, usos previstos y limitaciones del modelo base, que aplican sin cambios.
- El badge de tamano de Hugging Face (~4B) es enganoso: los recuentos de parametros deben tomarse de la model card del modelo base (26,4B).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sula9000/Inkling-2-Mini-SOLOS-2.43bpw-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork SOLOS de llama.cpp: https://github.com/SulimanAbdulrazzaq/solos-llama.cpp
- Binarios precompilados del fork: https://github.com/SulimanAbdulrazzaq/solos-llama.cpp/releases
- GGUF de Unsloth usado en la comparacion: unsloth/Inkling-2-Mini-GGUF (UD-IQ1_M)
