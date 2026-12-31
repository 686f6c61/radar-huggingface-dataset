# rambrogi/ComfyUI-H3-Continuity-Studio

## Resumen

ComfyUI-H3-Continuity-Studio es un repositorio de pesos auxiliares en formato safetensors publicado por el usuario rambrogi para el nodo personalizado ComfyUI-H3-Continuity-Studio, orientado a flujos de generación de vídeo con MiniMax H3 en ComfyUI. No es un modelo de lenguaje ni un modelo generativo completo: contiene tres artefactos compactos (2,63 MB en total) que actúan sobre un modelo base de difusión de vídeo (MiniMaxAI/MiniMax-H3 y Comfy-Org/MiniMax-H3) para mejorar la continuidad entre clips consecutivos, reducir el salto visible en las costuras ("seams") y calibrar el round-trip del VAE de vídeo.

El problema que resuelve es específico de los pipelines de vídeo multi-clip: al encadenar segmentos generados por difusión, aparecen inconsistencias fotométricas, deriva de luminancia y discontinuidades en la unión entre clips. El repositorio incluye una LoRA de rango 4 sobre el DiT, un calibrador de round-trip del VAE de vídeo de 24 canales y un adaptador de transición latente de bajo rango, todos entrenados con secuencias reales de continuación de MiniMax H3 y evaluados con particiones estrictamente separadas (held-out).

