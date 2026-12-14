# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix es una versión cuantizada de Qwen/Qwen3-1.7B, el modelo denso de 1.700 millones de parámetros de la familia Qwen3 desarrollada por Alibaba, adaptada específicamente para ejecutarse sobre aceleradores Tenstorrent (arquitectura Tensix). La publicación corre a cargo de Xylolabs, que ha aplicado cuantización en formato block-floating-point (BFP) con niveles bfloat4_b y bfloat8_b, empaquetando los pesos en tiles nativos de Tensix para su carga directa mediante TT-NN y el runtime tensix-runner.

El modelo resuelve un problema muy concreto: llevar un LLM moderno con modo de razonamiento a hardware no-GPU de Tenstorrent (en concreto, una placa TT-QuietBox 2 con chips Blackhole) manteniendo una fidelidad numérica verificada frente al checkpoint BF16 original. La cuantización BFP4 reduce el peso empaquetado a 2,402 GB y BFP8 a 2,758 GB, con una divergencia KL media de 0,04263 y 0,0016 respectivamente frente a BF16, lo que permite ejecutar el modelo en un único chip Blackhole con decodificación a 71 tok/s.

Es relevante ahora porque demuestra que la cuantización de bloques con exponente compartido (block-floating-point) es viable en aceleradores Tensix, un ecosistema alternativo a NVIDIA/AMD que está ganando tracción en inferencia de bajo consumo: el modelo rinde a unos 55 W en decodificación sobre un chip Blackhole.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en block-floating-point para Tensix |
| Parámetros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3 soporta contexto largo, pero la ficha no lo especifica) |
| Tipos de cuantización | BFP4 (MLP gate/up en bfloat4_b, atención y MLP down en bfloat8_b, resto bf16) y BFP8 (atención y MLP en bfloat8_b, resto bf16) |
| Idiomas soportados | No disponibles en la ficha; la evaluación KL de BFP4 cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetables a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3-1.7B, que según la model card upstream incluye soporte para alternar entre modo de razonamiento (thinking) y modo sin razonamiento dentro del mismo modelo, además de capacidades de agente y tool calling. Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento en formato block-floating-point (BFP), donde cada bloque de pesos comparte un exponente y los mantissas se almacenan con 4 o 8 bits. El reparto de precisión es asimétrico: en BFP4, las capas MLP gate y up usan bfloat4_b mientras que atención y MLP down usan bfloat8_b, dejando el resto en bf16.

Los pesos se almacenan como bytes de tile Tensix, lo que evita conversiones en tiempo de carga. La fidelidad se midió como divergencia KL media frente a BF16 sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,04263 para BFP4 y 0,0016 para BFP8. En dispositivo, 32 tokens greedy coinciden con transformers sobre los mismos pesos, y las capas 0, 14 y 27 muestran una PCC de al menos 0,99995.

## Capacidades

