# Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es una cuantizacion de los pesos de mistralai/Ministral-3-14B-Instruct-2512-BF16 realizada por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo conserva la torre de texto del Ministral 3 14B Instruct y elimina la torre de vision y su proyector, de modo que el artefacto resultante es un modelo exclusivamente de generacion de texto.

La cuantizacion emplea formatos de bloque BFP (block floating point) propios de Tensix: en la variante text-bfp4-packed, las capas MLP usan bfloat4_b, la atencion usa bfloat8_b y el resto permanece en bf16, con un tamano empaquetado de 10,593 GB. Existe tambien una variante text-bfp8-packed (atencion y MLP en bfloat8_b, resto en bf16) de 15,627 GB. Ambas se distribuyen como ficheros safetensors con tiles empaquetados para tt-metal y pueden desempaquetarse a una rejilla BF16 compatible con Transformers.

Su relevancia radica en que permite ejecutar un modelo de 14B parametros en NPUs Tenstorrent con requisitos de memoria reducidos y una divergencia controlada respecto al original en BF16 (KL medio de 0,01849 para BFP4 y 0,00046 para BFP8 sobre 12.104 posiciones de texto en ingles y coreano). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral-3-14B-Instruct-2512; solo torre de texto, sin vision) |
| Parametros totales | 14B (segun el nombre del modelo base; no verificado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b + atencion bfloat8_b + resto bf16) y BFP8 (atencion y MLP bfloat8_b + resto bf16) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tiles empaquetados para Tensix; desempaquetables a rejilla BF16) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ, segun la referencia al repositorio tensix-bfp-gptq) del checkpoint BF16 de Ministral-3-14B-Instruct-2512. No se ha reentrenado: los pesos proceden del modelo base y se transforman a formatos de bloque BFP especificos de Tensix. La torre de vision y el proyector multimodal del modelo original se han eliminado, por lo que el resultado es un modelo de texto puro.

La cuantizacion distingue por tipo de capa: en la variante BFP4 las capas MLP se almacenan en bfloat4_b y la atencion en bfloat8_b; en la variante BFP8 ambas usan bfloat8_b. El resto de tensores permanece en bf16. Los pesos se empaquetan en tiles para su carga directa en tt-metal/ttnn y pueden desempaquetarse mediante `python -m tensix_bfp.packed unpack` a una rejilla BF16 utilizable con Transformers. La evaluacion de fidelidad se realizo con KL medio frente a BF16 sobre 12.104 posiciones de WikiText-2 (ingles) y Wikipedia en coreano, en texto plano y con plantilla de chat, con un limite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto en 11 idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Razonamiento y generacion de codigo heredados del modelo base Instruct (no se detallan capacidades especificas en la model card).
- Soporte de plantilla de chat (la evaluacion KL incluye texto con chat template).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge.
- Sin capacidades de vision: la torre de vision y el proyector han sido eliminados en esta exportacion.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en NPUs Tenstorrent: el modelo esta empaquetado para cargarse directamente en Wormhole y Blackhole con tt-metal v0.81.1, lo que permite desplegar un 14B Instruct en hardware Tensix sin conversion adicional.
- Servicio de generacion de texto en produccion sobre TT-QuietBox 2: con la variante BFP8 se miden 2.937 tok/s de prefill (pp512) y 20,4 tok/s de decode (tg128) a batch 1, adecuado para cargas interactivas de un solo usuario o baja concurrencia.
- Asistentes conversacionales multilingues: el modelo cubre 11 idiomas, incluidos espanol, frances, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe, con plantilla de chat.
- Evaluacion de impacto de cuantizacion: las dos variantes (BFP4 y BFP8) permiten comparar en el mismo hardware el compromiso entre memoria (10,593 GB frente a 15,627 GB) y fidelidad (KL 0,01849 frente a 0,00046).
- Prototipado en Transformers: tras desempaquetar los tiles a rejilla BF16 con `tensix_bfp.packed unpack`, los pesos pueden cargarse en el stack de Transformers para pruebas fuera de Tensix.
- Despliegue con restricciones de memoria: la variante BFP4 reduce el peso empaquetado a 10,593 GB, lo que facilita ejecutar el modelo en configuraciones de NPU con presupuesto de memoria ajustado.
- Generacion de codigo y tareas instruct generales: al derivar de un modelo Instruct de 14B, puede emplearse en tareas de generacion y transformacion de texto, aunque no se documentan capacidades especificas en la model card.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decode trazado sin MTP, tensix-runner 5fd3503 sobre TT-NN 0.83.0):

