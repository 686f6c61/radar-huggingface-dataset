# ProprietaryLegal/Qwen4-35B-A3B-Megaspeed-Honeypot-NVFP4

## Resumen

Qwen4-35B-A3B Megaspeed Honeypot NVFP4 es una cuantizacion en 4 bits del modelo Qwen4-35B-A3B de Qwen, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura del modelo base. La ficha la publica el usuario ProprietaryLegal (PLI Labs) y su objetivo declarado es ofrecer una version NVFP4 que pueda ejecutarse en cuatro tarjetas NVIDIA Tesla V100 de 16 GB o mas, hardware Volta sin soporte nativo para matmul en 4 bits.

El planteamiento tecnico consiste en recuantizar los 10.240 expertos del modelo base a 4 bits con un procedimiento de ajuste propio, manteniendo el resto del fichero de RadixArk (tabla de grupos de palabras en 8 bits, atencion, expertos compartidos, codificador de imagen y cabeza de drafter en 16 bits). El autor afirma una distancia media KL de 0,0433 frente al original en 16 bits, un 10,4 % inferior a la del release NVFP4 de RadixArk (0,0483), con un mismo tamano de 46,9 GB y velocidades equivalentes.

Es relevante como ejemplo de cuantizacion NVFP4 adaptada a GPUs antiguas (V100) para modelos MoE grandes, y porque el pipeline declarado es image-text-to-text, por lo que el modelo base incorpora vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), cuantizacion NVFP4 / Model Optimizer, formato W4A16_NVFP4 |
| Parametros totales | 35B (35.000 millones, segun nombre del modelo base; alcance del recuento no verificado) |
| Parametros activos | 3B (A3B, segun nombre del modelo base) |
| Longitud de contexto | no disponible (la card menciona lecturas de prompts de hasta 30.000 tokens en pruebas de velocidad, sin especificar el limite oficial) |
| Tipos de cuantizacion | NVFP4 4-bit para expertos (W4), grupos de palabras en 8-bit, activaciones en 16-bit (W4A16); resto de componentes en 16-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos. Esta version mantiene la arquitectura intacta de RadixArk salvo por los expertos: los 10.240 expertos se han recuantizado individualmente a 4 bits partiendo del original en 16 bits de Qwen, mediante un ajuste que selecciona los valores de 4 bits que minimizan el cambio en las distribuciones del siguiente token. El resto del fichero (tabla de grupos de palabras en 8 bits, capas de atencion, expertos compartidos, codificador de imagen y drafter head en 16 bits) procede sin cambios del release de RadixArk, eliminando las escalas para activaciones de 4 bits porque V100 no las aprovecha.

El ajuste se realizo en aritmetica de 32 bits y sin activaciones de 4 bits. El autor no proporciona datos sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO), por lo que esa informacion no esta disponible en la ficha. Metodologicamente se selecciono la receta sobre 72 filas de texto publico independientes y se evaluo sobre 136 filas publicas no usadas durante el ajuste, con intervalos de confianza bootstrap del 95 %.

## Capacidades

- Generacion de texto en chat multi-turno, con ventanas de contexto de al menos 30.000 tokens en pruebas reales.
- Razonamiento y respuestas de razonamiento (el autor reporta evaluacion especifica en filas de tipo "reasoning").
- Generacion y respuesta sobre codigo de programacion.
- Tool calling / function calling, medido como categoria propia en las pruebas de fidelidad (distancia KL de 0,0281 frente a 0,0355 de RadixArk).
- Capacidades de vision (pipeline image-text-to-text; el codificador de imagen se conserva en 16 bits).
- Respuestas de dominio legal y textos tipo enciclopedia (categorias evaluadas por el autor).
- Decodificacion especulativa mediante el drafter de Inco AI (Qwen4-35B-A3B-DFlash2), usado en las mediciones de velocidad.
- Servido por protocolo OpenAI en el build de cuatro V100.

## Casos de uso

