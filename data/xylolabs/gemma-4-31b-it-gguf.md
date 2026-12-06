# Xylolabs/gemma-4-31B-it-GGUF

## Resumen

Gemma 4 31B IT GGUF es la versión cuantizada en formato GGUF del modelo multimodal google/gemma-4-31B-it, publicada por Xylolabs. Se trata de una conversión y cuantización de los pesos originales de Google orientada a su ejecución con llama.cpp sobre CUDA, Metal o CPU, lo que permite desplegar un modelo de aproximadamente 30.700 millones de parámetros en hardware de consumo y en estaciones de trabajo con memoria unificada. El pipeline declarado es image-text-to-text, es decir, admite entradas de imagen y texto.

El repositorio ofrece siete niveles de cuantización (desde Q8_0 de 32,636 GB hasta Q2_K de 11,916 GB), además de dos proyectores multimodales (mmproj) en F16 y Q8_0 y una matriz de importancia (imatrix) empleada para generar los niveles cuantizados de tipo IQ. La licencia es Apache 2.0, lo que facilita su uso comercial sin las restricciones adicionales que suelen acompañar a otros modelos de la familia Gemma.

Su relevancia actual radica en que permite ejecutar un modelo de 31B con capacidades multimodales en una única RTX 4090 o RTX 3090 (con el archivo Q3_K_M y 32K de contexto), o en un H100 con el archivo Q8_0 y hasta 256K de contexto. Los idiomas declarados son inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (30,7B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K según hardware (32K en 24 GB, 64K en 48 GB, 256K en 80 GB o más) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS-imat, Q3_K_M, IQ3_M, Q2_K |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible corresponde únicamente a la ficha de la cuantización, no a la del modelo base. Se sabe que el modelo original es google/gemma-4-31B-it, un transformer multimodal con pipeline image-text-to-text y 30,7 mil millones de parámetros, pero no se detallan en la información proporcionada la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones de arquitectura.

En cuanto al proceso de cuantización, Xylolabs ha generado los pesos GGUF y ha publicado una matriz de importancia (gemma-4-31B-it.imatrix, 27,52 MB) utilizada para los niveles IQ. La evaluación de precisión toma como referencia el paso en BF16 del modelo en Transformers sobre chat en inglés y coreano, y reporta divergencia KL media y acuerdo top-1 frente a esa referencia. La conversión requiere llama.cpp en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior. El modelo admite un modo de razonamiento controlable mediante el parámetro enable_thinking en la plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y coreano.
- Procesamiento de imágenes junto con texto (image-text-to-text), mediante los proyectores mmproj en F16 o Q8_0.
- Modo de razonamiento activable o desactivable: con enable_thinking en false responde directamente; con true emplea etiquetas think para el razonamiento interno.
- Ejecución local con llama.cpp en CUDA, Metal o CPU.
- Compatibilidad con llama-server, lo que habilita su uso como servidor HTTP con plantilla de chat Jinja (--jinja).
- No se documenta en la información disponible soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Asistente conversacional local en inglés o coreano: con el archivo Q3_K_M (15,3 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB con 32K de contexto, lo que permite desplegar un chatbot privado sin dependencia de la nube.
- Análisis de documentos con imágenes: gracias al pipeline image-text-to-text y a los proyectores mmproj, se pueden procesar capturas, diagramas o páginas escaneadas junto con preguntas en texto.
- Procesamiento de contextos largos en servidor: con un H100 de 80 GB y el archivo Q8_0 se alcanzan 256K de contexto, adecuado para resumir o consultar corpus extensos en una sola pasada.
- Despliegue en estaciones de trabajo Apple Silicon: en un Mac Studio M5 Max o M5 Ultra con memoria unificada de 128 GB o más, el Q8_0 (32,6 GB) se ejecuta vía Metal con contexto de hasta 256K.
- Evaluación e investigación de cuantizaciones: la publicación de la imatrix y de las tablas de KL y top-1 permite reproducir y comparar el impacto de cada nivel de cuantización sobre la fidelidad respecto a BF16.
- Servicio de inferencia ligero con llama-server: integrable en un backend HTTP interno para aplicaciones que requieran un modelo multimodal con licencia Apache 2.0 y sin restricciones de uso comercial.
- Prototipado en hardware de consumo: con el archivo Q2_K (11,9 GB) o IQ3_M (14,4 GB) se puede probar el modelo en GPUs de 16 GB, aceptando la pérdida de fidelidad que reflejan las métricas (top-1 del 71,12% en Q2_K frente al 97,36% en Q8_0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La ficha del autor incluye exclusivamente métricas de fidelidad de la cuantización frente al paso en BF16 del modelo en Transformers, evaluadas sobre chat en inglés y coreano:

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q2_K | 11,916 GB | 0,4023 | 71,12% |
| IQ3_M | 14,424 GB | 0,1230 | 83,13% |
| Q3_K_M | 15,287 GB | 0,1086 | 83,72% |
| IQ4_XS-imat | 16,736 GB | 0,0493 | 88,24% |
| Q5_K_M | 21,846 GB | 0,0116 | 94,02% |
| Q6_K | 25,201 GB | 0,0048 | 95,78% |
| Q8_0 | 32,636 GB | 0,0015 | 97,36% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,9 GB (Q2_K) y 32,6 GB (Q8_0) solo para los pesos; hay que sumar el proyector multimodal (0,810 GB en Q8_0 o 1,199 GB en F16) y la memoria para el contexto KV.
- RTX 4090 / RTX 3090 (24 GB): archivo Q3_K_M (15,3 GB) con 32K de contexto.
- RTX 5090 (32 GB): archivo Q5_K_M (21,8 GB) con 32K de contexto.
- RTX 6000 Ada o 2 x 24 GB (48 GB): archivo Q8_0 (32,6 GB) con 64K de contexto.
- H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB): archivo Q8_0 con 256K de contexto.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB), todos con Q8_0 y 256K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior, con soporte CUDA (GGML_CUDA=ON) y Metal. No se documentan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de tareas que permitan una comparación cuantitativa con modelos alternativos. La siguiente tabla recoge únicamente los datos verificables de esta ficha frente al modelo base del que deriva:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-GGUF | 30,7B | hasta 256K según hardware | GGUF (7 niveles) | Apache 2.0 | Hugging Face, llama.cpp |
| google/gemma-4-31B-it | 30,7B | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otras alternativas de 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y coreano; el rendimiento en castellano no está documentado y no puede asumirse.
- Alucinación: no se han publicado evaluaciones de veracidad o tasa de alucinación en la información disponible; al ser un modelo conversacional, el riesgo persiste.
- Sesgos: no se documentan análisis de sesgo en la ficha del autor.
- Pérdida de fidelidad por cuantización: en Q2_K el acuerdo top-1 con BF16 cae al 71,12% y la KL media sube a 0,4023, lo que puede degradar tareas sensibles a la precisión; para producción conviene Q5_K_M o superior (top-1 ≥ 94%).
- Contexto efectivo variable: los 256K solo se alcanzan con 80 GB o más de memoria; en GPUs de 24 GB el contexto práctico es de 32K.
- Dependencia de versión: requiere llama.cpp en el commit indicado o posterior; versiones anteriores pueden no cargar correctamente los pesos.
- La información sobre el entrenamiento, los datos y las capacidades de tool calling del modelo base no está incluida en esta ficha; conviene consultar la model card de google/gemma-4-31B-it antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el archivo LICENSE y las atribuciones correspondientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
