# toewpq/AMA-10

## Resumen

AMA-10 es un framework de modelo fundacional multimodal "any-to-any" (texto, visión y audio) desarrollado por el usuario toewpq y publicado en Hugging Face bajo licencia Apache 2.0. Su rasgo diferencial es que se implementa en C11 puro, sin dependencias de PyTorch, con kernels nativos para CPU (AVX2/FMA, OpenMP) y una ruta de ejecución OpenCL orientada a GPUs de consumo como la RTX 4050. El proyecto introduce tres contribuciones arquitectónicas originales: Predictive-Surprise Dynamic Chunking (PS-DC), Surprise-Gated Residual U-Net Fusion y Cross-Loop Error-Feedback (CLEF), documentadas en un paper técnico incluido en el repositorio.

El checkpoint publicado (`v0.4`, escala "Small") tiene 3.546.567 parámetros en FP32 (13,53 MB) y una versión cuantizada nativa en BitNet b1.58 de 0,97 MB lógica, pensada para despliegue en el edge. Soporta 20 idiomas (árabe, búlgaro, alemán, griego, inglés, español, francés, hindi, italiano, japonés, neerlandés, polaco, portugués, ruso, suajili, tailandés, turco, urdu, vietnamita y chino) y combina un backbone híbrido Gated DeltaNet + GQA con RoPE y profundidad recurrente.

Es relevante ahora porque propone una alternativa de entrenamiento e inferencia totalmente autocontenida en C, con cuantización b1.58 y entrenamiento RLVR (GRPO), pero el propio autor advierte en su informe de auditoría que los pesos incluidos son un checkpoint de validación en fase alfa: no alcanzan los umbrales de calidad de producción frontier (BPB ≤ 1,10, PSNR ≥ 24 dB, RLVR ≥ 80%).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 4 capas core (proporción 3:1 Gated DeltaNet : GQA+RoPE), profundidad recurrente R=2, d_model=256; PS-DC + CLEF; fusión U-Net residual con gate de sorpresa |
| Parámetros totales | 3.546.567 (escala "Small", v0.4) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32 (13,53 MB) y BitNet b1.58 nativo con QAT (0,97 MB lógicos, 1,17 MB en disco); QuEST FWHT |
| Idiomas soportados | 20: ar, bg, de, el, en, es, fr, hi, it, ja, nl, pl, pt, ru, sw, th, tr, ur, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario `.ama10` (FP32) y `.ama10q` (b1.58 edge); cargador streaming `.ama10d` |

## Arquitectura y entrenamiento

El backbone combina capas Gated DeltaNet (atención lineal con estado recurrente) y capas GQA con RoPE en proporción 3:1, con `d_model=256` y una profundidad recurrente por defecto de R=2 iteraciones. Sobre esta base, AMA-10 añade tres mecanismos propios: PS-DC, que enruta fronteras de chunk mediante un predictor causal de estado local de un paso y una innovación predictiva log-energética `ψ_t = log(1 + ||e_t - ê_t||²/D)` con priors de compresión adaptativos por modalidad; Surprise-Gated Residual U-Net Fusion, que propaga detalles locales de alta sorpresa (UTF-8, píxeles, muestras acústicas) mediante un gate aprendido `g_t ⊙ Δ_t` para evitar el desenfoque intra-chunk; y CLEF, que acelera el razonamiento latente recurrente con momento residual entre iteraciones `η_fb(h^(r) - h^(r-1))` y BPTT exacto. La generación visual y de audio usa rectified flow (JiT x₁-Flow).

El entrenamiento se realizó con semilla fija `20261221` sobre 15.500 registros de entrenamiento y 1.000 de test oficial retenido, cubriendo 20 idiomas, CIFAR-10 RGB y PCM contiguo de LibriSpeech. El pipeline incluye autograd analítico (75/75 gradientes verificados), optimizadores Muon + AdamW, QAT b1.58, destilación multi-teacher por logits y entrenamiento RLVR con GRPO. La ablación controlada frente a H-Net clásico (arXiv:2507.07955) muestra 240,1 samp/s frente a 171,3 samp/s (1,40x) y BPB de 3,361 frente a 3,449 con solo un +0,068% de parámetros.

