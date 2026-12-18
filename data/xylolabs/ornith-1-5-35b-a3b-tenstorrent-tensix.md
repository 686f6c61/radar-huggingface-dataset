# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix es una cuantizacion especializada del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs, pensada para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). Se trata de un decodificador de texto derivado de la familia Qwen3.5 (componentes heredados bajo Apache 2.0) con arquitectura Mixture-of-Experts: 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token.

El modelo original combina capacidades multimodales (vision) y multi-token prediction (MTP), pero esta variante elimina los pesos de vision y los pesos de MTP, desactivando el drafting. El objetivo es ofrecer una version compacta (21,2 GB empaquetados) optimizada para el formato de tiles de Tensix con cuantizacion de bloque (block floating point), de modo que pueda ejecutarse en hardware Tenstorrent mediante el runtime tensix-runner y la libreria ttnn.

Es relevante porque demuestra un flujo de cuantizacion especifico para NPUs de Tenstorrent con perdida de calidad medida (KL medio de 0,058 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano), ademas de metricas de rendimiento y consumo energetico en un chip Blackhole p300c. La licencia heredada es MIT, con componentes Qwen3.5 bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (decodificador de texto; derivado de Qwen3.5) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | A3B (aproximadamente 3.000 millones activos por token, segun el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atencion, expertos compartidos, LM head), BF16 para el resto; almacenado en tiles Tensix |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | MIT (modelo base); componentes Qwen3.5 heredados bajo Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`text-bfp4-packed/`) |
| Tamano del repo | 21,2 GB |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B |
| Relacion con el modelo base | Cuantizado |
| Hardware objetivo | Tenstorrent Tensix (Blackhole, Wormhole) via tt-metal / ttnn |
| Descargas / likes | 94 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-11-12 / 2026-12-16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts heredado de la familia Qwen3.5, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (denominacion A3B). Los pesos se reorganizan y cuantizan en formato de bloque (block floating point) compatible con las unidades Tensix: los expertos enrutados usan `bfloat4_b`, mientras que la atencion, los expertos compartidos y el LM head usan `bfloat8_b`, y el resto de tensores permanecen en BF16. Los tensores se almacenan como tiles Tensix, lo que permite cargarlos directamente en el runtime.

