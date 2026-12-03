# Xylolabs/Aion-1.0-Instruct-2.3B-GGUF

## Resumen

Aion-1.0-Instruct-2.3B-GGUF es la version cuantizada en formato GGUF del modelo instructivo Aion-1.0-Instruct-2.3B desarrollado por Microsoft. La publica el usuario Xylolabs en Hugging Face y esta pensada para su ejecucion con llama.cpp, lo que permite desplegar el modelo en hardware de consumo y en entornos sin infraestructura de GPU de datacenter. El modelo base cuenta con 2.288.831.488 parametros (aproximadamente 2,3 mil millones) y esta afinado para tareas de conversacion y generacion de texto.

La relevancia de esta publicacion radica en que el modelo base emplea una arquitectura propia (`aion`) que el llama.cpp de serie no reconoce. Xylolabs distribuye un parche (`aion-llama.cpp.patch`) que anade soporte para dicha arquitectura, junto con una matriz de importancia y nueve cuantizaciones que van desde F16 (4,59 GB) hasta Q2_K (1,01 GB). Esto convierte al modelo en una opcion practica para inferencia local con contexto de hasta 32K tokens.

El modelo soporta ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones) y se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integracion en productos derivados. El repositorio ocupa 17,3 GB e incluye tanto los pesos cuantizados como la matriz de importancia y el parche de compilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aion (arquitectura propia no soportada por llama.cpp de serie; requiere parche `aion-llama.cpp.patch`) |
| Parametros totales | 2.288.831.488 (aproximadamente 2,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors no se distribuye en este repo |

## Arquitectura y entrenamiento

La model card de esta publicacion no detalla la arquitectura interna del modelo base. Lo unico que se indica de forma explicita es que se trata de una arquitectura denominada `aion` que el llama.cpp estandar no reconoce, motivo por el cual se publica un parche especifico para anadir su soporte. No se especifican en la informacion disponible el numero de capas, la dimension del modelo, el tipo de atencion ni si incorpora mecanismos como atencion lineal o decodificacion especulativa.

Tampoco se documentan en esta ficha el volumen de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por fases de RLHF, DPO u otras tecnicas de alineacion. El autor de la cuantizacion unicamente declara que ha convertido los pesos originales a GGUF y los ha cuantizado, manteniendo la licencia MIT del modelo base. Para detalles de entrenamiento habria que consultar la model card del modelo original de Microsoft.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct/chat.
- Soporte multilingue en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Ejecucion local mediante llama.cpp con soporte de plantillas Jinja (`--jinja` obligatorio).
- Contexto de hasta 32K tokens para conversaciones y documentos largos.
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del repositorio), lo que permite servirlo a traves de `llama-server`.
- Capacidad de razonamiento y codigo: no se documenta de forma especifica en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el pipeline es text-generation).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en ocho idiomas con hasta 32K tokens de contexto, ejecutandose en una sola GPU de consumo con la cuantizacion Q8_0 (2,44 GB) o Q4_K_M (1,57 GB).
- Despliegue en hardware limitado: con la cuantizacion Q2_K (1,01 GB) o IQ3_M (1,18 GB) el modelo cabe en equipos con poca VRAM o en CPU, lo que permite prototipado rapido sin GPU dedicada.
- Servicio de chat autoalojado: mediante `llama-server` con `--jinja` y contexto de 32K se puede exponer un endpoint compatible con clientes de chat, util para entornos con requisitos de privacidad.
- Traduccion y asistencia multilingue: al cubrir en, de, es, pt, it, fr, zh y ja, sirve para tareas de traduccion, resumen o reescritura entre estos idiomas en aplicaciones de escritorio o moviles.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer informacion de contratos, articulos o transcripciones sin trocear el texto en exceso.
- Educacion y prototipado de investigación: su tamano reducido y licencia MIT lo hacen adecuado para experimentar con tecnicas de prompting, evaluacion de cuantizaciones o comparacion de arquitecturas en entornos academicos.
- Integracion en herramientas de escritorio: al compilarse con llama.cpp, puede embeberse en aplicaciones nativas (CLI o servidor local) sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1 frente a una referencia en transformers f32 sobre pesos BF16), que miden cuanto se degrada cada cuantizacion respecto al modelo original, no la calidad absoluta del modelo en tareas estandar.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| F16 | 4,59 GB | 0,00027 | 98,92% | 0,00019 | 99,25% | 0,00025 | 98,96% |
| Q8_0 | 2,44 GB | 0,00212 | 97,61% | 0,00180 | 98,12% | 0,00238 | 97,25% |
| Q6_K | 2,03 GB | 0,00272 | 97,17% | 0,00292 | 97,65% | 0,00320 | 96,97% |
| Q5_K_M | 1,77 GB | 0,00404 | 96,34% | 0,00388 | 97,30% | 0,00454 | 96,43% |
| Q4_K_M | 1,57 GB | 0,00716 | 95,24% | 0,00656 | 96,46% | 0,00787 | 95,31% |
| Q4_K_S | 1,40 GB | 0,01446 | 93,84% | 0,01298 | 95,16% | 0,01687 | 93,16% |
| IQ4_XS | 1,28 GB | 0,02268 | 92,24% | 0,02136 | 93,87% | 0,02575 | 91,43% |
| IQ3_M | 1,18 GB | 0,04580 | 89,40% | 0,04892 | 90,67% | 0,05419 | 87,92% |
| Q2_K | 1,01 GB | 0,17564 | 79,48% | 0,17004 | 83,64% | 0,20950 | 77,38% |

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1 GB con Q2_K hasta 4,6 GB con F16, mas el espacio necesario para el contexto KV cache de hasta 32K tokens.
- GPU recomendadas por el autor: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB unificada) y B300 (288 GB).
- Cabe en GPU de consumo: si. Con F16 (4,6 GB) cabe en cualquier GPU con 8 GB o mas; con Q4_K_M (1,57 GB) o Q2_K (1,01 GB) cabe en equipos de gama baja o incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`) con el parche `aion-llama.cpp.patch` aplicado sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333`. No se documenta compatibilidad con vLLM, TGI, Ollama u otros motores en la informacion disponible.
- Flags de ejecucion recomendados por el autor: `--jinja` (obligatorio) y `-ngl 99` para descargar todas las capas en GPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento (benchmarks de tareas) que permitan una comparacion cuantitativa con modelos de tamano similar. A continuacion se comparan unicamente los atributos estructurales conocidos.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-GGUF | 2,3B | 32K | 8 idiomas | MIT | GGUF |
| Modelos Llama 3.2 de 1B/3B (referencia) | 1B / 3B | no disponible en esta ficha | no disponible en esta ficha | licencia Llama | safetensors / GGUF |
| Modelos Qwen2.5 de 1,5B/3B (referencia) | 1,5B / 3B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (segun version) | safetensors / GGUF |

La comparacion de rendimiento con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un parche no oficial de llama.cpp: el modelo no funciona con el llama.cpp de serie, lo que anade complejidad de mantenimiento y riesgo de rotura al actualizar la libreria.
- La cuantizacion Q2_K degrada notablemente la fidelidad (top-1 del 77-83% y KL de 0,17-0,21), por lo que no es recomendable para produccion.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan en la model card analisis de sesgos ni de seguridad.
- Limitaciones de idioma: aunque se declaran ocho idiomas, no se especifica el nivel de calidad por idioma ni el volumen de datos de entrenamiento en cada uno.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; conviene conservar el archivo LICENSE.
- Al ser una cuantizacion de terceros, la responsabilidad sobre el comportamiento del modelo recae en el modelo base de Microsoft; el autor de la cuantizacion solo declara la conversion y cuantizacion de los pesos.
- No se documenta soporte para tool calling, agentes ni modos de razonamiento extendido, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Parche de llama.cpp: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/aion-llama.cpp.patch
- Matriz de importancia: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/Aion-1.0-Instruct-2.3B.imatrix.gguf
- Licencia: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
