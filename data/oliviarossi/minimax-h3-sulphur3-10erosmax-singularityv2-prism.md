# OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-Prism

## Resumen

Minimax-H3-Sulphur3-10Erosmax-SingularityV2-Prism es un modelo de difusión para vídeo generado mediante el fusión (merge) de tres checkpoints derivados de MiniMax-H3, un modelo de vídeo de MiniMaxAI. El autor, OliviaRossi, combina Sulphur-3, 10Eros-Max 8stepTurbo y Singularity V2 (ref2va) mediante una técnica propietaria denominada Tri-PRISM (Spectral Denoise, hyperspherical Fréchet SLERP, mediación de conflictos de signo y reanclaje de magnitud de filas), e incorpora además tres LoRAs horneados secuencialmente (DMAD, PDMD 4NFE y RealismSlider).

El resultado es un checkpoint de difusión en formato ComfyUI (BF16 e INT8 ConvRot) pensado para generación texto-a-vídeo e imagen-a-vídeo en pipelines locales. El interés práctico reside en que condensa en un único archivo las capacidades de tres variantes afinadas (aceleración de pasos, realismo y control de referencia) sin necesidad de encadenar LoRAs en tiempo de inferencia, y ofrece una versión INT8 cuantizada con error relativo L2 medio del 0,936 % sobre 200 capas lineales.

La ficha se basa únicamente en la información pública disponible en la model card y los metadatos de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (base MiniMax-H3); detalles internos no disponibles |
| Parametros totales | No disponible (checkpoint base referenciado de 66,28 GB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (FP32 en proyecciones AdaLN rank-8), INT8 ConvRot (`int8_tensorwise`, `convrot_groupsize=256`) |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License (más licencias de los modelos y LoRAs de origen) |
| Formato de pesos | safetensors (formato ComfyUI `diffusion_models`) |
| Tamano del repositorio | 61,4 GB |
| Libreria | comfyui |
| Pipeline | image-to-video (también text-to-video según tags) |
| Modelo base | MiniMaxAI/MiniMax-H3, SulphurAI/Sulphur-3, TenStrip/10Eros-Max, WarmBloodAban/Minimax-h3_Singularity |

## Arquitectura y entrenamiento

El modelo es un merge de difusión para vídeo construido sobre MiniMax-H3. La receta combina tres checkpoints: `Sulphur-3` (`s3.safetensors`), `10Eros-Max 8stepTurbo` (`10Eros_Max_8stepTurbo_v1.0_hybrid.safetensors`) y `Singularity V2 ref2va` (`Minimax-h3_Singularity_ref2va_v2_bf16.safetensors`, checkpoint completo de 66,28 GB plegado sobre una base compartida de AdaLN de rango 8). La fusión aplica Tri-PRISM con reducción de ruido espectral, SLERP hiperesférico de tres vías, mediación de conflictos de signo y reanclaje de magnitud de filas, junto con plegado exacto de curva AdaLN de rango 8 (`canonical_t1`).

Sobre el merge base se hornean tres LoRAs de forma secuencial: DMAD (`dmad_minimax_h3_8step_full_critic_comfyui.safetensors`) a escala 0,85, PDMD 4NFE (`minimax_h3_pdmd_4nfe_comfyui_v6.safetensors`) a escala 0,333 y `MMH3-RealismSlider-V1` a escala 1,5. No se dispone de información sobre el número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) empleados en el entrenamiento original de MiniMax-H3.

## Capacidades

- Generación de vídeo texto-a-vídeo (según tags del repositorio).
- Generación de vídeo imagen-a-vídeo (pipeline declarado).
- Aceleración de inferencia por pasos: los LoRAs horneados DMAD y PDMD 4NFE apuntan a regímenes de 4 a 8 pasos.
- Control de referencia (`ref2va`) heredado del checkpoint Singularity V2.
- Ajuste de realismo mediante el LoRA RealismSlider horneado a escala 1,5.
- Ejecución nativa en ComfyUI mediante `Load Diffusion Model` (`UNETLoader`), con soporte INT8 ConvRot desde ComfyUI v0.27.0.
- Capacidades de tool calling, agentes, razonamiento textual o multilingüismo: no disponibles (es un modelo de difusión de vídeo, no un LLM).

## Casos de uso

