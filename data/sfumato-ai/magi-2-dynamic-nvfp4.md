# sfumato-ai/MAGI-2-Dynamic-NVFP4

## Resumen
MAGI-2-Dynamic-NVFP4 es una cuantización de precisión mixta del modelo de difusión audio-video `sand-ai/MAGI-2` (482,26B parámetros), empaquetada por Sfumato AI para su motor de inferencia `tela`. El modelo original, desarrollado por SANDAI PTE. LIMITED (Sand AI), es un DiT (Diffusion Transformer) multimodal de 40 capas que genera vídeo y audio sincronizados a partir de texto e imagen, con una arquitectura híbrida Dense-MM + Sparse-MoE.

La cuantización reduce el peso de 965,09 GB en BF16 a 260,94 GiB (280,19 GB) distribuidos en 41 shards de `.safetensors`, una reducción de 3,44×. La estrategia combina BF16 para tensores críticos (480 tensores: normas, routers, adaptadores de modalidad, sinks de atención), INT8-ConvRot para las proyecciones densas (304 tensores) y NVFP4 nativo de Blackwell para los expertos MoE (72 tensores, 4,50 bpw de media). Es relevante porque permite ejecutar un modelo de 482B parámetros en GPU Blackwell consumer (RTX 5090) o profesional (RTX PRO 6000), algo inviable en BF16.

La contrapartida es la dependencia estricta de hardware: requiere instrucciones FP4 MMA nativas de NVIDIA Blackwell (`sm_120`/`sm_121`), por lo que no funciona en RTX 30/40 ni en aceleradores no NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) híbrido Dense-MM + Sparse-MoE, 40 capas |
| Parámetros totales | 482,26B |
| Parámetros activos | no disponible (4.096 expertos por capa MoE en 36 capas) |
| Longitud de contexto | no disponible (modelo de difusión, no de texto) |
| Tipos de cuantización | BF16 (480 tensores), INT8-ConvRot (~8,24 bpw, 304 tensores), NVFP4 E2M1 + UE4M3 blk-16 (72 tensores, 4,50 bpw) |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license (other) |
| Formato de pesos | safetensors (41 shards, 260,94 GiB / 280,19 GB) |

## Arquitectura y entrenamiento
El modelo base es un DiT audio-video de 40 capas con estructura híbrida: 4 capas densas multimodales (capas 0-1 y 38-39) y 36 capas sparse-MoE (capas 2-37) con 4.096 expertos por capa. Incluye adaptadores de modalidad de entrada/salida (vídeo, audio y texto), proyecciones de hiperconexión de manifold de 4 flujos (`mhc_attn`, `mhc_mlp`), sinks de atención y routers MoE. La cuantización preserva en BF16 exacto todos estos componentes sensibles (480 tensores), aplica INT8-ConvRot a las proyecciones densas (`linear_qkv`, `linear_proj`, FFN densas, `split`/`merge`, `shared_*`, `modality_*`) y cuantiza a NVFP4 nativo los bancos de expertos (`W_gate_up`, `W_down`) con escalas `UE4M3` por bloque de 16 elementos y `weight_scale_2` FP32 por tensor en layout `row_major_low_even`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO. La cuantización se realizó directamente desde los pesos BF16 oficiales de `sand-ai/MAGI-2` mediante el perfil `dynamic-nvfp4` de `tela` (`native/src/models/magi2/quant_plan.cpp` y `tools/magi2_quantize_modal.py`).

## Capacidades
- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado.
- Generación de vídeo a partir de imagen (image-to-video) mediante condicionamiento `--ref` o `--first-frame`.
- Generación de audio conjunta (audio-video generation) con códec EAR-VAE a 44,1 kHz estéreo.
- Control de resolución, relación de aspecto, fps y duración (ejemplo canónico: 540p, 9:16, 25 fps, 5 s, 126 frames).
- Decodificación con TurboVAED y VAE de vídeo Wan2.2 para condicionamiento.
- Modo `--spark on` para el pipeline de generación.
- Codificador de texto externo Qwen3.5-27B (no incluido en el repo) con tokenizer propio.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (es un modelo de difusión, no un LLM).

