# William-WSDS/Qwen3.8-27B-BF16-GGUF

## Resumen

Qwen3.8-27B-BF16-GGUF es una conversion a formato GGUF del modelo multimodal Qwen3.8-27B desarrollado por el equipo Qwen (Alibaba), publicada por el usuario William-WSDS en colaboracion con Ward Software Defined Systems LLC. El modelo original es un transformer multimodal de tipo image-text-to-text con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y una ventana de contexto de 262.144 tokens. Esta version concreta no aplica cuantizacion: mantiene los pesos en BF16, el mismo formato en que Qwen distribuye el modelo original, y anade un proyector multimodal independiente (mmproj) para el procesamiento de imagenes.

El proposito de esta publicacion es servir como modelo nativo del sistema operativo embraOS, que integra llama.cpp 1.1.1 en su imagen y descarga estos dos ficheros (modelo y proyector) fijados por hash sha256. No se trata de un fine-tuning ni de una modificacion de los pesos: unicamente se ha convertido el formato de almacenamiento de safetensors a GGUF sin alterar la plantilla de chat ni los valores numericos.

La relevancia de esta ficha es doble: por un lado documenta las capacidades del modelo base Qwen3.8-27B (multimodal, contexto largo, licencia Apache-2.0); por otro, advierte de que el BF16 sin cuantizar impone requisitos de hardware muy elevados (54,66 GB de pesos) y de que el rendimiento en CPU sin AVX es practicamente inutilizable. Es, por tanto, una opcion orientada a GPU con memoria suficiente o a sistemas x86 con AVX2 como minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); pesos en BF16 y F32 |
| Parametros totales | 27.320.697.856 (aprox. 27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16 sin cuantizar (esta publicacion); existe una variante Q4_K_M en otro repositorio del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal y proyector mmproj por separado) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que procesa texto e imagenes. La publicacion GGUF conserva 770 tensores en el fichero principal (410 en BF16, que ocupan 52.105 MiB, y 360 en F32, 10 MiB) y 334 tensores en el proyector (110 BF16, 870 MiB, y 224 F32, 18 MiB). El proyector es de tipo `qwen3vl_merger`, lo que confirma que la ruta de vision sigue el esquema de la familia Qwen3-VL.

El fichero incluye el bloque de prediccion de multiples tokens simultaneos (`qwen35.nextn_predict_layers = 1`, 810 MiB), que el conversor escribe por defecto. Sin embargo, llama.cpp 1.1.1 no lo utiliza tal como embraOS arranca el servidor, y lo senala al cargar el modelo con el aviso "model has unused tensor". Es decir, la decodificacion especulativa multi-token no esta activa en este despliegue.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card de esta publicacion se limita a documentar el proceso de conversion (llama.cpp v1.1.1, `convert_hf_to_gguf.py` con `--outtype bf16`) y la verificacion de hashes sha256 de cada fichero de pesos original antes de convertir.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat sin modificar respecto al modelo original.
- Procesamiento de imagenes: el proyector `qwen3vl_merger` permite entrada image-text-to-text; el servidor exige entre 1.024 y 1.024 tokens por imagen (fijado por embraOS).
- Razonamiento y respuesta con modo de pensamiento (thinking), configurable segun la model card de Qwen.
- Capacidades de codigo y matematicas: no documentadas de forma especifica en la informacion disponible, pero propias de la familia Qwen3.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio no esta relleno).
- Contexto largo de 262.144 tokens, adecuado para documentos extensos o conversaciones muy largas.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: gracias a la ventana de 262.144 tokens y al proyector multimodal, el modelo puede procesar informes, manuales o articulos cientificos completos con figuras y tablas en una sola pasada.
- Asistente conversacional de contexto largo en escritorio: integrado en embraOS como modelo nativo servido por llama.cpp, permite conversaciones multi-turno sin perder el hilo durante cientos de miles de tokens.
- Extraccion de informacion de capturas de pantalla o diagramas: el modelo recibe imagenes de 1.024 tokens y puede describir, transcribir o razonar sobre su contenido.
- Procesamiento por lotes en GPU de una sola maquina: con una GPU que aloje los 54,66 GB de pesos, se puede servir via llama-server para tareas de resumen y generacion sobre corpus documentales.
- Base para cuantizacion posterior: este repositorio sirve como fuente BF16 de referencia para generar variantes Q4_K_M u otras, como ya se hizo en el repositorio hermano del mismo autor.
- Evaluacion y validacion de pipelines multimodales: al no haber cuantizacion, es util como linea base de calidad para comparar el efecto de la cuantizacion en tareas de vision y texto.
- Despliegue en entornos x86 con AVX2 y GPU dedicada: escenario realista para estaciones de trabajo con CUDA o Vulkan donde se prioriza fidelidad de pesos sobre velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente aporta mediciones de velocidad de inferencia en CPU:

