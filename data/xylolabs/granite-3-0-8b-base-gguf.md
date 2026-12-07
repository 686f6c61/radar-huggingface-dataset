# Xylolabs/granite-3.0-8b-base-GGUF

## Resumen

Xylolabs/granite-3.0-8b-base-GGUF es una familia de cuantizaciones GGUF del modelo base IBM Granite 3.0 8B, publicada por Xylolabs para su uso con llama.cpp. No se trata de un modelo nuevo, sino de una escalera de cuantizaciones (desde Q2_K hasta Q8_0) calibradas con imatrix y evaluadas frente a la referencia BF16 mediante divergencia KL y acuerdo top-1. El modelo subyacente es un transformer denso de 8.170.835.968 parametros (~8,17 mil millones).

La relevancia de esta publicacion radica en la trazabilidad de la cuantizacion: el autor documenta metricas objetivas de fidelidad (KL y top-1) para cada nivel de compresion sobre WikiText-2 y un corpus de prosa reservado, lo que permite elegir el compromiso tamano/calidad con datos, no a ciegas. El modelo base Granite 3.0 8B de IBM esta orientado a generacion de texto y se distribuye bajo licencia Apache 2.0, lo que facilita su adopcion comercial.

El contexto nativo del modelo base es de 32K tokens segun la tabla de hardware de la model card. Esta ficha cubre exclusivamente la variante cuantizada; los detalles de entrenamiento y capacidades del modelo original no se detallan en la informacion disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM Granite 3.0 8B); no disponible el detalle interno en la informacion proporcionada |
| Parametros totales | 8.170.835.968 (~8,17 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino cuantizaciones del checkpoint ibm-granite/granite-3.0-8b-base (revision 4fad7f8a). La arquitectura subyacente es un transformer denso de aproximadamente 8,17 mil millones de parametros; la model card no aporta detalles sobre atencion, capas ni composicion del dataset de entrenamiento original, por lo que esos datos se consideran no disponibles en esta fuente.

La innovacion tecnica de esta publicacion esta en el proceso de cuantizacion: las variantes estan calibradas con imatrix (importance matrix), una tecnica que pondera la importancia de cada peso durante la cuantizacion para preservar mejor la calidad en niveles de compresion agresivos. El autor evalua cada nivel frente a una referencia GGUF en BF16 midiendo divergencia KL media y acuerdo top-1 en WikiText-2 y en un corpus de prosa reservado, lo que permite cuantificar la perdida de fidelidad de forma granular.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Inferencia local eficiente mediante llama.cpp en multiples niveles de cuantizacion.
- Ejecucion en CPU, GPU y Apple Silicon gracias al formato GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible en el repositorio).
- Soporte de contexto de 32K tokens segun la tabla de hardware.
- No se documentan en la informacion disponible capacidades especificas de tool calling, agentes, vision, audio ni modo thinking; al ser un modelo base, no esta ajustado para seguir instrucciones de forma nativa.

## Casos de uso

- Despliegue en hardware de consumo: usar Q4_K_M (4,94 GB) o Q5_K_M (5,80 GB) en una RTX 4090 o 3090 de 24 GB permite servir el modelo con contexto de 32K manteniendo un acuerdo top-1 superior al 92-95 % frente a BF16.
- Prototipado rapido en portatiles: la variante Q2_K (3,10 GB) o Q3_K_M (4,00 GB) cabe en GPUs con 6-8 GB de VRAM y sirve para validar pipelines antes de escalar a cuantizaciones mayores.
- Fine-tuning y evaluacion de pipelines de generacion: al ser un modelo base, es adecuado como punto de partida para tareas de continuacion de texto, perplexity scoring y generacion de datos sinteticos en entornos con recursos limitados.
- Inferencia en servidores sin GPU dedicada: llama.cpp permite ejecutar las variantes Q4/Q5 en CPU con suficiente RAM, util para servicios de baja concurrencia o entornos air-gapped.
- Aplicaciones de investigacion que requieren reproducibilidad: las metricas KL y top-1 publicadas permiten seleccionar la cuantizacion con una fidelidad conocida y documentar el compromiso en publicaciones.
- Despliegue en Apple Silicon: la tabla de hardware indica soporte en Mac Studio M5 Max con 128 GB usando Q8_0 y contexto de 32K, util para desarrollo local en equipos de sobremesa.
- Serving con vLLM u otros motores que acepten GGUF: aunque el repositorio esta orientado a llama.cpp, el formato GGUF es consumible por varios runtimes, lo que facilita integrarlo en stacks existentes.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (no benchmarks de tareas como MMLU o HumanEval). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,199882 | 81,28 % | 0,305275 | 73,47 % |
| Q3_K_M | 4,00 GB | 0,068131 | 89,06 % | 0,082745 | 86,28 % |
| IQ4_XS | 4,43 GB | 0,027567 | 92,85 % | 0,027803 | 91,28 % |
| Q4_K_S | 4,69 GB | 0,024077 | 93,07 % | 0,024957 | 91,75 % |
| Q4_K_M | 4,94 GB | 0,020249 | 93,75 % | 0,019896 | 92,84 % |
| Q5_K_M | 5,80 GB | 0,007192 | 95,97 % | 0,007352 | 95,29 % |
| Q6_K | 6,71 GB | 0,002709 | 97,46 % | 0,002960 | 97,02 % |
| Q8_0 | 8,68 GB | 0,000816 | 98,47 % | 0,001057 | 98,07 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3,1 GB (Q2_K) hasta ~8,7 GB (Q8_0), mas el espacio para el contexto KV cache (32K tokens incrementa el consumo segun el runtime).
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con Q2_K/Q3_K_M hasta 24 GB con Q8_0.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF; el repositorio incluye el comando `llama-cli -hf Xylolabs/granite-3.0-8b-base-GGUF:Q4_K_M`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/granite-3.0-8b-base-GGUF | ~8,17 B | 32K | GGUF | Apache 2.0 | Cuantizaciones imatrix con metricas KL publicadas |
| ibm-granite/granite-3.0-8b-base (original) | ~8,17 B | 32K | safetensors | Apache 2.0 | Modelo base en BF16, referencia de calidad |
| Otras cuantizaciones GGUF de Granite 3.0 8B | ~8,17 B | 32K | GGUF | Apache 2.0 | No disponible el detalle de calibracion en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a modelos de otros autores; la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- Al ser un modelo base (no instruct), no sigue instrucciones de forma fiable; requiere prompting de continuacion o fine-tuning para tareas conversacionales.
- Las cuantizaciones agresivas (Q2_K, Q3_K_M) muestran una degradacion notable: KL de 0,20 y 0,068 y top-1 del 81,28 % y 89,06 % en WikiText-2, lo que puede afectar a tareas sensibles a la fidelidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue equilibrado.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original y de las herramientas de cuantizacion empleadas.
- El contexto de 32K incrementa el consumo de memoria del KV cache; en GPUs de 24 GB con Q8_0 puede requerir ajustes de offloading o reduccion de contexto.
- Las metricas publicadas son de fidelidad de cuantizacion, no de calidad en tareas; no deben interpretarse como rendimiento en benchmarks como MMLU o HumanEval.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Repositorio de la herramienta de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
