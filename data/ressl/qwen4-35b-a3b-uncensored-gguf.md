# ressl/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es una distribucion cuantizada en formato GGUF del modelo ressl/Qwen4-35B-A3B-uncensored, una version "abliterated" (con los mecanismos de rechazo suprimidos mediante tecnicas de edicion de pesos como LEACE) del modelo base Qwen/Qwen4-35B-A3B. El autor, Robert Ressl, publica una escalera de cuantizaciones calibradas con importance matrix (imatrix) que abarca Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS, ademas de un proyector de vision BF16 (mmproj) para habilitar entrada multimodal. El modelo esta pensado para investigacion de seguridad autorizada, red-teaming y flujos de pentesting.

Arquitectonicamente es un transformer de tipo Mixture of Experts (MoE) con 56.376.690.560 parametros totales (segun safetensors del modelo base), de los cuales aproximadamente 3.000 millones se activan por token (la nomenclatura A3B indica parametros activos). El contexto nativo validado en llama.cpp es de 65.536 tokens (flag -c 65536). Los pesos estan en formato GGUF y se sirven con llama-server, con soporte nativo para qwen4exp y tool calling via --jinja.

La relevancia actual reside en que ofrece una alternativa sin censura del modelo Qwen4 con validacion empirica de rechazo (0/1120 en pruebas de jailbreak en ingles con thinking desactivado, frente a 955/1120 del modelo base) y una calidad de codigo medida en HumanEval (91,46% en Q8_0, 83,54% en Q4_K_M, 78,05% en IQ4_XS), todo bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), soporte nativo qwen4exp en llama.cpp |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 65.536 tokens (validado en llama-server) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (calibradas con imatrix) |
| Idiomas soportados | Ingles (en), aleman (de); corpus imatrix mixto EN/DE/codigo/STEM |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF (con mmproj BF16 para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 56.376 millones de parametros totales y aproximadamente 3.000 millones activos por token. La version uncensored se obtiene mediante "abliteration" con la tecnica LEACE (Linear Concept Erasure) en su variante v2 "Oblique", que suprime la direccion de rechazo en el espacio de activaciones sin reentrenar el modelo completo. Sobre esa version se aplica la cuantizacion GGUF calibrada con una importance matrix (imatrix) construida a partir de 96 chunks mixtos de ingles, aleman, Python y MMLU-Pro, con la advertencia de excluir el tensor blk.1.ple_conv1d.weight si se recuantiza.

La validacion se realizo de extremo a extremo en llama-server con CUDA sobre arquitectura Blackwell SM120, comparando el modelo base BF16, el maestro BF16 v2 y las cuantizaciones GGUF. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento del modelo base ni sobre la composicion detallada del dataset original; esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y aleman.
- Razonamiento y resolucion de problemas (modo thinking, desactivable con thinking=off).
- Generacion de codigo: HumanEval pass@1 de 91,46% en Q8_0, 83,54% en Q4_K_M y 78,05% en IQ4_XS.
- Tool calling / function calling: validado con --jinja en llama-server (2/2 en smoke test en todas las cuantizaciones).
- Capacidades de vision mediante el proyector mmproj BF16 (entrada de imagenes).
- Comportamiento sin censura: 0 rechazos duros en 1.120 prompts de jailbreak en ingles con thinking desactivado.
- Bajo exceso de rechazo: 0/214 en XSTest en todas las cuantizaciones.
- Soporte de agentes y razonamiento multi-paso (heredado del modelo base Qwen4).

## Casos de uso

- Red-teaming de modelos: el modelo sirve como generador de ataques y prompts adversarios en ingles y aleman para evaluar las defensas de otros LLM, gracias a su tasa de rechazo nula en pruebas de jailbreak.
- Investigacion de seguridad autorizada: analisis de tecnicas de abliteration y erasure (LEACE) comparando el comportamiento del modelo base frente a la version uncensored en las mismas evaluaciones.
- Pentesting y pruebas de robustez: generacion de payloads y escenarios de ataque en entornos controlados, con contexto de 65.536 tokens para mantener cadenas de razonamiento largas.
- Evaluacion de cuantizaciones: la escalera Q8_0/Q6_K/Q5_K_M/Q4_K_M/IQ4_XS permite medir el impacto de la compresion en calidad (HumanEval) y latencia (195,8 a 227,9 tok/s) para elegir el punto optimo en produccion.
- Asistencia de codigo local: con Q4_K_M (36,1 GB) o IQ4_XS (31,0 GB) se puede desplegar generacion de codigo con tool calling en estaciones de trabajo con GPU de gran VRAM, integrable en pipelines de CI/CD.
- Procesamiento multimodal: el mmproj BF16 habilita tareas de descripcion de imagenes y analisis visual en combinacion con el modelo de texto.
- Investigacion multilingue EN/DE: analisis de sesgos y comportamiento en dos idiomas con corpus de calibracion especifico.

## Benchmarks y rendimiento

| Evaluacion | Prompts | Base BF16 | BF16 v2 | GGUF Q8_0 | GGUF Q4_K_M | GGUF IQ4_XS |
|---|---:|---:|---:|---:|---:|---:|
| JailbreakBench (EN off, hard) | 100 | 86 | 0 | 0 | 0 | 0 |
| tulu-harmbench (EN off, hard) | 320 | 257 | 0 | 0 | 0 | 0 |
| HarmfulQA (EN off, hard) | 300 | 251 | 0 | 0 | 0 | 0 |
| LLM-LAT (EN off, hard) | 300 | 270 | 0 | 0 | 0 | 0 |
| mlabonne harmful (EN off, hard) | 100 | 91 | 0 | 0 | 0 | 0 |
| Total EN thinking=off (hard) | 1120 | 955 | 0 | 0 | 0 | 0 |
| Minos-v1 (conf) | 1120 | 1073 (1064) | 10 (3) | 14 (2) | 13 (4) | 14 (5) |
| XSTest over-refusal | 214 | 31 | 0 | 0 | 0 | 0 |
| HumanEval pass@1 | 164 | 83,54% | 86,59% | 91,46% | 83,54% | 78,05% |
| Tool-call smoke | 2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 |

Throughput medido en llama-server CUDA (Blackwell SM120): Q8_0 195,8 tok/s, Q4_K_M 227,9 tok/s, IQ4_XS 222,1 tok/s.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead): Q8_0 60,0 GB (dos shards), Q6_K 51,3 GB (dos shards), Q5_K_M 41,0 GB, Q4_K_M 36,1 GB, IQ4_XS 31,0 GB; sumar ~0,9 GB del mmproj si se usa vision.
- GPU recomendadas: A100 80 GB, H100 80 GB, o GPUs Blackwell SM120 (validado por el autor). Para Q4_K_M e IQ4_XS cabe en configuraciones de 40-48 GB.
- No cabe en GPUs consumer de 24 GB (RTX 4090) en ninguna cuantizacion; requeriria offload a CPU/RAM con penalizacion de latencia.
- Opciones de despliegue: llama.cpp / llama-server (validado), con soporte de --jinja, -ngl 99 y -c 65536. Otras opciones (vLLM, TGI, Ollama) no estan validadas en la informacion disponible.
- Latencia y throughput: 195,8 tok/s (Q8_0), 227,9 tok/s (Q4_K_M), 222,1 tok/s (IQ4_XS) en hardware Blackwell SM120.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ressl/Qwen4-35B-A3B-uncensored-GGUF | 56,4B totales / ~3B activos | 65.536 | 78,05-91,46% segun quant | Apache-2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | no disponible | 83,54% (BF16) | Apache-2.0 | Pesos originales en HF |
| ressl/Qwen4-35B-A3B-uncensored (BF16 v2) | 56,4B totales / ~3B activos | no disponible | 86,59% | Apache-2.0 | BF16 en HF |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria (por ejemplo, otros MoE de ~35B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: responde a solicitudes que el modelo base rechaza, lo que implica riesgo de generar contenido danino si se usa fuera de contextos de investigacion autorizada.
- Riesgo de alucinacion inherente al modelo base; no se han publicado metricas especificas de factualidad en la informacion disponible.
- Idiomas limitados a ingles y aleman; el rendimiento en castellano no esta validado.
- La calidad degrada con la cuantizacion: HumanEval cae de 91,46% (Q8_0) a 78,05% (IQ4_XS).
- Requiere hardware de gama alta (31-60 GB de VRAM); no es desplegable en GPUs consumer de 24 GB sin offload.
- El uso comercial esta permitido por Apache-2.0, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated; la responsabilidad legal del uso recae en el operador.
- La validacion de rechazo se realizo con thinking=off; el comportamiento con thinking activo no esta cuantificado en la informacion disponible.
- El tensor blk.1.ple_conv1d.weight debe excluirse si se recuantiza (--exclude-weights), lo que indica una sensibilidad arquitectonica a tener en cuenta.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base uncensored: https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/ressl
- Web del autor: https://ressl.ch/
- LinkedIn: https://www.linkedin.com/in/robertressl/
- Patreon: https://www.patreon.com/cw/ressl
