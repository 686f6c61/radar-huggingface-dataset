# Xylolabs/Qwen4-35B-A3B-Mobilint-ARIES

## Resumen

Qwen4-35B-A3B-Mobilint-ARIES es un empaquetado cuantizado del modelo de texto Qwen/Qwen4-35B-A3B (revision `849378c8db`) publicado por Xylolabs Inc. en formato propietario `.mxqpack`, específicamente compilado para ejecutarse en el NPU Mobilint ARIES (MLA100). Se trata de un modelo MoE de 35B de parámetros totales con 3B activos por token, cuantizado a 4 y 2 bits en los expertos, 6 bits en la atención y 16 bits en las activaciones, con un peso medio inferior a 4,5 bits por peso.

El pack ocupa 18,03 GB y requiere 15,94 GiB de DRAM en el NPU. Su interés radica en que permite ejecutar un modelo MoE de 35B en hardware NPU de bajo consumo (17,5 W en decodificación, con 7,75 tok/s de velocidad de generación) en un entorno con memoria muy limitada, algo que con cuantizaciones convencionales sería difícil de conseguir. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Mobilint, Inc.

La relevancia actual del artefacto es la aparición de pipelines de cuantización específicos para NPU (mxqpack) frente a los formatos habituales GGUF o safetensors, lo que abre la puerta a inferencia local de modelos grandes en dispositivos con aceleradores dedicados en lugar de GPUs consumidoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en transformer; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos a 4 bits y 2 bits; atención a 6 bits; activaciones a 16 bits; peso medio < 4,5 bits/parámetro; tabla n-gram PLE int4 (`qwen4_ple_int4_b32.bin`, 11,52 GB) |
| Idiomas soportados | No disponible |
| Licencia | Xylolabs Proprietary License 1.0 para los archivos compilados; el modelo original Qwen/Qwen4-35B-A3B mantiene Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario de Xylolabs para NPU ARIES/MLA100); archivo auxiliar `.bin` con la tabla PLE |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura MoE (mezcla de expertos) con 35B de parámetros totales y 3B activos por token, lo que permite un coste de inferencia por token equivalente al de un modelo denso de 3B. Sobre ese modelo, Xylolabs ha aplicado una cuantizacion heterogénea: los expertos se comprimen a 4 bits y 2 bits, la atención se mantiene a 6 bits y las activaciones se ejecutan en 16 bits, buscando un equilibrio entre tamaño en memoria y fidelidad. El pack no incluye el drafter de MTP del original, porque el runtime `aries-rt` decodifica sin él.

No se detalla en la información disponible la composición del dataset de entrenamiento del modelo base, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. Tampoco se indica el número de tokens de entrenamiento. Lo que sí se documenta es la calidad de la cuantizacion: divergencia KL de 0,0802 frente al modelo FP32 original en WikiText-2 (medida sobre 256 tokens) y de 0,2002 en el conjunto de chat, con top-1 de 91,0 % (WikiText-2) y 77,3 % (chat).

## Capacidades

- Generación de texto en modo chat (`--chat`), incluida una fase de razonamiento previa a la respuesta controlada con `--thought-stub`.
- Razonamiento en cadena cuando está activada la fase think (etiquetas think gestionadas por el runtime).
- Generación de código y de respuesta conversacional, heredada del modelo base Qwen/Qwen4-35B-A3B.
- Ejecución en NPU ARIES (MLA100) mediante el runtime `aries-rt` de `mblt-open-runtime` v0.10.0 o posterior.
- Compatibilidad con descarga directa vía `hf download` y carga local del pack.
- No disponible información sobre tool calling, agentes multi-paso, visión, audio u otras modalidades.

## Casos de uso

- Inferencia local de un modelo MoE de 35B en un portátil o equipo de escritorio con NPU ARIES: el pack de 18 GB cabe en 15,94 GiB de DRAM del NPU y consume 17,5 W en decodificación, lo que lo hace apto para estaciones de trabajo alimentadas por USB4 sin depender de una GPU dedicada.
- Asistentes de chat privados en entornos con requisitos de confidencialidad: al ejecutarse íntegramente en hardware local, los datos no salen del dispositivo, y el modo `--chat` ofrece conversación multi-turno aunque la ventana de contexto exacta no está documentada.
- Generación de código asistida en entornos con GPU insuficiente: el modelo base Qwen4-35B-A3B está orientado a código, y la cuantización a <4,5 bits/parámetro mantiene 91,0 % de top-1 en WikiText-2, lo que permite usarlo en un editor o CLI local sin servidor remoto.
- Prototipado de pipelines de cuantización NPU: sirve como referencia práctica para convertir otros modelos Qwen a `.mxqpack` y medir la penalización KL de diferentes combinaciones de bits (4/2/6/16).
- Evaluación de rendimiento NPU en despliegues de borde: 7,75 tok/s de decodificación y 4413 ms hasta el primer token sobre una petición de 128 tokens con un equipo conectado mediante dock USB4 ofrecen una métrica realista para dimensionar aplicaciones interactivas.
- Aplicaciones de bajo consumo alimentadas por batería o PoE: los 17,5 W de consumo durante la decodificación permiten integrarlo en dispositivos de borde, kioscos o asistentes on-premise con presupuesto térmico reducido.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL vs. FP32 (WikiText-2, 256 tokens) | 0,0802 |
| Divergencia KL vs. FP32 (chat, 256 tokens) | 0,2002 |
| Top-1 (WikiText-2) | 91,0 % |
| Top-1 (chat) | 77,3 % |
| Velocidad de decodificación | 7,75 tok/s (512 tokens generados tras prompt de 128 tokens, en dock USB4) |
| Tiempo hasta el primer token | 4413 ms |
| Consumo durante decodificación | 17,5 W |
| Tamano del pack | 18,03 GB |
| DRAM del NPU requerida | 15,94 GiB |

