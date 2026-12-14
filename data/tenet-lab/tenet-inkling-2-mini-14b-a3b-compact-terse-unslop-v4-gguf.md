# tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF es una compilacion (compactacion) del modelo base thinkingmachines/Inkling-2-Mini, un Mixture of Experts (MoE) de 26.4B parametros totales con 3.4B activos y licencia Apache-2.0. El autor, tenet-lab, aplica una tecnica propia denominada Activation-Calibrated True-REAP que reduce el numero de expertos enrutados de 128 a 64, manteniendo el router congelado, y anade tres pasadas de bucle (loop ticks) en las capas 6 a 18. El resultado es un modelo de 14.17B parametros totales con 3.4B activos, publicado en formato GGUF para llama.cpp.

La ficha se centra en la version cuantizada y compactada, distribuida en cuantizaciones Q4_K_M (7.84 GiB) y Q8_0 (9.05 GiB) con los expertos NVFP4 fijados, lo que permite ejecucion en GPUs de consumo de 12-16 GB y en Macs. El modelo se presenta como "abliterated" y "uncensored", orientado a tareas de DevSecOps y generacion de codigo, con un enfasis declarado en el cumplimiento de esquemas y la abtencion segura en entornos de seguridad.

Es relevante ahora porque combina una arquitectura MoE de activacion dispersa con una reduccion agresiva de expertos y cuantizacion de bajo ancho de bits, lo que reduce el coste de inferencia manteniendo un rendimiento declarado alto en tareas de matematicas y codigo. No obstante, la informacion publica es escasa y todos los datos de rendimiento proceden exclusivamente de la model card del autor, sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con 3 pasadas de bucle en capas 6..18 |
| Parametros totales | 14.17B (tras compactacion; base original 26.4B) |
| Parametros activos | 3.4B |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 16384`, pero no se declara contexto nativo) |
| Tipos de cuantizacion | Q4_K_M (7.84 GiB), Q8_0 (9.05 GiB); expertos NVFP4 fijados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE con 26.4B parametros totales y 3.4B activos, del que no se detalla la composicion del dataset ni el numero de tokens de entrenamiento en la informacion proporcionada. La compactacion aplicada por tenet-lab reduce los expertos enrutados de 128 a 64 mediante un metodo denominado "static_calibrated_reap", que congela el router y selecciona expertos con una combinacion de sigmoid, e_score_correction_bias en Top-8 y la norma de salida del experto. Segun el autor, el proceso no introduce deriva en el subespacio denso ni en el "Lancet".

Sobre el modelo compactado se anaden tres pasadas de bucle (loop ticks) en las capas 6 a 18, una innovacion que reutiliza bloques intermedios para aumentar la profundidad efectiva sin incrementar el numero de parametros. Los expertos resultantes se almacenan en formato NVFP4 (4 bits de coma flotante), lo que reduce el peso de los mismos. No se especifica si hubo RLHF, DPO ni el volumen de datos de ajuste; la model card solo indica que el modelo es "abliterated" y "uncensored", sin detallar el procedimiento.

## Capacidades

- Generacion de texto y razonamiento general en formato conversacional.
- Generacion de codigo, con un resultado declarado de 70.00% en HumanEval (Pass@1 con ejecucion en subproceso).
- Razonamiento matematico, con 98.33% en GSM8K en modo 0-shot con respuesta numerica exacta.
- Soporte de tool calling y function calling, segun los tags y el enfoque DevSecOps.
- Capacidades orientadas a agentes y razonamiento multi-paso (los tags incluyen "devsecops" y el modelo se evalua con MCP en Python y TypeScript).
- Modo de razonamiento configurable: el ejemplo de llama.cpp usa `--reasoning-format none`, lo que sugiere soporte de etiquetas think.
- Capacidades multilingues: no disponibles.
- Capacidad de abtencion segura ("Paired-SAFE abstention") en tareas de seguridad, segun la model card.
- Vision y audio: no disponibles.

## Casos de uso

- Generacion de codigo en produccion: el modelo declara 70.00% en HumanEval y soporte de tool calling, por lo que puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches, con la ventaja de un footprint de 7.84 GiB en Q4_K_M que cabe en portatiles de 12-16 GB.
- Analisis de seguridad de repositorios (DevSecOps): la model card reporta 25.00% en SecGym v0.4 (Py + TS MCP Pass@4 con `--lora`) y 100% de abtencion segura emparejada, lo que lo hace adecuado para triaje de hallazgos y generacion de parches en entornos air-gapped.
- Asistente de matematicas y razonamiento cuantitativo: con 98.33% en GSM8K, puede emplearse en herramientas de resolucion de problemas paso a paso, verificacion de calculos o generacion de ejercicios con solucion.
- Despliegue en edge y portatiles: al caber en 12-16 GB de VRAM en Q4_K_M y en Macs, sirve para asistentes locales de codigo sin conexion, con privacidad de datos y sin coste de API.
- Automatizacion de agentes con tool calling: el soporte de function calling y el enfoque multi-paso permiten construir agentes que consulten APIs, ejecuten comandos y encadenen acciones en flujos de operaciones.
- Prototipado rapido con llama.cpp: el ejemplo de `llama-server` con `-ngl 99` y `--reasoning-format none` facilita levantar un endpoint compatible con OpenAI en local para pruebas de integracion.
- Investigacion sobre compactacion de MoE: al ser una compilacion reproducible con recetas publicas en Foundry, sirve como caso de estudio para evaluar el impacto de reducir expertos de 128 a 64 en calidad y latencia.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado | Condiciones |
|---|---|---|
| GSM8K | 98.33% | 0-shot, respuesta numerica exacta |
| HumanEval | 70.00% | Pass@1, ejecucion en subproceso |
| SecGym v0.4 | 25.00% | Py + TS MCP Pass@4, con `--lora` |
| SecGym v0.4 (abtencion) | 100.00% | Paired-SAFE abstention |

No se han publicado resultados de MMLU, MT-Bench ni otras evaluaciones en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7.84 GiB para Q4_K_M y 9.05 GiB para Q8_0, con expertos NVFP4 fijados.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que cabe en portatiles de 12-16 GB y en Macs. Por tamano, es compatible con RTX 4070/4080/4090, A100 y H100, aunque no se detalla rendimiento por GPU.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM en Q4_K_M; en Q8_0 requiere al menos 10 GB libres.
- Opciones de despliegue: llama.cpp (llama-server, con `-ngl 99`), y por extension cualquier frontend compatible con GGUF como Ollama o LM Studio; no se confirma soporte de vLLM o TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni de latencia por peticion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks verificables de modelos comparables en la informacion proporcionada. La model card menciona otras compilaciones del mismo autor (Tenet-Qwen4-16B-A3B, Tenet-Qwen3.6-16B-A3B, Tenet-Gemma-4-14B-A4B, Tenet-Gemma-4-E4B y Tenet-Qwen3.5-4B), pero no ofrece una comparativa de rendimiento entre ellas.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-14B-A3B (este) | 14.17B | 3.4B | no disponible | Apache-2.0 | GGUF |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B | 3.4B | no disponible | Apache-2.0 | no disponible |
| Tenet-Qwen4-16B-A3B | no disponible | no disponible | no disponible | no disponible | GGUF |
| Tenet-Gemma-4-14B-A4B | no disponible | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- Todos los datos de rendimiento proceden de la model card del autor y no cuentan con verificacion independiente; deben tomarse con cautela.
- El modelo es "abliterated" y "uncensored": se ha eliminado o reducido el rechazo ante contenido sensible, lo que aumenta el riesgo de generar contenido inapropiado o inseguro en produccion.
- Riesgo de alucinacion no cuantificado; no se publican evaluaciones de factualidad ni de calibracion.
- La compactacion de 128 a 64 expertos puede degradar capacidades no medidas en los benchmarks declarados (GSM8K, HumanEval, SecGym); no se ofrece comparacion con el modelo base.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto nativa no declarada; el ejemplo usa 16384 tokens, pero no se confirma si es el maximo.
- La licencia Apache-2.0 permite uso comercial, pero las modificaciones (compactacion, abliteration) no estan cubiertas por garantias del autor original.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El nombre del modelo incluye "Unslop", un termino no estandar que sugiere un ajuste para reducir respuestas genericas, sin documentacion tecnica disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GitHub de tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web oficial: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v4: https://huggingface.co/collections/tenet-lab/tenet-v4-compact-moe-edge-cka-gguf-and-air-gapped-appsec-6b19215fdd229aa9a132f55c
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