- Generación de clips publicitarios cortos: a partir de un prompt de texto se puede producir vídeo con el checkpoint BF16 en ComfyUI, aprovechando el LoRA de realismo horneado para reducir el ajuste manual de estética.
- Animación de retratos o personajes a partir de una imagen fija: el pipeline image-to-video permite animar una foto de entrada, y la variante `ref2va` heredada facilita mantener la identidad de referencia.
- Prototipado rápido de storyboards: la aceleración a 4-8 pasos (DMAD/PDMD) reduce el coste por iteración en fases de exploración visual.
- Despliegue en GPU de consumo con INT8 ConvRot: la variante cuantizada reduce el peso del checkpoint y permite cargarlo en equipos con menos VRAM que la versión BF16, a cambio de un error L2 medio del 0,936 % en las 200 capas cuantizadas.
- Investigación sobre técnicas de merge de modelos: el repositorio incluye `merge_report.json` con telemetría por capa de Tri-PRISM y de cuantización, útil para reproducir o analizar el proceso de fusión.
- Integración en flujos ComfyUI existentes: al ser un `diffusion_models` estándar, se puede sustituir el UNET de un workflow ya montado sin cambiar el resto del grafo (salvo requisito de ComfyUI >= v0.27.0 para INT8).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint base de referencia ocupa 66,28 GB en BF16 y el repositorio completo 61,4 GB; la variante BF16 del merge y la INT8 ConvRot tienen tamaños distintos, pero no se detallan.
- GPU recomendadas: no disponible. Por tamaño del checkpoint base, la inferencia en BF16 requiere GPUs de clase A100/H100 de 80 GB o configuraciones multi-GPU; no se confirma en la información.
- GPU de consumo: la variante INT8 ConvRot está pensada para reducir requisitos, pero no se especifica si cabe en RTX 4090 (24 GB) u otras.
- Despliegue: ComfyUI (>= v0.27.0 para INT8 ConvRot nativo), mediante `Load Diffusion Model` (`UNETLoader`) y colocando el `.safetensors` en `ComfyUI/models/diffusion_models/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minimax-H3-Sulphur3-10Erosmax-SingularityV2-Prism | Merge de difusión vídeo (ComfyUI) | No disponible (base 66,28 GB BF16) | No disponible | MiniMax H3 Community License | Hugging Face (OliviaRossi) |
| MiniMaxAI/MiniMax-H3 | Modelo base de vídeo | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |
| SulphurAI/Sulphur-3 | Finetune de vídeo | No disponible | No disponible | No disponible | Hugging Face |
| TenStrip/10Eros-Max | Finetune de vídeo (8stepTurbo) | No disponible | No disponible | No disponible | Hugging Face |
| WarmBloodAban/Minimax-h3_Singularity | Finetune de vídeo (ref2va) | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos de origen del merge, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un merge experimental de un autor individual con 0 descargas registradas en el momento de la consulta; no hay validación externa publicada.
- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad de vídeo.
- La licencia MiniMax H3 Community License impone restricciones que no se detallan en la información disponible; es necesario revisar el texto completo antes de uso comercial. Además, se heredan las licencias de los tres modelos base y de los tres LoRAs horneados.
- La cuantización INT8 ConvRot introduce un error relativo L2 medio del 0,936 % en las 200 capas lineales cuantizadas; puede afectar a la fidelidad visual en casos exigentes.
- El requisito de ComfyUI >= v0.27.0 para INT8 ConvRot limita la compatibilidad con instalaciones antiguas.
- No se especifican idiomas soportados ni sesgos conocidos; al ser un modelo de vídeo, los sesgos visuales y de representación no están documentados.
- Riesgo de alucinación visual (artefactos, incoherencias temporales) no evaluado en la información disponible.
- El nombre del repositorio (`...Prism`) y el título de la model card (`...TriPrism`) no coinciden; conviene verificar el archivo correcto antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-Prism
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Sulphur-3: https://huggingface.co/SulphurAI/Sulphur-3
- Modelo base 10Eros-Max: https://huggingface.co/TenStrip/10Eros-Max
- Modelo base Singularity: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- LoRA DMAD: https://huggingface.co/ZhengmingYu/DMAD
- LoRA PDMD 4NFE: https://huggingface.co/Iwannapose/minimax_h3_pdmd_4nfe_comfyui
- Vídeo de muestra: https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism/resolve/main/SkinSample.mp4 (enlace incluido en la model card; el repositorio referenciado en la URL no coincide con el ID de esta ficha)
