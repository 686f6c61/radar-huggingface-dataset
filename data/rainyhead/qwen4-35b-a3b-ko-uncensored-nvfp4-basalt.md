# rainyhead/Qwen4-35B-A3B-KO-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-KO-Uncensored-NVFP4-Basalt es un empaquetado comunitario no oficial del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario rainyhead en Hugging Face. Se distribuye como un único fichero `.basalt` (formato Basalt v2) listo para ejecutarse en el motor Emerald v0.4.0 o superior, sin necesidad de conversión adicional. El paquete combina pesos cuantizados en NVFP4 para los expertos, proyecciones en FP8, proyecciones densas en int8 e IQ4_NL para el PLE, todo ello en 33,7 GiB (36,2 GB de repositorio).

El modelo parte de una arquitectura Qwen4-35B-A3B, es decir, un transformer con mezcla de expertos (MoE) de 35 mil millones de parámetros totales y 3 mil millones activos por token. Sobre esa base se aplican varias modificaciones: una versión "uncensored/abliterated" proveniente de kitaniai, una cabeza de salida coreana (KO-Gate) de pbomaster para reducir la fuga de caracteres de otros idiomas, y un drafter especulativo DFlash2 embebido de RadixArk. El resultado está orientado a generación de texto en coreano e inglés con contexto largo (hasta 262 144 tokens según la configuración recomendada) y despliegue en hardware consumer de gama alta, como la RTX Spark N1X.

