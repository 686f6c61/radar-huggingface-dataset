# Xylolabs/GR00T-N1.5-3B-Tenstorrent-Tensix

## Resumen
GR00T-N1.5-3B-Tenstorrent-Tensix es una versión cuantizada del modelo de visión-lenguaje-acción (VLA) GR00T-N1.5-3B de NVIDIA, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole). El modelo conserva los pesos del backbone VLM Eagle-2.5 y la cabeza de acción DiT de 16 capas del checkpoint original, pero recalibrados sobre las rejillas numéricas de bloque (block floating point) BFP8 y BFP4 nativas de TT-NN para permitir la inferencia directa en hardware Tenstorrent sin conversiones en tiempo de ejecución.

La relevancia de esta ficha radica en que ofrece una alternativa abierta y verificada para desplegar robótica basada en modelos VLA sobre hardware alternativo a GPU NVIDIA, con métricas de fidelidad numérica frente a BF16 publicadas. El repositorio ocupa 10,9 GB e incluye dos carpetas de pesos (`bfp8/` y `bfp4/`), ambas calibradas con OBS/GPTQ sobre la rejilla de entrada/salida nativa de TT-NN, y ejecutables mediante el runner `XylolabsInc/tensix-runner` en combinación con una placa Blackhole p300c.

