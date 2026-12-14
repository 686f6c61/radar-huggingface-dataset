# Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix

## Resumen

Qwen3.5-9B-Base-Tenstorrent-Tensix es una distribucion cuantizada del modelo base Qwen3.5-9B-Base de Alibaba Qwen, adaptada por Xylolabs para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la naturaleza multimodal del original (pipeline image-text-to-text, con torre de vision), pero los pesos se han convertido a formatos de bloque de coma flotante (block floating point, BFP) propios del ecosistema Tensix: bfloat4_b y bfloat8_b, almacenados como tiles nativos de TT-NN.

La relevancia de esta ficha no esta en el modelo linguistico en si, sino en el trabajo de cuantizacion y empaquetado para hardware no-GPU. Xylolabs publica dos variantes empaquetadas: BFP4 (9,377 GB) y BFP8 (12,833 GB), ambas cargables mediante la herramienta tensix-runner sobre la pila TT-Metal/TT-NN. La cuantizacion se valido midiendo la divergencia KL respecto a BF16 sobre 8.188 posiciones de texto en ingles y coreano.

El modelo base Qwen3.5-9B-Base es un transformer preentrenado de 9.000 millones de parametros con capacidades multimodales, pensado para fine-tuning, experimentos de in-context learning e investigacion. Esta distribucion concreta esta orientada a inferencia en NPU Tenstorrent y no sustituye al checkpoint original para uso en GPU o CPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), derivado de Qwen3.5; incluye modulos DeltaNet segun la model card |
| Parametros totales | 9B (heredados del modelo base Qwen3.5-9B-Base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion, MLP y DeltaNet excepto a/b; bfloat8_b en DeltaNet a/b; resto bf16/float32); BFP8 (bfloat8_b en atencion, DeltaNet y MLP; resto bf16/float32) |
| Idiomas soportados | no disponible (la validacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); convertible a bf16 para Transformers mediante `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo base es un transformer preentrenado de 9B parametros de la familia Qwen3.5, con soporte multimodal (image-text-to-text). La model card de Xylolabs menciona explicitamente modulos DeltaNet dentro de la red, sobre los que aplica cuantizacion diferenciada: en BFP4, las partes a/b de DeltaNet se mantienen en bfloat8_b mientras el resto de DeltaNet, atencion y MLP usan bfloat4_b. El resto de tensores permanece en bf16 o float32.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La innovacion tecnica de esta distribucion es el pipeline de cuantizacion BFP con empaquetado en tiles Tensix, junto con la validacion mediante divergencia KL (0,02453 para BFP4 y 0,00064 para BFP8 frente a BF16), con un limite de tolerancia de 1,5 veces la referencia Q4_K_M. Los pesos empaquetados son identicos a la rejilla sin empaquetar salvo por el signo del cero (-0,0 se carga como +0,0).

## Capacidades

- Generacion de texto y modelado de lenguaje sobre el checkpoint base preentrenado.
- Capacidades multimodales heredadas (image-text-to-text); la torre de vision no esta operativa en el dispositivo Tenstorrent segun la model card.
- Razonamiento y conocimiento general propios de un modelo base de 9B (sin ajuste instructivo en esta variante).
- Soporte de plantilla de chat con tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir PEFT tipo LoRA eficiente.
- Inferencia en NPU Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- No se documenta soporte de tool calling, agentes ni modo thinking en la informacion disponible.
- Capacidades multilingues: no documentadas; la evaluacion de cuantizacion cubre ingles y coreano.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar el modelo en placas Blackhole (por ejemplo TT-QuietBox 2) o Wormhole para inferencia de texto sin depender de GPU NVIDIA, usando tensix-runner y la pila TT-NN.
- Evaluacion de cuantizacion BFP: comparar BFP4 y BFP8 frente a BF16 midiendo divergencia KL sobre corpus de referencia, util para decidir el compromiso entre tamano (9,4 GB frente a 12,8 GB) y fidelidad.
- Investigacion en eficiencia energetica: la model card reporta 56,0 W (BFP4) y 62,1 W (BFP8) en decodificacion, lo que permite estudios de consumo por token en NPU.
- Base para fine-tuning: al ser un checkpoint base con tokens de control de chat, sirve como punto de partida para LoRA/PEFT antes de volver a cuantizar para Tensix.
- Experimentos de in-context learning: uso previsto declarado por el autor del modelo base, con prompts largos y ejemplos en contexto.
- Prototipado de pipelines multimodales en el host: desempaquetar a bf16 y ejecutar con Transformers para validar comportamiento antes de portar a la NPU (la vision no corre en dispositivo).
- Benchmarking de serving en NPU: medir prefill (3.265 tok/s en pp512 con BFP4) y decodificacion (19,1 tok/s en tg128) para dimensionar aplicaciones de batch 1.

## Benchmarks y rendimiento

Rendimiento en un chip Blackhole de una placa p300c, batch 1, decodificacion eager sin MTP, relojes de fabrica, media de 3 ejecuciones con tensix-runner `580d273` sobre TT-NN 0.83.0:

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 3.265 | 3.253 |
| Primer token, prompt de 512 tokens (ms) | 156,8 | 157,4 |
| Decodificacion tg128 (tok/s) | 19,1 | 20,7 |
| Decodificacion a profundidad 4096 (tok/s) | 19,0 | 20,5 |
| Potencia en decodificacion (W) | 56,0 | 62,1 |
| Tamano empaquetado (GB) | 9,377 | 12,833 |
| KL media frente a BF16 | 0,02453 | 0,00064 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card indica que en dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos y que las capas 0, 16 y 31 alcanzan PCC de al menos 0,99999.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; las cifras publicadas corresponden a un chip Blackhole de una placa p300c (TT-QuietBox 2).
- Memoria: los pesos empaquetados ocupan 9,377 GB (BFP4) y 12,833 GB (BFP8); se requiere memoria del dispositivo suficiente para el checkpoint mas estados de ejecucion (no se detalla el overhead).
- No esta pensado para GPU consumer ni CPU: los pesos son tiles Tensix y necesitan tensix-runner (`e4361257` o posterior) sobre TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0).
- Despliegue alternativo: desempaquetar a bf16 con `tensix_bfp.packed` y cargar en Transformers; en ese caso aplican los requisitos habituales de un modelo de 9B en bf16 (del orden de 18 GB de VRAM, estimacion no confirmada en la informacion).
- Throughput medido: 19,1 tok/s (BFP4) y 20,7 tok/s (BFP8) en decodificacion; prefill de aproximadamente 3.260 tok/s.
- Consumo medido en decodificacion: 56,0 W (BFP4) y 62,1 W (BFP8).
- Solo texto en dispositivo: la torre de vision aun no se ejecuta en la NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-Tenstorrent-Tensix (BFP4/BFP8) | 9B | no disponible | Tiles Tensix para NPU Tenstorrent | Apache 2.0 | Cuantizacion BFP validada por KL; 19-21 tok/s en Blackhole |
| Qwen/Qwen3.5-9B-Base (original) | 9B | no disponible | Safetensors bf16; GPU/CPU con Transformers, vLLM, SGLang | Apache 2.0 | Referencia de calidad; no ejecutable en Tensix sin conversion |
| Otros checkpoints cuantizados de la familia Qwen3.5 (GGUF, AWQ, GPTQ) | 9B | no disponible | GGUF/AWQ/GPTQ para GPU/CPU | segun autor | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo con alternativas; la comparacion disponible es de formato, hardware y fidelidad de cuantizacion.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no ajustado para instrucciones: no se recomienda su interaccion directa sin fine-tuning.
- La torre de vision no funciona en el dispositivo Tenstorrent; solo se admiten prompts de texto en la NPU.
- Dependencia fuerte de un stack concreto: tensix-runner `e4361257` o posterior y TT-NN 0.83.0; versiones distintas pueden no cargar los tiles empaquetados.
- La cuantizacion BFP4 introduce divergencia respecto a BF16 (KL 0,02453), aceptable segun el criterio del autor pero no nula; BFP8 es mas fiel (KL 0,00064) a costa de mayor tamano y consumo.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 9B; no se documentan evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no declarados; la validacion cubre solo ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones se documentan en `NOTICE`; conviene revisarlo antes de redistribuir.
- Las cifras de rendimiento corresponden a batch 1 y un unico chip Blackhole; no extrapolables a otros despliegues sin medir.
- Repositorio con 126 descargas y 0 likes: ecosistema pequeno, menor soporte comunitario y mayor riesgo de cambios de formato (ya se retiraron las carpetas sin empaquetar el 2026-12-12).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- README del modelo base (version fijada): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Version de tensix-runner usada en benchmarks: https://github.com/XylolabsInc/tensix-runner/tree/580d2730a6b212a8a3a657db86a418c176660030
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Qwen Chat: https://chat.qwen.ai
