# oneiron-dev/Majorana-1-DFlash2-4090

## Resumen

Majorana-1-DFlash2-4090 es un runtime de inferencia en Triton y CUDA Graphs estáticas, publicado por oneiron-dev bajo licencia Apache-2.0, que permite ejecutar en una única GPU de consumo RTX 4090 el modelo `SyzygyResearch/Majorana-1` (un transformer con bucles, o "looped transformer", cuantizado a 1.716 bits por peso con cuantización trellis de Inkling-2-Mini) combinado con un "drafter" de decodificación especulativa DFlash-2. El repositorio no contiene pesos: el CLI descarga en tiempo de ejecución los checkpoints desde Hugging Face.

El problema que resuelve es el cuello de botella de latencia en la decodificación MoE cuando los expertos se desempaquetan al vuelo en cada paso forward. La versión v2 añade dos backends MoE compactados en memoria al cargar el modelo (`all_w4a16_g64_asym` y `core_fp8_pc_w4a16`) que usan Tensor Cores de Ada para desempaquetar W4A16 G64 y FP8 E4M3, logrando hasta 178,33 tok/s de decodificación frente a 64,92 tok/s en modo autorregresivo (2,747x) con un pico de VRAM de 16,57 GiB.

Es relevante porque demuestra que un MoE cuantizado a muy baja precisión (1,716 bpp) más decodificación especulativa puede alcanzar velocidades de decodificación competitivas en hardware de consumo de 24 GB, con precisión mantenida en GSM8K (56/64, 0,8750) y ARC-Challenge (29/32, 0,9062).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con capas MoE (24 capas MoE: 12 capas núcleo en bucle + 12 capas prelude/coda) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 1,716 bpp (nativo); W4A16 G64 asimétrico; FP8 E4M3; FP8 no-experto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (el drafter `RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block` no declara licencia en el Hub) |
| Formato de pesos | No incluidos en el repositorio; se descargan en tiempo de ejecución desde Hugging Face (tamaño del repo: 0,0 GB) |

## Arquitectura y entrenamiento

El modelo subyacente, `SyzygyResearch/Majorana-1`, es un transformer con bucles (looped transformer) de arquitectura Inkling-2-Mini cuantizado a 1,716 bits por peso mediante cuantización trellis codificada. Dispone de 24 capas MoE: 12 capas núcleo que se ejecutan en bucle y 12 capas prelude/coda. El runtime v2 implementa dos backends MoE compactados construidos en GPU directamente desde el checkpoint descargado: `all_w4a16_g64_asym`, que convierte las 24 capas MoE a W4A16 G64 con desempaquetado BF16 mediante truco de bits en Ada, y `core_fp8_pc_w4a16`, que mantiene las 12 capas núcleo en FP8 E4M3 y las 12 prelude/coda en W4A16 G64.

