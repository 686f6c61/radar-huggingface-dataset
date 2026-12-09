# rSalone/Qwen4-35B-A3B-Deqwenish-JA-uncensored-Basalt

## Resumen

Qwen4-35B-A3B Deqwenish-JA (Basalt NVFP4) es un empaquetado cuantizado en formato NVFP4 calibrado del modelo Qwen4-35B-A3B Deqwenish-JA, un ajuste fino de Qwen4-35B-A3B orientado a reducir la mezcla de chino, coreano e ingles en respuestas en japones. Lo publica el usuario rSalone y se distribuye bajo licencia Apache-2.0. El modelo base es un transformer de tipo MoE con 35B parametros totales y 3B activos por token, segun la nomenclatura A3B.

El paquete no es un GGUF ni un conjunto de pesos safetensors al uso: es un archivo `.basalt` disenado para el motor de inferencia Basalt v0.7.1, que incorpora expertos cuantizados a NVFP4 con GPTQ, capas densas en int8, cabeza de salida en int8, atencion en fp8, tabla n-gram IQ4_NL, soporte de vision, MTP y un drafter de decodificacion especulativa DFlash 2 de RadixArk. El objetivo practico es ejecutar un modelo de 35B en una GPU de consumo como la RTX 5090 de 32 GB con contexto de hasta 262.144 tokens.

La relevancia de esta ficha radica en su caracter de ejemplo de empaquetado cuantizado calibrado para un motor no estandar, con evaluacion publicada de mezcla linguistica, tool calling, codigo, vision y throughput. Es un artefacto muy especializado, con cero descargas y cero likes en el momento de la consulta, y depende de un ecosistema (Basalt) poco extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nomenclatura A3B del modelo base); sin confirmar detalles internos en la informacion disponible |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 262.144 tokens (configuracion de ejemplo en `basalt serve`) |
| Tipos de cuantizacion | NVFP4 calibrado (expertos GPTQ), `dense_i8`, `head_i8`, `hc_fp8`, tabla n-gram IQ4_NL; versiones GGUF BF16/Q8/Q4/Q3/NVFP4/mmproj en repo separado |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack para motor Basalt); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, aunque la informacion proporcionada no detalla el numero de expertos, la composicion del dataset original ni si hubo RLHF o DPO en el modelo base. Sobre esa base se aplico primero una eliminacion de rechazos (L4-35) y despues un ajuste LoRA con r=16, alpha=32 y 220 pasos, orientado a reducir la contaminacion de chino, coreano e ingles en respuestas japonesas. No se realizo destilacion de otro modelo: las respuestas del conjunto de entrenamiento fueron escritas por el propio Qwen4-35B-A3B, y solo los fragmentos con idioma extranjero fueron reescritos por modelos mayores.

El empaquetado que nos ocupa aplica el pipeline oficial Basalt v0.7.1 de cinco etapas con calibracion NVFP4, partiendo del checkpoint BF16 fusionado. La calibracion GPTQ uso 3.000 conversaciones (2,85M tokens) procedentes de `smoltalk`, `aya_dataset` (subset no ingles), `self-oss-instruct-sc2` y 400 conversaciones en japones. El pack incluye ademas un drafter de decodificacion especulativa DFlash 2, soporte de vision y MTP. La innovacion tecnica principal es la combinacion de cuantizacion NVFP4 calibrada con decodificacion especulativa y atencion en fp8 dentro de un mismo contenedor, lo que permite servir un MoE de 35B en 32 GB de VRAM.

## Capacidades

- Generacion de texto en japones con reduccion de mezcla de idiomas extranjeros (30,7% de texto extranjero mezclado frente al 76,3% del pack Basalt oficial del modelo base, sobre 388 prompts japoneses).
- Razonamiento y generacion de codigo: supera 10/10 pruebas de codigo en la evaluacion del autor.
- Tool calling / function calling: 12/12 en primera vuelta y 6/6 en tareas multi-turno con herramientas.
- Capacidades de agente y razonamiento multi-paso, segun los resultados de tareas multi-turno con herramientas.
- Vision: comprobacion de vision superada (Pass) en la evaluacion del autor.
- Modo thinking: el dataset de entrenamiento es `llm-jp-4.1-thinking-sft-data`, por lo que se espera soporte de razonamiento extendido, aunque no se detalla en la informacion disponible.
- Modelo sin censura (uncensored): responde a peticiones que el modelo original rechaza, incluidas peticiones para adultos.
- Multilingue limitado: la unica lengua declarada es japones; el ajuste busca precisamente evitar fugas a otros idiomas.

## Casos de uso

