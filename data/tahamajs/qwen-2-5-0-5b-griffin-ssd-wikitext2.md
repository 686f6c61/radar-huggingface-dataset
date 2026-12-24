# tahamajs/qwen-2.5-0.5b-griffin-ssd-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-griffin-ssd-wikitext2` es un checkpoint experimental derivado de Qwen2.5-0.5B en el que se han sustituido quirúrgicamente 18 de las 24 capas de atencion del decoder original por bloques `GriffinSSDBlock` (ventana local mas atencion lineal SSD) mediante el framework NeuralOps. El autor es tahamajs (Mohammad Taha Majlesi) en colaboracion con Hoosha AI, y el modelo se publica con licencia MIT como parte del proyecto "Qwen Attention Zoo", orientado a evaluar arquitecturas de atencion subcuadratica en modelos pequenos.

El modelo parte de los 510 millones de parametros de Qwen2.5-0.5B y conserva el tokenizador y la interfaz de generacion de texto del modelo base, pero reemplaza parte de la atencion GQA original por un patron hibrido intercalado 3:1 con 6 capas de atencion cuadratica completa como anclas. Tras una destilacion de conocimiento en dos etapas sobre WikiText-2, el modelo alcanza una perplejidad de validacion de 171,65, lo que lo convierte en una pieza de investigacion util para estudiar la viabilidad de atencion lineal en LLMs pequenos, no en un modelo listo para produccion.

