# ufadev/Inkling-2-Mini-VQ4D-u8

## Resumen

Inkling-2-Mini-VQ4D-u8 es una compilación cuantizada a 2,125 bits por peso (bpw) del modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE (mixture of experts) y esquema de bucle ("looped transformer") de 26,4 mil millones de parámetros, 24 capas y 128 expertos por capa. La publica el usuario ufadev bajo licencia Apache 2.0 y está empaquetada en el formato propietario VQ4D-u8 (cuantización vectorial 4D con diseño AoSoA16), pensado para ejecutarse con el motor lattice-ml.

El problema que resuelve es la inferencia de un MoE de gran tamaño en hardware de consumo: el repositorio completo ocupa 7,2 GB y el modelo cabe en 7,23 GiB de RAM cableada, lo que permite ejecutarlo en Macs de 16 GB (Apple Silicon M1–M5) y en GPUs NVIDIA de 8 GB o más (sm_89, RTX 4060 en adelante). Incluye una LoRA de recuperación de rango 32 destilada por KL que se fusiona en los pesos de atención Q8_0 al cargar, sin coste de inferencia.

Es relevante porque demuestra una vía de cuantización directa NVFP4/MXFP8 → VQ4D-u8 sin doble cuantización, con un codebook gaussiano FP16 de 256 centroides que cabe en 2 KB de SRAM, y porque el formato no es compatible con llama.cpp, Ollama, vLLM ni LM Studio: requiere el binario lattice-ml específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (24 capas × 128 expertos, 3 proyecciones por experto) |
| Parametros totales | 26,4 mil millones (26.4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K / 128K (con `--kv-k4v2`) |
| Tipos de cuantizacion | VQ4D-u8 (2,125 bpw, cuantización vectorial 4D, AoSoA16); atención Q8_0 tras fusionar la LoRA |
| Idiomas soportados | en, ru, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | vq4d (propietario de lattice-ml) + safetensors en el repo; no compatible con GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE con 24 capas y 128 expertos por capa, con un calendario de bucle de 48 visitas (3 pasadas en la configuración por defecto, 36 visitas en modo de 2 pasadas). Sobre él, esta compilación aplica cuantización vectorial 4D (`VQ4D-u8`) a las 9.216 matrices de expertos en una sola pasada directa desde los pesos NVFP4/MXFP8 originales, sin pasar por una cuantización intermedia de 1,72 bpw en trellis. La cuantización usa un codebook de 256 centroides gaussianos FP16 que cabe íntegramente en 2 KB de SRAM (threadgroup en GPU) y un layout AoSoA16, combinado con una transformada FWHT ortogonal exacta (H_768 / H_384 con signos SU/SV).

La LoRA de recuperación incluida (`lora/`, r=32, 51 MiB) se destiló por KL durante 600 pasos en 1× H100 contra el profesor de 3 pasadas, sobre las proyecciones q/k/v/o, y se fusiona en los pesos de atención Q8_0 al cargar, con 0% de sobrecoste en inferencia. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y ruso, con soporte multilingüe declarado.
- Razonamiento y matemáticas: la evaluación de 30 tareas reporta 10/10 en matemáticas.
- Generación de código: 7/10 en pruebas unitarias de Python con `assert` tras aplicar la LoRA de recuperación (3/10 sin ella).
- Razonamiento factual y en ruso: 10/10 en la categoría combinada de razonamiento/RU.
- Decodificación especulativa opcional (`--spec 1`) y control de esfuerzo (`--effort 0`).
- Servidor compatible con API OpenAI y Anthropic en el binario de macOS.
- No se documentan tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac de 16 GB: el modelo cabe en 7,23 GiB de RAM cableada y sirve 64K de contexto con 0,41 GiB adicionales, lo que permite mantener conversaciones multi-turno largas sin acceso a red.
- Generación de código en estaciones de trabajo con GPU de 8 GB: con 7/10 en pruebas unitarias de Python y decodificación a 24,61 tok/s en M1 Pro, es viable para autocompletado y revisión de código en local.
- Razonamiento matemático en entornos sin conexión: la evaluación reporta 10/10 en matemáticas a temperatura 0, adecuado para resolución de problemas paso a paso en portátiles.
- Atención en ruso: el modelo declara soporte de ruso y obtiene 10/10 en la categoría de razonamiento/RU, útil para asistentes o traducción técnica en ese idioma.
- Servidor API local para prototipado: el binario `lattice-macos-arm64` expone un servidor compatible con OpenAI/Anthropic, lo que permite sustituir llamadas a la nube en pruebas de integración.
- Despliegue en CUDA sin SDK: los binarios precompilados `lattice-cuda-run-linux-sm89` y `lattice-cuda-serve-linux-sm89` no requieren CUDA Toolkit, lo que simplifica el despliegue en máquinas Linux/WSL2 con RTX 4060 o superior.
- Evaluación comparativa de cuantización: el repositorio incluye `scripts/bench_quality_30.py`, reutilizable para medir el impacto de la cuantización en tareas de matemáticas, código y razonamiento.

## Benchmarks y rendimiento

Rendimiento en Apple M1 Pro 16 GB (`MacBookPro18,3`), decodificación greedy (`temp=0`, `--effort 0`, `--spec 1`), `wall_decode` real:

| Motor / Modelo | RAM cableada | `wall_decode` | Notas |
|---|---|---|---|
| `inkling-metal` (VQ4D-u8 + lora/, 3 pasadas) | 7,23 GiB | 24,61 tok/s (40,6 ms/tok) | Este repo |
| `inkling-metal` (VQ4D-u8 + `--loop-passes 2` + LoRA) | 7,21 GiB | 27,57 tok/s (36,3 ms/tok) | Calendario de 36 visitas |
| `inkling-metal` (Majorana-1 FP32, trellis 1,72 bpw) | 5,57 GiB | 14,71 tok/s (68,0 ms/tok) | Límite por ALU |
| `inkling-metal` (oQ2.5e-mtp, `--spec 6`) | 9,64 GiB | 12,12 tok/s (82,5 ms/tok) | MLX 2,5 bits |
| `Ollama 0.33.3` (UD-Q2_K_XL.gguf) | ~9,5 GiB | 10,51 tok/s | Base GGUF |
| `llama.cpp 1.1.0` (UD-Q2_K_XL.gguf, Metal) | ~9,5 GiB | 3,88 tok/s | Base GGUF |

Evaluación automática de 30 tareas (`temp=0`, `max_tokens=256`, M1 Pro 16 GB vía HTTP):

| Variante | Matemáticas | Python (`assert`) | Razonamiento / RU | Total | Velocidad E2E HTTP |
|---|---|---|---|---|---|
| `lattice` (VQ4D-u8 + lora/) | 10/10 | 7/10 | 10/10 | 27/30 (90,0%) | 22,45 tok/s |
| `Majorana-1` nativo (trellis 1,72 bpw) | 10/10 | 4/10 | 10/10 | 24/30 (80,0%) | 13,74 tok/s |
| `lattice` (VQ4D-u8, sin LoRA) | 10/10 | 3/10 | 10/10 | 23/30 (76,7%) | 24,05 tok/s |

Métricas a nivel de pesos (9.216 matrices de expertos): SQNR medio 10,151 dB (mín. 10,135, máx. 10,167), similitud coseno media de matvec 0,9505. A nivel de modelo frente al profesor ModelOpt: acuerdo Top-1 forzado por profesor del 95,83% (100% código, 95,83% chat, 91,67% matemáticas) y divergencia KL media de 0,0693. La LoRA redujo la KL estudiante→profesor en UltraChat SFT aproximadamente 3× (0,625 → ~0,18–0,21).

## Requisitos de hardware

- VRAM/RAM cableada mínima: 7,23 GiB para las 24 capas residentes; con `--kv-k4v2` se añaden 0,41 GiB para 64K de contexto y 0,83 GiB para 128K (6,375 KB/tok).
- Apple Silicon: Macs M1–M5 con macOS 15+ y 16 GB o más de RAM; binario `lattice-macos-arm64` de 2,7 MB sin dependencias.
- NVIDIA CUDA: GPUs sm_89 (RTX 4060 en adelante) con 8 GB o más, en Linux o WSL2; binarios precompilados sin CUDA Toolkit.
- No soportado: Macs de 8 GB, CPU-only, GPUs AMD e Intel.
- Despliegue: únicamente motor lattice-ml; no compatible con llama.cpp, Ollama, vLLM ni LM Studio.
- Throughput: 24,61 tok/s en M1 Pro 16 GB (3 pasadas) y 27,57 tok/s en modo de 2 pasadas; 22,45 tok/s por HTTP E2E.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento observado |
|---|---|---|---|---|---|
| Inkling-2-Mini-VQ4D-u8 (este repo) | 26,4B MoE | 64K/128K | apache-2.0 | lattice-ml | 24,61 tok/s, 27/30 en eval de 30 tareas |
| Inkling-2-Mini en GGUF (UD-Q2_K_XL) | 26,4B MoE | no disponible | apache-2.0 | llama.cpp / Ollama | 10,51 tok/s (Ollama), 3,88 tok/s (llama.cpp) |
| Majorana-1 (trellis 1,72 bpw) | no disponible | no disponible | no disponible | inkling-metal | 14,71 tok/s, 24/30 en eval de 30 tareas |
| oQ2.5e-mtp (MLX 2,5 bits) | no disponible | no disponible | no disponible | inkling-metal | 12,12 tok/s, 9,64 GiB de RAM |

## Limitaciones y advertencias

- Formato propietario VQ4D-u8: no funciona con llama.cpp, Ollama, vLLM ni LM Studio; requiere lattice-ml.
- Requiere al menos 7,23 GiB de RAM cableada o VRAM; no cabe en Macs de 8 GB ni en equipos CPU-only, AMD o Intel.
- La cuantización a 2,125 bpw introduce pérdida de calidad: sin la LoRA de recuperación el modelo baja a 3/10 en pruebas de Python, y la KL media frente al profesor es de 0,0693.
- Riesgo de alucinación inherente a modelos de 26,4B cuantizados a 2 bits; no se documentan evaluaciones de factualidad a gran escala.
- Idiomas: solo inglés y ruso están declarados; el resto de idiomas multilingües no tienen cobertura verificada.
- La LoRA de recuperación se destiló con 600 pasos sobre UltraChat SFT; su efecto fuera de ese dominio no está medido.
- Uso comercial permitido por Apache 2.0, pero la compatibilidad de formato limita la portabilidad entre motores.
- El modelo base tiene 48 visitas de bucle en 3 pasadas; reducir a 2 pasadas (36 visitas) mejora la velocidad pero no se reporta su impacto en calidad.

## Enlaces

- Hugging Face: https://huggingface.co/ufadev/Inkling-2-Mini-VQ4D-u8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor lattice-ml: https://github.com/neolite/lattice-ml
- Binario macOS: https://github.com/neolite/lattice-ml/releases/latest
- Script de evaluación: https://github.com/neolite/lattice-ml/blob/main/scripts/bench_quality_30.py
