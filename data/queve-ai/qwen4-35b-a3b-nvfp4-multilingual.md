# queve-ai/Qwen4-35B-A3B-NVFP4-multilingual

## Resumen

Qwen4-35B-A3B-NVFP4-multilingual es una variante fusionada del modelo MoE Qwen4-35B-A3B de Qwen, cuantizado en NVFP4 por RadixArk, a la que se ha integrado en los pesos un LoRA de correccion multililingue de LPFchan. El objetivo es reducir la mezcla de idiomas (insercion de palabras en chino o ingles dentro de respuestas en espanol o ingles) en motores de inferencia que no cargan LoRA sobre arquitecturas MoE.

El modelo mantiene la arquitectura MoE original, con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del nombre. La modificacion se limita a la capa de salida (`lm_head`), que no esta cuantizada (BF16), por lo que la cuantizacion NVFP4 del resto de pesos no se ha alterado. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

Es relevante ahora porque permite desplegar en vLLM un modelo Qwen4 con soporte multimodal y correccion de idioma en un unico artefacto de pesos, con decodificacion especulativa MTP conservada y opciones documentadas tanto para GB10/DGX Spark como para dos Tesla V100S de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia Qwen4, tipo `qwen4_moe`), multimodal imagen-texto |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura del modelo) |
| Longitud de contexto | Hasta 131.072 tokens documentados en GB10; hasta 262.144 en V100S con tp=2 |
| Tipos de cuantizacion | NVFP4 (8-bit, modelopt) en pesos principales; `lm_head` en BF16 |
| Idiomas soportados | es, en (medidos); otros segun el autor del LoRA |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 ficheros, uno modificado: `model-00010-of-00011.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un modelo MoE de la familia Qwen4 con capacidad de entrada imagen-texto (pipeline `image-text-to-text`). Sobre el modelo base `RadixArk/Qwen4-35B-A3B-NVFP4` (revision `b5e5f103d0413640b83981af5b9cb932fd0e6d53`) se ha fusionado el LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (v3.2, revision `b34eb577a3a488f593a992c8f7a2f82cbf940a67`) con la formula `W + scale · (alpha / r) · B · A` y scale 1.0.

El LoRA actua unicamente sobre `lm_head`, que permanece en BF16 en la cuantizacion NVFP4, de modo que no fue necesario recuantizar ningun peso. No se usaron datos propios en la fusion. Se conserva la parte de decodificacion especulativa MTP y, segun el autor, su tasa de aceptacion no cambia. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen4-35B-A3B ni sobre si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en espanol e ingles con mezcla de idiomas reducida respecto al modelo base.
- Razonamiento con modo thinking (las etiquetas think se gestionan mediante `reasoning-parser qwen4` en vLLM).
- Entrada multimodal imagen-texto (pipeline declarado `image-text-to-text`).
- Soporte de tool calling y function calling (`--enable-auto-tool-choice`, `--tool-call-parser qwen4` o `qwen3_coder`).
- Tareas de agente multi-paso: el autor reporta 212 de 216 tareas de agente resueltas, frente a 208 sin el LoRA, en V100S.
- Decodificacion especulativa MTP integrada (`method: mtp`, 3 o 4 tokens especulativos segun configuracion).
- Capacidad multilingue limitada en la practica a es/en medidos; otros idiomas no verificados.

## Casos de uso

- Atencion al cliente en espanol: el modelo reduce la mezcla de idiomas del 29,9 % al 6,7 % sin razonamiento, lo que mejora la consistencia linguistica en conversaciones multi-turno con ventanas de hasta 131.072 tokens.
- Asistentes en ingles con tool calling: soporta function calling nativo en vLLM y decodificacion especulativa MTP, adecuado para agentes que invocan APIs en produccion.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre texto en capturas o PDFs escaneados combinando vision y generacion.
- Pipelines de agentes multi-paso: los 212/216 resultados en tareas de agente indican viabilidad para orquestacion de herramientas con razonamiento intermedio.
- Despliegue en hardware de gama professional: cabe en GB10 (DGX Spark) con 30 GiB reservados a KV cache y en dos Tesla V100S de 32 GB con tensor parallelism 2.
- Evaluacion comparativa de cuantizacion: util para medir impacto de NVFP4 y de la fusion de LoRA sobre calidad y latencia frente al modelo base sin LoRA.
- Generacion en entornos con presupuesto de memoria ajustado: la cuantizacion NVFP4 reduce el peso respecto a BF16 y el repo ocupa 46,9 GB en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas propias de mezcla de idiomas:

| Escenario | Sin LoRA | Con LoRA (estos pesos) |
|---|---|---|
| Espanol sin razonamiento (V100S, 705/1.410 respuestas) | 29,9 % | 6,7 % |
| Espanol con razonamiento (V100S, 705/705) | 29,4 % | 7,7 % |
| Ingles sin razonamiento (V100S, 1.410/1.410) | 3,6 % | 2,8 % |
| Ingles con razonamiento (V100S, 1.410/1.410) | 6,2 % | 11,5 % |
| Espanol sin razonamiento (GB10, 80/240) | 68,8 % | 12,9 % |

Ademas, tareas de agente en V100S: 212/216 resueltas con LoRA frente a 208/216 sin el. Con scale 1.5 en la fusion no se hallaron diferencias claras en espanol (5,2 % vs 6,7 %, p = 0,13) y el dano en ingles con razonamiento casi se duplica (21,5 % vs 11,5 %).

## Requisitos de hardware

- Repositorio de 46,9 GB en disco (11 safetensors, NVFP4).
- GB10 / DGX Spark: configuracion documentada con vLLM, `--max-model-len 131072`, `--kv-cache-memory-bytes 32212254720` (30 GiB de cache), `--kv-cache-dtype fp8`. Con 12 GiB de cache hay margen para otros servicios, aunque con 8 chats activos y 4 agentes la cache se saturo en algunos momentos (1 de cada 100 respuestas tardo mas de 30 s en arrancar).
- Dos Tesla V100S de 32 GB: configuracion con 1Cat-vLLM (`queveai/vllm-volta:1.6.1`), `--dtype half`, `-tp 2`, `--max-model-len 262144`, `--gpu-memory-utilization 0.90`, `--max-num-seqs 16`.
- Memoria del host: vLLM mantiene la tabla de n-gramas del modelo (unos 20 GB) en RAM; con el modelo cargado se midieron 33,5 GB de memoria compartida en uso. En 1Cat-vLLM son unos 19 GiB entre sus dos procesos.
- Motor recomendado: vLLM con soporte Qwen4 (la version 0.35.0 no incluye los parsers `qwen4`); para Volta, 1Cat-vLLM 1.6.1.
- No se documenta soporte en GPU consumer (RTX 4090, etc.) ni con llama.cpp u Ollama.
- Latencia y throughput no disponibles como cifras absolutas; solo el dato de que 1 de cada 100 respuestas supero 30 s de arranque en el peor escenario GB10 descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mezcla de idioma (es) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| queve-ai/Qwen4-35B-A3B-NVFP4-multilingual | 35B totales / 3B activos | 131.072–262.144 | 6,7 % sin razonamiento (V100S) | Apache 2.0 | Hugging Face, vLLM |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B / 3B | no disponible | 29,9 % sin razonamiento (V100S) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no medido en esta ficha | Apache 2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre lm_head | no disponible | reduce la mezcla segun su autor | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- En ingles con razonamiento el LoRA empeora la mezcla de idiomas: 11,5 % frente al 6,2 % del modelo sin LoRA. Para este caso el autor recomienda usar el original.
- La mezcla de idiomas se reduce pero no desaparece (6,7 % en espanol sin razonamiento en V100S; 12,9 % en GB10).
- Mantener `presence_penalty` en 0. Con 1,5 la mezcla aumenta (16,0 % en V100S y 26,3 % en GB10 en espanol sin razonamiento).
- Solo se han medido espanol e ingles; el comportamiento en otros idiomas es desconocido.
- Las cifras en espanol provienen de un detector automatico; las de ingles se revisaron manualmente para eliminar falsos positivos.
- La medicion en V100S se hizo con la version 1.6.0 del motor, no con la 1.6.1 del comando documentado.
- Requiere versiones de vLLM con parsers `qwen4`; versiones antiguas (0.35.0) no son compatibles con la configuracion mostrada.
- Alto consumo de memoria del host por la tabla de n-gramas (unos 20 GB en vLLM; 33,5 GB de memoria compartida medida con el modelo cargado).
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permitida para uso comercial, sujeta a los terminos de la licencia del modelo base Qwen.
- El autor advierte que el modelo no es suyo: Qwen aporta el modelo, RadixArk la cuantizacion NVFP4 y LPFchan el LoRA; queve-ai solo fusiono y midio.

## Enlaces

- Hugging Face: https://huggingface.co/queve-ai/Qwen4-35B-A3B-NVFP4-multilingual
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizacion NVFP4 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Tokenizer recomendado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
