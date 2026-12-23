# p4ik/Qwen4-35B-A3B-Multilingual-v2-MLX-BEAM-4bit

## Resumen

Qwen4-35B-A3B-Multilingual-v2-MLX-BEAM-4bit es una cuantizacion mixta de precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario p4ik para Apple Silicon mediante la libreria MLX. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de vision-lenguaje y un cabezal MTP (multi-token prediction) para decodificacion especulativa, en el que se han fusionado dos LoRA entrenados especificamente contra la mezcla de idiomas.

El problema que aborda es la consistencia linguistica en modelos multilingues: la version base de referencia (oQ4e-mtp) presenta errores de idioma en el 49 % de las respuestas en una bateria de 15 idiomas, mientras que esta version reduce esa tasa al 13 % sin sacrificar las capacidades de codigo, uso de herramientas o vision. El modelo pesa 32,92 GiB con una media de 4,83 bits por peso (el nombre "4bit" indica la precision dominante, no la media).

Es relevante ahora porque demuestra que se pueden corregir sesgos de mezcla de idiomas en modelos MoE cuantizados mediante LoRA fusionados, manteniendo el 95 % de los pesos byte-identicos respecto al checkpoint base, y porque habilita inferencia multimodal con decodificacion especulativa en hardware de consumo Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), vision-language, con cabezal MTP |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit mixta (media 4,83 bits por peso en el LM; lm_head a 8-bit) |
| Idiomas soportados | multilingue (15 idiomas probados: arabe, chino, frances, aleman, griego, hebreo, hindi, hungaro, japones, coreano, ruso, espanol, tailandes, ucraniano, ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 35,3 GB (32,92 GiB de pesos) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con torre de vision y cabezal MTP (multi-token prediction) para decodificacion especulativa. Sobre el checkpoint cuantizado oQ4e-mtp (commit b2ba2a3) se han fusionado dos LoRA entrenados para reducir la mezcla de idiomas y scripts extranos en las respuestas. El resultado mantiene el 95 % de los pesos byte-identicos al checkpoint base.

La cuantizacion es mixta: 4,83 bits por peso de media en el modelo de lenguaje (sin contar la tabla de n-gramas, el cabezal MTP ni la torre de vision), con el `lm_head` a 8 bits. El proceso de entrenamiento de los LoRA no esta documentado en la informacion disponible (no se indica numero de tokens, composicion del dataset ni si hubo RLHF/DPO). La innovacion destacable es la correccion de mezcla de idiomas mediante LoRA fusionados sin degradar las capacidades base: ambos checkpoints resuelven los 44 prompts de control (ingles, traduccion, codigo, uso de herramientas).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) activable o desactivable.
- Entrada de imagenes (image-text-to-text), verificada en los cuatro motores compatibles.
- Soporte de tool calling / function calling.
- Decodificacion especulativa mediante MTP (multi-token prediction), verificada en mlx-beam y oMLX.
- Capacidades multilingues en 15 idiomas, con consistencia mejorada (errores de idioma reducidos del 49 % al 13 %).
- Generacion de codigo y traduccion (incluidos en los 44 prompts de control resueltos).
- Capacidades de agente y razonamiento multi-paso no documentadas explicitamente; el soporte de tool calling sugiere viabilidad, pero no se detalla.
- Entrada de video no probada.

## Casos de uso