## Casos de uso
- Generación de clips verticales para redes sociales: el modelo produce vídeo 9:16 a 540p y 25 fps con audio sincronizado en 16 pasos, adecuado para contenido corto de 5 segundos con condicionamiento por imagen de referencia.
- Publicidad y prototipado creativo: a partir de una imagen de producto (`--ref`) se generan variaciones de vídeo con audio, reduciendo el coste frente a rodaje o render 3D.
- Doblaje y locución sintética integrada: al generar audio y vídeo en el mismo modelo, se evita la desincronización típica de pipelines separados de vídeo y TTS.
- Previsualización de escenas para cine o animación: el modo image-to-video con `--first-frame` permite animar storyboards manteniendo coherencia con el frame inicial.
- Investigación en modelos de difusión multimodal: la cuantización NVFP4 permite experimentar con un DiT de 482B en una sola GPU Blackwell, algo imposible en BF16.
- Despliegue en estaciones de trabajo con RTX PRO 6000 (96 GiB): el footprint de 260,94 GiB obliga a repartir shards o usar memoria unificada, pero es viable en entornos de un solo nodo con suficiente VRAM o swap.
- Benchmarking de cuantización: sirve como referencia para comparar calidad y velocidad de NVFP4 frente a INT8-ConvRot o W4A8 en el mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas de calidad, determinismo y velocidad medidas en `tela` sobre RTX PRO 6000 Blackwell (96 GiB, `sm_120`) con la escena canónica Scene 10 (Cara Bed Whisper, 512×896, 25 fps, 5 s, 16 pasos, seed 42), pero los valores numéricos no aparecen en el fragmento proporcionado.

## Requisitos de hardware
- VRAM estimada: el checkpoint ocupa 260,94 GiB (280,19 GB) en disco; la inferencia completa requiere cargar los 41 shards, por lo que se necesita un entorno con al menos ~280 GB de memoria (VRAM o memoria unificada/swap).
- GPU recomendadas: NVIDIA Blackwell exclusivamente, `sm_120` (RTX 5090, RTX PRO 6000, B200) y `sm_121` (DGX Spark GB10). Las instrucciones FP4 MMA nativas (`tcgen05` / `mma.sync.aligned.kind::mxf4nvf4`) no existen en generaciones anteriores.
- No cabe en GPU consumer de generaciones previas (RTX 30/40, `sm_86`/`sm_89`); en esos casos el autor recomienda usar cuantizaciones INT8-ConvRot, W4A8 o EXL3 de MAGI-2.
- Opciones de despliegue: motor `tela` (repositorio `sfumato-ai/tela`) compilado con CUDA 12.8+ para `sm_120`/`sm_121`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (es un modelo de difusión, no un LLM).
- Activos auxiliares necesarios: codificador de texto Qwen3.5-27B (W4A8 INT), tokenizer Qwen3.5-27B, VAE de vídeo Wan2.2, TurboVAED, códec de audio EAR-VAE 44 kHz y `audio_latent_stats.safetensors`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-Dynamic-NVFP4 | 482,26B (MoE) | no aplica (difusión) | no disponible | magi-model-community-license | Hugging Face, requiere `tela` + Blackwell |
| sand-ai/MAGI-2 (BF16) | 482,26B (MoE) | no aplica | referencia completa | magi-model-community-license | Hugging Face, 965,09 GB |
| Cuantizaciones INT8-ConvRot / W4A8 / EXL3 de MAGI-2 | 482,26B | no aplica | no disponible | magi-model-community-license | mencionadas por el autor, no enlazadas |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- Dependencia estricta de hardware Blackwell (`sm_120`/`sm_121`): no ejecutable en RTX 30/40 ni en GPUs AMD/Intel.
- Footprint de 260,94 GiB: requiere estaciones de trabajo con VRAM o memoria unificada muy elevada; no es desplegable en GPUs consumer de gama media.
- Licencia `magi-model-community-license` (other): es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial; no se documentan aquí los términos exactos.
- Al ser una cuantización de 4 bits en los expertos MoE, puede introducir degradación de calidad frente al BF16 original; la model card afirma verificación de calidad pero no aporta cifras en el fragmento disponible.
- Riesgo de artefactos y alucinación visual/auditiva inherente a los modelos de difusión generativa, especialmente en audio sincronizado.
- Idiomas soportados no disponibles: el comportamiento multilingüe del codificador de texto Qwen3.5-27B condiciona la calidad de los prompts.
- Requiere activos auxiliares externos (Qwen3.5-27B, VAEs, códec de audio) que no están incluidos en el repositorio; sin ellos el modelo no es funcional.
- El autor indica que la cuantización se hizo con `tela` y está pensada para ese motor; el soporte en otros frameworks no está documentado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sfumato-ai/MAGI-2-Dynamic-NVFP4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Motor `tela`: https://github.com/sfumato-ai/tela
- Perfil de Sfumato AI: https://huggingface.co/sfumato-ai
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face.