- Despliegue de un MoE de 35B en infraestructura V100 existente: el modelo esta disenado para cuatro Tesla V100 de 16 GB o mas, lo que permite aprovechar flotas de GPUs Volta que no pueden ejecutar el original de 113,6 GB ni el formato NVFP4 estandar pensado para Blackwell.
- Atencion al cliente automatizada: la ventana de contexto verificada de 30.000 tokens en lecturas y el soporte de chat multi-turno lo hacen adecuado para conversaciones largas con historial extenso, a 17.314 tokens/s de lectura en cuatro V100.
- Asistentes de codigo en pipelines locales: la velocidad de generacion de codigo de 549 tokens/s en cuatro V100 permite completar o generar codigo en un flujo interactivo o integrado en CI/CD, con tool calling para ejecutar acciones.
- Generacion aumentada de respuestas sobre documentos legales: el modelo base ha sido evaluado por el autor en respuestas legales (distancia KL de 0,0768 frente al original), por lo que puede usarse para consultas sobre normativa y textos juridicos con contexto largo.
- Agentes con function calling: la categoria de tool calling presenta la mayor reduccion de distancia relativa (-21 % respecto a RadixArk), lo que hace de esta cuantizacion una opcion razonable para agentes que encadenan herramientas en varios pasos.
- Investigacion sobre cuantizacion W4A16 en hardware antiguo: el modelo y su build asociado sirven para estudiar como recuantizar expertos MoE sin activaciones de 4 bits y medir el impacto en fidelidad.
- Analisis de imagenes y textos combinados: al conservar el codificador de imagen en 16 bits y el pipeline image-text-to-text, puede emplearse para tareas de vision-lenguaje en el mismo entorno de V100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona, en cambio, mediciones de fidelidad (distancia KL media del siguiente token respecto al original en 16 bits, aritmetica de 32 bits) y de velocidad sobre cuatro V100:

| Metrica | Este modelo | NVFP4 de RadixArk | Original 16-bit Qwen |
|---|---|---|---|
| Peso del repo | 46,9 GB | 46,9 GB | 113,6 GB |
| Distancia KL al original (menor mejor) | 0,0433 | 0,0483 | 0 |
| Mismo token mas probable que el original | 94,2 % | 93,8 % | 100 % |
| Generacion de codigo (4x V100, tokens/s) | 549 | 550 | no cabe |
| Lectura de 30.000 tokens (4x V100, tokens/s) | 17.314 | 17.262 | no cabe |

Desglose de distancia KL por tipo de texto (modelo / RadixArk): chat 0,0894 / 0,1037; legal 0,0768 / 0,0836; opiniones judiciales 0,0463 / 0,0514; enciclopedia 0,0402 / 0,0439; tool calls 0,0281 / 0,0355; codigo 0,0306 / 0,0332; respuestas de codigo 0,0186 / 0,0218; razonamiento 0,0127 / 0,0153. Mejora global del 10,4 % (intervalo bootstrap del 95 %: 8,9 a 12,1 %). El NVFP4 de AdrienBrault se situa en 0,0487 en las mismas 136 filas.

| Velocidad en cuatro V100 (tokens/s) | Este modelo | NVFP4 de RadixArk |
|---|---:|---:|
| Lectura de 1.000 tokens | 9.225 | 9.049 |
| Lectura de 8.000 tokens | 17.309 | 17.271 |
| Lectura de 30.000 tokens | 17.314 | 17.262 |
| Escritura de codigo, un chat | 549 | 550 |
| Escritura de prosa | 401 | 396 |
| Cuatro chats simultaneos | 1.183 | 1.170 |

Condiciones de medida: cuatro V100 de 32 GB unidas por NVLink, cada una limitada a 16.144 MiB y a 200 W, memoria a 1.053 MHz, servidor HTTP con protocolo OpenAI y drafter de Inco AI, temperatura 0 en escritura.

## Requisitos de hardware

