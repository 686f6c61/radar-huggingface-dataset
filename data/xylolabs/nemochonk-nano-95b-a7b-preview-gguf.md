# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen
NemoChonk-Nano-95B-A7B-Preview-GGUF es una cuantizacion en formato GGUF del modelo Mistral 5 Nano Preview de Mistral AI, preparada por Xylolabs para su uso con llama.cpp. El modelo original es un MoE de 95.2B parametros totales con solo 6.7B activos por token, entrenado conjuntamente por Mistral y NVIDIA a traves de la Nemotron Coalition, con ventana de contexto de 1M de tokens y entrada multimodal de texto e imagen.

La relevancia practica de esta version CUANTIZADA radica en que Xylolabs aplica cuantizacion mixta de precision (GSQ-RCO) que permite bajar el footprint de ~95B a ficheros de entre 21.5 GB (IQ1_S) y 53.4 GB (MXFP4_MOE), con metricas de fidelidad publicas (KL divergence y top-1 agreement) frente al GGUF nativo MXFP4+BF16. Con 76.509 descargas en diez dias, esta version se ha convertido en una de las vias mas accesibles para ejecutar el modelo en GPUs de 32, 48 u 80 GB.

El modelo base esta orientado a chat, copilotos, generacion de codigo, traduccion (unos 50 idiomas), razonamiento con esfuerzo ajustable (`low`/`high`/`max`) y flujos agenticos largos gracias al contexto de 1M.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), transformer; modelo base Mistral 5 Nano Preview |
| Parametros totales | 95.192.439.439 (95,2 millardos) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens en el modelo base; las guias de hardware de Xylolabs recomiendan 256K con las cuantizaciones indicadas |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q3_K_XL, MXFP4_MOE (builds mixtos GSQ-RCO) |
| Idiomas soportados | Aproximadamente 50 (segun la model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | GGUF (multi-parte, `llama.cpp` b13445 o superior) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 95.2B parametros totales en el que solo 6.7B estan activos por token, lo que reduce el coste de inferencia para volumenes altos. Segun la model card del modelo base, fue el primer modelo preentrenado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition. Emplea tokenizer `n4-v6` con vocabulario de ~262k tokens y precision nativa MXFP4; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF/DPO.

Sobre la innovacion aplicada en esta publicacion: Xylolabs construye los ficheros GGUF mediante cuantizacion mixta de precision denominada GSQ-RCO (con builds etiquetados IQ1_S a MXFP4_MOE), y publica metricas de fidelidad frente al GGUF nativo MXFP4+BF16 (KL divergence y top-1 agreement) para cada rung de cuantizacion. La model card indica que todos los ficheros incorporan plantilla de chat desde la revision del 2026-12-28 (antes solo IQ1_S la tenia). El razonamiento se controla con el parametro `reasoning_effort` (`low`, `high` por defecto, `max`); no hay modo sin razonamiento, por lo que `none` equivale a `low`.

## Capacidades
- Generacion de texto y conversacion multi-turno con contexto muy largo (1M tokens en el modelo base).
- Razonamiento con esfuerzo ajustable por peticion (`low`/`high`/`max`). Emite etiquetas think, por lo que hay que consumir el stream con parser adecuado.
- Generacion de codigo y soporte para integracion en copilotos y agentes de programacion (la propia model card propone prompts para agentes codificadores).
- Entrada multimodal texto e imagen, salida de texto (heredado del modelo base).
- Multilingue: aproximadamente 50 idiomas segun el modelo base.
- Flujos agenticos de larga duracion y procesamiento de documentos extensos gracias al contexto de 1M.
- Modo de razonamiento controlable y compatibilidad con llama.cpp (b13445+) y llama-server.

## Casos de uso
- Atencion al cliente automatizada: conversaciones multi-turno con contexto muy largo (hasta 1M tokens en el modelo base) permiten mantener historial extenso y documentacion de producto sin truncar.
- Generacion de codigo en produccion: el modelo puede actuar como backend en copilotos y en agentes de programacion; la propia model card incluye un prompt para que un agente codificador lo despliegue automaticamente.
- Procesamiento de documentos extensos: resumen, extraccion y analisis de contratos, informes o libros tecnicos usando la ventana de 1M tokens, con `reasoning_effort=max` en tareas complejas.
- Flujos agenticos y multi-paso: planificacion y ejecucion encadenada de tareas con menos perdida de contexto por el tamano de ventana.
- Traduccion automatica multilingue: entrenado/soportado en ~50 idiomas, adecuado para pipelines de traduccion con verificacion posterior.
- Despliegue en GPU unica: las builds MXFP4_MOE (53.4 GB) y IQ3_S (44.2 GB) permiten servir el modelo en una H100/H200 o en GPUs de 48 GB con contexto de 256K.
- Investigacion local y fine-tuning: el modelo base esta pensado para que investigadores lo ejecuten y ajusten localmente; las cuantizaciones reducen el coste para experimentar.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad de cuantizacion (KL divergence y top-1 agreement) frente al GGUF nativo MXFP4 + BF16; no se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| IQ1_S | 21,53 GB | 1,3168 | 0,9606 | 1,3141 | 1,1972 | 58,2 % |
| IQ1_M | 24,74 GB | 1,0187 | 0,6827 | 0,9700 | 0,8905 | 63,8 % |
| IQ2_XXS | 28,21 GB | 0,1094 | 0,0930 | 0,2944 | 0,1656 | 85,6 % |
| IQ2_XS | 32,44 GB | 0,0672 | 0,0626 | 0,2234 | 0,1177 | 88,3 % |
| IQ2_S | 34,05 GB | 0,0488 | 0,0387 | 0,0737 | 0,0538 | 91,1 % |
| IQ2_M | 37,03 GB | 0,0334 | 0,0273 | 0,0524 | 0,0377 | 92,7 % |
| IQ3_XXS | 41,37 GB | 0,0201 | 0,0154 | 0,0314 | 0,0223 | 94,2 % |
| IQ3_S | 44,17 GB | 0,0160 | 0,0121 | 0,0256 | 0,0179 | 94,9 % |
| Q3_K_XL | 49,80 GB | 0,0071 | 0,0066 | 0,0114 | 0,0083 | 96,3 % |
| MXFP4_MOE | 53,38 GB | 0,0017 | 0,0015 | 0,0025 | 0,0019 | 98,2 % |

Referencia para el despliegue por memoria (guia de la model card): 32 GB -> IQ2_XXS (28,2 GB) con 256K de contexto; 48 GB -> IQ3_S (44,2 GB) con 256K; 80 GB o mas (H100) -> MXFP4_MOE (53,4 GB) con 256K.

## Requisitos de hardware
- VRAM estimada: entre 28 GB (IQ2_XXS) y 53,4 GB (MXFP4_MOE) para los pesos; la model card recomienda 256K de contexto en los despliegues con 32/48/80 GB.
- GPUs recomendadas: 1x H100 o 1x H200 para el modelo base (precision FP8) segun la model card de Mistral; para las cuantizaciones, MXFP4_MOE cabe en 80 GB y IQ3_S/IQ2_XS/IQ2_M en 48 GB.
- En GPU de consumo: no indicado en la informacion disponible; las builds mas pequeñas (IQ1_S de 21,5 GB, IQ2_XXS de 28,2 GB) irian a GPUs de 24-32 GB, aunque la fidelidad de las cuantizaciones IQ1 es baja (top-1 < 64 %).
- Opciones de despliegue: llama.cpp b13445 o superior (`llama-server -m ... -ngl 99 -fit off -c 8192`, y `--jinja --chat-template-file chat_template.jinja` si se usa una copia antigua); compatible con las pipelines de `text-generation` del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---:|---:|---:|---|---|
| NemoChonk-Nano-95B-A7B (esta cuantizacion) | 95,2B | 6,7B | 1M (256K recomendado en las builds GGUF) | Mistral 5 Ecosystem Open-Weight | GGUF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | MXFP4/BF16 |
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95,2B | 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | GGUF (archivo GSQ-RCO) |

No se dispone de datos de benchmarks publicados del modelo que permitan comparar su rendimiento efectivo frente a otros modelos de tamano similar; la model card solo afirma que iguala el rendimiento de otros modelos frontera de codigo abierto, sin cifras en la informacion proporcionada.

## Limitaciones y advertencias
- La model card advierte de que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- Las cuantizaciones IQ1_S e IQ1_M degradan gravemente la calidad (top-1 del 58,2 % y 63,8 %, KL > 0,89); para produccion se recomienda partir de IQ2_XXS o superiores.
- No hay modo sin razonamiento: `reasoning_effort=none` equivale a `low`; las respuestas siempre contendran etiquetas think.
- Cambio relevante en la revision del 2026-12-28: antes solo IQ1_S incluia plantilla de chat; si se descargo una copia antigua hay que volver a descargarla o iniciar con `--jinja --chat-template-file chat_template.jinja`.
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other" con condiciones de atribucion (`NOTICE`); revisar terminos antes de uso comercial.
- El modelo base exige hardware tipo H100/H200 para precision completa; el uso de cuantizaciones GGUF muy agresivas introduce sesgos y alucinaciones mayores que el original.
- Idiomas soportados: "aproximadamente 50" segun la model card del original; no hay lista oficial en la informacion proporcionada.
- No hay benchmarks estandar publicados; la fidelidad se mide solo como KL/top-1 frente al GGUF nativo.

## Enlaces
- Hugging Face (esta publicacion): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Archivo GSQ-RCO: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Guia en Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks: `BENCHMARKS.md` en el repositorio de la publicacion
- Plantilla de chat: `chat_template.jinja` en el repositorio de la publicacion
- Licencia: `LICENSE.md`; atribucion: `NOTICE`