Cada visita MoE compacta los IDs de expertos activos en un único CTA con prefix-sum sin atómicas, fusiona Gate+Up+SwiGLU con softcap y fusiona la proyección Down ponderada. En el microbenchmark de la capa 11 con batch size 8 (HBM en frío con L2 vaciada), el W4A16 G64 compactado ejecuta en 0,1669 ms frente a 0,9042 ms del decodificado trellis nativo (5,418x de aceleración de kernel, coseno 0,989577 respecto a la salida trellis exacta), y el FP8 E4M3 en 0,2673 ms (3,383x, coseno 0,999035). La decodificación especulativa se realiza con DFlash-2: `incoai/Inkling-2-Mini-DFlash2` (5L, K7) o `RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block` (3L, K8).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa DFlash-2 (tau medio de 4,281 a 5,276 según el drafter).
- Razonamiento matemático: 56/64 (0,8750) en GSM8K test.
- Razonamiento de sentido común y científico: 29/32 (0,9062) en ARC-Challenge con el tier W4A16 G64.
- Ejecución de capas MoE con routing de expertos activos compactado en GPU.
- Soporte de tres backends MoE seleccionables por CLI: `trellis_v2` (bajo VRAM), `all_w4a16_g64_asym` (máxima velocidad) y `core_fp8_pc_w4a16` (FP8 en núcleo).
- Compatibilidad con CUDA Graphs estáticas y kernels Triton.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Inferencia de modelos MoE cuantizados en una RTX 4090: el runtime permite ejecutar Majorana-1 en 16,57 GiB de VRAM con 178,33 tok/s, adecuado para estaciones de trabajo con una sola GPU de 24 GB.
- Evaluación de decodificación especulativa en producción: permite comparar drafters DFlash-2 (incoai 5L K7 frente a RedHatAI 3L K8) con métricas de tau medio y aceleración frente a autorregresivo, útil para elegir configuración según presupuesto de VRAM y latencia.
- Servicio de generación de texto con baja latencia: con 150,20 tok/s end-to-end en el tier más rápido, puede alimentar APIs de chat o completado en entornos de un solo usuario o baja concurrencia.
- Investigación sobre cuantización trellis y W4A16: el código permite comparar el backend trellis nativo (1,716 bpp) con los backends compactados W4A16 G64 y FP8 E4M3, midiendo impacto en calidad (coseno 0,989577 y 0,999035) y velocidad.
- Benchmarking reproducible en hardware de consumo: los resultados se midieron sobre 96 prompts sellados (64 GSM8K y 32 ARC-Challenge) con batch size 1, decodificación greedy y dos rondas consecutivas, lo que sirve como referencia para validar otras implementaciones.
- Despliegue en entornos con restricciones de memoria: el tier `trellis_v2` mantiene el decodificado nativo de bajo consumo de VRAM para GPUs con menos de 16 GiB, permitiendo el mismo modelo en hardware más limitado.
- Integración en pipelines de evaluación de modelos: el CLI descarga los checkpoints desde Hugging Face en la primera ejecución, facilitando la reproducción de experimentos en CI o entornos de investigación.

## Benchmarks y rendimiento

Resultados medidos en 96 prompts sellados no vistos (`majorana_inkling_heldout_v1.jsonl`: 64 de GSM8K hasta 256 tokens generados y 32 de ARC-Challenge con tres pasadas de bucle), batch size 1, decodificación greedy, una RTX 4090, ejecución `LP-101-majorana-v2-w4moe-release`.

| Tier | Método | Decode tok/s | E2E tok/s | Aceleración vs AR (IC bootstrap) | Tau medio | GSM8K | ARC | Dispersión entre rondas | VRAM pico |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|
| W4A16 G64 MoE + FP8 no-experto | Autorregresivo | 64,92 | 60,94 | 1,000x | - | 56/64 (0,8750) | 29/32 (0,9062) | 0,08% | 16,59 GiB |
| W4A16 G64 MoE + FP8 no-experto | incoai 5L DFlash2 K7 | 145,75 | 126,29 | 2,245x (2,161 a 2,336) | 4,437 | 56/64 (0,8750) | 29/32 (0,9062) | 0,12% | 16,77 GiB |
| W4A16 G64 MoE + FP8 no-experto | RedHatAI 3L DFlash2 K8 | 178,33 | 150,20 | 2,747x (2,641 a 2,868) | 5,276 | 56/64 (0,8750) | 29/32 (0,9062) | 0,98% | 16,57 GiB |
| FP8 Core + W4A16 PC MoE + FP8 no-experto | Autorregresivo | 60,53 | 57,23 | 1,000x | - | 56/64 (0,8750) | 28/32 (0,8750) | no disponible | no disponible |
| FP8 Core + W4A16 PC MoE + FP8 no-experto | RedHatAI 3L DFlash2 K8 | 152,57 | 131,92 | 2,521x | 5,098 | 56/64 (0,8750) | 28/32 (0,8750) | no disponible | 21,58 GiB |
| FP8 Core + W4A16 PC MoE + FP8 no-experto | incoai 5L DFlash2 K7 | 125,98 | 111,84 | 2,081x | 4,281 | 56/64 (0,8750) | no disponible | no disponible | 21,78 GiB |

