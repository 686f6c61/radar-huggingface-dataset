# Xylolabs/Llama-3.2-3B-Instruct-GGUF

## Resumen

Llama-3.2-3B-Instruct-GGUF es una distribucion de cuantizaciones GGUF del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo base lo desarrollo Meta dentro de la familia Llama 3.2, orientada a instrucciones y conversacion, con 3.212.749.888 parametros totales y una ventana de contexto de 128K tokens en su version original. Esta publicacion concreta no aporta pesos nuevos: ofrece una escalera de cuantizaciones calibradas con imatrix desde Q2_K hasta Q8_0, con evaluacion de divergencia KL frente a una referencia BF16.

El interes practico de esta ficha reside en la cuantizacion: permite ejecutar un modelo de 3B parametros en hardware de consumo con perdidas de calidad medibles y documentadas. El autor publica tablas de divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada para cada nivel de cuantizacion, lo que facilita elegir el compromiso entre tamano en disco y fidelidad de la distribucion de tokens.

La relevancia actual es la de un artefacto de despliegue: no introduce arquitectura ni entrenamiento nuevos, sino que empaqueta el modelo de Meta en formatos optimizados para inferencia local y en CPU/GPU con llama.cpp. La licencia es llama3.2, heredada del modelo base, y el repositorio ocupa 17.2 GB en total al contener los ocho ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; las tablas de hardware del autor indican 32K en sus pruebas |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponibles en la informacion proporcionada (el modelo base de Meta declara soporte multilingue, sin detalle en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Llama 3.2, con 3.212.749.888 parametros. Esta publicacion no entrena ni modifica el modelo: aplica cuantizacion GGUF con calibracion imatrix sobre el checkpoint `0cb88a4f` de meta-llama/Llama-3.2-3B-Instruct. La calibracion imatrix ajusta la importancia de los tensores durante la cuantizacion para reducir el error en las capas mas sensibles, lo que se traduce en una mejor preservacion de la distribucion de salida a igualdad de bits.

El autor documenta la fidelidad de cada nivel mediante divergencia KL media y acuerdo top-1 frente a una referencia BF16, evaluados sobre WikiText-2 y sobre prosa reservada. No se detalla en la informacion disponible la composicion del dataset de entrenamiento del modelo base, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card de Meta y no se reproducen aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct, heredadas del modelo base.
- Razonamiento basico y respuesta a instrucciones; el tamano de 3B limita la profundidad en tareas complejas.
- Generacion de codigo y matematicas a nivel basico, sin garantias de correccion en problemas extensos.
- Soporte de tool calling y function calling segun las capacidades del modelo base de Meta (no verificado en esta publicacion).
- Capacidades multilingues heredadas del modelo base; el autor no documenta la lista de idiomas.
- Sin vision ni audio: el modelo base Llama 3.2 3B es solo texto.
- Sin modo de razonamiento explicito ni etiquetas think documentadas en esta publicacion.

## Casos de uso

- Inferencia local en portatil o equipo de sobremesa: con la cuantizacion Q4_K_M (2.02 GB) el modelo cabe en GPU de consumo de 8 GB o menos y permite prototipado sin conexion.
- Asistentes conversacionales embebidos: el formato instruct y el contexto amplio del modelo base permiten mantener dialogos multi-turno en aplicaciones de escritorio o moviles con llama.cpp.
- Clasificacion y extraccion de informacion: tareas de etiquetado, resumen y extraccion de entidades sobre lotes de documentos, donde el coste por token es minimo al ejecutarse en local.
- Generacion de codigo asistida en IDE: con Q5_K_M o Q6_K se obtiene mayor fidelidad para autocompletado y explicacion de fragmentos, integrable mediante llama.cpp en plugins de editor.
- Filtrado y preprocesado de datos: uso como modelo auxiliar para deduplicar, reformatear o puntuar textos antes de entrenar modelos mayores, aprovechando el bajo coste de inferencia.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en hardware propio, los datos no salen del dispositivo, lo que encaja en sectores regulados.
- Pruebas de regresion de pipelines: la escalera de cuantizaciones permite comparar calidad frente a coste y fijar el nivel adecuado para cada entorno de produccion.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL prosa reservada | Top-1 prosa reservada |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1.36 GB | 0.325052 | 74.29% | 0.491366 | 66.85% |
| Q3_K_M | 1.69 GB | 0.059207 | 88.29% | 0.090798 | 84.63% |
| IQ4_XS | 1.83 GB | 0.026521 | 91.81% | 0.041784 | 89.55% |
| Q4_K_S | 1.93 GB | 0.022471 | 92.53% | 0.033763 | 90.36% |
| Q4_K_M | 2.02 GB | 0.020474 | 92.72% | 0.031131 | 90.67% |
| Q5_K_M | 2.32 GB | 0.007542 | 95.61% | 0.012022 | 94.28% |
| Q6_K | 2.64 GB | 0.003542 | 97.02% | 0.005878 | 95.75% |
| Q8_0 | 3.42 GB | 0.000587 | 98.68% | 0.001137 | 98.23% |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1.36 GB (Q2_K) y 3.42 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV, que crece con la ventana utilizada.
- GPU recomendadas segun el autor: RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: cualquier tarjeta con 8 GB o mas puede ejecutar Q8_0; con 4-6 GB basta Q4_K_M o inferior.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; el autor indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-GGUF | 3.21B | 128K (modelo base) | GGUF | llama3.2 | Escalera Q2_K a Q8_0 con evaluacion KL |
| meta-llama/Llama-3.2-3B-Instruct | 3.21B | 128K | safetensors | llama3.2 | Modelo base original, requiere conversion a GGUF |
| Otros repos GGUF de Llama-3.2-3B | 3.21B | 128K | GGUF | llama3.2 | Sin datos de calibracion imatrix ni metricas KL en la informacion disponible |
| Qwen2.5-3B-Instruct | no disponible | no disponible | safetensors/GGUF | Apache 2.0 | Alternativa de tamano similar; datos no verificados en esta ficha |

## Limitaciones y advertencias

- Las cuantizaciones bajas degradan la calidad: Q2_K presenta un acuerdo top-1 del 74.29% en WikiText-2 y del 66.85% en prosa reservada, insuficiente para produccion sensible.
- El modelo base de 3B tiene capacidad limitada de razonamiento y puede alucinar en tareas de conocimiento factual o calculo complejo.
- La licencia llama3.2 impone condiciones de uso comercial y de redistribucion que deben revisarse antes de desplegar en producto.
- El autor no documenta los idiomas soportados en esta publicacion; el rendimiento fuera del ingles no esta verificado.
- Las tablas de hardware del autor fijan 32K de contexto, por debajo de los 128K del modelo base; usar ventanas mayores incrementa la memoria KV y puede requerir ajustes.
- No hay datos publicados de benchmarks de tarea, por lo que no es posible comparar calidad con alternativas sin evaluacion propia.
- El repositorio ocupa 17.2 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