Los datos proceden del archivo `BENCHMARKS.md` y del `accuracy-by-size.csv` referenciados en la model card. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- NPU Mobilint ARIES (MLA100) como acelerador principal; el runtime debe ser `aries-rt` de `mblt-open-runtime` v0.10.0 o posterior y el driver `aries-open-driver` v0.2.0 o posterior sobre Linux x86-64.
- 15,94 GiB de DRAM en el NPU para los pesos empaquetados.
- Almacenamiento para el pack de 18,03 GB más la tabla PLE int4 de 11,52 GB, que se lee desde el host.
- No está diseñado para GPUs consumidoras ni para CUDA: es un formato propietario de NPU. No cabe en GPUs de consumo con el runtime estándar.
- Opciones de despliegue: únicamente `aries-rt` (runtime de `mblt-open-runtime`) con el subcomando `pack-llm`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento declarado: 7,75 tok/s de decodificación, 4413 ms hasta el primer token y 17,5 W durante la decodificación, medido con el equipo en un dock USB4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Mobilint-ARIES | 35B totales / 3B activos (cuantizados a <4,5 bits/parámetro) | No disponible | KL 0,0802 WikiText-2; 7,75 tok/s en MLA100 | Xylolabs Proprietary 1.0 (compilados) + Apache 2.0 (base) | HF, formato `.mxqpack` |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible en esta ficha | Apache 2.0 | HF |
| Otras builds GGUF del mismo base | 35B totales / 3B activos (según cuantización) | No disponible | No disponible | Apache 2.0 si son del autor original | No disponible en la información proporcionada |

No se dispone de datos de modelos comparables cuantizados a 4/2 bits en NPU en la información proporcionada.

## Limitaciones y advertencias

- Licencia propietaria Xylolabs Proprietary License 1.0 para los archivos compilados: la reutilización, redistribución o uso comercial de los binarios `.mxqpack` y `.bin` debe revisarse en el archivo `LICENSE` del repositorio; el modelo original Qwen/Qwen4-35B-A3B sigue bajo Apache 2.0.
- Dependencia total de hardware y software de Xylolabs: sin NPU ARIES (MLA100), driver `aries-open-driver` v0.2.0 o posterior y runtime `aries-rt` v0.10.0 o posterior, el pack no es utilizable. No hay soporte para CUDA, ROCm, Metal o CPUs estándar documentado.
- Plataforma restringida: el script de instalación documentado solo cubre Linux x86-64 con binarios precompilados.
- La tabla PLE int4 (11,52 GB) se lee desde el host, por lo que el requisito de memoria total incluye el sistema anfitrión, no solo el NPU.
- Calidad degradada por cuantización: la divergencia KL sube de 0,0802 (WikiText-2) a 0,2002 (chat), lo que implica mayor desviación en conversación que en texto puro.
- No incluye el drafter MTP del original, por lo que no hay decodificación especulativa en este pack.
- El modo de razonamiento previo ("thinking") está activado por defecto; para respuestas directas debe usarse `--thought-stub true`, y esto puede afectar a la latencia del primer token.
- No se documentan idiomas soportados, sesgos conocidos, comportamiento frente a alucinaciones ni longitud de contexto; conviene validarlos empíricamente antes de usar en producción.
- La ausencia de benchmarks estándar (MMLU, HumanEval, GSM8K) impide comparar objetivamente con otros modelos MoE de 35B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión concreta del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Repositorio `mblt-open-runtime`: https://github.com/XylolabsInc/mblt-open-runtime
- Repositorio `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: `BENCHMARKS.md` en el repositorio de Hugging Face del modelo
- CSV de precisión: `accuracy-by-size.csv` en el repositorio de Hugging Face del modelo
- Manifiesto: `MANIFEST` en el repositorio de Hugging Face del modelo
- Licencia: `LICENSE` en el repositorio de Hugging Face del modelo
- Licencia original: `LICENSE-ORIGINAL` en el repositorio de Hugging Face del modelo
- Aviso legal: `NOTICE` en el repositorio de Hugging Face del modelo
