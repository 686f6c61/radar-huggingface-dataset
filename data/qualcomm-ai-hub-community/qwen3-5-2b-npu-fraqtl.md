# qualcomm-ai-hub-community/Qwen3.5-2B-NPU-fraQtl

## Resumen

Qwen3.5-2B-NPU-fraQtl es una cuantizacion Q4_0 en formato GGUF del modelo base Qwen/Qwen3.5-2B, publicada por el colaborador fraQtl a traves de la organizacion qualcomm-ai-hub-community. El objetivo del artefacto es ejecutar un modelo conversacional de aproximadamente 1.880 millones de parametros en la NPU Hexagon de los SoC Snapdragon mediante el backend Hexagon de llama.cpp, manteniendo la fidelidad respecto al modelo original en bf16.

Frente a una cuantizacion Q4_0 convencional (round-to-nearest), este build aplica redondeo GPTQ ponderado por Hessiana con una importance matrix construida a partir de conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat de Qwen, ademas de una correccion de escalas plegada en los mismos bytes y tipos. El resultado es un fichero de 1.214.873.792 bytes (unos 1,2 GB) que, segun la model card, altera menos respuestas del modelo original que la alternativa Q4_0 de unsloth en MMLU-Pro.

El modelo es relevante para el despliegue en dispositivo (edge) con requisitos de memoria muy ajustados y para pipelines de agentes que necesitan tool calling en local. La licencia es Apache 2.0 y el pipeline declarado es text-generation; la model card indica explicitamente que el modelo es solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen/Qwen3.5-2B; no se detalla en la model card) |
| Parametros totales | 1.881.825.088 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (un unico fichero GGUF, todos los tensores fijados al type map Q4_0 de unsloth, compatibles con Hexagon) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero Qwen3.5-2B-fraQtl-NPU-Q4_0.gguf, 1.214.873.792 bytes) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino una conversion cuantizada del modelo base Qwen/Qwen3.5-2B. La model card no describe la arquitectura interna del modelo base (numero de capas, dimensiones ocultas, mecanismo de atencion ni ventana de contexto); solo confirma que se trata de un modelo de texto con plantilla de chat propia de Qwen y capacidad de tool calling.

El metodo de cuantizacion consta de tres pasos declarados: primero, redondeo GPTQ ponderado por Hessiana (Frantar et al., 2022) en lugar de round-to-nearest, con una importance matrix derivada de una mezcla de calibracion de conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat de Qwen; segundo, fijacion de todos los tensores al type map Q4_0 de unsloth, de modo que todos los tipos sean soportados por Hexagon; tercero, una correccion de escalas hacia el modelo original plegada en las escalas almacenadas, sin cambiar bytes ni tipos. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, porque el trabajo es exclusivamente de compresion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.5-2B.
- Tool calling / function calling: evaluado con BFCL v4 live (2.251 prompts), con 927 llamadas correctas sobre 1.351 y 605 aciertos sobre 884 en la decision de no llamar.
- Razonamiento de un solo paso con modo thinking desactivado en las evaluaciones publicadas (la model card indica "thinking off" en MMLU-Pro y BFCL).
- Respuesta a preguntas de conocimiento general y profesional: 3.401 respuestas correctas sobre 12.032 en MMLU-Pro.
- Ejecucion en NPU Hexagon de Snapdragon mediante el backend Hexagon de llama.cpp, ademas de CPU y GPU.
- Capacidades multimodales: no disponible (la model card indica "Text model only").
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistentes conversacionales en dispositivo: el fichero de 1,2 GB permite mantener un modelo de chat en memoria de un movil o mini-PC con Snapdragon, sin conexion a red, usando llama-cli o el backend Hexagon.
- Agentes locales con tool calling: las 927 llamadas de herramienta correctas en BFCL v4 live sobre 1.351 lo hacen util para flujos de agente que invocan APIs locales (calendario, ficheros, shell) en entornos sin conectividad.
- Clasificacion y extraccion de informacion en el borde: preguntas de opcion multiple y tareas de primer token (formato first-letter answer usado en MMLU-Pro) encajan en pipelines de etiquetado y triaje que corren en el dispositivo.
- Enrutamiento y preprocesado en pipelines mayores: al ocupar solo 1,2 GB, puede convivir con un modelo mayor en la misma maquina y encargarse de la reformulacion de prompts, la seleccion de herramientas o la generacion de borradores.
- Prototipado rapido de aplicaciones de IA generativa: la invocacion directa con `llama-cli -hf fraQtl/Qwen3.5-2B-NPU-GGUF:Q4_0` reduce el tiempo de puesta en marcha y evita descargar pesos en bf16.
- Demos y pruebas de regresion de cuantizacion: el repositorio incluye comparaciones pareadas contra unsloth Q4_0 con tests de McNemar, lo que lo convierte en una referencia util para validar pipelines de cuantizacion propios.
- Inferencia en entornos con restricciones de memoria o energia: al ejecutarse en la NPU Hexagon, reduce el consumo frente a CPU/GPU en dispositivos moviles y embebidos.

## Benchmarks y rendimiento

