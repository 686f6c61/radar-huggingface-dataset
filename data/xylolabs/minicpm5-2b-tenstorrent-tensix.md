# Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix

## Resumen

MiniCPM5-2B-Tenstorrent-Tensix es una exportación cuantizada y empaquetada en tiles del modelo openbmb/MiniCPM5-2B, publicada por Xylolabs para su ejecución sobre aceleradores NPU Tenstorrent Tensix (arquitecturas Blackhole y Wormhole). El modelo base es un transformer denso de 2.000 millones de parámetros desarrollado por OpenBMB dentro de la serie MiniCPM5, diseñado para despliegue en dispositivo y entornos con recursos limitados, con soporte de inglés y chino.

Esta variante no es un modelo nuevo: reemplaza los pesos de atención y MLP por formatos de bloque cuantizado propietarios de Xylolabs (bfloat8_b y bfloat4_b, denominados bfp8 y bfp4), manteniendo embeddings, cabeza LM y normalizaciones en BF16. Su relevancia radica en que permite ejecutar un modelo de 2B con calidad cercana a la versión original sobre hardware Tenstorrent, con tasas de decodificación de entre 104 y 151 tokens por segundo en un único chip Blackhole p300c.

El repositorio ocupa 4,3 GB e incluye dos carpetas de exportación: bfp8 (3,176 GB empaquetados, KL media de 0,0016 frente a BF16 y 98,3 % de coincidencia top-1) y bfp4 (2,185 GB, KL media de 0,0981 y 87,2 % top-1, con una decodificación aproximadamente un 20 % más rápida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base MiniCPM5-2B), pesos cuantizados por tiles para Tensix (bfloat8_b / bfloat4_b) |
| Parametros totales | 2B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (bfp8) y bfloat4_b (bfp4) en atención y MLP; embeddings, LM head y norms en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles para Tenstorrent Tensix (carpetas bfp8/ y bfp4/, desempacables a BF16) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer denso de 2B parámetros, segundo miembro de la serie MiniCPM5 tras MiniCPM5-1B. Según la model card, escala la misma receta de entrenamiento del 1B y está orientado a despliegue local y escenarios con restricciones de cómputo. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La contribución de esta variante es la cuantización post-entrenamiento con empaquetado por tiles (tensix-bfp-gptq) para las unidades Tensix de Tenstorrent. Los pesos de atención y MLP se almacenan en bloques bfloat8_b o bfloat4_b, mientras que embeddings, cabeza LM y normalizaciones permanecen en BF16. Existe una herramienta (`python -m tensix_bfp.packed unpack`) para recuperar los tensores en BF16.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento, programación, matemáticas y comprensión de contexto largo (según la model card del base).
- Uso de herramientas (tool use) y tareas agénticas, señaladas como ventajas del base frente a modelos de tamaño comparable.
- Ejecución en inferencia sobre NPU Tenstorrent Tensix mediante tensix-runner.
- No se documentan capacidades multimodales, de visión ni de audio en la información disponible.

## Casos de uso

- Asistentes locales en inglés y chino: el modelo de 2B cabe en un único chip Blackhole p300c (180 W TDP) y decodifica a más de 100 tokens/s, lo que permite desplegar un asistente de texto en entornos con GPU convencional no disponible.
- Prototipado y evaluación en hardware Tenstorrent: la carpeta bfp8 con KL media de 0,0016 frente a BF16 sirve para validar pipelines de inferencia (32/32 tokens greedy coinciden con `transformers`) antes de pasar a producción.
- Despliegue con restricciones energéticas: con consumos medidos de 63,3 W (bfp4) y 66,8 W (bfp8) y 0,385–0,504 J/token, es adecuado para escenarios de borde donde el presupuesto energético importa.
- Tareas de generación de código y razonamiento ligero: el base reporta ventajas en código, matemáticas, contexto largo y uso de herramientas frente a modelos 2B comparables.
- Aplicaciones de contexto largo: aunque la longitud exacta no aparece en la información, la model card destaca la comprensión de contexto largo como fortaleza; conviene verificar el límite real antes de poner en producción.
- Inferencia con tool calling y flujos agénticos multi-paso: el base está optimizado para uso de herramientas y tareas agénticas, lo que permite integrarlo en agentes ligeros en dispositivo.

## Benchmarks y rendimiento

Métricas de cuantización y ejecución sobre un único chip Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode plano, trazado con `--kernels`, ttnn 0.83.0):

| Carpeta | Tamaño (GB) | KL media a BF16 | Top-1 (%) | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| bfp8 | 3,176 | 0,0016 | 98,3 | 7 246 | 124,49 | 104,76 | 66,8 | 0,504 |
| bfp4 | 2,185 | 0,0981 | 87,2 | 8 115 | 151,48 | 123,96 | 63,3 | 0,385 |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole, Wormhole). No se documenta ejecución sobre GPU CUDA en la información disponible.
- Memoria: el repositorio pesa 4,3 GB; las carpetas empaquetadas ocupan 3,176 GB (bfp8) y 2,185 GB (bfp4). Los pesos desempacados a BF16 ocupan más.
- Rendimiento de referencia: Blackhole p300c (TT-QuietBox 2, 180 W TDP) con 7 246–8 115 tok/s en prefill pp512 y 104,76–151,48 tok/s en generación tg128.
- Despliegue: tensix-runner (vía `tensix-runner run <carpeta> "<prompt>" --trace --kernels tensix-kernels`) y tensix-kernels v0.4.0; la primera ejecución compila kernels y tarda más.
- No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Tenstorrent-Tensix (este) | 2B (base) | no disponible | bfloat8_b, bfloat4_b en Tensix; unpack a BF16 | Apache 2.0 | Hugging Face (Xylolabs) |
| openbmb/MiniCPM5-2B (base) | 2B | no disponible | BF16 (original) | no disponible en la información | Hugging Face (OpenBMB) |
| openbmb/MiniCPM5-1B | 1B (misma serie) | no disponible | no disponible | no disponible en la información | Hugging Face (OpenBMB) |

El repositorio no incluye comparativas numéricas con otros modelos; la model card del base menciona que MiniCPM5-2B es competitivo con modelos de clase 4B, pero no se aportan cifras en la información disponible.

## Limitaciones y advertencias

- Solo se ha validado sobre hardware Tenstorrent Tensix; no es un formato utilizable directo en GPUs CUDA o CPU sin pasar por el desempacado a BF16 y un runtime compatible con transformers.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- La cuantización bfp4 pierde calidad de forma notable: 87,2 % top-1 y KL 0,0981, lo que la hace poco recomendable para tareas sensibles a la fidelidad; se aconseja bfp8 (98,3 % top-1).
- La longitud de contexto máxima no se detalla en la información disponible; debe verificarse en la documentación del base.
- Riesgo de alucinación no cuantificado en la información disponible.
- El proyecto es independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de dicha empresa.
- Licencia Apache 2.0, que permite uso comercial; deben consultarse los archivos LICENSE y NOTICE del repositorio para cumplir con las obligaciones de atribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/minicpm5-2b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiniCPM5-2B-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://openbmb.cn/docs/
- MiniCPM GitHub: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
