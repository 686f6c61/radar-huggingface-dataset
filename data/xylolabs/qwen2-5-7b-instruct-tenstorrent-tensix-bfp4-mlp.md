# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen
Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP es una cuantificación del modelo Qwen/Qwen2.5-7B-Instruct publicada por Xylolabs, empaquetada en tiles Tensix con precisión block-floating-point para ejecutarse en NPUs de Tenstorrent (Wormhole y Blackhole). El modelo conserva la arquitectura del transformer denso original de 7.000 millones de parámetros, pero redistribuye la precisión: las capas MLP usan `bfloat4_b`, las de atención `bfloat8_b` y el resto se mantiene en `bf16`, lo que reduce el peso empaquetado a 6,269 GB frente a los 9,121 GB de la variante BFP8.

La relevancia de esta ficha radica en que ofrece una vía de despliegue de un LLM de 7B en hardware acelerador no-GPU con métricas de rendimiento y consumo publicadas por el autor (hasta 9.213 tok/s de prefill y 102 tok/s de decodificación sostenida con 4 chips Blackhole). El modelo está orientado a inferencia de texto en inglés y su licencia Apache 2.0 coincide con la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-7B-Instruct) |
| Parametros totales | 7B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block-floating-point: MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` (variante BFP4); atencion y MLP `bfloat8_b`, resto `bf16` (variante BFP8) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (safetensors), con opcion de desempaquetado a BF16 |

## Arquitectura y entrenamiento
La arquitectura subyacente es el transformer denso de Qwen2.5-7B-Instruct, un modelo de 7.000 millones de parámetros con atención estándar y bloques MLP. Xylolabs no ha reentrenado el modelo: la ficha describe una cuantificación post-entrenamiento (GPTQ con esquema block-floating-point) que produce dos variantes empaquetadas. La variante BFP4 asigna 4 bits a los pesos MLP, 8 bits a la atención y mantiene el resto en `bf16`; la variante BFP8 usa 8 bits en atención y MLP. La divergencia respecto al BF16 se mide con KL sobre 16.104 posiciones en inglés y coreano: 0,0470 para BFP4 y 0,00158 para BFP8.

El empaquetado está diseñado para los NPUs Tensix de Tenstorrent (Wormhole, Blackhole) mediante las pilas tt-metal, TT-NN y tt-forge. Los pesos se organizan como tiles Tensix con una precisión por carpeta, y el autor ofrece una herramienta (`tensix-bfp-gptq`) para desempaquetar a BF16. No se detallan en la información disponible los datos de entrenamiento originales de Qwen2.5-7B-Instruct, ni si hubo RLHF o DPO, más allá de lo que corresponde al modelo base.

## Capacidades
- Generación de texto en inglés.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen2.5-7B-Instruct.
- Ejecución en NPUs Tensix de Tenstorrent mediante `tensix-runner` y kernels `tensix-kernels`.
- Soporte de dos niveles de precisión seleccionables por carpeta (`bfp4-packed/` y `bfp8-packed/`).
- Desempaquetado a BF16 para inspección o ejecución alternativa.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Despliegue de un LLM de 7B en aceleradores Tenstorrent Blackhole: el modelo se ejecuta con `tensix-runner` sobre 1, 2 o 4 chips, con cifras publicadas de prefill y decodificación, lo que permite planificar capacidad en función del número de chips.
- Inferencia de bajo consumo energético: con 1 chip Blackhole la variante BFP4 consume 75,6 W y 1,305 J/token, adecuado para entornos con restricciones térmicas o de energía.
- Servicio de generación de texto en inglés con latencia controlada: la decodificación sostenida alcanza 102,11 tok/s con 4 chips en BFP4, suficiente para aplicaciones interactivas de chat o resumen.
- Evaluación de cuantización block-floating-point: investigadores que quieran comparar la degradación KL de BFP4 frente a BFP8 sobre el mismo modelo base.
- Prototipado en hardware no-GPU: equipos que desarrollan pipelines de inferencia sobre Wormhole o Blackhole y necesitan un modelo de referencia con métricas reproducibles.
- Investigación sobre empaquetado de pesos en tiles Tensix: el repositorio incluye herramientas de desempaquetado y kernels, útil para estudiar formatos de cuantización específicos de acelerador.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c 180 W TDP, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp4-packed/` | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| `bfp4-packed/` | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| `bfp8-packed/` | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| `bfp8-packed/` | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Calidad de cuantización (KL medio respecto a BF16 sobre 16.104 posiciones en inglés y coreano):

| Variante | Tamaño empaquetado (GB) | KL medio |
|---|---:|---:|
| BFP4 | 6,269 | 0,0470 |
| BFP8 | 9,121 | 0,00158 |

La coincidencia con transformers en decodificación greedy es de 31+1/32 en BFP4 (1, 2 y 4 chips) y 32/32 en BFP8, con un PCC mínimo por capa de 0,999813. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM: no aplica directamente, ya que el modelo está empaquetado para NPUs Tensix; el tamaño empaquetado es de 6,269 GB (BFP4) y 9,121 GB (BFP8).
- Hardware objetivo: Tenstorrent Wormhole y Blackhole; las mediciones publicadas se han realizado en Blackhole p300c (180 W TDP) en configuraciones de 1, 2 y 4 chips (TT-QuietBox 2).
- No se documenta ejecución en GPUs de consumo en la información disponible.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; descarga mediante `hf download`; desempaquetado a BF16 con `tensix-bfp-gptq`.
- Rendimiento y consumo: ver tabla de benchmarks (hasta 9.213,78 tok/s de prefill y 102,11 tok/s sostenidos con 4 chips en BFP4; 75,6 W con 1 chip).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP | 7B | No disponible | Apache 2.0 | NPUs Tenstorrent (Wormhole, Blackhole) | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (BF16) | 7B | No disponible | Apache 2.0 | GPU / CPU | Hugging Face |
| Variante BFP8 del mismo paquete | 7B | No disponible | Apache 2.0 | NPUs Tenstorrent | Hugging Face |

La comparativa con otros modelos de 7B cuantizados para GPU no está disponible en la información proporcionada. Frente al modelo base BF16, la variante BFP4 reduce el tamaño empaquetado a 6,269 GB con un KL medio de 0,0470, mientras que BFP8 lo reduce a 9,121 GB con KL de 0,00158.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen2.5-7B-Instruct, hereda los sesgos del modelo base.
- Alucinación: no se aportan evaluaciones de alucinación; la cuantización BFP4 introduce una divergencia medible (KL 0,0470) que puede afectar a la fidelidad de las respuestas.
- Idioma: la model card declara únicamente inglés, aunque la evaluación KL incluye texto coreano; no se garantiza un rendimiento multilingüe.
- Licencia: Apache 2.0, con modificaciones anotadas en `NOTICE`; el uso comercial está permitido bajo los términos de dicha licencia.
- Hardware: el modelo está empaquetado específicamente para NPUs Tensix; no se documenta su ejecución en GPU sin desempaquetar a BF16.
- Marcas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.
- Contexto: la longitud de contexto no está disponible en la información proporcionada, por lo que no debe asumirse.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