- Atencion al cliente multilingue en Apple Silicon: el modelo gestiona conversaciones en 15 idiomas con una tasa de mezcla de idiomas del 13 %, adecuado para despliegues locales en Mac donde la privacidad y el coste de API son criticos.
- Generacion de codigo asistida con tool calling: los 44 prompts de control incluyen codigo y uso de herramientas; puede integrarse en flujos de edicion de codigo en local con mlx-beam u oMLX.
- Analisis de imagenes en local: la entrada de imagen esta verificada en los cuatro motores, permitiendo describir capturas, diagramas o documentos escaneados sin salir del equipo.
- Traduccion y localizacion aleman-ingles: el checkpoint incluye una prueba especifica en aleman con 120 respuestas juzgadas a ciegas, con solo 0,3 deslizamientos al ingles por cada 1.000 palabras.
- Prototipado de agentes con decodificacion especulativa: el cabezal MTP acelera la generacion en mlx-beam y oMLX, util para iterar rapido en tareas de razonamiento con thinking activado.
- Servidor local compatible con API OpenAI: los cuatro motores exponen endpoints `/v1/chat/completions`, lo que permite sustituir llamadas a API externas en pipelines existentes sin cambiar el codigo cliente.
- Evaluacion de cuantizacion mixta: como referencia tecnica para investigadores que comparan estrategias de cuantizacion (BEAM 4bit frente a oQ4e 4bit) en modelos MoE.

## Benchmarks y rendimiento

Los datos disponibles son de consistencia linguistica (langleak-bench 0.4.2, 12 respuestas por idioma, thinking desactivado), no de benchmarks academicos estandar:

| Metrica | oQ4e-mtp (base) | BEAM 4bit (este) |
|---|---|---|
| Pesos (GiB) | 32,80 | 32,92 |
| Bits por peso (LM) | 4,80 | 4,83 |
| `lm_head` | 6-bit | 8-bit |
| LoRA fusionados | 0 | 2 |
| Errores de idioma | 49 % | 13 % |
| — script extranjero | 36 % | 6 % |
| Aleman, prueba larga | 66 % | 9 % |
| — script extranjero | 24 % | 0 % |
| — deslizamientos al ingles (por 1.000 palabras) | 3,9 | 0,3 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 32,92 GiB de pesos, mas overhead de contexto y torre de vision; se recomienda al menos 48 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con 48 GB o mas (M2 Ultra, M3 Max 48 GB, M4 Max). No es compatible con GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente; no en GPUs de consumo convencionales.
- Opciones de despliegue: mlx-beam 0.1.0a13 (con vision y MTP), oMLX 0.8.7 (con vision y MTP), mlx-serve 26.12.6 (con vision, sin MTP), vllm-mlx 0.7.0 (con vision, sin MTP).
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP deberia reducir la latencia en mlx-beam y oMLX, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Pesos (GiB) | BPW | LoRA fusionados | Errores de idioma | Licencia | Motor |
|---|---|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 32,80 | 4,80 | 0 | 49 % | Apache 2.0 | MLX |
| p4ik/Qwen4-35B-A3B-Multilingual-v2-MLX-BEAM-4bit | 32,92 | 4,83 | 2 | 13 % | Apache 2.0 | MLX |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Experimental: construido para mlx-beam 0.1.0a13, una version alpha; verificado en otros motores, pero la estabilidad en produccion no esta garantizada.
- Entrada de video no probada.
- Los errores residuales de idioma se concentran casi todos en chino, griego, hebreo, japones, coreano, ruso y tailandes.
- La cuantizacion mixta a 4,83 bits por peso implica perdida de precision frente al modelo original en FP16/BF16, no cuantificada en benchmarks academicos.
- Solo compatible con Apple Silicon (formato MLX); no se puede desplegar en GPU NVIDIA ni en entornos CUDA.
- Las pruebas de consistencia linguistica usan 12 respuestas por idioma (langleak-bench) y 120 respuestas en aleman, muestras pequenas que limitan la precision estadistica.
- Riesgo de alucinacion no documentado; se aplican las advertencias habituales de modelos de lenguaje sin datos de evaluacion en tareas de factualidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B puede tener condiciones adicionales no detalladas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/p4ik/Qwen4-35B-A3B-Multilingual-v2-MLX-BEAM-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de partida: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- mlx-beam: https://github.com/p4ik/mlx-beam
- oMLX: https://github.com/jundot/omlx y https://omlx.ai
- mlx-serve: https://github.com/ddalcu/mlx-serve y https://mlxserve.com
- vllm-mlx: https://github.com/waybarrios/vllm-mlx
- langleak-bench: https://github.com/baguvics/langleak-bench
