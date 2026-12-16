# StudioYebisu-ship-it/Nemotron-Labs-Image-30B-A3B-W5W4-GPTQ-24GB-ComfyUI

## Resumen

Nemotron-Labs-Image-30B-A3B W5/W4 Mixed GPTQ (24GB ComfyUI) es una cuantización de precisión mixta W5A8/W4A8 del modelo de generación de imágenes por texto `nvidia/Nemotron-Labs-Image-30B-A3B`, publicada por el usuario `StudioYebisu-ship-it`. El objetivo es permitir que el modelo completo resida de forma permanente en una GPU de 24 GB (por ejemplo, una RTX 4090) dentro de ComfyUI, sin podar expertos y manteniendo una fidelidad de distribución (KL) frente al modelo BF16 de 60,8 GiB cercana a la del original.

El modelo base es un generador de imágenes autoregresivo con arquitectura híbrida Mamba2 + atención y capas MoE (30B parámetros totales, 3B activos, 128 expertos enrutados en 23 capas MoE). La cuantización emplea GPTQ con rotación Hadamard ConvRot en espacio de Hessian a 4096 tokens, kernels CUDA NVRTC personalizados y una asignación de precisión asimétrica por capa (10 capas w5/w5, 4 capas w5/w4 y 9 capas w4/w4).

Es relevante porque demuestra que un modelo de imagen de 30B MoE puede ejecutarse íntegramente en VRAM de consumo con una pérdida de fidelidad medible y pequeña (KL `all4_own = 0.03382` frente a 0.05299 de un baseline W4A8 uniforme). Su uso está restringido a fines no comerciales por la licencia NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + atención con capas MoE (modelo base autoregresivo de imagen) |
| Parametros totales | 30B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | No disponible (la calibración usa hasta 4096 tokens de visión por imagen) |
| Tipos de cuantizacion | W5A8 / W4A8 mixto (GPTQ con ConvRot); densos en BF16; expertos compartidos en int8 ConvRot (group=64) |
| Idiomas soportados | No disponible (la model card menciona evaluación de prompts en inglés y japonés) |
| Licencia | NVIDIA License (uso no comercial, sección 3.3) |
| Formato de pesos | safetensors (formato ComfyUI, `nemotron_labs_image_30b_a3b_w5w4_gptq_24gb.safetensors`, 22.900 GiB) |

## Arquitectura y entrenamiento

El modelo base combina bloques Mamba2, atención y 23 capas MoE con 128 expertos enrutados por capa. La cuantización de este repositorio (denominada V3-6b) mantiene los módulos densos (Mamba2, atención y `lm_head` de visión) en BF16, cuantiza los expertos compartidos a int8 con rotación ConvRot (grupo de 64) y aplica GPTQ con rotación Hadamard 64×64 en espacio ConvRot a los expertos enrutados, calibrado con hasta 4096 tokens de visión por imagen sobre 16 prompts, con `damp = 0.05` y encogimiento `/512.0`.

La asignación de bits es asimétrica dentro de cada capa MoE: 10 capas usan w5/w5 (L22, L24, L27, L29, L31, L34, L36, L38, L43, L51), 4 capas usan w5/w4 (L6, L17, L40, L47) y 9 capas usan w4/w4 (L1, L3, L8, L10, L13, L15, L20, L45, L49). No se poda ningún experto (128/128 retenidos). El presupuesto total de expertos enrutados es de 18.492.589.440 bytes (17,25 GiB), asignado mediante programación dinámica sobre un perfil de sensibilidad. Se incluye un parche de nodos ComfyUI (`patches/comfyui_nemotron_pruned_mixed.patch`) con kernels CUDA NVRTC que implementan la precisión mixta `up_proj`/`down_proj`.

## Capacidades