## Capacidades

- Generación de texto multilingüe en 20 idiomas, con evaluación en BPB sobre UTF-8.
- Modalidad any-to-any: entrada y salida de texto, visión (generación de imagen vía rectified flow) y audio (reconstrucción/generación vía flow ODE).
- Razonamiento latente recurrente mediante profundidad iterativa (R=2) y CLEF.
- Entrenamiento RLVR con GRPO para tareas verificables.
- Chunking dinámico adaptativo por modalidad (PS-DC) con ratio objetivo 0,35.
- Ejecución nativa sin PyTorch en C11 con kernels AVX2/FMA y OpenMP; ruta OpenCL para GPU.
- Cuantización nativa b1.58 (BitNet) con QAT para despliegue en edge.
- Cargador streaming `.ama10d` para pesos en disco.
- No se documenta soporte de tool calling, function calling ni modo thinking explícito en la información disponible.

## Casos de uso

- Investigación de arquitecturas de atención lineal: el código C11 y el paper incluido permiten reproducir ablaciones PS-DC/CLEF frente a H-Net clásico con semilla fija y métricas BPB/PSNR/SNR, útil para validar ideas de chunking dinámico antes de escalar.
- Despliegue en dispositivos edge sin runtime de Python: el paquete b1.58 de 0,97 MB lógicos y los kernels AVX2/OpenMP permiten ejecutar inferencia en CPU de consumo o GPUs modestas (RTX 4050 vía OpenCL) sin instalar PyTorch.
- Prototipado de pipelines any-to-any en entornos embebidos: al aceptar texto, imagen y audio en un único framework C, sirve para experimentar con fusión multimodal en dispositivos con memoria restringida.
- Evaluación de cuantización BitNet b1.58 con QAT: el checkpoint y el auditor cuantitativo permiten medir la degradación de BPB, PSNR y SNR al pasar de FP32 a b1.58 en un modelo pequeño.
- Base para destilación multi-teacher: el pipeline de destilación por logits incluido permite usar AMA-10 como estudiante pequeño en experimentos de compresión de conocimiento.
- Benchmarking de throughput en CPU: con 2.262,5 omni-steps/s medidos con AVX2+OpenMP, es adecuado para comparar kernels y estrategias de paralelización en C.
- Educación y reproducción de LLM desde cero: al ser autocontenido (autograd analítico, Muon/AdamW, GRPO), sirve como material didáctico para entender el ciclo completo de entrenamiento sin frameworks.

## Benchmarks y rendimiento

Ablación controlada frente a H-Net clásico (semilla 20261221, 15.500 train / 1.000 test, 20 idiomas + CIFAR-10 + LibriSpeech, escala Nano 300x16):

| Método | Parámetros | Throughput | BPB 20 idiomas | Ratio dinámico (objetivo 0,35) |
|---|---|---|---|---|
| H-Net clásico (`--no-psdc`) | 950.441 | 171,3 samp/s | 3,449 | 0,372 |
| AMA-10 PS-DC + CLEF | 951.087 (+0,068%) | 240,1 samp/s (1,40x) | 3,361 (-0,088) | 0,357 |

Progresión entre generaciones (held-out):

| Iteración | Escala (b1.58 edge) | BPB 20 idiomas | PSNR visión | SNR audio | Ratio chunk | RLVR pass |
|---|---|---|---|---|---|---|
| v0.1 (Nano) | 0,95M (0,29 MB) | 5,256 | 5,75 dB | -19,43 dB | 0,284 | 0,0% |
| v0.2 (Nano, JiT x₁-Flow) | 0,95M (0,29 MB) | 3,983 | 8,99 dB | -2,84 dB | 0,380 | 0,0% |
| v0.3 (Small, H-Net 1200x16) | 3,55M (0,97 MB) | 3,135 | 13,08 dB | +0,07 dB | 0,363 | 66,7% |
| v0.4 (Small, PS-DC+CLEF + RTX 4050) | 3,55M (0,97 MB) | 3,226 | 14,03 dB | +0,21 dB | 0,350 | 66,7% |