Microbenchmark de capa 11 con batch size 8 (HBM en frío, L2 vaciada): W4A16 G64 compactado 0,1669 ms frente a 0,9042 ms del trellis nativo (5,418x, coseno 0,989577); FP8 E4M3 0,2673 ms (3,383x, coseno 0,999035).

## Requisitos de hardware

- VRAM estimada: 16,57 GiB en el tier más rápido (`all_w4a16_g64_asym` + RedHatAI 3L); 16,77 GiB con incoai 5L; 21,58-21,78 GiB en los tiers `core_fp8_pc_w4a16`. El tier `trellis_v2` está pensado para GPUs con menor presupuesto de VRAM, aunque no se especifica su consumo exacto.
- GPU recomendada: una RTX 4090 (24 GB, arquitectura Ada) es el hardware de referencia; los kernels usan desempaquetado BF16 con truco de bits específico de Ada y CUDA Graphs estáticas.
- Cabe en GPU de consumo: sí, en RTX 4090 con los tiers W4A16 G64 y en el límite con los tiers FP8 (21,78 GiB de 24 GB).
- Opciones de despliegue: CLI propio con backends Triton y CUDA Graphs; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 178,33 tok/s de decodificación y 150,20 tok/s end-to-end en el mejor tier; 64,92 tok/s en autorregresivo con W4A16 G64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Majorana-1-DFlash2-4090 (runtime) | no disponible (base cuantizada a 1,716 bpp) | no disponible | 178,33 tok/s decode, GSM8K 0,8750, ARC 0,9062 en RTX 4090 | Apache-2.0 (drafter RedHatAI sin licencia declarada) | Hugging Face, pesos descargados en runtime |
| SyzygyResearch/Majorana-1 | no disponible | no disponible | Modelo base; el runtime reporta 64,92 tok/s AR con W4A16 G64 | Apache-2.0 | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | no disponible (drafter 5L, K7) | no disponible | Tau medio 4,437 en el runtime | Apache-2.0 | Hugging Face |
| RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block | no disponible (drafter 3L, K8) | no disponible | Tau medio 5,276 en el runtime | Sin licencia declarada en el Hub | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría fuera de los componentes listados.

## Limitaciones y advertencias

- El repositorio no contiene pesos: requiere descarga en tiempo de ejecución desde Hugging Face y conexión a red en la primera ejecución.
- El drafter `RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block` no declara licencia en el Hub, lo que introduce incertidumbre legal para uso comercial aunque el runtime sea Apache-2.0.
- Los kernels están optimizados para Ada (RTX 4090) con desempaquetado BF16 mediante truco de bits; no se documenta compatibilidad con otras arquitecturas de GPU.
- Los tiers FP8 (`core_fp8_pc_w4a16`) consumen 21,58-21,78 GiB de VRAM, muy cerca del límite de 24 GB de una RTX 4090, lo que deja poco margen para contexto largo u otras cargas.
- Los benchmarks se limitan a GSM8K y ARC-Challenge con batch size 1 y decodificación greedy; no hay datos de MMLU, HumanEval ni de concurrencia multi-usuario.
- La evaluación de ARC-Challenge usa logits de prefill de letra única y no depende del drafter, por lo que no mide la calidad de la decodificación especulativa en tareas abiertas.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El backend W4A16 G64 compactado no reproduce exactamente la salida trellis (coseno 0,989577), por lo que hay una degradación numérica medible frente al modelo nativo.
- No se dispone de información sobre el entrenamiento del modelo base (tokens, dataset, RLHF/DPO).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oneiron-dev/Majorana-1-DFlash2-4090
- Modelo base: https://huggingface.co/SyzygyResearch/Majorana-1
- Drafter incoai: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Drafter RedHatAI: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block
