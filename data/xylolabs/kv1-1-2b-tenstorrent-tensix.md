# Xylolabs/KV1-1.2B-Tenstorrent-Tensix

## Resumen

KV1-1.2B-Tenstorrent-Tensix es una distribucion de pesos cuantizados del modelo KV1-1.2B (a su vez derivado de LiquidAI/LFM2.5-1.2B-Instruct) preparada por Xylolabs para su ejecucion nativa en aceleradores Tenstorrent Tensix mediante la pila TT-NN (tt-metal). El modelo conserva la arquitectura LFM2 del original, un transformer hibrido de aproximadamente 1.200 millones de parametros, pero sus matrices lineales se han cuantizado a formatos de coma flotante por bloques (block-floating-point) bfloat4_b y bfloat8_b, de modo que el hardware Tensix las empaqueta sin perdida adicional.

El problema que resuelve es concreto: los aceleradores Tenstorrent no ejecutan de forma eficiente los pesos BF16 convencionales, y una cuantizacion generica introduce divergencia respecto al modelo de referencia. Xylolabs publica dos variantes (bfp4 y bfp8) cuyos tensores caen de forma bit-exacta en la rejilla numerica de TT-NN, con calibracion basada en Hessian OBS y descenso por coordenadas. La variante bfp8 ocupa 1,369 GB empaquetada y mantiene una divergencia KL media de 0,000833 frente a BF16, mientras que bfp4 baja a 0,967 GB con KL de 0,030509.

Es relevante ahora porque amplia el ecosistema de modelos ejecutables en hardware alternativo a GPU (Tenstorrent), un nicho en crecimiento para inferencia de bajo consumo. El repositorio tiene 4,7 GB y cero descargas en el momento de la consulta, lo que indica un lanzamiento muy reciente (diciembre de 2026) y escasa validacion externa todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido LFM2 (familia LFM2, base LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.200 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) por bloques; normas, embeddings y conv1d en bf16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licenciante: Liquid AI, Inc.; uso comercial solo con ingresos anuales inferiores a 10 M USD) |
| Formato de pesos | safetensors (BF16 con matrices lineales en rejilla bfloat4_b / bfloat8_b); carpetas bfp4/ y bfp8/ |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 de Liquid AI, descrita en la model card como familia LFM2 y en los tags como lfm2. Se trata de un transformer hibrido de 1.200 millones de parametros con capas de atencion y convolucionales (la model card menciona explicitamente capas conv lineales y conv1d en BF16), aunque el detalle exacto de la mezcla de capas no se especifica en la informacion disponible. El modelo base inmediato es klein-ml/KV1-1.2B (commit 56695c43), que a su vez deriva de LiquidAI/LFM2.5-1.2B-Instruct.