Datos publicados en la model card (MMLU-Pro con las 12.032 preguntas, thinking off, respuesta de primera letra; BFCL v4 live con 2.251 prompts, greedy, thinking off):

| Metrica | Original bf16 | unsloth Q4_0 | fraQtl NPU Q4_0 |
|---|---|---|---|
| Bytes del fichero | no disponible | 1.214.873.856 | 1.214.873.792 |
| MMLU-Pro: respuestas cambiadas vs original | — | 4.315 | 3.663 |
| MMLU-Pro: respuestas correctas del original rotas | — | 871 | 752 |
| MMLU-Pro: respuestas correctas | 3.633 | 3.391 | 3.401 |
| BFCL v4: total | 1.577 | 1.532 | 1.546 |
| BFCL v4: llamadas de herramienta correctas /1.351 | 955 | 917 | 927 |
| BFCL v4: aciertos al no llamar /884 | 608 | 601 | 605 |
| BFCL v4: respuestas rotas vs original | — | 139 | 115 |

Comparacion pareada fraQtl vs unsloth Q4_0: respuestas cambiadas 1.322 solo-nuestras frente a 1.974 solo-suyas (McNemar exacto p = 5,5 × 10⁻³⁰; en la mitad de ids pares, 636 frente a 1.028, p = 6 × 10⁻²²); respuestas correctas rotas 266 frente a 385 (p = 3,5 × 10⁻⁶); respuestas correctas 697 frente a 687 (sin diferencia). En BFCL v4, diferencias pareadas frente a unsloth Q4_0: total +14 [cota inferior unilateral del 95 %: −11,3], llamadas +10 [−9,2], rechazos +4 [−12,4]; la cota de rechazos no alcanza el margen de guarda de −12,0 por 0,4 filas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en torno a 1,2 GB para los pesos en Q4_0, mas overhead de contexto y de runtime de llama.cpp (no cuantificado en la model card).
- GPU recomendadas: no disponible; el fichero esta pensado para la NPU Hexagon de Snapdragon, y la model card indica que tambien funciona en CPU y GPU.
- Cabe en GPU de consumo: si, por tamano de pesos; la model card no especifica modelos concretos (RTX 4090, etc.) ni requisitos minimos.
- Opciones de despliegue: llama.cpp con backend Hexagon para la NPU; llama-cli para CPU/GPU; el resto de runtimes (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible; la model card senala que este tamano no se ha medido en dispositivo ("Not measured on device for this size").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | MMLU-Pro (correctas) | BFCL v4 (total) | Licencia |
|---|---|---|---|---|---|---|
| fraQtl Qwen3.5-2B NPU Q4_0 (este) | 1,88 B | no disponible | GGUF Q4_0, 1,21 GB | 3.401 / 12.032 | 1.546 / 2.251 | Apache 2.0 |
| unsloth Qwen3.5-2B Q4_0 | 1,88 B | no disponible | GGUF Q4_0, 1,21 GB | 3.391 / 12.032 | 1.532 / 2.251 | Apache 2.0 |
| Qwen3.5-2B bf16 (original) | 1,88 B | no disponible | safetensors bf16 | 3.633 / 12.032 | 1.577 / 2.251 | Apache 2.0 |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- Solo texto: la model card declara explicitamente "Text model only"; no hay soporte de vision ni audio.
- Evaluacion limitada: los resultados se circunscriben a MMLU-Pro y BFCL v4 live con thinking off; no se han publicado resultados en otras tareas (codigo, matematicas, generacion libre) ni con thinking activado.
- Sin medicion en dispositivo: la model card indica que este tamano no se ha medido en la NPU Hexagon, por lo que el rendimiento real en movil no esta verificado.
- Perdida de fidelidad respecto al original: 752 respuestas correctas del modelo bf16 se rompen en este fichero, y 3.663 respuestas cambian; no es equivalente al modelo original.
- Cota de rechazo en tool calling: la comparacion pareada frente a unsloth Q4_0 no alcanza el margen de guarda declarado (−12,0) por 0,4 filas, por lo que la equivalencia en la decision de no llamar no queda demostrada estadisticamente.
- Idiomas no declarados: la model card no lista idiomas soportados, lo que impide garantizar calidad multilingue.
- Riesgo de alucinacion: inherente a un modelo de 1,88 B de parametros; no se han publicado evaluaciones de factualidad ni de calibracion.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las dependencias (llama.cpp, backend Hexagon) deben verificarse por separado.
- Dependencia de tooling especifico: la ruta NPU requiere el backend Hexagon de llama.cpp y el type map Q4_0 de unsloth; otros tipos de cuantizacion no estan cubiertos por este build.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/Qwen3.5-2B-NPU-fraQtl
- Repositorio canonico del colaborador: https://huggingface.co/fraQtl/Qwen3.5-2B-NPU-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Comparador Q4_0 de unsloth: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Paper de GPTQ (Frantar et al., 2022): no disponible como enlace en la informacion proporcionada
- Backend Hexagon de llama.cpp: no disponible como enlace en la informacion proporcionada
- Imagen del repositorio: https://huggingface.co/fraQtl/Qwen3.5-2B-NPU-GGUF/resolve/main/Qwen3.5-2B-NPU-GGUF.png
