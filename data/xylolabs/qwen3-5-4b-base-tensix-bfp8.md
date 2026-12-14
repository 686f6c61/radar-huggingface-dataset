# Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8

## Resumen

Qwen3.5-4B-Base-Tensix-BFP8 es una cuantizacion de los pesos de Qwen/Qwen3.5-4B-Base realizada por Xylolabs para su ejecucion en NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversion de formato: los pesos originales en bf16 se almacenan como bloques de coma flotante de 8 bits (bfloat8_b) empaquetados en tiles Tensix, lo que reduce el peso en disco de los aproximadamente 9,3 GB del repositorio a una carpeta `bfp8-packed/` de 7,258 GB.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal de la familia Qwen3.5 sobre hardware de Tenstorrent en lugar de GPU, con una perdida de calidad medida y documentada (KL medio de 0,00072 frente a BF16 sobre 8.188 posiciones de texto en ingles y coreano). El modelo base es un transformer de 4B parametros con capacidades de imagen-texto, y esta version conserva esa naturaleza multimodal en los pesos, aunque el runtime actual solo ejecuta texto.

La ficha describe tanto el artefacto cuantizado como el modelo subyacente. Conviene tener presente que el pipeline declarado es image-text-to-text y que la licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, con atencion, MLP y capas DeltaNet) |
| Parametros totales | 4B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4), block floating point empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (el conjunto de evaluacion KL incluye ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B-Base, un transformer preentrenado de 4B parametros desarrollado por Qwen (Alibaba). La model card upstream menciona capas de atencion, MLP y DeltaNet, lo que sugiere una arquitectura hibrida con componentes de atencion lineal o estado recurrente, aunque no se detalla la proporcion ni el mecanismo exacto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; el modelo base es explicitamente "pre-trained only" y esta pensado para fine-tuning e investigacion, no para interaccion directa.

La innovacion de esta publicacion es la cuantizacion BFP8/BFP4 con empaquetado en tiles Tensix. Los pesos de atencion, DeltaNet y MLP se almacenan en bfloat8_b (o bfloat4_b en la variante BFP4), mientras que el resto de tensores permanece en bf16 o float32. La carpeta empaquetada contiene valores identicos a la rejilla sin empaquetar salvo el signo del cero (-0.0 se carga como +0.0). La evaluacion de la perdida se hizo con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y modelado de lenguaje sobre el modelo base Qwen3.5.
- Capacidades multimodales imagen-texto declaradas en el pipeline del modelo base.
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3.5.
- Soporte de plantilla de chat con tokens de control (`<|im_start|>`, `<|im_end|>`) para PEFT tipo LoRA.
- Capacidades multilingues: no documentadas en esta ficha; la evaluacion KL cubre ingles y coreano.
- No se confirma soporte de tool calling, agentes o modo thinking en la informacion disponible.
- En el runtime Tensix actual solo se ejecuta texto; la torre de vision no funciona en dispositivo.

## Casos de uso

- Inferencia en NPU Tenstorrent: desplegar un modelo de 4B en Wormhole o Blackhole sin GPU, usando `tensix-runner` para cargar los tiles empaquetados y obtener respuestas de texto.
- Investigacion en cuantizacion: comparar la perdida KL de BFP8 (0,00072) y BFP4 (0,03398) frente a BF16 sobre corpus controlados, como base para estudiar block floating point en aceleradores.
- Fine-tuning con LoRA: partir del checkpoint desempaquetado a bf16 con `tensix_bfp.packed` y aplicar PEFT aprovechando los tokens de control ya entrenados.
- Evaluacion de hardware: usar las metricas de prefill (4.388 tok/s en pp512) y decode (22,1 tok/s en tg128) como referencia para dimensionar despliegues en TT-QuietBox 2.
- Prototipado de asistentes de texto en entornos con restricciones de consumo energetico, dado el consumo medido de 56,9 W en decode sobre un chip Blackhole.
- Generacion de codigo y matematicas basicas en pipelines internos, siempre que se valide la calidad tras la cuantizacion BFP8.
- Experimentos de investigacion con modelos preentrenados: usar el checkpoint como base para in-context learning sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Rendimiento en un chip Blackhole de una placa p300c, batch 1, decode eager sin MTP, relojes de fabrica, media de 3 ejecuciones con `tensix-runner` sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0):

| Metrica | BFP8 (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 4.388 |
| Primer token, prompt de 512 tokens (ms) | 116,7 |
| Decode tg128 (tok/s) | 22,1 |
| Decode a profundidad 4096 (tok/s) | 27,3 |
| Potencia en decode (W) | 56,9 |

Calidad de cuantizacion (KL medio frente a BF16 sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano):

| Formato | Tamano empaquetado (GB) | KL medio |
|---|---|---|
| BFP4 | 5,476 | 0,03398 |
| BFP8 | 7,258 | 0,00072 |

En dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 16 y 31 presentan PCC de al menos 0,99998. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent, familias Wormhole y Blackhole. No esta pensado para GPU convencional en su formato empaquetado.
- VRAM: no aplica; el modelo se ejecuta en memoria de la NPU. El tamano empaquetado es de 7,258 GB (BFP8) y 5,476 GB (BFP4).
- GPU recomendadas: no disponible para el formato Tensix. Para el checkpoint desempaquetado a bf16 puede usarse cualquier GPU con memoria suficiente para 4B parametros en bf16, aunque no se documenta.
- Cabe en consumer GPU: solo tras desempaquetar a bf16; el artefacto original requiere hardware Tenstorrent.
- Opciones de despliegue: `tensix-runner` (version e4361257 o posterior) para Tensix; `tensix_bfp.packed` para desempaquetar a bf16 y usar con transformers, vLLM o SGLang.
- Latencia y throughput: primer token en 116,7 ms con prompt de 512 tokens; decode de 22,1 tok/s a 128 tokens y 27,3 tok/s a profundidad 4096 en un chip Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-Tensix-BFP8 (este) | 4B | no disponible | Tiles Tensix BFP8 | Apache 2.0 | NPU Tensix |
| Qwen3.5-4B-Base-Tensix-BFP4 (mismo autor) | 4B | no disponible | Tiles Tensix BFP4 | Apache 2.0 | NPU Tensix |
| Qwen/Qwen3.5-4B-Base (original) | 4B | no disponible | safetensors bf16 | Apache 2.0 | GPU/CPU |

La comparacion con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Frente al modelo base, la variante BFP8 reduce el peso a 7,258 GB con una perdida KL de 0,00072, mientras que BFP4 baja a 5,476 GB con KL de 0,03398.

## Limitaciones y advertencias

- La torre de vision no se ejecuta en dispositivo; solo hay soporte de texto en el runtime actual.
- El modelo base es preentrenado y no esta alineado para dialogo directo; requiere fine-tuning o plantillas adecuadas.
- La cuantizacion BFP4 introduce una perdida de calidad medible (KL 0,03398), muy superior a la de BFP8; no se recomienda para tareas sensibles sin validacion.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica completa.
- Requiere `tensix-runner` e4361257 o posterior y TT-NN 0.83.0; versiones anteriores pueden fallar al cargar los tiles.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene revisar el fichero NOTICE por los cambios introducidos respecto al modelo base.
- La evaluacion de calidad se limita a texto en ingles y coreano; el rendimiento en castellano no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Model card upstream: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8/blob/main/BENCHMARKS.md