- VRAM estimada: el repo pesa 46,9 GB en disco; el build de referencia reparte la ejecucion en cuatro Tesla V100 de 16 GB o mas cada una, con 16.144 MiB usados por tarjeta.
- GPU recomendadas: cuatro Tesla V100 de 16 GB o mas (Volta) con el build V100 Megaspeed Honeypot V-4; el autor no ha probado el modelo en Blackwell y remite a RadixArk para esas tarjetas.
- Cabe en GPU consumer: no disponible; no se documenta soporte en GPUs de consumo.
- Opciones de despliegue: build propio del autor basado en 1CatRT de 1CatAI (clonado desde GitHub, instalacion con scripts/install.sh y servidor en http://127.0.0.1:18049, protocolo OpenAI); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primera palabra mas rapida que la lectura completa del prompt; lectura de 30.000 tokens a 17.314 tokens/s; generacion de 549 tokens/s en codigo, 401 en prosa y 1.183 tokens/s agregados con cuatro chats concurrentes, segun las condiciones de la seccion de benchmarks.
- Requisito de software: el programa que cargue el fichero debe conocer la mezcla de formatos (expertos en 4 bits con activaciones en 16 bits, sin escalas de activacion de 4 bits).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Talla | Distancia KL al Qwen original | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Megaspeed Honeypot NVFP4) | 35B totales / 3B activos | no disponible | apache-2.0 | 46,9 GB | 0,0433 | Hugging Face + build para 4x V100 |
| RadixArk Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | 46,9 GB | 0,0483 | Hugging Face, orientado a Blackwell |
| AdrienBrault Qwen4-35B-A3B-NVFP4A16-4o6 | 35B totales / 3B activos | no disponible | no disponible | 46,9 GB | 0,0487 | Hugging Face |
| Qwen4-35B-A3B original | 35B totales / 3B activos | no disponible | no disponible | 113,6 GB | 0 (referencia) | Hugging Face |

## Limitaciones y advertencias

- No hay resultados de benchmarks estandar publicados; las unicas medidas son de fidelidad frente al original y de velocidad en el hardware del autor.
- Las mediciones de velocidad y fidelidad se han realizado en cuatro V100 con un build concreto y un drafter especifico; no son extrapolables a otros entornos.
- La cuantizacion a 4 bits introduce deriva respecto al original: la coincidencia del token mas probable es del 94,2 %, no del 100 %; en chat la distancia KL es de 0,0894, la mas alta de las categorias medidas.
- El formato es W4A16_NVFP4 y omite las escalas de activaciones de 4 bits: debe cargarse con software que entienda esa mezcla, no es un NVFP4 estandar para Blackwell.
- No se ha probado en Blackwell; en esas tarjetas el autor recomienda el release de RadixArk.
- No se dispone de informacion sobre sesgos, idiomas oficialmente soportados ni riesgo de alucinacion mas alla de lo que aplique al modelo base.
- La licencia apache-2.0 del repo no informa sobre condiciones adicionales del modelo base Qwen, no detalladas en la informacion disponible.
- El alcance de los 35B/3B parametros procede del nombre del modelo base y no esta verificado; el propio hub advierte que el recuento de parametros no esta confirmado.
- Riesgo de alucinacion: no cuantificado por el autor; como cualquier LLM de 35B, requiere verificacion en tareas legales o tecnicas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ProprietaryLegal/Qwen4-35B-A3B-Megaspeed-Honeypot-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- NVFP4A16 de AdrienBrault: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6
- Drafter de Inco AI: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Build V100 Megaspeed Honeypot V-4: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-4-Qwen4-35B-A3B-NVFP4-4x16GB
- Script de reloj de memoria V100: https://github.com/ProprietaryLegal/v100-memory-clock
- Labs del autor: https://proprietarylegal.com/labs.html
- Papers citados en los tags: arxiv:2505.22988, arxiv:2608.28113, arxiv:2606.07618, arxiv:2210.17323