Su relevancia radica en que documenta de forma transparente el coste de la sustitucion (perplejidad de partida de 379.143,46) y el proceso de recuperacion mediante destilacion, algo poco frecuente en checkpoints experimentales. Con 58 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de investigacion temprano y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de Qwen2.5 con atencion hibrida 3:1 (`griffin_ssd`: ventana local + atencion lineal SSD) y 6 capas de atencion cuadratica completa como anclas |
| Parametros totales | 510.085.240 (510 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (entrenado con `seq_len=512`; el modelo base Qwen2.5-0.5B soporta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (no se publican artefactos GGUF ni cuantizados; el repo contiene pesos en FP16/BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors` de 972,96 MB + `attention_weights.safetensors` de 114,75 MB) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen2.5-0.5B` (arquitectura Qwen2 con 14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896` y GQA). Sobre ese modelo se aplica una "cirugia" de atencion mediante `QwenAttentionAdapter` y el registro de atenciones de NeuralOps: 18 de las 24 capas se sustituyen por `GriffinSSDBlock`, que combina una ventana de atencion local con atencion lineal de tipo SSD; las 6 capas restantes, en los indices `[3, 7, 11, 15, 19, 23]`, conservan la atencion cuadratica original como anclas. El adaptador expande las 2 cabezas KV a 7x cuando es necesario y respeta el contrato de proyeccion `o_proj` unica. El modulo `GriffinSSDBlock` soporta uso autoregresivo causal, bidireccional y cross-attention, pero no GQA nativo ni RoPE.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre `wikitext-2-raw-v1`, con `seq_len=512`, acumulacion de gradiente de 4 y `topk=64`. La etapa 1 (alineamiento con backbone congelado) dura 77 pasos (54,6 s) y combina MSE de estados ocultos por capa con coseno a peso 0,25, saltando `lm_head`; la etapa 2 (destilacion de representacion multicapa) dura 200 pasos (125,3 s) con peso de coseno de 0,50. En total son 277 pasos y 180,3 s de optimizacion, con un pico de VRAM de 20.004 MB en FP16 autocast con parametros maestros en FP32. La perplejidad causal pasa de 379.143,46 justo despues de la cirugia (etapa 0) a 171,65 tras la destilacion, una delta de -378.971,80 que confirma la recuperacion parcial de la capacidad del modelo original.

## Capacidades

- Generacion de texto autoregresiva en ingles con interfaz de generacion de Qwen2 (`AutoModelForCausalLM`, `model.generate`).
- Modelado de lenguaje causal evaluado en WikiText-2 (perplejidad declarada de 171,65).
- Compatibilidad con la interfaz del modelo base Qwen2.5-0.5B, incluida la carga mediante el tokenizador original.
- El bloque `GriffinSSDBlock` soporta atencion bidireccional y cross-attention a nivel de modulo, aunque el checkpoint esta orientado a generacion causal.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo "thinking".
- No se declara soporte multilingue mas alla del ingles.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve para reproducir y comparar el efecto de sustituir atencion cuadratica por `griffin_ssd` en un modelo de 510 M, midiendo la perplejidad en WikiText-2 frente al modelo base.
- Estudio de destilacion de conocimiento tras cirugia de atencion: permite replicar la metodologia de dos etapas (alineamiento con backbone congelado + destilacion multicapa) y comparar curvas de recuperacion.
- Banco de pruebas de frameworks: util para validar la integracion de NeuralOps (`load_surgeried_model`, `apply_qwen_attention_surgery`) en pipelines propios antes de aplicar patrones hibridos a modelos mayores.
- Docencia y experimentacion academica: modelo de tamano reducido (510 M) que cabe en una GPU de consumo y permite demostrar en clase el impacto de modificar la atencion de un transformer.
- Investigacion sobre eficiencia de memoria: las capas SSD reducen el coste de atencion a secuencias largas; el checkpoint sirve para medir consumo de VRAM y latencia en `seq_len` superiores a 512 frente a Qwen2.5-0.5B original.
- Prototipado de generacion de texto en ingles sobre dominio WikiText-2: adecuado para pruebas de hibridacion en entornos de investigacion, no para despliegues en produccion.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| qwen-2.5-0.5b-griffin-ssd-wikitext2 | Causal Language Modeling | wikitext-2-raw-v1 (validacion) | Perplejidad | 171,65 (no verificado) |
| qwen-2.5-0.5b-griffin-ssd-wikitext2 (etapa 0, pre-KD) | Causal Language Modeling | wikitext-2-raw-v1 | Perplejidad | 379.143,46 |

Los datos proceden del `model-index` y de la model card del autor; el valor de 171,65 figura como `verified: false`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible, ni resultados del modelo base Qwen2.5-0.5B para comparar.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 972,96 MB en `model.safetensors` mas 114,75 MB en `attention_weights.safetensors`, es decir, aproximadamente 1,1 GB en FP16; con overhead de activaciones y KV cache, se estima un consumo en torno a 1,5-2 GB en FP16 para secuencias cortas.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; el entrenamiento de destilacion registro un pico de 20.004 MB, por lo que para reproducirlo se necesitan al menos 24 GB (RTX 3090/4090, A5000, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4070, RTX 4090 y series equivalentes.
- Opciones de despliegue: la via documentada es `neuralops.hub.load_surgeried_model` o `transformers` con `apply_qwen_attention_surgery`; no se publican artefactos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa no documentada. vLLM y TGI no se mencionan en la documentacion del modelo.
- Latencia y throughput estimados: no disponibles; el unico dato de tiempo es el entrenamiento (180,3 s para 277 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tapioca-qwen-2.5-0.5b-griffin-ssd-wikitext2 (este) | 510 M | No disponible (base: 32.768) | PPL 171,65 en WikiText-2 | MIT | Hugging Face, 58 descargas |
| Qwen/Qwen2.5-0.5B (base) | 510 M | 32.768 tokens | No comparado en la informacion disponible | Apache 2.0 | Hub oficial, ampliamente usado |
| Modelos pequenos con atencion lineal/SSM (p. ej. Mamba-370M, Griffin) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de benchmarks comparativos directos entre este checkpoint y el modelo base ni frente a otras arquitecturas subcuadraticas; cualquier comparacion exigiria ejecutar evaluaciones propias.

## Limitaciones y advertencias

- La perplejidad de 171,65 es muy superior a la que cabria esperar de un Qwen2.5-0.5B intacto, lo que indica que la sustitucion de atencion degrada seriamente la calidad del lenguaje; no es un modelo apto para produccion.
- El entrenamiento se limita a WikiText-2 (`wikitext-2-raw-v1`) y a secuencias de 512 tokens, por lo que el comportamiento en otros dominios y en contextos largos no esta validado.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El bloque `GriffinSSDBlock` no soporta GQA nativo ni RoPE; la model card indica `supports_rope: N/A`, lo que puede afectar a la extrapolacion de contexto.
- Riesgo elevado de alucinacion y de degeneracion gramatical dada la perplejidad registrada.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base Qwen2.5-0.5B tiene su propia licencia Apache 2.0, cuyos terminos conviene revisar.
- La metrica declarada no esta verificada (`verified: false`), y no hay evaluaciones independientes ni benchmarks estandar.
- El campo `base_model` del Hub apunta a `Qwen/Qwen2.5-0.5B`, pero el README de citacion referencia un repositorio `Hooshaai/qwen-2.5-0.5b-griffin-ssd-wikitext2`; conviene confirmar la procedencia de los artefactos publicados.
- La carga requiere pasos adicionales (cirugia de atencion o `neuralops.hub`) y no funciona como un `AutoModelForCausalLM` estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-griffin-ssd-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Referencia del checkpoint citado en el README: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-griffin-ssd-wikitext2
