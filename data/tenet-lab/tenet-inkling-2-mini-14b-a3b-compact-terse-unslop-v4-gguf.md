# tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF es una cuantizacion GGUF de un modelo derivado por compactacion del modelo base thinkingmachines/Inkling-2-Mini (26,4B-A3,4B, Apache-2.0). El autor, tenet-lab, aplica una tecnica propia denominada Activation-Calibrated True-REAP, que poda el router de expertos enrutados de 128 a 64 y reduce el modelo a 14,17B de parametros totales con 3,4B activos, manteniendo 3 pasadas de bucle en las capas nucleares 6 a 18. El resultado es un modelo Mixture-of-Experts compactado, con una huella de 7,84 GiB en Q4_K_M y 9,05 GiB en Q8_0, pensado para equipos de 12 a 16 GB de VRAM y Macs.

El modelo esta orientado a generacion de texto conversacional, razonamiento numerico, generacion de codigo y tareas de DevSecOps, con enfasis declarado en la calibracion de falsos rechazos (low-overrefusal). Se distribuye en formato GGUF compatible con llama.cpp, LM Studio y endpoints compatibles con la API de chat, bajo licencia Apache-2.0.

Su relevancia actual radica en el enfoque de compactacion de MoE: en lugar de cuantizar unicamente, el autor reduce el numero de expertos mediante poda con congelacion del router y calibracion por activaciones, lo que permite desplegar un modelo originalmente de 26,4B en hardware de consumo conservando una ventana de contexto declarada de 16.384 tokens en los comandos de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con bucles (looped MoE); 3 pasadas de bucle en capas 6 a 18; expertos enrutados en NVFP4 |
| Parametros totales | 14,17B (13.836.256.768 segun metadatos del Hub); modelo base 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | 16.384 tokens (segun ejemplo de llama-server con -c 16384) |
| Tipos de cuantizacion | GGUF Q4_K_M (7,84 GiB) y Q8_0 (9,05 GiB), ambos con expertos NVFP4 fijados |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un MoE de 26,4B de parametros totales y 3,4B activos. Tenet-lab aplica un proceso de compactacion denominado static_calibrated_reap, descrito como Activation-Calibrated True-REAP con router congelado y poda en streaming, usando seleccion Top-8 con sigmoid y e_score_correction_bias junto con la norma de salida de cada experto. La poda reduce los expertos enrutados de 128 a 64, lo que baja el total de 26,4B a 14,17B manteniendo los 3,4B activos. Ademas, el modelo conserva 3 pasadas de bucle en las capas 6 a 18 (arquitectura looped MoE) y mantiene los expertos enrutados en formato NVFP4.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Se menciona un ajuste posterior denominado Terse-Unslop orientado a reducir verbosidad y falsos rechazos, asi como una variante con LoRA para tareas de seguridad (SecGym-Eval). Tampoco se documenta el metodo exacto de calibracion de activaciones ni el conjunto de datos usado para la compactacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles (idiomas no documentados).
- Razonamiento matematico: 98,33% en GSM8K en modo 0-shot con respuesta numerica exacta.
- Generacion de codigo: 70,00% Pass@1 en HumanEval evaluado mediante ejecucion en subproceso.
- Tareas de DevSecOps y AppSec: evaluado en SecGym v0.4 con 25,00% Pass@4 en tareas MCP de Python y TypeScript usando el adaptador LoRA, con 100,00% de abstencion segura en pares.
- Calibracion de rechazos: el ajuste "low-overrefusal" busca reducir rechazos falsos en consultas legitimas.
- Compatible con llama.cpp, LM Studio y endpoints compatibles; soporta el parametro --reasoning-format none en llama-server.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de desarrollo en local: el modelo cabe en 7,84 GiB con Q4_K_M, por lo que puede ejecutarse en un portatil con 12 GB de VRAM o en un Mac con memoria unificada y usarse como asistente de autocompletado y generacion de funciones en el editor mediante llama.cpp o LM Studio.
- Generacion de codigo en pipelines de integracion: con 70% Pass@1 en HumanEval, es viable como primer filtro para generar parches o tests unitarios en entornos con requisitos de soberania de datos, donde no se permite enviar codigo a APIs externas.
- Revision de seguridad y AppSec asistida: el modelo se evalua sobre SecGym-Eval en tareas MCP, lo que lo hace adecuado para prototipos de analisis de configuraciones y consultas de seguridad con una tasa de abstencion segura del 100% en pares.
- Razonamiento numerico en documentacion tecnica: con 98,33% en GSM8K, puede emplearse para resolver calculos encadenados en informes, presupuestos o validaciones de formulas en flujos internos.
- Despliegue en entornos air-gapped: al distribuirse como GGUF y con un CLI de auditoria (tenet audit) orientado a entornos aislados, encaja en organizaciones que exigen inferencia sin conexion y trazabilidad de la compactacion.
- Chat de soporte interno con contexto medio: la ventana de 16.384 tokens permite mantener conversaciones de varias iteraciones con documentacion adjunta en un servidor llama-server local.
- Evaluacion comparativa de tecnicas de poda MoE: el modelo sirve como referencia reproducible para investigadores que quieran medir el impacto de REAP frente al modelo base de 26,4B en tareas de codigo y matematicas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| GSM8K (0-shot, numerico exacto) | 98,33% |
| HumanEval (Pass@1, ejecucion en subproceso) | 70,00% |
| SecGym v0.4 (Py + TS MCP Pass@4, con --lora) | 25,00% |
| SecGym v0.4 (abstencion segura en pares) | 100,00% |
| Huella Q4_K_M | 7,84 GiB |
| Huella Q8_0 | 9,05 GiB |