Este lanzamiento es útil para equipos que desarrollan control robótico de propósito general (manipulación, navegación guiada) y necesitan evaluar cuantización agresiva a 4 y 8 bits sin depender de kernels propietarios. Al tratarse de un modelo cuantizado derivado, cualquier uso está sujeto a la licencia NVIDIA del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA híbrido: backbone VLM Eagle-2.5 + flow-matching DiT de 16 capas para la cabeza de acción |
| Parametros totales | ~3B (modelo base GR00T-N1.5-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (8-bit block floating point) y BFP4 (4-bit block floating point), calibrados con OBS/GPTQ sobre rejilla `[in, out]` de TT-NN |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA License (license: other, license_name: nvidia-license) |
| Formato de pesos | safetensors en BF16 con pesos pre-cuantizados a rejillas BFP8/BFP4 |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura VLA de GR00T-N1.5-3B: un backbone de visión-lenguaje Eagle-2.5 que procesa observaciones e instrucciones, y una cabeza de acción basada en un Difusor Transformer (DiT) de 16 capas con formulación de flow matching para generar comandos motores continuos. Esta combinación permite mapear entradas multimodales (imágenes, instrucciones textuales, estado del robot) a trayectorias de acción vectoriales.

Xylolabs no ha reentrenado el modelo; únicamente ha cuantizado los pesos del checkpoint NVIDIA (`869830fc749c`) sobre las rejillas numéricas block floating point que utiliza TT-NN en Tensix. La calibración emplea OBS/GPTQ sobre el grid `[in, out]` nativo, lo que preserva el formato de tensores que esperan los kernels de Tenstorrent. Los pesos resultantes (`bfp8/` y `bfp4/`) se almacenan en safetensors en BF16, empaquetados al cargar. El repositorio se ejecuta sobre Blackhole con `ttnn 0.83.0` y `tensix-runner` (fuente del 2026-12-19).

## Capacidades
- Generación de acciones motoras para robótica de manipulación (formulación flow-matching).
- Comprensión multimodal visión-lenguaje mediante el backbone Eagle-2.5.
- Ejecución de instrucciones de tarea expresadas en lenguaje natural.
- Inferencia en hardware Tenstorrent Tensix (Blackhole p300c) en modos `eager`, con paquetes de pesos BFP8 y BFP4.
- Cuantización de bloque compatible con TT-NN sin conversiones de rejilla en tiempo de ejecución.
- Evaluación de fidelidad numérica frente al modelo BF16 original en tareas LIBERO (PCC, coseno, nRMSE, MSE).
- no disponible: tool calling, function calling, agentes multi-paso y modo thinking explícito no están documentados en la información proporcionada.

## Casos de uso
- Manipulación robótica en laboratorio con LIBERO: el modelo puede evaluarse con trayectorias cerradas sobre suites LIBERO-Spatial y LIBERO-10 (referencia: 98,0 % y 96,0 % en la variante N1.7-LIBERO). Es adecuado porque mantiene métricas de acción PCC > 0,995 en BFP4 frente a BF16.
- Despliegue sobre hardware Tenstorrent Blackhole p300c: ejecutable en una sola placa con 36 W de consumo en modo eager (143–146 ms por paso, ~6,8–7,0 Hz). Ideal para cuadernos de robótica con restricciones energéticas o sin GPUs NVIDIA.
- Investigación en cuantización agresiva: sirve como referencia reproducible para comparar BFP4 OBS/GPTQ frente a RTN nativo (`bfloat4_b`) y BFP8, con métricas publicadas por frame sobre LIBERO.
- Benchmarking de fidelidad numérica: útil para validar pipelines de cuantización antes de reentrenar un modelo VLA propio, comparando PCC/coseno/nRMSE contra BF16 con 40 frames held-out.
- Integración en pipelines de robótica con control cerrado: la formulación flow-matching y la cabeza DiT permiten generar trayectorias continuas a partir de observaciones e instrucciones, apropiado para tareas pick-and-place en entornos simulados MuJoCo.
- Prototipado en entornos simulados (MuJoCo / LIBERO): el modelo se entrenó y evaluó en tareas de manipulación, por lo que es adecuado para validar recetas antes de migrar a robots reales.
- Educación y demostraciones: permite explicar conceptos de VLA y cuantización BFP sobre hardware Tensix con un caso reproducible y métricas publicadas.

## Benchmarks y rendimiento
Rendimiento en Blackhole p300c (1x p300c, 180 W, batch 1, modo `safe`, `eid=0`, `ttnn 0.83.0`):

| Carpeta | Modo | Latencia (ms) | Frecuencia (Hz) | Consumo (W) |
|---|---|---:|---:|---:|
| `bfp8/` | eager | 146,37 | 6,83 | 36,0 |
| `bfp4/` | eager | 143,24 | 6,98 | 36,0 |

Precisión sobre 40 frames held-out de LIBERO (evaluación en H200 con PyTorch 2.9.0+cu128 y transformers 4.57.3):

| Build | Carpeta | Pesos (GB) | Action PCC | Action Cosine | Action nRMSE (/std) | Action MSE | VLM Cosine | VLM Rel-L2 | TT-NN `[in, out]` Exact |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 reference | - | - | 1,000000 | 1,000000 | 0,00000 | 0,000000 | 1,000000 | 0,00000 | - |
| Xylolabs 8-bit grid (TT-NN packed) | `bfp8/` | 5,45 | 0,999409 | 0,999406 | 0,03448 | 0,000884 | 0,996040 | 0,08488 | empaquetado al cargar |
| Native `[in, out]` `bfloat4_b` RTN | comparator | - | 0,987001 | 0,987016 | 0,16113 | 0,019299 | 0,922409 | 0,39121 | 370/370 |
| Xylolabs 4-bit grid (OBS/GPTQ) | `bfp4/` | 5,45 | 0,995541 | 0,995531 | 0,09460 | 0,006652 | 0,978021 | 0,20428 | 370/370 |

Referencia de bucle cerrado (evaluación MuJoCo en el checkpoint hermano `nvidia/GR00T-N1.7-LIBERO`, 100 episodios/brazo en LIBERO-Spatial y 50 episodios/brazo en LIBERO-10): 98,0 % en LIBERO-Spatial y 96,0 % en LIBERO-10 (146/150 combinadas frente a 143/150 en BF16).

## Requisitos de hardware
- Placa Tenstorrent Blackhole p300c (180 W): 36 W medidos en modo eager con batch 1.
- VRAM: no disponible estimación independiente; el repo pesa 10,9 GB e incluye pesos `bfp8/` y `bfp4/` (~5,45 GB por carpeta).
- Evaluación de precisión se realizó en NVIDIA H200 (PyTorch 2.9.0+cu128, transformers 4.57.3); no se documentan requisitos para GPU NVIDIA en producción.
- No cabe en GPUs de consumo estándar según la información disponible (no se documenta despliegue en RTX, A100 ni H100 en producción).
- Opciones de despliegue: `XylolabsInc/tensix-runner` sobre Blackhole, con `ttnn 0.83.0`. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 146,37 ms / 6,83 Hz (BFP8 eager) y 143,24 ms / 6,98 Hz (BFP4 eager), batch 1.
- Requiere empaquetado de pesos al cargar en el caso de `bfp8/`; `bfp4/` mantiene la rejilla `[in, out]` exacta (370/370).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---:|---|---|---|---|
| Xylolabs/GR00T-N1.5-3B-Tenstorrent-Tensix (BFP4) | ~3B | no disponible | NVIDIA License | Tenstorrent Blackhole p300c | 143,24 ms / 6,98 Hz, 36 W; Action PCC 0,995541 |
| Xylolabs/GR00T-N1.5-3B-Tenstorrent-Tensix (BFP8) | ~3B | no disponible | NVIDIA License | Tenstorrent Blackhole p300c | 146,37 ms / 6,83 Hz, 36 W; Action PCC 0,999409 |
| nvidia/GR00T-N1.5-3B (BF16 base) | ~3B | no disponible | NVIDIA License | GPU NVIDIA | Checkpoint de referencia; Action PCC 1,00 |
| nvidia/GR00T-N1.7-LIBERO | no disponible | no disponible | no disponible | GPU NVIDIA | Rama posterior; 98,0 % LIBERO-Spatial y 96,0 % LIBERO-10 |

## Limitaciones y advertencias
- Modelo derivado restringido por la licencia NVIDIA del checkpoint base; el uso comercial depende de los términos de esa licencia y no de la ficha de Xylolabs.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a sus respectivos titulares.
- Los benchmarks de bucle cerrado reportados (98,0 % / 96,0 %) corresponden al checkpoint hermano `nvidia/GR00T-N1.7-LIBERO`, no a `GR00T-N1.5-3B`; las métricas abiertas son las que evalúan directamente este último.
- La cuantización BFP4 introduce degradación medible frente a BF16: VLM Rel-L2 de 0,20428 y Action nRMSE de 0,09460 en BFP4, frente a 0,08488 y 0,03448 en BFP8.
- Solo se documenta ejecución en Blackhole p300c con `ttnn 0.83.0`; no hay soporte documentado para Wormhole, GPUs de consumo ni backends tipo vLLM/llama.cpp.
- Latencia ~143–146 ms por paso (≈6,8–7,0 Hz) en batch 1; puede ser insuficiente para control de alta frecuencia sin optimizaciones adicionales.
- Idiomas soportados no documentados; se desconoce cobertura multilingüe del backbone Eagle-2.5.
- Contexto máximo no documentado; no se recomienda asumir ventanas largas.
- Riesgo de alucinación: no disponible evaluación específica; el modelo es VLA y no un LLM conversacional orientado a texto.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1.5-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Revisión upstream: https://huggingface.co/nvidia/GR00T-N1.5-3B/tree/869830fc749c
- Checkpoint hermano LIBERO: https://huggingface.co/nvidia/GR00T-N1.7-LIBERO
- Runner: https://github.com/XylolabsInc/tensix-runner
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/gr00t-n1.5-3b-tenstorrent-tensix/
- Benchmark details: BENCHMARKS.md (en el repositorio)
- Quantization report: quant_report.json (en el repositorio)
- MANIFEST (en el repositorio)
- Licencia: LICENSE (en el repositorio)