- Atencion al cliente en japones: el ajuste Deqwenish reduce la aparicion de chino, coreano e ingles en respuestas, lo que mejora la coherencia linguistica en conversaciones multi-turno con contexto de hasta 262.144 tokens.
- Agentes con herramientas en produccion japonesa: los resultados de 12/12 en tool calling de primera vuelta y 6/6 en multi-turno lo hacen apto para pipelines de agentes que consultan APIs o bases de datos.
- Generacion de codigo en entornos con requisitos de idioma japones: 10/10 en pruebas de codigo y soporte de tool calling permiten integrarlo en asistentes de desarrollo o revision de parches.
- Procesamiento de documentos largos con vision: el soporte de vision y el contexto de 262.144 tokens permiten analizar informes o capturas junto con texto extenso en una sola pasada.
- Despliegue en estacion de trabajo con RTX 5090: el pack NVFP4 ocupa 34,4 GB y alcanza 435 tok/s en un unico request y 935 tok/s con cuatro concurrentes, lo que permite servir un modelo de 35B en hardware de consumo.
- Investigacion sobre cuantizacion y motores de inferencia: sirve como referencia para evaluar el pipeline Basalt v0.7.1 frente a GGUF/llama.cpp (KL de 0,0378 frente a 0,0258 de la referencia llama.cpp, y 0,1385 del pack oficial del modelo base).
- Generacion de contenido creativo sin restricciones de rechazo: el caracter uncensored permite escenarios de escritura que el modelo original declina, con la responsabilidad de uso en el operador.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en RTX 5090 de 32 GB con Basalt v0.7.1:

| Metrica | Este pack (Basalt NVFP4) | Deqwenish-JA Q4_K_XL (Strata) | Basalt NVFP4 oficial (base) |
|---|---:|---:|---:|
| Texto extranjero mezclado (388 prompts japoneses) | 30,7% | 30,9% | 76,3% |
| Tool call primera vuelta (12 tareas) | 12/12 | 11/12 | 11/12 |
| Tareas multi-turno con herramientas (6 tareas) | 6/6 | 6/6 | 6/6 |
| Pruebas de codigo (10 tareas) | 10/10 | 9/10 | 10/10 |
| Comprobacion de vision | Pass | Pass | Pass |
| Throughput (1 req / 4 concurrentes, temp 0) | 435 / 935 tok/s | 286 / 283 tok/s | 406 / 923 tok/s |
| KL frente a Deqwenish-JA BF16 (40 chunks) | 0,0378 (Top-1 90,0%) | 0,0258 (ref. llama.cpp) | 0,1385 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 34,4 GB en disco; con `--kv int8` y `--ple-io ram` el autor lo ejecuta en una RTX 5090 de 32 GB, lo que implica offload parcial de parametros a RAM del sistema.
- GPU recomendadas: RTX 5090 (32 GB) es la referencia validada por el autor; GPUs profesionales con 40-80 GB (A100, H100, L40S) permitirian el pack completo en VRAM sin offload.
- GPU de consumo: cabe en RTX 5090; en GPUs de 24 GB (RTX 4090, 3090) requeriria offload adicional y no hay datos publicados de rendimiento en ese escenario.
- Opciones de despliegue: motor Basalt v0.7.1 (`basalt serve`); para llama.cpp u otros motores hay que usar el repositorio GGUF separado.
- Latencia y throughput: 435 tok/s con un request y 935 tok/s con cuatro concurrentes en RTX 5090, segun el autor.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=20`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Deqwenish-JA Basalt NVFP4) | 35B totales / 3B activos | 262.144 tokens | `.basalt` | Apache-2.0 | Hugging Face, 0 descargas |
| Deqwenish-JA Q4_K_XL (Strata) | 35B totales / 3B activos | no disponible | GGUF/Q4_K_XL | Apache-2.0 | Repositorio GGUF del autor |
| Basalt NVFP4 oficial (modelo base) | 35B totales / 3B activos | no disponible | `.basalt` | Apache-2.0 | `jesdga/Qwen4-35B-A3B-Basalt` |
| Qwen4-35B-A3B original | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | `Qwen/Qwen4-35B-A3B` |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye modelos de otros fabricantes con los que contrastar. En rendimiento, este pack supera al oficial en mezcla linguistica (30,7% frente a 76,3%) y en tool calling de primera vuelta (12/12 frente a 11/12), con throughput ligeramente superior (435 frente a 406 tok/s en un request).

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el original rechaza, incluidas peticiones para adultos; el autor declara que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion no cuantificado: no hay benchmarks estandar publicados que permitan estimar la fiabilidad factual.
- Idioma: solo se declara japones; el ajuste penaliza la mezcla de otros idiomas, por lo que su uso en castellano, ingles u otras lenguas no esta respaldado.
- Perdida de calidad por cuantizacion: el KL frente al BF16 es de 0,0378, superior al 0,0258 de la referencia llama.cpp, lo que indica una divergencia mayor que la cuantizacion Q4_K_XL.
- Dependencia de ecosistema: el pack solo funciona con el motor Basalt v0.7.1; para llama.cpp u otros motores hay que descargar el repositorio GGUF.
- Requisito de hardware especifico: la configuracion validada es RTX 5090 con 32 GB y offload a RAM; no hay datos de rendimiento en otras GPUs.
- Madurez: cero descargas y cero likes en el momento de la consulta, con creacion y ultima actualizacion el mismo dia (8 de diciembre de 2026); no hay evidencia de uso en produccion.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de los datos de entrenamiento (llm-jp, smoltalk, aya, self-oss-instruct) deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rSalone/Qwen4-35B-A3B-Deqwenish-JA-uncensored-Basalt
- Repositorio GGUF del mismo modelo: https://huggingface.co/rSalone/Qwen4-35B-A3B-Deqwenish-JA-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base sin rechazos L4-35: https://huggingface.co/rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF
- Motor Basalt: https://github.com/Niko1221/Basalt
- Pack Basalt oficial del modelo base: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Dataset de entrenamiento: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