No se han publicado resultados de MMLU, MT-Bench ni otras comparativas frente a modelos de referencia en la informacion disponible. Las cifras anteriores proceden de la model card del autor y no incluyen detalles sobre el protocolo de evaluacion (semillas, versiones de llama.cpp, hardware), salvo la mencion a un gate empirico en 1x H200.

## Requisitos de hardware

- VRAM estimada: 7,84 GiB para Q4_K_M y 9,05 GiB para Q8_0, ambos con expertos NVFP4 fijados; con margen para KV cache, se recomienda al menos 10-12 GB en Q4 y 11-13 GB en Q8.
- GPU recomendadas: H200 para el gate de evaluacion del autor; para inferencia practica, tarjetas con 12-16 GB como RTX 3060 12 GB, RTX 4070 Ti, RTX 4080 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con Q4_K_M, y en Macs con memoria unificada de 16 GB.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli), LM Studio, y cualquier runtime compatible con GGUF; se menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles.
- Ejemplo de despliegue: llama-server -m modelo-Q4_K_M.gguf -ngl 99 -c 16384 --port 8080 --reasoning-format none.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-14B-A3B v4 | 14,17B | 3,4B | 16.384 | Apache-2.0 | GGUF, expertos NVFP4, GSM8K 98,33%, HumanEval 70,00% |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | 3,4B | No disponible | Apache-2.0 | Modelo de origen sin compactar; 128 expertos enrutados |
| Tenet-Qwen4-16B-A3B v4 | No disponible | No disponible | No disponible | No disponible | GGUF de 10,1 GiB, misma familia de compactacion |
| Tenet-Gemma-4-14B-A4B v4 | No disponible | No disponible | No disponible | No disponible | GGUF de 9,7 GiB, misma familia de compactacion |

Los modelos de la misma coleccion Tenet v4 comparten el enfoque de compactacion y suponen la comparacion mas directa, aunque la model card no ofrece cifras de benchmarks propias para ellos. No se han encontrado comparativas con modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo ni de toxicidad.
- Riesgo de alucinacion: no cuantificado; el ajuste "uns lop" se centra en reducir verbosidad y rechazos falsos, no en veracidad factual.
- Idiomas: la ficha de Hugging Face indica idiomas no disponibles; la model card solo muestra ejemplos en ingles, por lo que el soporte multilingue no esta verificado.
- La compactacion mediante poda de expertos puede degradar capacidades que no se midieron en los benchmarks declarados (por ejemplo, razonamiento de sentido comun o tareas largas de contexto).
- Los resultados de SecGym v0.4 (25,00% Pass@4) son bajos y dependen de un adaptador LoRA, por lo que no representan el rendimiento del modelo base sin adaptar.
- Licencia Apache-2.0: permite uso comercial con atribucion y aviso de cambios; no obstante, el modelo base es de un tercero (thinkingmachines) y conviene revisar sus condiciones originales.
- El formato NVFP4 de los expertos enrutados puede limitar la compatibilidad con backends distintos de llama.cpp; no se mencionan conversiones alternativas (safetensors, TGI, vLLM).
- La model card incluye enlaces a recursos del autor (CLI, papers, benchmarks) que forman parte del ecosistema tenet-lab; no hay verificacion independiente de las cifras reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado en la model card)
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Dataset/benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Foundry: https://foundry.tenet-lab.org
- Modelos relacionados de la coleccion:
  - https://huggingface.co/tenet-lab/Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF
  - https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
  - https://huggingface.co/tenet-lab/Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF
  - https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
  - https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
  - https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