| Escenario | Lectura de prompt (tok/s) | Escritura (tok/s) |
|---|---|---|
| x86 de 8 nucleos con AVX2 | 6,3 | 0,51 |
| x86 sin AVX (backend sin vectorizacion) | 0,49 | 0,45 |

| Tarea del proyector | Con AVX2 | Sin AVX |
|---|---|---|
| Codificacion de imagen de 1.024 tokens | 19 s | 155 s |
| Lectura de esos 1.024 tokens por el modelo | 165 s | 35 min |

La model card indica que la escritura esta limitada por los 48 GiB de pesos que se leen por cada token, por lo que una GPU que aloje el modelo completo es el unico escenario practico para uso interactivo.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 54,66 GB solo para los pesos del modelo, mas 931 MB del proyector y el espacio para el contexto KV; en la practica se recomienda una GPU con 64 GB o mas, o repartir entre varias GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. Una RTX 4090 (24 GB) no puede alojar el modelo completo en BF16.
- Cabe en consumer GPU: no en BF16. Para GPUs de consumo seria necesario recurrir a la variante Q4_K_M (aproximadamente un tercio del tamano).
- CPU: requiere x86 con AVX como minimo para vectorizar BF16; sin AVX el rendimiento cae a 0,45-0,49 tok/s, inviable para uso interactivo. En Arm el calculo BF16 se hace valor a valor, tambien lento.
- Opciones de despliegue: llama.cpp 1.1.1 (llama-server) con `--mmproj` y `--image-min-tokens 1024 --image-max-tokens 1024`; integrado de forma nativa en embraOS. No se documenta soporte para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: en CPU x86 con AVX2, 0,51 tok/s de escritura y 6,3 tok/s de lectura de prompt; en GPU con CUDA o Vulkan se espera un rendimiento muy superior, aunque no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-BF16-GGUF (esta publicacion) | 27,3 mil M | 262.144 | GGUF BF16 | Apache-2.0 | Hugging Face, embraOS |
| Qwen3.8-27B-GGUF (Q4_K_M, mismo autor) | 27,3 mil M | 262.144 | GGUF Q4_K_M (aprox. un tercio del tamano) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (original) | 27,3 mil M | 262.144 | safetensors | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otras familias de modelos del mismo tamano. La comparacion se limita, por tanto, a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Los ficheros son modificados respecto al original (conversion de formato) y no estan probados, aprobados ni respaldados por el equipo Qwen. La conversion puede alterar el comportamiento y reducir la precision.
- El BF16 sin cuantizar exige aproximadamente 55 GB de almacenamiento y una GPU de gama alta o multi-GPU; no es viable en GPUs de consumo.
- En CPU sin AVX el modelo es practicamente inutilizable (0,45-0,51 tok/s de escritura; 35 minutos para leer 1.024 tokens de imagen).
- El bloque de prediccion multi-token esta presente pero no se utiliza en el arranque de llama.cpp 1.1.1 en embraOS, por lo que no aporta aceleracion.
- No se documentan idiomas soportados ni resultados de benchmarks, lo que dificulta evaluar sesgos y calidad multilingue.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan evaluaciones especificas de fidelidad.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no tener afiliacion con el equipo Qwen y no reclamar la propiedad del modelo; "Qwen" pertenece a su titular.
- En embraOS, estos ficheros se rigen por la Seccion 5 y el Anexo A de la licencia de embraOS, lo que anade condiciones adicionales para ese despliegue concreto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/William-WSDS/Qwen3.8-27B-BF16-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante Q4_K_M del mismo autor: https://huggingface.co/William-WSDS/Qwen3.8-27B-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS
- Licencia de embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS/blob/main/LICENSE