El trabajo de Xylolabs no es un reentrenamiento sino una cuantizacion post-entrenamiento orientada a hardware. Emplea calibracion Hessian OBS combinada con descenso por coordenadas para ajustar los pesos a la rejilla numerica de ttNN (bfloat4_b y bfloat8_b). La variante bfp4 mantiene MLP en bfloat4_b y atencion/convolucion lineal en bfloat8_b, mientras que bfp8 deja todas las capas lineales del decoder en bfloat8_b. Las normas, embeddings y conv1d permanecen en BF16 en ambas. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto en ingles y otros idiomas (no se detalla la lista; el modelo original LFM2.5-Instruct es multilingue, pero no se confirma en esta ficha).
- Razonamiento y respuesta a instrucciones, heredado de LFM2.5-1.2B-Instruct.
- Ejecucion en aceleradores Tenstorrent Tensix mediante TT-NN, con empaquetado nativo de pesos bfloat4_b y bfloat8_b.
- Carga directa con transformers (trust_remote_code=True) ademas de la ruta TT-NN.
- Inferencia con KV cache estandar en BF16 (set_kv_quant(False)), lo que preserva la precision de la cache.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp8/ en una tarjeta Tensix mediante tensix-runner para servir generacion de texto sin depender de GPU NVIDIA, aprovechando el empaquetado bit-exacto de los pesos.
- Inferencia de bajo consumo en el borde: la variante bfp4 (0,967 GB empaquetada) permite ejecutar un modelo de 1.200 millones de parametros en dispositivos con memoria limitada y acelerador Tensix.
- Prototipado de pipelines TT-NN: usar ambas carpetas para comparar el impacto de BFP4 frente a BFP8 en calidad (KL 0,0305 frente a 0,00083) antes de fijar una configuracion de produccion.
- Generacion de texto asistida en entornos con requisitos de privacidad: al ejecutarse en hardware local, los datos no salen del dispositivo, adecuado para resumen o redaccion interna.
- Evaluacion de cuantizacion por bloques: servir como referencia reproducible para medir divergencia KL y acuerdo top-1 frente a BF16 en tareas de WikiText-2.
- Integracion en flujos de transformers: cargar el modelo con trust_remote_code=True para tareas de generacion en CPU/GPU cuando no se dispone de hardware Tensix, aceptando el coste de descomprimir la rejilla BFP.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a BF16 sobre fragmentos de 512 tokens de WikiText-2, con KV cache BF16. No se aportan resultados de MMLU, HumanEval, GSM8K ni similares.

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Acuerdo top-1 |
|---|---:|---:|---:|
| bfp4/ | 0,967 | 0,030509 | 89,74 % |
| bfp8/ | 1,369 | 0,000833 | 98,18 % |

## Requisitos de hardware

- VRAM/memoria: la variante bfp4 requiere al menos 0,967 GB empaquetada; bfp8, 1,369 GB. El repositorio completo ocupa 4,7 GB.
- Hardware objetivo: aceleradores Tenstorrent Tensix con la pila tt-metal y TT-NN; el empaquetado bfloat4_b/bfloat8_b es nativo de este hardware.
- GPU consumer: no se documenta soporte optimizado para GPU; la carga via transformers con trust_remote_code=True es posible pero no se detalla rendimiento ni huella de memoria en ese caso.
- Despliegue: tensix-bfp-gptq y tensix-runner (repositorios de Xylolabs) para la ruta Tenstorrent; transformers para la ruta generica. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KV1-1.2B-Tenstorrent-Tensix | 1.200 M | no disponible | BFP4 / BFP8 bit-exacto para Tensix | LFM Open v1.0 (<10 M USD ingresos) | Hugging Face (0 descargas) |
| klein-ml/KV1-1.2B | 1.200 M | no disponible | BF16 original | no disponible | Hugging Face (modelo base) |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.200 M | no disponible | BF16, GGUF, MLX (segun model card) | LFM Open v1.0 | Hugging Face (modelo de referencia) |

La comparativa se limita a la cadena de derivacion del propio modelo; no se dispone de datos de rendimiento de tareas que permitan contrastarlo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La variante bfp4 pierde aproximadamente un 10 % de acuerdo top-1 frente a BF16 (89,74 %), lo que puede degradar tareas sensibles a la precision.
- Solo se han publicado metricas de fidelidad sobre WikiText-2; no hay evaluacion en tareas de razonamiento, codigo o matematicas.
- Licencia LFM Open v1.0: el uso comercial exige ingresos anuales inferiores a 10 M USD; por encima es necesario acuerdo con Liquid AI.
- El modelo esta optimizado para hardware Tenstorrent; fuera de esa plataforma el beneficio del formato BFP se pierde y el rendimiento no esta documentado.
- Cero descargas y validacion externa practicamente nula; tratar como lanzamiento experimental.
- Riesgo de alucinacion y sesgos del modelo original no cuantificados en esta distribucion.
- Idiomas soportados no confirmados en la informacion disponible; verificar antes de desplegar en produccion multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo de referencia original: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner para Tensix: https://github.com/XylolabsInc/tensix-runner
- Licencia LFM Open v1.0: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/KV1-1.2B-Tenstorrent-Tensix/blob/main/NOTICE