- Generación de imágenes a partir de texto (pipeline `text-to-image`), en resolución 1024×1024 con `batch=1` y `batch=4`.
- Generación autoregresiva con decodificación rápida (`FastDecoder`) verificada frente a `forward_sequence` con paridad de logits `cos = 0.999993–0.999994`.
- Integración con ComfyUI mediante nodo y parche propios (`ComfyUI-Nemotron-Image`).
- Capacidad multilingüe parcial en prompts: se reportan métricas KL separadas para inglés (`EN3_own`) y japonés (`JP_own`).
- Retención completa de expertos, lo que según la model card preserva capacidades raras y no inglesas.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión de entrada ni modo de razonamiento.

## Casos de uso

- Generación de imágenes en estación de trabajo con GPU de 24 GB: el checkpoint de 22,900 GiB con pico de 20,7790 GiB en `batch=1` a 1024×1024 permite ejecutar el modelo completo sin descargar expertos a RAM, usando ComfyUI con `experts_on_card=True`.
- Investigación en cuantización de modelos MoE: los ficheros `metadata/sensitivity_profile_v3.json`, `metadata/allocation_plan.json` y `metadata/v3_ablation_results.json` permiten reproducir y comparar asignaciones de bits por capa frente a baselines RTN y W4A8 uniforme.
- Evaluación de fidelidad de cuantización: las métricas KL (`all4_own`, `EN3_own`, `JP_own`, `all4_frc`, `EN3_frc`) frente al BF16 de 60,8 GiB sirven como referencia para validar pipelines de cuantización GPTQ en modelos de imagen.
- Prototipado de flujos de imagen en ComfyUI: el parche de nodos y el checkpoint en formato ComfyUI permiten montar un pipeline text-to-image local con prompts en inglés y japonés para experimentación.
- Benchmarking de memoria en GPUs de consumo: los datos de pico de VRAM (20,7790 GiB en `batch=1`, 21,0014 GiB en `batch=4`, 5,0031 GiB para decodificación VAE L24SQ) permiten planificar despliegues en tarjetas de 24 GB.
- Docencia y demostraciones no comerciales: la licencia permite uso en investigación y evaluación, por lo que es adecuado para aulas, talleres y pruebas de concepto internas.

## Benchmarks y rendimiento

Fidelidad cuantitativa (imágenes held-out con 4096 tokens, KL frente a BF16 de 60,8 GiB, `T=0.9`; menor es mejor):

| Variante | Residente en 24 GB | `module_bytes` | `all4_own` | `EN3_own` | `JP_own` | `all4_frc` | `EN3_frc` | Configuración |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `ALL-W4 RTN` | Sí | — | 0.05299 | 0.03988 | 0.09231 | 0.03814 | 0.03100 | Baseline W4A8 uniforme |
| `V2-C` | Sí | 20.35 GiB | 0.04467 | 0.03467 | 0.07466 | — | — | W4/W6 mixto + podado + RTN |
| `V3-3` | Sí | 20.5644 GiB | 0.03813 | 0.02732 | 0.07053 | 0.02329 | 0.01899 | Podado + GPTQ (`n_cal=1536, damp=0.01`) |
| `V3-6a` | Sí | 20.5644 GiB | 0.03407 | 0.02539 | 0.06010 | 0.02120 | 0.01751 | Podado (`L1=80,L3=112`) + GPTQ (`n_cal=4096, damp=0.05`) |
| `V3-6b` (publicado) | Sí | 20.6033 GiB | 0.03382 | 0.02575 | 0.05803 | 0.02135 | 0.01778 | Sin poda (128) + densos BF16 + GPTQ (`n_cal=4096, damp=0.05`) |
| `V3-6c` | Sí | 20.5667 GiB | 0.03493 | 0.02636 | 0.06064 | 0.02180 | 0.01813 | Podado + `--int8-i...` (truncado en la model card) |

Verificación del checkpoint subido (reconstrucción en A100-80GB, SHA-256 `cf2ab039...`): `experts_on_card=True`, `module_bytes=20.6033 GiB`, paridad de logits `cos = 0.999993` (`top1 = (176505, 176505)`), KL con semilla 42 en 4 imágenes held-out a `T=0.9`: `all4_own = 0.03493`, `EN3_own = 0.02585`, `JP_own = 0.06217`.