La relevancia de este paquete radica en su enfoque práctico: agrupa en un solo fichero cuantización agresiva, decodificación especulativa y ajuste idiomático para coreano, apuntando a equipos con 64-96 GB de VRAM unificada. Es una release de comunidad, sin descargas ni likes en el momento de la consulta, y no procede de Qwen, Alibaba ni NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B); empaquetado Basalt v2 con expertos NVFP4, proyecciones FP8, proyecciones densas int8, PLE IQ4_NL |
| Parametros totales | 35B (heredado de Qwen4-35B-A3B) |
| Parametros activos | 3B (heredado de Qwen4-35B-A3B) |
| Longitud de contexto | 262 144 tokens (configuración recomendada, kv int8) |
| Tipos de cuantizacion | NVFP4 (expertos), FP8 (hyper-connections), dense_i8 (proyecciones), IQ4_NL (PLE); KV cache int8 |
| Idiomas soportados | Coreano (ko), inglés (en), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` v2 (fichero único, 36,2 GB); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales y 3B activos. El paquete Basalt no reentrena el modelo: reempaqueta pesos ya existentes. Los expertos se almacenan en NVFP4, las hyper-connections en FP8, las proyecciones en int8 denso y el PLE en IQ4_NL. Sobre esa base cuantizada se injertan 34 ediciones de proyecciones en BF16 procedentes de la variante uncensored de kitaniai, y se sustituye la cabeza `lm_head.weight` (BF16) por la del KO-Gate de pbomaster para calibrar la salida en coreano.

El paquete incorpora además un drafter especulativo DFlash2 embebido, que acelera la decodificación mediante generación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada; esos detalles corresponden al modelo base Qwen4-35B-A3B y no se detallan en la model card del paquete.

## Capacidades

- Generación de texto en coreano e inglés, con soporte multilingüe declarado.
- Razonamiento con modo "thinking" configurable (activado o desactivado), según los benchmarks reportados.
- Generación de código Python y salida estructurada en JSON.
- Escritura de prosa técnica y ficción creativa en coreano.
- Contexto largo: hasta 262 144 tokens con KV cache int8, con pruebas de needle recall superadas a 64K y 128K.
- Decodificación especulativa integrada mediante DFlash2.
- Supresión de fuga de caracteres de otros idiomas (vietnamita, japonés, cirílico, CJK) en generación coreana, gracias al KO-Gate y a los parámetros de muestreo recomendados.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Generación de código Python en producción: los benchmarks reportan 167,86 tok/s sin thinking y 148,72 tok/s con thinking a 32K, con cero caracteres CJK en las pruebas, lo que lo hace apto para asistentes de código en equipos de desarrollo con GPU de gama alta.
- Salida estructurada JSON: 140,33 tok/s en la prueba de JSON estructurado, adecuado para pipelines que necesitan respuestas parseables y de baja latencia.
- Redacción técnica en coreano: 110,06 tok/s en prosa técnica coreana con cero fugas de otros idiomas, útil para documentación, manuales y contenido editorial en coreano.
- Escritura creativa en coreano: 64,09 tok/s en ficción creativa, con la pureza idiomática como ventaja frente a variantes sin KO-Gate.
- Procesamiento de documentos largos: con contexto de 262K tokens y prefill de 6 663 tok/s a 64K y 6 346 tok/s a 128K, permite resumir, extraer y analizar contratos, informes o expedientes extensos en una sola pasada.
- Asistentes conversacionales multi-turno en coreano: la configuración recomendada admite `max-running: 2` y caché de conversación de 2 GiB en memoria y 8 GiB en disco, pensada para servir conversaciones con historial largo.
- Investigación sobre modelos sin censura: la variante abliterated permite estudiar comportamientos sin rechazos en entornos controlados de investigación.

## Benchmarks y rendimiento

Medidos en un ASUS ProArt P14 con RTX Spark N1X (96 GB de pool de GPU, CUDA 13.5), Emerald v0.4.0, contexto 262K, KV int8 y DFlash2:

| Carga de trabajo | Velocidad | Notas |
|---|---|---|
| Código Python (thinking OFF) | 167,86 tok/s | 2 041 tok en 12,16 s (CJK=0) |
| Código Python (thinking ON, 32K) | 148,72 tok/s | 10 764 tok en 72,38 s (CJK=0) |
| JSON estructurado (thinking OFF) | 140,33 tok/s | 330 tok en 2,35 s (CJK=0) |
| Prosa técnica coreana (thinking OFF) | 110,06 tok/s | 1 575 tok en 14,31 s (CJK=0) |
| Ficción creativa coreana (thinking OFF) | 64,09 tok/s | 319 tok en 4,98 s (CJK=0) |
| Prefill en frío 64K | 6 663,0 tok/s | 72 308 tok, TTFT 10,85 s, needle recall PASS |
| Prefill en frío 128K | 6 346,6 tok/s | 146 744 tok, TTFT 23,12 s, needle recall PASS |

Tiempo de carga: 11,4-12,9 s, con 19,5 GiB de VRAM residente y caché KV int8 elástica. Prueba de pureza coreana (3 ejecuciones, 19 213 caracteres, temp=0,7, top_p=0,8, min_p=0,05): cero fugas de vietnamita, japonés o cirílico; 3 ocurrencias CJK en 19 213 caracteres (1,56 por cada 10 000 caracteres). No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,5 GiB residentes en inferencia según la medición del autor, más caché KV int8 elástica; el paquete ocupa 36,2 GB en disco.
- GPU recomendadas: RTX Spark N1X (96 GB de pool) según la configuración de referencia; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en equipos con memoria unificada amplia (64-96 GB) como la RTX Spark N1X; no se confirma su funcionamiento en GPUs consumer de 24 GB.
- Opciones de despliegue: motor Emerald v0.4.0+ / Basalt (`bin/basalt serve`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es específico del motor.
- Latencia y throughput: TTFT de 10,85 s a 64K y 23,12 s a 128K en prefill en frío; throughput de generación entre 64 y 168 tok/s según carga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este paquete (Basalt KO-Uncensored NVFP4) | 35B totales / 3B activos | 262 144 | Apache-2.0 | `.basalt` v2 | Uncensored, KO-Gate, DFlash2, motor Emerald |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors (probable) | Modelo oficial, sin modificaciones |
| kitaniai/Qwen4-35B-A3B-Uncensored-NVFP4 | 35B totales / 3B activos | no disponible | Apache-2.0 | NVFP4 | Uncensored, sin KO-Gate ni DFlash2 |
| pbomaster/Qwen4-35B-A3B-KO-Gate | 35B totales / 3B activos | no disponible | Apache-2.0 | no disponible | Solo cabeza coreana, sin cuantización NVFP4 |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo no oficial: no procede de Qwen, Alibaba, NVIDIA, RadixArk, Kitani ni Basalt; es una modificación comunitaria sin garantías de soporte.
- Variante uncensored/abliterated: elimina rechazos de seguridad, lo que implica riesgo de generar contenido dañino, sesgado o inapropiado; no apto para producción sin filtros externos.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad; como todo modelo generativo, puede producir información falsa con apariencia plausible.
- Dependencia del motor: el formato `.basalt` solo se ejecuta en Emerald v0.4.0+ / Basalt; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Fuga idiomática residual: aunque el KO-Gate la reduce, se reportan 3 ocurrencias CJK en 19 213 caracteres; los parámetros de muestreo recomendados (temp=0,7, top_p=0,8, min_p=0,05) son necesarios para lograrlo.
- Contexto y hardware: el contexto de 262K exige memoria unificada de 64-96 GB; no se confirma su viabilidad en GPUs de 24 GB.
- Idiomas: el foco es coreano e inglés; el rendimiento en castellano no está evaluado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad del contenido generado recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/rainyhead/Qwen4-35B-A3B-KO-Uncensored-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante uncensored: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored-NVFP4
- Cabeza KO-Gate: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Motor Emerald: https://github.com/BenGoldfeder17/Emerald
- Herramienta Basalt: https://github.com/jesdga95/basalt