- Generación de texto y diálogo multi-turno, heredadas de Qwen3-1.7B.
- Modo de razonamiento (thinking) y modo directo, conmutables dentro del mismo modelo (etiquetas think en el modelo base).
- Razonamiento matemático y lógico, con mejora declarada por Qwen frente a QwQ y Qwen2.5 instruct.
- Generación de código.
- Capacidades de agente y tool calling / function calling, según la model card upstream.
- Soporte multilingüe heredado de Qwen3 (la evaluación de cuantización incluye inglés y coreano; el listado completo de idiomas no está disponible).
- Ejecución en hardware Tenstorrent Tensix mediante tensix-runner y TT-NN.
- Desempaquetado a bf16 para su uso en Transformers con `tensix_bfp.packed`.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue de un LLM de 1,7B en un chip Blackhole de una TT-QuietBox 2 con 71 tok/s de decodificación y 55 W de consumo, útil cuando no se quiere depender de GPU NVIDIA.
- Asistentes conversacionales de bajo consumo: el modelo cabe en 2,4-2,8 GB empaquetado y mantiene coherencia numérica verificada, adecuado para chat multi-turno en entornos con restricción energética.
- Prototipado de pipelines de agentes: el soporte de tool calling y modo thinking de Qwen3 permite construir flujos multi-paso sobre hardware Tensix antes de escalar a modelos mayores.
- Evaluación de cuantización BFP: el repositorio sirve como referencia reproducible para medir el impacto de bfloat4_b/bfloat8_b con métricas KL y PCC documentadas.
- Generación de código en entornos embebidos o de borde: con 1,7B parámetros y cuantización de 4 bits, es viable en placas de bajo perfil térmico.
- Investigación en hardware alternativo: permite comparar el rendimiento de Tensix frente a GPU en tareas de text-generation con un modelo conocido y licencia permisiva.
- Fine-tuning o destilación posterior: al poder desempaquetarse a bf16, se puede reutilizar como checkpoint para Transformers en flujos de ajuste.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificación trazada, relojes de fábrica, media de 3 ejecuciones con tensix-runner 580d273 sobre TT-NN 0.83.0):

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 14.501 | 35,3 | 71,1 | 65,1 | 55,4 | 0,04263 |
| BFP8 (`bfp8-packed/`) | 14.936 | 34,3 | 71,5 | 65,5 | 55,8 | 0,0016 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo está pensado para memoria y tiles de Tensix. Tamaño empaquetado: 2,402 GB (BFP4) y 2,758 GB (BFP8); el repo completo ocupa 3,9 GB.
- Hardware objetivo: chip Tenstorrent Blackhole, probado en una TT-QuietBox 2 (placa p300c, un chip).
- GPU consumer: no es el destino del modelo; no hay datos de ejecución en RTX 4090 u otras GPU consumer. Para GPU habría que desempaquetar a bf16 y usar el checkpoint Qwen3-1.7B original.
- Despliegue: tensix-runner (versión e4361257 o posterior) sobre TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0. Para Transformers, desempaquetar con `tensix_bfp.packed` de tensix-bfp-gptq.
- Latencia y throughput: primer token en 34-35 ms con prompt de 512 tokens; prefill de 14.500-14.900 tok/s; decodificación de 71 tok/s a profundidad corta y 65 tok/s a profundidad 4096; consumo de 55 W en decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix (BFP4/BFP8) | 1,7B | No disponible | BFP4/BFP8 en tiles Tensix | Apache 2.0 | Hugging Face, requiere tensix-runner |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en la ficha | bf16 safetensors | Apache 2.0 | Hugging Face, Transformers/vLLM |
| Qwen3-1.7B en GGUF (cuantizaciones comunitarias) | 1,7B | No disponible | Q4_K_M, Q8_0, etc. | Apache 2.0 | Hugging Face, llama.cpp/Ollama |

La diferencia clave frente al base y a las versiones GGUF es el backend: este checkpoint solo es directamente ejecutable en Tensix; para GPU o CPU hay que usar el modelo original o desempaquetar a bf16.

## Limitaciones y advertencias

- Solo se ejecuta de forma nativa en hardware Tenstorrent Tensix con tensix-runner e4361257 o posterior; no es un checkpoint estándar de safetensors cargable directamente en Transformers sin desempaquetar.
- La cuantización BFP4 introduce una divergencia KL media de 0,04263 frente a BF16, mayor que la de BFP8 (0,0016); para tareas sensibles a precisión conviene BFP8.
- El listado completo de idiomas soportados no está disponible en la ficha; la evaluación de cuantización solo cubre inglés y coreano.
- La longitud de contexto no se especifica en la información proporcionada; hay que consultar la model card de Qwen3-1.7B para el dato exacto.
- Riesgo de alucinación inherente a un modelo de 1,7B parámetros; no hay evaluación de benchmarks estándar publicada en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero los cambios respecto al base están documentados en `NOTICE` y conviene revisarlos.
- Las carpetas desempaquetadas (`bfp4/`, `bfp8/`) se eliminaron el 2026-12-12; solo quedan las versiones empaquetadas en tiles.
- El rendimiento reportado corresponde a un único chip Blackhole con relojes de fábrica y batch 1; no hay datos de escalado multi-chip.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Model card upstream: https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Paper Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
