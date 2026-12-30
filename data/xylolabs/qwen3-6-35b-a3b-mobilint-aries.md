# Xylolabs/Qwen3.6-35B-A3B-Mobilint-ARIES

## Resumen

Qwen3.6-35B-A3B-Mobilint-ARIES es una build cuantizada en formato `.mxqpack` del modelo de texto Qwen/Qwen3.6-35B-A3B, empaquetada por Xylolabs Inc. (Jiyong Youn, hletrd) para ejecutarse en la aceleradora NPU Mobilint ARIES (MLA100). Se trata de un modelo Mixture-of-Experts (MoE) de 35B parámetros totales con 3B activos, del que no se dispone de más detalle arquitectónico que el derivado de su nomenclatura y de la información del pack.

La build aplica cuantización heterogénea: expertos en 4 y 2 bits, atención en 6 bits y activaciones en 16 bits, lo que reduce el tamaño del paquete a 17,62 GB y el consumo de DRAM de la NPU a 15,75 GiB. Está pensada para despliegues con memoria limitada, con un rendimiento medido de 10,07 tok/s en decodificación, 11,4 s hasta el primer token y 18,3 W de consumo durante la decodificación.

Su relevancia radica en que demuestra que un MoE de 35B puede ejecutarse con precisión razonable (KL de 0,0256 frente al FP32 original en WikiText-2) sobre hardware dedicado tipo NPU conectado por USB4, fuera del circuito habitual de GPU. La licencia es Apache 2.0 y el proyecto es una iniciativa comunitaria independiente, sin afiliación con Mobilint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivada de Qwen3.6-35B-A3B; nomenclatura de tags `qwen3_5_moe` |
| Parámetros totales | 35B (según ID del modelo) |
| Parámetros activos | 3B (según ID del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos 4 bits y 2 bits, atención 6 bits, activaciones 16 bits; media inferior a 4,5 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (paquete propietario para runtime `aries-rt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-35B-A3B, un transformer de tipo Mixture-of-Experts con 35B parámetros totales y 3B activos por token. La información disponible no detalla el número de expertos, la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se especifica la ventana de contexto del modelo original.

La innovación de esta build concreta es el pipeline de empaquetado de Xylolabs (`tensix-bfp-gptq`), que produce un único archivo `.mxqpack` optimizado para la NPU ARIES/MLA100. La cuantización se aplica de forma diferenciada por componente (expertos a 2 y 4 bits, atención a 6 bits, activaciones en 16 bits) para mantener la fidelidad del modelo con un presupuesto inferior a 4,5 bits por peso. El pack no incluye el drafter MTP del modelo original, ya que el runner decodifica sin él; además, el prompt se procesa token a token en lugar de en paralelo. El modo de razonamiento se activa desactivando `--thought-stub` en el runtime.

## Capacidades

- Generación de texto en modo chat mediante `aries-rt pack-llm --chat`.
- Modo de razonamiento opcional (activado con `--thought-stub false`), con etiquetas think gestionadas por el runtime.
- Capacidades heredadas del modelo base Qwen3.6-35B-A3B en tareas de texto (razonamiento, código, matemáticas), aunque la model card no las detalla explícitamente.
- Soporte de tool calling y agentes: no documentado en la información disponible.
- Capacidades multimodales: no disponibles; el pack contiene únicamente el modelo de texto.
- Multilingüismo: no disponible; no se publican idiomas soportados.

## Casos de uso

- Despliegue en hardware con memoria limitada: el pack ocupa 15,75 GiB de DRAM en NPU, lo que permite ejecutar un MoE de 35B en una aceleradora ARIES conectada por USB4, escenario inviable con un modelo de 35B en FP16.
- Asistentes conversacionales locales en modo chat: el runtime `aries-rt` expone `--chat` y `--prompt` con hasta 512 tokens de generación, adecuado para consultas interactivas en entornos de escritorio.
- Procesamiento por lotes de baja concurrencia: con 10,07 tok/s de decodificación y 11,4 s hasta el primer token, sirve para tareas de generación offline donde la latencia no es crítica, como resúmenes o extracción de información.
- Investigación en cuantización de MoE: la tabla de precisión (KL 0,0256 en WikiText-2 y 0,0492 en chat, Top-1 del 92,6 %) y los ficheros `accuracy-by-size.csv` permiten comparar estrategias de cuantización por componente.
- Prototipado de agentes de código con runtime propio: la model card sugiere un flujo dirigido a agentes de programación que ejecutan el modelo vía `mblt-open-runtime`, útil para integrar un LLM local en un pipeline de desarrollo.
- Evaluación de consumo energético: el dato de 18,3 W durante la decodificación permite dimensionar soluciones de inferencia con restricciones de potencia en entornos de borde.
- Referencia para despliegue en NPU ARIES/MLA100: cualquiera que necesite validar el stack `aries-open-driver` v0.2.0+ y `aries-rt` v0.8.0+ tiene en este pack una carga de trabajo real de 17,62 GB.

## Benchmarks y rendimiento

Datos publicados por el autor para el fichero `qwen3.6-35b-a3b-mla100.mxqpack`:

| Métrica | Valor |
|---|---|
| Tamaño del pack | 17,62 GB |
| DRAM de NPU | 15,75 GiB |
| KL en WikiText-2 | 0,0256 |
| KL en chat | 0,0492 |
| Top-1 en WikiText-2 / chat | 92,6 % / 92,6 % |
| Decodificación | 10,07 tok/s |
| Tiempo hasta el primer token | 11,4 s |
| Consumo (solo decodificación) | 18,3 W |

Condiciones de medición: KL frente al modelo original en FP32 sobre 256 tokens (menor es mejor). Velocidad medida en 512 tokens generados tras un prompt de 128 tokens, con la tarjeta en un dock USB4, y lectura del prompt token a token. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- NPU Mobilint ARIES (MLA100) con al menos 15,75 GiB de DRAM disponible; el pack requiere 17,62 GB de almacenamiento.
- No se menciona soporte de GPU (A100, H100, RTX 4090) ni de CPU; el formato `.mxqpack` solo es utilizable con `aries-rt` de `mblt-open-runtime` v0.8.0 o superior.
- No cabe en GPU de consumo porque no hay runtime para ello en la información disponible.
- Despliegue: driver `aries-open-driver` v0.2.0+ y runtime `mblt-open-runtime` v0.8.0+ sobre Linux x86-64; instalación mediante `install.sh --prebuilt --version v0.8.0`.
- Latencia y throughput medidos: 10,07 tok/s en decodificación, 11,4 s hasta el primer token y 18,3 W.
- Conexión requerida: dock USB4 (según el setup de las mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Mobilint-ARIES | 35B totales, 3B activos | no disponible | 92,6 % Top-1 frente a sí mismo en FP32; 10,07 tok/s en NPU | Apache 2.0 | Hugging Face (`.mxqpack`) |
| Qwen/Qwen3.6-35B-A3B (original) | 35B totales, 3B activos | no disponible | Referencia FP32; sin datos propios | Apache 2.0 | Hugging Face |
| Alternativas GGUF (p. ej. cuantizaciones de Qwen3.6-35B-A3B) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | No hay datos en la información disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Alcance: es una build cuantizada; la comparación de precisión mostrada es contra el propio Qwen3.6-35B-A3B en FP32, no contra otros modelos ni frente a ground truth de benchmarks.
- Hardware exclusivo: solo funciona con NPU ARIES/MLA100 y el stack `mblt-open-runtime` v0.8.0+, driver `aries-open-driver` v0.2.0+ y Linux x86-64; no es portable a GPU, CPU ni Apple Silicon.
- Sin drafter MTP: el pack no incluye el drafter del modelo original, por lo que no hay decodificación especulativa; el prompt también se lee token a token, lo que penaliza el tiempo hasta el primer token.
- Riesgo de alucinación: no se documenta ninguna evaluación de fiabilidad ni de sesgo; el KL de 0,0492 en chat indica mayor desviación respecto al FP32 en ese modo.
- Idiomas y contexto: no se publican límites de contexto ni idiomas verificados.
- Licencia Apache 2.0 permitida para uso comercial, con la obligación de conservar el `NOTICE` con la atribución a Jiyong Youn y Xylolabs Inc.
- Marcas: el proyecto es comunitario e independiente, sin afiliación, respaldo ni patrocinio de Mobilint Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint.
- Repo recién publicado (0 descargas, 0 likes al momento de redactar la ficha); validación externa inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Mobilint-ARIES
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B (revisión `345d467b117d1fd5eda9b879a5988de9ae5f47a7`)
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Ficheros citados en la model card: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `NOTICE`, `LICENSE` (en el repositorio de Hugging Face)
