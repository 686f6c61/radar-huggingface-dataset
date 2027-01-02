# XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT2

## Resumen

DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT2 es un empaquetado en formato nativo de XeWay (`xeway-native-plain-v1`) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, cuantizado a precisión mixta INT2 para ejecutarse en GPU Intel Arc (Alchemist Xe1 y Battlemage Xe2) bajo Linux mediante el motor XeWay 2.0.0. El pack deriva directamente del checkpoint sin pérdida MXFP4 publicado por Intel (`intel-ai/DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound`, commit `e54d252f`), aplicando cuantización AutoRound con recorte MSE-óptimo por grupos de 128.

El modelo subyacente es un transformer MoE de 40 bloques troncales con 384 expertos enrutados por capa (top-6, gating sqrt-softplus, `routed_scaling_factor=1.5`, `swiglu_limit=10.0`), un experto compartido, cuatro flujos residuales de hiperconexión (Sinkhorn 20), KV comprimida con indexador "lightning" (6.400 B por token), ventana de contexto de 1M tokens con YaRN ×16, tablas Engram PLE en las capas 1 y 14, torre de visión `deepseek4v` de 32 capas y un drafter especulativo DSpark de 3 capas.

Es relevante porque demuestra que un modelo de razonamiento multimodal de escala muy grande (peso total del pack: 386,22 GB) puede ejecutarse en hardware consumer profesional Intel Arc de 12–32 GB por tarjeta mediante volcado dinámico de expertos a RAM y SSD local, a costa de un throughput muy bajo (en torno a 3–4 tokens/s medidos en 3× Arc Pro B70 de 32 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE denso por bloques (`deepseek41`): 40 bloques troncales, 384 expertos enrutados por capa (top-6, gating sqrt-softplus), 1 experto compartido, 4 flujos residuales de hiperconexion (Sinkhorn 20), KV comprimida con lightning indexer, tablas Engram PLE, torre de vision `deepseek4v` de 32 capas y drafter DSpark de 3 capas |
| Parametros totales | no disponible (el pack ocupa 386,22 GB; no se indica el recuento de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (native, YaRN ×16); el ejemplo de arranque usa 131.072 tokens |
| Tipos de cuantizacion | Mixta INT2 (2,425 bpw de media): 99 roles `AutoRound2` + 21 roles `AutoRound3`, ambos con recorte MSE-optimo por grupos de 128; pool denso en Q8_0 (proyecciones y `output.weight`), F32/BF16 para normas, gates e indexadores, BF16 para `token_embd.weight`; Engram en `MXFP8Rows`; drafter DSpark en `MXFP4` lossless (`BlockX8`); vision en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | XeWay Native (`xeway-native-plain-v1`, sin GGUF): `model.meta`, `tensors.txt`, `tensors.bin`, `experts.bin`, `vision.bin`, `vision.txt`, `dspark/` y manifiesto `xeway_model.json` |

## Arquitectura y entrenamiento

El tronco sigue el diseño `deepseek41`: 40 bloques MoE con 384 expertos enrutados por capa, selección top-6, gating sqrt-softplus, factor de escala de enrutamiento 1,5 y límite SwiGLU de 10,0, más un experto compartido por capa. Los residuos emplean hiperconexiones con normalización Sinkhorn (iteraciones 20) en cuatro flujos. La atención utiliza KV comprimida junto con un indexador ligero (6.400 bytes por token de KV), lo que permite el modo de contexto largo con YaRN ×16 hasta 1M de tokens. Las tablas Engram PLE se sitúan en las capas 1 y 14 y se transmiten en streaming desde SSD.

El pack de este repositorio es una recuantización del checkpoint MXFP4 de Intel: 120 roles de expertos (40 capas × 3 roles) se reasignan a 99 roles `AutoRound2` y 21 roles `AutoRound3`, con los roles de frontera de capa MoE y los `down_proj` interiores de indexador, KV, Engram y DSpark protegidos a mayor precisión. El drafter especulativo DSpark (3 capas `mtp.0..2`, tamaño de bloque 5, rango Markov 256, cabeza de confianza) se conserva en MXFP4 sin pérdida y sus 3×128 expertos de borrador residen en el pool de CPU. La torre de visión `deepseek4v` (32 capas, parches 14×14, aligner 3×3) se mantiene en BF16/F32 junto con los sesgos de enrutamiento VL por capa. No hay información sobre datos de entrenamiento, corpus o fases de RLHF/DPO.

## Capacidades

- Generación de texto autoregresiva con razonamiento de contexto largo (hasta 1M de tokens con YaRN ×16; 131.072 tokens en la configuración medida).
- Entrada multimodal imagen-texto: pipeline `image-text-to-text` con torre de visión `deepseek4v` de 32 capas.
- Enrutamiento Mixture-of-Experts con 384 expertos por capa y experto compartido, orientado a eficiencia computacional por token.
- Memoria extendida vía tablas Engram PLE en las capas 1 y 14, almacenadas en SSD y consultadas durante la inferencia.
- Decodificación especulativa nativa mediante el drafter DSpark (bloque de 5, rango Markov 256, cabeza de confianza) con ventana `min-p` (`spec-min-p 0.50`).
- Ejecución por capas repartidas entre varias GPU Intel Arc con `--layer-split auto` y últimos stages reservados a las capas objetivo 37–39 del drafter.
- No se documentan capacidades explícitas de tool calling, function calling, agentes o multilingüismo en la información disponible.

## Casos de uso

- Inferencia multimodal en estaciones Intel Arc: usar la torre de visión nativa `deepseek4v` sobre imágenes en equipos con 1–8 GPU Arc en Linux para tareas de descripción y razonamiento sobre imágenes, manteniendo el pool denso y el KV cache en VRAM.
- Contexto muy largo con `--max-context 1000000` (YaRN ×16) para análisis de documentos extensos o bases de código, aunque en configuraciones de 3 tarjetas el prefill es lento (TTFT de 3,6 s para un prompt de 17 tokens, carga de 114,2 s), por lo que es más adecuado en rigs con mayor residencia de expertos.
- Experimentación con cuantización AutoRound en hardware Intel: aprovechar las tres tierras de precisión publicadas (MXFP4 510,22 GB, INT3 454,17 GB, INT2 386,22 GB) para comparar impacto en calidad frente al requisito de almacenamiento en NVMe local.
- Reparto por capas en multi-GPU (`--layer-split auto`): ejecutar el modelo en rigs de 4–8 tarjetas Arc o con 256+ GB de RAM, donde la verificación especulativa de DSpark compensa al reducir ~30 % la lectura de expertos desde NVMe.
- Validación de decodificación especulativa DSpark: el pack incluye el drafter MXFP4 lossless y permite medir tasas de aceptación (97,1 %, 33/34 en la prueba publicada) en configuraciones de `--draft mtp` frente a `--draft off`.
- Prototipado y evaluación local de modelos MoE de escala grande sin GPU NVIDIA: útil en equipos de investigación con Arc Pro B70/32 GB que quieren probar variantes cuantizadas en el motor XeWay (`xeway setup ds41-autoround-native`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Sí figuran mediciones de rendimiento de inferencia en `llmway (3× Intel Arc Pro B70 32 GB, Xe2 Battlemage, 91,7 GiB RAM, Linux, XeWay 2.0.0, NVMe local)`:

| Configuracion | GPU | Contexto | Carga | Prefill | Decode | Notas |
|---|---|---:|---:|---:|---:|---|
| 3× B70 (13,26) Mixed INT2 + DSpark | 3× Arc Pro B70 | 32768 | 114,2 s | TTFT 3,6 s (17 tokens) | 3,853 tok/s (`draft=off`), 3,184 tok/s (DSpark, aceptacion 33/34 = 97,1 %) | respuesta: «The capital of France is Paris.» |

## Requisitos de hardware

- VRAM estimada: el pool denso ocupa 9,77 GB y queda residente en VRAM; el KV cache consume 6.400 B por token; los expertos enrutados (164,77 GB en `experts.bin`) se almacenan por niveles en VRAM, RAM y SSD local. No se publica un requisito mínimo único de VRAM, pero el modo `spill_experts` está pensado para tarjetas de 12–32 GB.
- GPU recomendadas: Intel Arc Alchemist Xe1 y Battlemage Xe2; medición publicada con 3× Intel Arc Pro B70 de 32 GB. No hay datos para A100, H100 o RTX 4090 (el pack es específico de la pila XeWay para Arc en Linux).
- Cabida en GPU consumer: sí en GPU Intel Arc de 12–32 GB, siempre que haya RAM y NVMe local suficientes; no se describe soporte para GPU consumer NVIDIA o AMD.
- Opciones de despliegue: motor XeWay 2.0.0 (`xestrata-engine`, binario `strata` con `--native`), configuración rápida `python3 xeway setup ds41-autoround-native`. No se indican opciones vLLM, llama.cpp, Ollama ni TGI (el pack es GGUF-free y propietario de la pila XeWay).
- Almacenamiento: es obligatorio colocar el pack en NVMe/SSD local; no se soporta CIFS/SMB/NFS. La tabla Engram (202,76 GB, 768.022.850 filas) se transmite desde SSD local.
- Latencia y throughput: en 3× Arc Pro B70 con contexto 32.768, carga de 114,2 s, TTFT de 3,6 s y decodificación de 3,853 tok/s (`draft=off`) o 3,184 tok/s con DSpark. Elegir `--draft off` da más tok/s con 3 tarjetas de 32 GB; DSpark reduce la lectura de NVMe por token en ~30 % y es preferible con 4–8 tarjetas o 256+ GB de RAM.

## Comparativa con modelos similares

| Modelo | Tamano del pack | Precisión de expertos | Contexto | Licencia | Hardware objetivo |
|---|---:|---|---:|---|---|
| XeWay DeepSeek-V4.1-Flash-1214-Native-MXFP4 | 510,22 GB | MXFP4 lossless (120/120 roles) | 1M | MIT | Intel Arc (XeWay) |
| XeWay DeepSeek-V4.1-Flash-1214-Native-INT3 | 454,17 GB | Mixta INT3 (3,425 bpw): 21 MXFP4 + 99 AutoRound3 | 1M | MIT | Intel Arc (XeWay) |
| XeWay DeepSeek-V4.1-Flash-1214-Native-INT2 (este repo) | 386,22 GB | Mixta INT2 (2,425 bpw): 21 AutoRound3 + 99 AutoRound2 | 1M | MIT | Intel Arc (XeWay) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | BF16 original (no disponible) | 1M | no disponible | no disponible |
| intel-ai/DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound | no disponible | MXFP4 lossless | 1M | no disponible | no disponible |

No se han publicado comparativas frente a modelos de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- La cuantización INT2 es agresiva (2,425 bpw); no se publican evaluaciones de calidad (perplejidad, MMLU u otras) que cuantifiquen la pérdida frente al MXFP4 o al modelo base.
- Rendimiento muy bajo en configuraciones de 3 tarjetas (≈3,2–3,9 tokens/s), lejos de un uso interactivo fluido; requiere 4–8 GPU o 256+ GB de RAM para mejorar la residencia de expertos.
- Dependencia de almacenamiento local: el pack debe estar en NVMe/SSD; el uso sobre red compartida (CIFS/SMB/NFS) no está soportado.
- Dependencia de la pila XeWay 2.0.0 y de Linux; no hay soporte descrito para llama.cpp, GGUF, vLLM ni GPU NVIDIA/AMD.
- El drafter DSpark puede reducir el throughput en configuraciones con poca VRAM porque la verificación de 6 filas carga más expertos únicos desde SSD.
- Los sesgos, riesgos de alucinación e idiomas soportados no están documentados en la información disponible.
- La licencia MIT aplica al empaquetado, pero los términos del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` no se detallan; conviene verificarlos antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no cuenta con validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT2
- Drafter DSpark: https://huggingface.co/drafter:deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en los tags)
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint MXFP4 de Intel: https://huggingface.co/intel-ai/DeepSeek-V4.1-Flash-1214-MXFP4-AutoRound
- Tier MXFP4: https://huggingface.co/XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-MXFP4
- Tier INT3: https://huggingface.co/XeWay/DeepSeek-V4.1-Flash-1214-AutoRound-Native-INT3
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