Auditoría cuantitativa frente a objetivos de producción v1.0:

| Métrica | Medido | Objetivo v1.0 | Estado |
|---|---|---|---|
| Idiomas held-out | 20 | ≥ 20 (meta 50-100+) | PASS |
| BPB multilingüe UTF-8 | 3,226 | ≤ 1,10 | FAIL |
| PSNR visión (flow ODE) | 14,03 dB | ≥ 24,0 dB | FAIL |
| SNR audio (flow ODE) | 0,21 dB | ≥ 15,0 dB | FAIL |
| Ratio dinámico H-Net | 0,350 | 0,15-0,70 (sin colapso) | PASS |
| RLVR verificable | 66,7% | ≥ 80,0% | FAIL |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño (3,55M parámetros) el checkpoint FP32 ocupa 13,53 MB y la versión b1.58 0,97 MB lógicos, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: el autor referencia explícitamente la RTX 4050 como plataforma OpenCL de desarrollo; al ser un modelo de escala edge, no requiere A100/H100.
- Cabe en GPU consumer: sí, holgadamente, incluidas GPUs integradas con OpenCL.
- Opciones de despliegue: runtime C11 propio con kernels AVX2/FMA y OpenMP; ruta OpenCL; cargador streaming `.ama10d`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.262,5 omni-steps/s con AVX2+OpenMP en el entorno de auditoría; 240,1 samp/s en la ablación de entrenamiento con PS-DC+CLEF frente a 171,3 samp/s de H-Net clásico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (BPB 20 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMA-10 Small v0.4 | 3,55M | no disponible | 3,226 | Apache 2.0 | Hugging Face (toewpq/AMA-10) |
| AMA-10 Nano (ablación) | 0,95M | no disponible | 3,361 (con PS-DC+CLEF) / 3,449 (H-Net) | Apache 2.0 | Hugging Face |
| H-Net clásico (arXiv:2507.07955) | 0,95M | no disponible | 3,449 | no disponible | Paper |
| Otros modelos edge de 3-4M parámetros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más fiable es la ablación controlada del propio autor frente a H-Net clásico, que muestra mejoras de 1,40x en throughput y -0,088 BPB con un coste de +0,068% en parámetros. No se dispone de comparativas con modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- Checkpoint en fase alfa: el informe de auditoría del autor califica explícitamente los pesos v0.4 como validación, no aptos para producción frontier; fallan BPB, PSNR, SNR y RLVR frente a los objetivos v1.0.
- Calidad de visión y audio muy limitada: PSNR de 14,03 dB y SNR de 0,21 dB están lejos de los umbrales de 24 dB y 15 dB.
- Riesgo de alucinación elevado: con BPB de 3,226 y solo 15.500 registros de entrenamiento, la fidelidad del texto generado es baja.
- Contexto: longitud de contexto no documentada, lo que impide planificar casos de uso con ventanas largas.
- Cobertura idiomática evaluada pero de calidad desigual: 20 idiomas declarados, sin desglose por idioma ni métricas individuales.
- Sesgos: no se documentan análisis de sesgos; el dataset (CIFAR-10, LibriSpeech y datos multilingües no detallados) puede introducir sesgos de dominio.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint de validación no se recomienda su despliegue productivo sin reentrenamiento a escala.
- Dependencia de runtime propietario: los formatos `.ama10`/`.ama10q`/`.ama10d` y el cargador C11 requieren el framework del autor; no hay integración con ecosistemas estándar (transformers, vLLM, llama.cpp).
- Escalabilidad no demostrada: el autor indica que alcanzar calidad frontier requiere preentrenamiento a escala `val50m`/`edge1b` con destilación multi-teacher y RLVR, no realizado en este release.

## Enlaces

- Hugging Face: https://huggingface.co/toewpq/AMA-10
- Paper de referencia H-Net: https://arxiv.org/abs/2507.07955
- Artefactos incluidos en el repo: `AMA10_PSDC_CLEF_PAPER.md`, `ama10_small_v0.4_psdc.ama10`, `ama10_small_v0.4_psdc.ama10q`, `config.json`, `AUDIT_REPORT.md`