Es relevante ahora porque los flujos de generación de vídeo por segmentos son cada vez más comunes y estos pesos ofrecen mejoras medibles y verificables con checksums SHA-256, integrados en un nodo de ComfyUI v3.1.0+, con licencia MIT y sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 4 sobre DiT de MiniMax H3 (bloques 20, 24, 28, 32, 36, 40, 44, 47; proyecciones qkv_proj y out_proj) + calibrador VAE 24 ch + adaptador latente de bajo rango |
| Parametros totales | No disponible (pesos: 2,53 MB LoRA + 75 KB calibrador + 24 KB adaptador = 2,63 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto; opera sobre clips de vídeo) |
| Tipos de cuantizacion | No disponible (pesos safetensors; el modelo base usa bf16/fp16) |
| Idiomas soportados | No disponible (modelo de vídeo, sin interfaz de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (tres ficheros: `h3_seam_continuity_lora_v1`, `h3_vae_roundtrip_calibrator_v1`, `h3_seam_transition_adapter_v1`) |
| Modelo base | MiniMaxAI/MiniMax-H3 y Comfy-Org/MiniMax-H3 |
| Repo | 0,0 GB (tamaño de repo reportado; los pesos suman 2,63 MB) |
| Descargas / likes | 0 / 0 en el momento de la consulta |

## Arquitectura y entrenamiento

El componente principal es `h3_seam_continuity_lora_v1.safetensors`, una LoRA de rango 4 (alpha=4.0) aplicada a las proyecciones `qkv_proj` y `out_proj` de los bloques de transformer 20, 24, 28, 32, 36, 40, 44 y 47 del DiT de MiniMax H3 (`MiniMaxH3Model`). Se carga con el `LoraLoaderModelOnly` estándar de ComfyUI o con los nodos `H3C_LearnedContinuity`, `H3C_ContinuationModel` y `H3C_ClipLoraRouter`. La fuerza recomendada es 0,55–0,75 (por defecto 0,65); con `seam_scoped = true` la modificación se limita a los tokens de costura posteriores a la continuación, de modo que el clip 1 permanece bit-idéntico.

Los otros dos artefactos son: un calibrador de round-trip del VAE de vídeo de 24 canales con proyección fotométrica por fase, cuyo entrenamiento garantiza una fuga inferior a 1e-6 en el subespacio nulo ortogonal de 21 dimensiones (geometría y movimiento); y un adaptador de transición latente de costura de bajo rango consciente de la fase con invarianza exacta del prefijo transportado (carryErr = 0.0). El entrenamiento se realizó en Colab sobre secuencias reales de continuación multi-clip de MiniMax H3 frente a los checkpoints oficiales de Comfy-Org (`vae/minimax_h3_video_vae_fp16.safetensors` y `diffusion_models/minimax_h3_ref2va_pruned_bf16.safetensors`), con particiones estrictamente separadas. No se especifican volumen de vídeo, número de pasos ni técnica de optimización en la información disponible.

## Capacidades

- Mejora de continuidad entre clips generados con MiniMax H3 en ComfyUI: reduce la discontinuidad visible en la unión entre segmentos consecutivos.
- Calibración fotométrica del VAE de vídeo de 24 canales: corrige la deriva de luminancia y el error de color introducido en cada round-trip del VAE.
- Adaptador de transición latente de costura: suaviza el paso entre segmentos respetando una invarianza exacta del prefijo transportado.
- Integración directa con ComfyUI: carga mediante `LoraLoaderModelOnly` y mediante los nodos `H3C_LearnedContinuity`, `H3C_SeamLatentPolish`, `H3C_SeamLatentPolish`, `H3C_ClipLoraRouter`, `H3C_Timeline`, `H3C_ContinuityProtection`, `H3C_DiskCache` y `H3C_SaveSegment`.
- Modo de alcance por costura (`seam_scoped`): permite aplicar la LoRA solo a los tokens posteriores a la continuación, manteniendo el bit-idéntico del primer clip.
- Reproducibilidad verificable: manifiesto con checksums SHA-256 por fichero y script `weights_manifest.py`.
- No soporta generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües: es un conjunto de pesos de adaptación de vídeo, no un modelo base.

## Casos de uso

- **Vídeo multi-clip en ComfyUI con MiniMax H3**: encadenar varios segmentos generados por difusión usando el flujo de ejemplo `examples/default_workflow_v3.1.0_rc1_continuity.json` y los nodos `H3C_LearnedContinuity` (antes del muestreo) y `H3C_SeamLatentPolish` (después del muestreador, antes de `H3C_DiskCache`/`H3C_SaveSegment`); la LoRA reduce la discontinuidad de costura y el calibrador elimina la deriva fotométrica.
- **Reproducción de round-trips del VAE en pipelines de vídeo**: en flujos que codifican y decodifican latentes varias veces (por ejemplo, edición iterativa o segmentación), el calibrador `h3_vae_roundtrip_calibrator_v1` aplica una proyección fotométrica por fase que limita la deriva de luminancia (en 20 saltos reales, −32,8 % de deriva mediana de luma y +1,07 dB de PSNR).
- **Integración con el `LoraLoaderModelOnly` estándar**: para flujos de ComfyUI que no usan el nodo personalizado, basta situar `h3_seam_continuity_lora_v1.safetensors` en `ComfyUI/models/loras/` y aplicar fuerza 0,55–0,75; sirve para pipelines existentes con el modelo DiT de MiniMax H3.
- **Verificación de integridad en producción**: automatizar la comprobación SHA-256 de los tres ficheros frente a `manifest.json` para asegurar que los nodos de continuidad cargan los pesos esperados antes de lanzar un render.
- **Pipelines automatizados o standalone**: descargar los pesos por CLI (`hf download`) en entornos sin instalación completa del nodo, por ejemplo en un worker de renderizado o en CI dedicado a validación de salida de vídeo.
- **Calibración de color entre clip 1 y siguientes**: usar `H3C_Timeline` con `vae_calibrator_strength` para ajustar la proyección fotométrica según la fase del clip y reducir los saltos de luminancia en la unión (en pares reales, −45,1 % de paso de luma en la unión).
- **Control de deriva en composiciones largas**: aplicar `H3C_ContinuityProtection` y `H3C_SeamLatentPolish` en cadenas de muchos clips para limitar la acumulación de error entre segmentos sin necesidad de reentrenar el modelo base.

## Benchmarks y rendimiento

Evaluación held-out publicada en la model card (particiones separadas del entrenamiento, verificadas por el autor). No se han publicado resultados de MMLU, HumanEval ni GSM8K porque no es un modelo de lenguaje.

| Componente | Metrica | Baseline | Con pesos | Mejora |
|---|---|---|---|---|
| `h3_vae_roundtrip_calibrator_v1` | PSNR por fase (24 ch) | factores lineales estáticos | 30,696 dB | +7,852 dB |
| `h3_vae_roundtrip_calibrator_v1` | CIELAB ΔE76 | 8,141 | 5,045 | −38,0 % |
| `h3_vae_roundtrip_calibrator_v1` | Fuga en subespacio nulo (21-D) | — | < 1e-6 | — |
| `h3_vae_roundtrip_calibrator_v1` (20 saltos reales) | PSNR | — | — | +1,07 dB |
| `h3_vae_roundtrip_calibrator_v1` (20 saltos reales) | SSIM | 0,7547 | 0,7696 | +0,0149 |
| `h3_vae_roundtrip_calibrator_v1` (20 saltos reales) | ΔE76 | — | — | −12,5 % |
| `h3_vae_roundtrip_calibrator_v1` (20 saltos reales) | Deriva mediana de luma | — | — | −32,8 % |
| `h3_vae_roundtrip_calibrator_v1` (20 saltos reales) | MSE latente | — | — | −12,2 % |
| `h3_seam_continuity_lora_v1` | RF velocity MSE (validación 50 bloques) | 7,27789 | 7,04054 | −3,26 % |
| `h3_seam_continuity_lora_v1` | Post-seam x0 MSE | 2,40335 | 2,32210 | −3,38 % |
| `h3_seam_continuity_lora_v1` | Cross-seam velocity L1 | — | — | −1,41 % |
| `h3_seam_transition_adapter_v1` | Invarianza del prefijo transportado | — | max_carry_err = 0,0 | exacta |
| `h3_seam_transition_adapter_v1` | PSNR sobre costura perturbada | 30,547 dB | 33,329 dB | +2,782 dB |
| `h3_seam_transition_adapter_v1` | Error de paso de costura | — | — | −44,1 % |
| `h3_seam_transition_adapter_v1` (pares reales H3) | `seam_pop_ratio` (píxel) | 2,5319 | 1,6958 | −33,0 % |
| `h3_seam_transition_adapter_v1` (pares reales H3) | Paso de luma en la unión (u8) | 4,6735 | 2,5669 | −45,1 % |

## Requisitos de hardware

- **Memoria**: los tres ficheros suman 2,63 MB, por lo que el requisito extra de VRAM respecto al modelo base MiniMax H3 es despreciable; el coste real lo determina el DiT y el VAE de MiniMax H3 en bf16/fp16, cuyos requisitos concretos no están disponibles en la información proporcionada.
- **GPU**: las métricas de entrenamiento se obtuvieron en Colab, pero la model card no especifica el acelerador; no hay GPU recomendada publicada para inferencia. Cualquier GPU capaz de ejecutar el DiT MiniMax H3 en ComfyUI es suficiente para cargar los adaptadores.
- **GPU de consumo**: cabe en cualquier GPU de consumo que ya ejecute el modelo base, ya que los pesos añadidos son de tamaño despreciable; no se detalla qué modelos concretos soportan el DiT base.
- **Despliegue**: ComfyUI (v3.1.0+ del nodo ComfyUI-H3-Continuity-Studio) con `LoraLoaderModelOnly` o los nodos H3C; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a vídeo).
- **Latencia y throughput**: no disponibles. El único dato relacionado es que los pesos están entrenados en Colab y que la evaluación se realizó sobre 50 bloques del DiT y 20 saltos de round-trip del VAE.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la información proporcionada. Los pesos de continuidad de ComfyUI-H3-Continuity-Studio son específicos del DiT y del VAE de MiniMax H3 y no tienen equivalente documentado en la fuente.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComfyUI-H3-Continuity-Studio (este repo) | LoRA + calibrador VAE + adaptador de costura para MiniMax H3 | 2,63 MB de pesos | no aplica | MIT | Hugging Face + nodo ComfyUI |
| MiniMaxAI/MiniMax-H3 | Modelo base de generación de vídeo | no disponible | no disponible | no disponible | no disponible |
| Comfy-Org/MiniMax-H3 | Reempaquetado ComfyUI del modelo base | no disponible | no disponible | no disponible | no disponible |
| Alternativas de continuidad para vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Específico de MiniMax H3**: los pesos están entrenados contra los checkpoints `minimax_h3_ref2va_pruned_bf16.safetensors` y `minimax_h3_video_vae_fp16.safetensors`; no son transferibles a otros modelos de vídeo.
- **No es un modelo autónomo**: no genera vídeo por sí mismo ni acepta prompts; requiere el nodo ComfyUI-H3-Continuity-Studio v3.1.0+ o `LoraLoaderModelOnly` sobre el DiT base.
- **Sesgos**: no hay información sobre sesgos del dataset de entrenamiento, que consiste en secuencias reales de continuación de MiniMax H3.
- **Alucinación**: no aplica como en un LLM, pero la LoRA modifica tokens de costura; su fuerza (0,55–0,75) es un hiperparámetro que puede afectar la fidelidad del contenido si se sube en exceso.
- **Licencia MIT**: permite uso comercial y modificación con atribución; no obstante, el modelo base MiniMax H3 tiene su propia licencia no especificada en esta fuente y debe verificarse por separado.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-31; el tamaño de repo reportado (0,0 GB) no coincide con el contenido descrito (2,63 MB), lo que sugiere una subida reciente o incompleta.
- **Sin información de exportación a otros formatos**: solo safetensors; no hay GGUF ni cuantizaciones publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rambrogi/ComfyUI-H3-Continuity-Studio
- LoRA de continuidad: https://huggingface.co/rambrogi/ComfyUI-H3-Continuity-Studio/resolve/main/h3_seam_continuity_lora_v1.safetensors
- Calibrador VAE: https://huggingface.co/rambrogi/ComfyUI-H3-Continuity-Studio/resolve/main/h3_vae_roundtrip_calibrator_v1.safetensors
- Adaptador de transición: https://huggingface.co/rambrogi/ComfyUI-H3-Continuity-Studio/resolve/main/h3_seam_transition_adapter_v1.safetensors
- Manifiesto con checksums: https://huggingface.co/rambrogi/ComfyUI-H3-Continuity-Studio/resolve/main/manifest.json
- Nodo ComfyUI-H3-Continuity-Studio: https://github.com/KadoBOT/ComfyUI-H3-Continuity-Studio
- Informe de evaluación held-out: https://github.com/KadoBOT/ComfyUI-H3-Continuity-Studio/blob/main/docs/research/2026-12-25-colab-trained-continuity-eval.md
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
