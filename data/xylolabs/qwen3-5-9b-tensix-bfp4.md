# Xylolabs/Qwen3.5-9B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-9B-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen/Qwen3.5-9B de Qwen Team, adaptada especificamente para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs y no modifica la licencia original: Apache 2.0. El modelo base pertenece a la familia Qwen3.5, orientada a agentes multimodales nativos, y el pipeline declarado es image-text-to-text, aunque en esta version el vision tower no se ejecuta todavia en el dispositivo.

El interes de esta ficha no esta en el modelo de lenguaje en si, sino en el formato de cuantizacion: block floating point de 4 bits (bfloat4_b) aplicado a las capas de atencion, DeltaNet y MLP, manteniendo el resto en bf16 o float32. Los pesos se almacenan como tiles de Tensix en lugar de safetensors convencionales, lo que obliga a usar el runtime tensix-runner o a desempaquetarlos a bf16 para Transformers. El repositorio ocupa 16,7 GB e incluye tanto la variante BFP4 (9,374 GB empaquetada) como la BFP8 (12,833 GB).

La relevancia es doble: por un lado demuestra que un modelo de 9B puede servirse en hardware no-GPU con un coste de calidad medido (KL medio de 0,03473 frente a BF16 en BFP4); por otro, expone las limitaciones actuales de este tipo de port, como la ausencia de decodificacion especulativa (MTP) y de soporte de vision en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5; incluye capas DeltaNet segun la model card) |
| Parametros totales | no disponible (el nombre indica 9B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion, DeltaNet y MLP; resto bf16/float32 |
| Idiomas soportados | no disponible (los datos de calibracion KL cubren ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetables a bf16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 descrita en el blog del Qwen Team como orientada a "agentes multimodales nativos". La model card de esta cuantizacion menciona explicitamente capas de atencion, DeltaNet y MLP como los bloques afectados por la cuantizacion, lo que sugiere una arquitectura hibrida con componentes de atencion lineal tipo DeltaNet junto a atencion clasica. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El trabajo de Xylolabs es de cuantizacion post-entrenamiento con block floating point, no de entrenamiento. La calibracion se evalua mediante divergencia KL sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. Los pesos empaquetados son identicos a la rejilla desempaquetada salvo por el signo del cero (-0.0 se carga como +0.0). Requiere tensix-runner e4361257 o posterior.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Qwen3.5-9B.
- Capacidad multimodal image-text-to-text declarada en el pipeline, aunque el vision tower no se ejecuta todavia en el dispositivo Tensix.
- Soporte de plantilla de chat (la evaluacion KL incluye prompts con chat template).
- Capacidades de codigo, matematicas y tool calling: no documentadas en la informacion disponible para esta cuantizacion; deben asumirse las del modelo base, sin verificacion en este port.
- Multilingue: no disponible; la calibracion cubre ingles y coreano.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: el caso principal es servir Qwen3.5-9B sobre tarjetas Wormhole o Blackhole (por ejemplo TT-QuietBox 2) sin GPU, usando tensix-runner con los pesos empaquetados.
- Despliegue de bajo consumo: con 52 W de potencia de decodificacion en BFP4 sobre un chip Blackhole, encaja en escenarios donde el consumo energetico es critico (edge industrial, laboratorios con suministro limitado).
- Evaluacion de cuantizacion BFP4: util como referencia para medir el impacto de bfloat4_b en modelos multimodales, comparando la KL de 0,03473 frente a BFP8 (0,00074).
- Prototipado de pipelines de chat en ingles y coreano: la calibracion cubre ambos idiomas, por lo que es razonable para demos conversacionales en esos idiomas.
- Investigacion en aceleradores no-GPU: sirve para estudiar el rendimiento de prefill (3.267 tok/s en pp512) y decode (20,3 tok/s en tg128) en arquitecturas Tensix.
- Generacion de texto por lotes de tamano 1: las metricas publicadas son con batch 1, adecuadas para asistentes interactivos de un solo usuario.
- Extraccion de pesos para Transformers: el desempaquetado a bf16 permite reutilizar el modelo en entornos estandar cuando no se dispone de hardware Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decode eager sin MTP, relojes de fabrica, media de 3 ejecuciones):

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 3.267 | 3.282 |
| Primer token, prompt de 512 tokens (ms) | 156,7 | 156,0 |
| Decode tg128 (tok/s) | 20,3 | 22,7 |
| Decode a profundidad 4096 (tok/s) | 18,8 | 22,6 |
| Potencia de decodificacion (W) | 52,0 | 60,9 |
| KL medio a BF16 (16.312 posiciones) | 0,03473 | 0,00074 |
| Tamano empaquetado (GB) | 9,374 | 12,833 |

En el dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 16 y 31 presentan PCC de al menos 0,99999. No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole; probado en un chip p300c de TT-QuietBox 2.
- VRAM: no aplica; el modelo se ejecuta en memoria del acelerador Tensix, no en GPU.
- GPU: no soportado de forma nativa; para uso en GPU hay que desempaquetar a bf16 y cargar con Transformers, lo que requiere memoria proporcional a un modelo de 9B en bf16 (no confirmado en la informacion disponible).
- Consumer GPU: no disponible; el formato empaquetado no es compatible con llama.cpp, Ollama ni vLLM.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para los pesos empaquetados; tensix-bfp-gptq (`tensix_bfp.packed unpack`) para convertirlos a bf16 y usar Transformers.
- Latencia y throughput: prefill de 3.267 tok/s (pp512) y decode de 20,3 tok/s (tg128) en BFP4 sobre Blackhole; primer token en 156,7 ms con prompt de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Tensix-BFP4 | 9B (sin verificar) | no disponible | Tiles Tensix BFP4 | Apache 2.0 | Tenstorrent Wormhole/Blackhole |
| Xylolabs Qwen3.5-9B-Tensix-BFP8 | 9B (sin verificar) | no disponible | Tiles Tensix BFP8 | Apache 2.0 | Tenstorrent Wormhole/Blackhole |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | safetensors bf16 | Apache 2.0 | GPU/CPU via Transformers |
| Cuantizaciones GGUF Q4_K_M del base | 9B | no disponible | GGUF | Apache 2.0 | CPU/GPU via llama.cpp |

La comparativa directa con otras cuantizaciones del mismo modelo base no esta disponible en la informacion proporcionada mas alla de la referencia Q4_K_M usada como umbral de KL.

## Limitaciones y advertencias

- El vision tower no funciona en el dispositivo: a pesar del pipeline image-text-to-text, solo se admiten prompts de texto en Tensix.
- Sin decodificacion especulativa (MTP): el decode es eager, lo que limita el throughput a unos 20 tok/s.
- Formato propietario: los pesos empaquetados solo cargan con tensix-runner; no son utilizables directamente en ecosistemas estandar (vLLM, llama.cpp, TGI, Ollama).
- Perdida de calidad medible: KL medio de 0,03473 en BFP4 frente a BF16, aceptable bajo el umbral de 1,5x Q4_K_M pero no despreciable.
- Cobertura de calibracion limitada a ingles y coreano; el comportamiento en castellano no esta verificado.
- Idiomas soportados no declarados oficialmente en esta ficha.
- Riesgo de alucinacion y sesgos: no documentados especificamente para esta cuantizacion; heredados del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse segun el NOTICE del repositorio.
- El recuento de parametros no esta verificado; el tamano de 9B proviene del nombre del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
