# Xylolabs/gemma-4-31B-Tenstorrent-Tensix

## Resumen

Gemma-4-31B-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal google/gemma-4-31B, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). Lo desarrolla Xylolabs mediante su herramienta tensix-bfp-gptq, que aplica cuantización de bloque en coma flotante (block-floating-point, BFP) con formatos bfloat4_b y bfloat8_b nativos del hardware Tensix. El objetivo es hacer viable el despliegue de un modelo de 31.000 millones de parámetros en hardware de inferencia de bajo consumo sin renunciar a una calidad cercana a bf16.

El modelo conserva la arquitectura y capacidades del Gemma 4 base (pipeline image-text-to-text), pero redistribuye la precisión: las capas de atención y MLP se almacenan en BFP8 o BFP4 según la carpeta, mientras el resto de tensores permanece en bf16. Esto permite dos perfiles bien diferenciados: uno de máxima fidelidad (BFP8, KL medio de 0,00154 frente a bf16) y otro de máxima compresión (BFP4, 23,5 GB empaquetados, KL de 0,02813).

Es relevante ahora porque demuestra un flujo completo de cuantización específica para NPUs Tensix con métricas de divergencia KL verificadas y benchmarks de latencia y consumo reales sobre TT-QuietBox 2, algo poco habitual en el ecosistema de aceleradores alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de google/gemma-4-31B |
| Parametros totales | 31.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 para el resto de tensores |
| Idiomas soportados | no disponible (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; variantes empaquetadas en tiles Tensix (bfp4-packed, bfp8-packed) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es una cuantizacion post-entrenamiento (PTQ) del Gemma-4-31B de Google. La innovacion esta en el esquema de cuantizacion por bloques en coma flotante (block-floating-point) implementado en tensix-bfp-gptq, que asigna formatos bfloat4_b o bfloat8_b a las matrices de atencion y MLP mientras mantiene el resto en bf16. Los pesos se almacenan en dos modalidades: carpetas "grid" (tensores convencionales legibles por transformers) y carpetas "packed" (bytes de tiles Tensix listos para cargar con tensix-runner). Ambas variantes contienen valores identicos salvo el signo del cero (-0.0 se carga como +0.0).

La validacion de calidad se hizo midiendo la divergencia KL frente a bf16 sobre 8.184 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M. No se documentan datos de entrenamiento, composicion del dataset ni etapas de RLHF/DPO, ya que corresponden al modelo base y no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (el modelo publicado es la version pretrained, sin plantilla de chat).
- Procesamiento multimodal image-text-to-text por herencia del pipeline del modelo base; no obstante, la torre de vision aun no se ejecuta en el dispositivo Tensix (solo se soportan prompts de texto en NPU).
- Razonamiento y codigo: capacidades heredadas de Gemma-4-31B, no verificadas de forma independiente en esta cuantizacion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas; la evaluacion KL cubre ingles y coreano.
- Ejecucion en hardware Tensix (Wormhole, Blackhole) mediante tt-metal, ttNN y tt-forge.

## Casos de uso

- Inferencia de texto en NPU Tensix: desplegar Gemma-4-31B en placas Tenstorrent Blackhole o Wormhole usando tensix-runner, aprovechando el formato empaquetado para carga directa en tiles.
- Escenarios con restriccion energetica: el perfil BFP4 consume 71,7 W en decodificacion sobre Blackhole, adecuado para entornos donde el presupuesto de potencia es critico.
- Servicio de continuacion de texto y generacion larga: el modelo pretrained sirve para tareas de autocompletado, redaccion asistida o generacion de documentacion con prompts de texto.
- Evaluacion de precision de cuantizacion: usar las metricas KL publicadas para comparar el impacto de BFP4 frente a BFP8 en pipelines propios antes de comprometerse con un formato.
- Investigacion en aceleradores alternativos: banco de pruebas para estudiar latencia (prefill pp512 de 1.079-1.232 tok/s) y throughput de decodificacion (9,8-12,2 tok/s) en hardware no-GPU.
- Integracion en pipelines de transformers: cargar la carpeta bfp8 con AutoModelForCausalLM en bfloat16 para validacion cruzada de pesos o para prototipado en GPU antes de portar a Tensix.
- Despliegue en entornos con memoria limitada: la variante BFP4 empaquetada ocupa 27,5 GB, lo que reduce los requisitos de almacenamiento frente al modelo base.

## Benchmarks y rendimiento

Calidad de cuantizacion (KL medio frente a bf16 sobre 8.184 posiciones, ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---:|---:|
| BFP4 (bfp4/) | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 23,534 | 0,02813 |
| BFP4 empaquetado (bfp4-packed/) | Igual que bfp4/ en tiles Tensix | 27,537 | 0,02813 |
| BFP8 (bfp8/) | Atencion y MLP bfloat8_b; resto bf16 | 33,938 | 0,00154 |
| BFP8 empaquetado (bfp8-packed/) | Igual que bfp8/ en tiles Tensix | 37,941 | 0,00154 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, batch 1, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 (bfp4/) | 1.079 | 474,5 | 9,8 | 9,4 | 71,7 |
| BFP8 (bfp8/) | 1.232 | 415,5 | 12,2 | 11,6 | 128,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica directamente; el modelo esta pensado para NPUs Tensix. El tamano en disco oscila entre 23,5 GB (BFP4) y 37,9 GB (BFP8 empaquetado).
- Hardware objetivo: placas Tenstorrent Wormhole y Blackhole; los benchmarks se realizaron en TT-QuietBox 2 (una chip Blackhole de una placa p300c para BFP4; dos chips en paralelo de tensor para BFP8).
- GPU de consumo: no es el destino del modelo; la carpeta bfp8 puede cargarse en GPU via transformers en bfloat16, pero requiere memoria suficiente para 31.000 millones de parametros (no disponible la cifra exacta).
- Despliegue: tensix-runner (requiere build e4361257 o posterior), tt-metal, ttNN 0.83.0 (KMD 2.12.0, firmware 19.15.0); para validacion en GPU, transformers con AutoModelForCausalLM.
- Latencia y throughput: prefill de 1.079-1.232 tok/s y decodificacion de 9,8-12,2 tok/s en Blackhole; el primer token tarda 415-475 ms con prompt de 512 tokens.
- Potencia: 71,7 W (BFP4) y 128,7 W (BFP8) durante decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs gemma-4-31B-Tenstorrent-Tensix | 31.000 M | no disponible | BFP4 / BFP8 / bf16 | Apache-2.0 | NPU Tenstorrent |
| google/gemma-4-31B | 31.000 M | no disponible | bf16 (original) | no disponible | GPU / TPU |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | Q4_K_M | no disponible | GPU / CPU |

La comparativa con alternativas equivalentes en el ecosistema Tensix no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo publicado es la version pretrained: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional sin un post-entrenamiento adicional.
- La torre de vision no se ejecuta en el dispositivo Tensix; en NPU solo se admiten prompts de texto.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,02813 frente a bf16, notablemente superior a la de BFP8 (0,00154); puede degradar tareas sensibles a la precision.
- Los benchmarks de calidad se limitan a 8.184 posiciones de ingles y coreano; no hay evaluacion en castellano ni en otras lenguas.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto especificas de esta cuantizacion.
- La licencia Apache-2.0 se aplica a estos pesos, pero conviene verificar las condiciones del modelo base google/gemma-4-31B para uso comercial.
- Requiere versiones concretas de tensix-runner, tt-metal y firmware; la incompatibilidad de versiones puede impedir la carga de los formatos empaquetados.
- El rendimiento medido corresponde a batch 1 y decodificacion sin MTP; el throughput en produccion con lotes mayores no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Paper de referencia: arxiv:2607.02770