Esta variante es solo texto: se han omitido los pesos de vision y los pesos de MTP, y el drafting (decodificacion especulativa multi-token) queda desactivado. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realizo con la herramienta tensix-bfp-gptq (metodo GPTQ aplicado a block floating point), y la perdida de calidad se midio con KL medio frente a BF16 sobre 8.188 posiciones de texto crudo en ingles y coreano, obteniendo 0,058006 para el paquete `text-bfp4-packed/`.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5 (no se documentan capacidades especificas en esta ficha).
- Decodificacion trazada (traced decode) en tensix-runner, que coincide con decodificacion eager en 32 de 32 tokens greedy.
- Ejecucion en un unico chip Tenstorrent Blackhole p300c con batch 1.
- Capacidades multimodales (vision) desactivadas en esta variante: los pesos de vision se han omitido.
- Multi-token prediction (MTP) y drafting desactivados.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: el modelo esta empaquetado en tiles Tensix y se carga directamente con tensix-runner, por lo que encaja en despliegues sobre Blackhole o Wormhole sin conversion adicional.
- Servicio de generacion de texto en ingles y coreano: el modelo soporta ambos idiomas y la cuantizacion se valido precisamente sobre texto crudo en esas dos lenguas (KL medio 0,058).
- Despliegues con restricciones de consumo energetico: en un chip Blackhole p300c a 180 W TDP se midieron 63,7 W de consumo y 0,796 J/token en decodificacion sostenida, lo que lo hace adecuado para entornos con presupuesto termico ajustado.
- Evaluacion de pipelines de cuantizacion: el paquete sirve como referencia reproducible para comparar block floating point (`bfloat4_b`/`bfloat8_b`) frente a BF16 usando BENCHMARKS.md y la herramienta tensix-bfp-gptq.
- Prototipado de decodificacion de baja latencia en NPU: con 1.926,81 tok/s en prefill (pp512) y entre 71,62 y 80,12 tok/s en decodificacion (tg128), es util para cargas interactivas de batch 1 sobre un solo chip.
- Investigacion en modelos MoE de 35B en aceleradores no-GPU: permite estudiar el comportamiento de un MoE grande (35B totales, 3B activos) sobre Tensix, incluyendo el efecto de cuantizar solo los expertos enrutados a 4 bits.
- Integracion en aplicaciones de texto que no requieren vision ni decodificacion especulativa: al eliminar los pesos de vision y MTP, el paquete reduce el tamano a 21,2 GB y simplifica el pipeline de inferencia.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`, `--kernels` en `02d7470`):

| Metrica | Valor |
|---|---|
| Chips | 1 |
| pp512 (tok/s) | 1.926,81 |
| tg128 d=0 (tok/s) | 73,79 |
| tg128 d=4096 (tok/s) | 71,62 |
| Decodificacion sostenida (tok/s) | 80,12 |
| Potencia (W) | 63,7 |
| Energia (J/token) | 0,796 |
| KL medio frente a BF16 | 0,058006 (8.188 posiciones, en y ko) |
| Coincidencia traced vs eager | 32/32 tokens greedy |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole, Wormhole). No es un paquete GGUF ni safetensors estandar para GPU.
- Tamano en disco: 21,2 GB empaquetados (`text-bfp4-packed/`).
- VRAM/VRAM equivalente: no disponible; el modelo esta pensado para memoria de Tensix, no para GPU convencional.
- GPU recomendadas: no aplica; no se documenta ejecucion en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el formato de tiles Tensix no es directamente cargable en GPUs de consumo.
- Opciones de despliegue: tensix-runner (`ce67aea` o posterior) para carga directa; `python -m tensix_bfp.packed unpack` (tensix-bfp-gptq) para desempaquetar tiles a BF16.
- Latencia y throughput: 1.926,81 tok/s en prefill (pp512); 71,62-80,12 tok/s en decodificacion; 63,7 W y 0,796 J/token en un chip Blackhole p300c.
- Nota: el modelo no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix (este) | 35B totales, ~3B activos (MoE) | no disponible | Tiles Tensix (bfp4/bfp8), Tenstorrent | MIT (base), Apache 2.0 (Qwen3.5) | Hugging Face, 94 descargas |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales, ~3B activos (MoE) | no disponible | Safetensors (BF16 probable), incluye vision y MTP | MIT | Hugging Face |
| Familia Qwen3.5 (componentes heredados) | no disponible | no disponible | Safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: los pesos de vision y de MTP se han omitido, por lo que no hay capacidades multimodales ni decodificacion especulativa multi-token.
- Idiomas limitados a ingles y coreano; no se documenta soporte para castellano ni otros idiomas.
- La cuantizacion introduce una perdida medible de calidad: KL medio de 0,058006 frente a BF16 sobre 8.188 posiciones; no se han publicado evaluaciones de calidad tipo MMLU, HumanEval o GSM8K para esta variante.
- Compatibilidad restringida a hardware Tenstorrent Tensix; no es ejecutable directamente en GPUs convencionales ni en runtimes estandar como vLLM, llama.cpp, Ollama o TGI.
- El rendimiento reportado es con batch 1 y MTP desactivado; no hay datos para batch mayor ni para configuraciones multi-chip.
- Licencia MIT para el modelo base, pero los componentes Qwen3.5 heredados mantienen Apache 2.0 y copyright de Alibaba Cloud; revisar NOTICE y UPSTREAM_QWEN_LICENSE antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion no evaluado en la informacion disponible; como cualquier modelo generativo de texto, puede producir contenido incorrecto.
- Sesgos conocidos no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio del modelo)
- Licencia del modelo base: LICENSE (en el repositorio del modelo)
- Licencia Qwen heredada: UPSTREAM_QWEN_LICENSE (en el repositorio del modelo)
- Avisos de herencia y cambios: NOTICE (en el repositorio del modelo)