Pico de VRAM en ejecución: 20,7790 GiB (`batch=1`, 1024×1024, solo LM, `reserved=20.8809 GiB`, `18.17s`); 21,0014 GiB en `batch=4`; 5,0031 GiB para decodificación VAE L24SQ tras descargar el LM.

## Requisitos de hardware

- VRAM estimada: 20,6033 GiB de módulos; pico de generación aislada de 20,7790 GiB (`batch=1`, 1024×1024) y 21,0014 GiB (`batch=4`); decodificación VAE adicional de 5,0031 GiB tras liberar el LM.
- GPU recomendadas: cualquier GPU con al menos 24 GB de VRAM (el objetivo declarado es RTX 4090); la verificación del checkpoint se realizó en A100-80GB.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con `experts_on_card=True` y sin volcar expertos a RAM (`experts_in_ram=False`).
- Opciones de despliegue: ComfyUI con el nodo `ComfyUI-Nemotron-Image` y el parche `patches/comfyui_nemotron_pruned_mixed.patch` (kernels CUDA NVRTC); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 18,17 s por generación aislada `batch=1` de 1024×1024 (solo LM); no se proporcionan cifras de throughput para `batch=4`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Image-30B-A3B W5/W4 GPTQ (este repo) | 30B totales, 3B activos (MoE) | No disponible | KL `all4_own = 0.03382`; 20,7790 GiB pico | NVIDIA License (no comercial) | Hugging Face, formato ComfyUI |
| Nemotron-Labs-Image-30B-A3B (BF16 original) | 30B totales, 3B activos (MoE) | No disponible | Referencia BF16 (60,8 GiB) | NVIDIA License (no comercial) | Hugging Face (`nvidia/Nemotron-Labs-Image-30B-A3B`) |
| ALL-W4 RTN (baseline de cuantización) | 30B totales, 3B activos (MoE) | No disponible | KL `all4_own = 0.05299` | Derivada de NVIDIA License | Documentado en la model card, no publicado como repo independiente |
| V3-6a (variante podada) | 30B totales, 3B activos (MoE) | No disponible | KL `all4_own = 0.03407`; 20,5644 GiB | Derivada de NVIDIA License | Documentado en la model card |

No se dispone de datos de benchmarks de modelos de imagen de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia NVIDIA (sección 3.3): uso exclusivamente no comercial (investigación o evaluación), salvo para NVIDIA Corporation y sus afiliados. No apto para producción comercial.
- La cuantización introduce degradación medible frente al BF16: KL `all4_own` de 0,03382 y `JP_own` de 0,05803, con mayor pérdida en japonés que en inglés.
- El parche de ComfyUI modifica código GPL v3.0 (`PedroMarinhoDev/ComfyUI-Nemotron-Image`); hay que respetar las obligaciones de dicha licencia al redistribuir.
- El proyecto no está afiliado, patrocinado ni respaldado por NVIDIA Corporation.
- La model card está redactada mayoritariamente en japonés e inglés; no hay información sobre sesgos, tasas de alucinación visual ni límites de contexto del modelo base.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una publicación de terceros, no oficial de NVIDIA.
- La variante `V3-6c` aparece truncada en la model card (`--int8-i...`), por lo que su configuración exacta no está disponible.
- No se documentan requisitos de versión de ComfyUI, CUDA ni controladores para los kernels NVRTC.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/Nemotron-Labs-Image-30B-A3B-W5W4-GPTQ-24GB-ComfyUI
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B
- Nodo ComfyUI referenciado: https://github.com/PedroMarinhoDev/ComfyUI-Nemotron-Image
- Parche de nodos ComfyUI: `patches/comfyui_nemotron_pruned_mixed.patch` (dentro del repositorio)
- Licencia NVIDIA: `LICENSE` (dentro del repositorio)
