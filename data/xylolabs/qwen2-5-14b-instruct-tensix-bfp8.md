# Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-Tensix-BFP8 es una distribucion cuantizada y empaquetada en formato de tiles de Tenstorrent Tensix del modelo Qwen2.5-14B-Instruct de Alibaba Qwen. La publica Xylolabs y esta pensada para ejecutarse en aceleradores NPU Wormhole y Blackhole de Tenstorrent mediante el runtime `tensix-runner`, en lugar de sobre GPU convencionales.

El modelo resuelve un problema muy concreto: llevar un LLM de 14.000 millones de parametros a hardware no-GPU con un formato de pesos adaptado a la arquitectura Tensix. Para ello aplica cuantizacion en bloque (block floating point) con los formatos propietarios `bfloat8_b` y `bfloat4_b`, y reorganiza los pesos en tiles Tensix. El repo ofrece dos variantes: `bfp8-packed` (17,161 GB, KL media de 0,00248 frente a BF16) y `bfp4-packed` (13,764 GB, KL media de 0,10044), lo que permite elegir entre fidelidad y huella de memoria.

Es relevante ahora porque demuestra que un modelo instructivo de 14B puede ejecutarse en una sola NPU Blackhole con metricas publicadas y verificables: 2.624 tok/s de prefill pp512, 18,0 tok/s de decode tg128 y 69,2 W de consumo en decode. Ademas, incluye utilidades para desempaquetar los pesos a una rejilla BF16 safetensors compatible con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B-Instruct); pesos reorganizados en tiles Tensix |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct); recuento exacto no disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no confirmada aqui) |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` y `bfloat4_b` (variantes `bfp8-packed` y `bfp4-packed`), con capas residuales en bf16 |
| Idiomas soportados | Ingles (segun metadatos); la evaluacion KL incluye texto en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados; opcion de desempaquetar a rejilla BF16 safetensors |
| Tamano del repo | 27,8 GB |
| Tamano por variante | `bfp8-packed`: 17,161 GB; `bfp4-packed`: 13,764 GB |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole NPU |
| Runtime | `tensix-runner` (commit `e4361257` o posterior), TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0 |
| Libreria declarada | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2.5. Xylolabs no reentrena el modelo: parte de los pesos oficiales y aplica un pipeline de cuantizacion en bloque y empaquetado en tiles Tensix, documentado en el repositorio `tensix-bfp-gptq`. El esquema de cuantizacion es block floating point, con formatos `bfloat8_b` y `bfloat4_b` propios del stack TT-Metal/TT-NN.

La variante BFP8 mantiene atencion y MLP en `bfloat8_b` y el resto en bf16, con una divergencia media de KL de 0,00248 frente a BF16 sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). La variante BFP4 baja gate y up del MLP a `bfloat4_b`, atencion y down del MLP a `bfloat8_b` y el resto en bf16, con KL media de 0,10044. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

Como innovacion tecnica destacable, el paquete incluye verificacion en dispositivo: 32 tokens greedy coinciden con Transformers sobre los mismos pesos (dentro de un paso de bfloat16) y las capas 0, 24 y 47 coinciden con PCC >= 0,99995. Tambien se ofrece una herramienta de desempaquetado (`python -m tensix_bfp.packed unpack`) para volver a una rejilla BF16 safetensors utilizable con Transformers o tt-transformers.

## Capacidades

- Generacion de texto en ingles, heredada de Qwen2.5-14B-Instruct.
- Razonamiento y matematicas: capacidades propias del modelo base, no verificadas de forma independiente en esta ficha.
- Generacion de codigo: capacidades del modelo base, no verificadas aqui.
- Instrucciones y conversacion multi-turno: el sufijo Instruct indica ajuste por instrucciones, aunque no se detalla el procedimiento.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Decodificacion greedy verificada en dispositivo con coincidencia frente a Transformers.
- Desempaquetado a BF16 safetensors para uso con Transformers o tt-transformers.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPU Tenstorrent: desplegar un modelo instructivo de 14B en una sola NPU Blackhole con `tensix-runner`, aprovechando los 18,0 tok/s de decode y 69,2 W de consumo medidos; adecuado para entornos con restricciones de potencia o sin GPU.
- Prototipado en hardware no-GPU: validar pipelines de generacion de texto sobre Wormhole o Blackhole antes de portar cargas a produccion, gracias a la coincidencia verificada con Transformers en 32 tokens greedy.
- Evaluacion de cuantizacion en bloque: comparar `bfp8-packed` (KL 0,00248) frente a `bfp4-packed` (KL 0,10044) para decidir el equilibrio entre fidelidad y huella de memoria (17,161 GB frente a 13,764 GB).
- Desempaquetado e integracion con Transformers: usar `tensix_bfp.packed unpack` para obtener una rejilla BF16 safetensors y ejecutar el modelo en infraestructura GPU o CPU existente.
- Servicio de generacion de texto en ingles con presupuesto energetico ajustado: el consumo de 69,2 W en decode en Blackhole lo hace apto para despliegues con limites termicos o electricos estrictos.
- Investigacion en formatos Tensix: emplear el paquete como referencia para estudiar el empaquetado en tiles y la cuantizacion block floating point en el stack TT-Metal/TT-NN.
- Evaluacion comparativa de hardware: utilizar las metricas publicadas (prefill pp512 de 2.624 tok/s, primer token en 195,1 ms con prompt de 512 tokens, decode a profundidad 4096 de 16,6 tok/s) como linea base en pruebas de NPU.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), una chip de placa p300c, batch 1, decode sin MTP, traced decode, relojes de fabrica, media de 3 ejecuciones con `tensix-runner` (`5fd3503`) sobre TT-NN 0.83.0:

| Metrica | Xylolabs BFP8, packed (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 2.624 |
| Primer token, prompt de 512 tokens (ms) | 195,1 |
| Decode tg128 (tok/s) | 18,0 |
| Decode a profundidad 4096 (tok/s) | 16,6 |
| Potencia en decode (W) | 69,2 |

Calidad de cuantizacion (KL media frente a BF16 sobre 16.104 posiciones de ingles y coreano: WikiText-2 test y Wikipedia en coreano):

| Variante | Formatos | Tamano (GB) | KL media a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4, packed (`bfp4-packed/`) | MLP gate y up en `bfloat4_b`; atencion y MLP down en `bfloat8_b`; resto bf16 | 13,764 | 0,10044 |
| Xylolabs BFP8, packed (`bfp8-packed/`) | Atencion y MLP en `bfloat8_b`; resto bf16 | 17,161 | 0,00248 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; las metricas publicadas corresponden a una chip Blackhole de una placa p300c (TT-QuietBox 2).
- Huella de pesos: 17,161 GB para `bfp8-packed` y 13,764 GB para `bfp4-packed`; el repo completo ocupa 27,8 GB.
- VRAM en GPU: no aplica al formato empaquetado; tras desempaquetar a BF16 safetensors, el modelo base de 14B requiere del orden de decenas de GB, aunque no se proporciona una cifra exacta en la informacion disponible.
- GPU consumer: no disponible; el paquete esta orientado a NPU Tenstorrent, no a GPU.
- Opciones de despliegue: `tensix-runner` (commit `e4361257` o posterior) sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; tras desempaquetar, Transformers o tt-transformers.
- Latencia y throughput: prefill pp512 de 2.624 tok/s, primer token en 195,1 ms con prompt de 512 tokens, decode tg128 de 18,0 tok/s, decode a profundidad 4096 de 16,6 tok/s y 69,2 W en decode, todo en Blackhole con batch 1 y decode trazado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-Tensix-BFP8 | 14B | No disponible | Tiles Tensix BFP8/BFP4 para Wormhole y Blackhole | Apache 2.0 | Hugging Face, 105 descargas |
| Qwen/Qwen2.5-14B-Instruct (base) | 14B | No disponible en esta ficha | Safetensors BF16 para GPU/CPU | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-14B-Instruct (GPTQ, AWQ, GGUF) | 14B | No disponible | Formatos para GPU/CPU | Apache 2.0 | No disponible en la informacion proporcionada |

La diferencia principal frente al modelo base y a cuantizaciones convencionales es el formato: Tensix BFP8/BFP4 empaquetado en tiles para NPU Tenstorrent, con metricas de KL y rendimiento especificas de ese hardware. No se dispone de datos comparativos de rendimiento frente a otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: los metadatos declaran solo ingles; aunque la evaluacion KL incluye coreano, no hay garantia de calidad multilingue.
- Riesgo de alucinacion: inherente al modelo base Qwen2.5-14B-Instruct; no se han publicado evaluaciones de fidelidad factual en esta informacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Contexto: la longitud de contexto no se especifica en la informacion proporcionada; debe consultarse la model card del modelo base.
- Hardware: el formato empaquetado solo es utilizable en NPU Tenstorrent Wormhole y Blackhole con `tensix-runner` (commit `e4361257` o posterior), TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0; fuera de ese stack hay que desempaquetar a BF16.
- Licencia: Apache 2.0, igual que el modelo base; los cambios se documentan en `NOTICE`. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- La variante BFP4 tiene una KL media de 0,10044 frente a BF16, considerablemente mayor que la de BFP8 (0,00248), por lo que puede degradar la calidad en tareas sensibles.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir de el.
- Las metricas de rendimiento se han medido con batch 1, decode trazado, sin MTP y relojes de fabrica; no representan cargas con batching o configuraciones optimizadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Commit de referencia de tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/5fd350392f5354d3226a7308a6cccb6106af653b
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del paquete: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8/blob/main/BENCHMARKS.md
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