| Metrica | text-BFP8 |
|---|---|
| Prefill pp512 (tok/s) | 2.937 |
| Primer token, prompt de 512 tokens (ms) | 174,3 |
| Decode tg128 (tok/s) | 20,4 |
| Decode a profundidad 4096 (tok/s) | 19,6 |
| Potencia en decode (W) | 76,1 |

Fidelidad de cuantizacion (KL medio frente a BF16 sobre 12.104 posiciones):

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| text-BFP4 | 10,593 | 0,01849 |
| text-BFP8 | 15,627 | 0,00046 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica que la decodificacion greedy-32 coincide con Transformers.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (probado en Blackhole p300c, TT-QuietBox 2).
- Memoria: pesos empaquetados de 10,593 GB (BFP4) o 15,627 GB (BFP8); el repo completo ocupa 23,5 GB.
- No esta pensado para GPU consumer: los formatos bfloat4_b y bfloat8_b y el empaquetado en tiles son especificos de Tensix.
- Software: tt-metal v0.81.1 con `--use_hf_rope` (tt-transformers); la medicion de rendimiento uso TT-NN 0.83.0 y tensix-runner 5fd3503.
- Despliegue: `models/tt_transformers/demo/simple_text_demo.py --use_hf_rope` con `HF_MODEL` apuntando al directorio de pesos; descarga con `hf download` incluyendo `text-bfp4-packed/*`.
- Uso alternativo en Transformers tras desempaquetar a rejilla BF16 (requiere VRAM equivalente a un modelo 14B en BF16, no cuantificado en el repo).
- Latencia y throughput medidos: 174,3 ms hasta el primer token con prompt de 512 tokens; 20,4 tok/s en decode a batch 1; 76,1 W de consumo en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B Tensix BFP4 | 14B | no disponible | BFP4/BFP8 Tensix | Apache 2.0 | NPU Tenstorrent |
| Xylolabs Ministral-3-14B Tensix BFP8 | 14B | no disponible | BFP8 Tensix | Apache 2.0 | NPU Tenstorrent |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | BF16 | Apache 2.0 | GPU/NPU genericos |
| Ministral 14B en Q4_K_M (referencia citada) | 14B | no disponible | GGUF Q4_K_M | Apache 2.0 | CPU/GPU |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks de calidad para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Modelo solo de texto: la torre de vision y el proyector del Ministral-3 original han sido eliminados, por lo que no admite entradas de imagen.
- Dependencia de hardware: los pesos estan empaquetados en tiles Tensix y no se cargan directamente en GPUs o en Transformers sin desempaquetar a BF16.
- Divergencia por cuantizacion: la variante BFP4 presenta un KL medio de 0,01849 frente a BF16, unas 40 veces mayor que BFP8 (0,00046); en tareas sensibles a precision puede ser preferible BFP8.
- La evaluacion de fidelidad cubre solo ingles y coreano (12.104 posiciones); no hay datos para el resto de idiomas declarados.
- No se han publicado resultados de benchmarks de calidad ni datos de sesgo o alucinacion en la informacion disponible.
- Restriccion de licencia heredada: el modelo base exige no usar el modelo de forma que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros del repo no esta verificado; el tamano de 14B procede del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio del modelo)
- Aviso legal: ./NOTICE (en el repositorio del modelo)
