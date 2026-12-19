# tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF es una version compactada y cuantizada en GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por tenet-lab. El autor aplica una tecnica de poda de expertos MoE (REAP, con calibracion por activaciones y destilacion mediante teacher top-64 forward-KL) que reduce el numero de expertos enrutados de 256 a 80, lo que supone una reduccion del 68,75 % de los expertos enrutados. El resultado es un modelo MoE de aproximadamente 33.660 millones de parametros totales con 3.000 millones activos (A3B), empaquetado para ejecutarse en GPU de consumo con reparto de pesos entre VRAM y RAM del host.

La ficha tecnica se centra en el despliegue en entornos de borde y air-gapped, con especial enfasis en seguridad de aplicaciones (AppSec/DevSecOps), calibracion de falsos rechazos y respuestas concisas. El repositorio ocupa 38,8 GB e incluye shards GGUF, un proyector multimodal (mmproj) y una tabla PLE/Engram en IQ4_NL pensada para memoria del sistema. El modelo declara soporte de vision (pipeline image-text-to-text) heredado del modelo base.

La relevancia actual radica en que permite ejecutar un MoE de 33,6B con solo 3B activos en GPU de 6 a 16 GB mediante cuantizacion IQ3_M/Q4_K_M, con metricas declaradas de 86,67 % en GSM8K y 88,33 % en HumanEval, y bajo licencia Apache-2.0, lo que facilita su integracion en pipelines privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) podado por REAP, con 80 expertos enrutados (de 256 originales) y bloque MTP `blk.40`; reparto GPU backbone + CPU PLE/Engram |
| Parametros totales | 33.662.338.944 (~33,6B) segun metadatos del Hub |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de despliegue usa `-c 16384` |
| Tipos de cuantizacion | CKA-Q4_K_M, CKA-IQ3_M, IQ4_NL (tabla PLE/Engram), Q8_0 (shexp del bloque MTP) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (shards `00001-of-00002.gguf` y `00002-of-00002.gguf`, mas `mmproj` y `engram/Tenet-Qwen4-engram-IQ4_NL.gguf_file`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 256 expertos enrutados. tenet-lab aplica REAP (expert pruning) con calibracion por activaciones y una destilacion de tipo teacher top-64 forward-KL para reducir el numero de expertos a 80, manteniendo el backbone de 40 bloques MoE mas un bloque MTP (`blk.40`, cuantizado en Q8_0 con `shexp`). El empaquetado separa el backbone GPU de la tabla PLE/Engram, que se carga en RAM del host en IQ4_NL mediante la opcion `-ot per_layer_token_embd=CPU` de llama.cpp.

El ajuste fino posterior (Terse-Unslop v4) se orienta a respuestas concisas y a la calibracion de rechazos falsos ("low-overrefusal", "false-refusal-calibration"), con enfasis declarado en AppSec/DevSecOps. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica destacable es la combinacion de poda de expertos MoE con cuantizacion CKA y el reparto GPU/CPU del modulo PLE, que permite ejecutar el modelo en GPU de consumo.

## Capacidades

- Generacion de texto conversacional y razonamiento en un solo turno o multi-turno.
- Generacion de codigo: declara 88,33 % de Pass@1 en HumanEval con CKA-Q4_K_M.
- Razonamiento matematico: declara 86,67 % de precision 0-shot en GSM8K con CKA-Q4_K_M.
- Vision / image-text-to-text: pipeline declarado `image-text-to-text` y proyector `mmproj` incluido en el repo.
- Calibracion de rechazos: orientado a reducir falsos rechazos ("low-overrefusal") en dominios de seguridad.
- Soporte de contexto largo en despliegue: el ejemplo de llama-server emplea `-c 16384`.
- Compatibilidad con llama.cpp, Ollama y LM Studio (tags `gguf`, `llama.cpp`, `ollama`, `lmstudio`).
- Soporte de plantilla de chat via `--jinja` en llama.cpp.
- No se declara explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Revision de seguridad de codigo en pipelines CI/CD: el modelo puede analizar diffs y ficheros de codigo dentro de un flujo DevSecOps, con la ventaja de ejecutarse en GPU de consumo o en entornos air-gapped sin salida a red, y con una tasa de falsos rechazos calibrada para reducir ruido en alertas.
- Asistente de codigo local en estaciones de trabajo: con el shard IQ3_M (5,95 GiB) cabe en GPUs de portatil de 6 GB y permite autocompletado, generacion de tests y explicacion de funciones sin enviar codigo a la nube.
- Analisis de capturas y diagramas tecnicos: el pipeline image-text-to-text con `mmproj` permite describir capturas de pantalla, diagramas de arquitectura o imagenes de errores en un asistente de soporte interno.
- Chatbot de atencion tecnica con contexto medio: el despliegue con `-c 16384` admite conversaciones multi-turno con historial de tickets y documentacion adjunta, adecuado para soporte de producto en entornos con requisitos de privacidad.
- Razonamiento matematico y financiero basico en herramientas internas: el 86,67 % en GSM8K lo hace util para calculos encadenados en asistentes de presupuestos o validacion de formulas, siempre con verificacion humana.
- Generacion de resumenes concisos de informes: el ajuste Terse-Unslop esta orientado a respuestas breves, lo que encaja en resumenes ejecutivos y extraccion de acciones a partir de documentos largos.
- Despliegue en entornos air-gapped: al no requerir conexion externa y soportar llama.cpp con pesos GGUF locales, es apto para redes aisladas de defensa, banca o industria.
- Evaluacion de modelos y experimentacion con poda MoE: util como referencia para investigadores que quieran reproducir la tecnica REAP sobre un MoE de 33,6B con solo 3B activos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| GSM8K | Accuracy (0-shot) | 86,67 % | CKA-Q4_K_M |
| HumanEval | Pass@1 | 88,33 % | CKA-Q4_K_M |
| WikiText-2 | Perplexity | 2,9045 | CKA-Q4_K_M |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,95 GiB con IQ3_M (shard 1 en GPU) y 7,77 GiB con Q4_K_M (shard 1 en GPU). El total CKA-Q4_K_M es de 18,50 GiB, repartidos entre GPU y RAM del host.
- RAM del host: el shard 2 en Q4_K_M ocupa 10,73 GiB y la tabla PLE/Engram en IQ4_NL se carga en RAM mediante `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: el autor reporta 177,8 tok/s en H200 con IQ3_M; no se especifican cifras para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, el shard IQ3_M (5,95 GiB) cabe en GPUs de portatil de 6 GB; el shard Q4_K_M (7,77 GiB) cabe en GPUs de 8 GB o superiores.
- Opciones de despliegue: llama.cpp (>= build #33626), llama-server, Ollama y LM Studio; el repo incluye tags y ejemplos para estos entornos.
- Latencia y throughput: 177,8 tok/s en H200 con IQ3_M segun el autor; no se proporcionan cifras de latencia ni throughput para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF | 33,6B totales / ~3B activos | No disponible (ejemplo con 16384) | GSM8K 86,67 %; HumanEval 88,33 %; WikiText-2 PPL 2,9045 | Apache-2.0 | Hugging Face (tenet-lab) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | No disponible | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (Qwen) |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | No disponible (variante compacta de 16B, 10,1 GiB) | No disponible | No disponible | Apache-2.0 | Hugging Face (tenet-lab) |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | No disponible (16B, 9,7 GiB) | No disponible | No disponible | Apache-2.0 | Hugging Face (tenet-lab) |

La comparativa detallada con alternativas de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks (GSM8K, HumanEval, WikiText-2) estan declarados por el autor y marcados como no verificados; deben tomarse como orientativos.
- La poda de expertos de 256 a 80 puede degradar capacidades en dominios poco representados en la calibracion; no se documenta la composicion del dataset de calibracion.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta garantizado.
- No se documenta la longitud de contexto maxima oficial; el valor 16384 aparece solo en el ejemplo de despliegue.
- El reparto GPU/CPU del modulo PLE exige configuracion especifica (`-ot per_layer_token_embd=CPU`) y llama.cpp reciente (>= #33626); versiones antiguas pueden no funcionar correctamente.
- El ajuste "Terse-Unslop" favorece respuestas concisas, lo que puede reducir el detalle en tareas que requieran explicaciones extensas.
- La calibracion de falsos rechazos orientada a AppSec puede aumentar la probabilidad de responder a solicitudes sensibles; conviene anadir politicas de seguridad externas en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Aunque la licencia es Apache-2.0, el modelo base y los datos de entrenamiento pueden estar sujetos a terminos adicionales no detallados en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Variante Qwen4-16B: https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante Qwen3.6-16B: https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-14B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Variante Gemma-4-E4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Variante Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
