# sfumato-ai/MAGI-2-UD-EXL3-2.5

## Resumen

MAGI-2-UD-EXL3-2.5 es una cuantización de precisión mixta del modelo de difusión audio-video `sand-ai/MAGI-2`, publicada por Sfumato AI para su runtime `tela`. El modelo original es un Diffusion Transformer (DiT) híbrido denso-MoE de 40 capas y 482.260 millones de parámetros, orientado a generación conjunta de vídeo y audio a partir de texto e imagen. Esta derivada reduce el peso en disco a 169,56 GB, un 5,69× menos que los pesos BF16 originales (965,09 GB), mediante una combinación de capas críticas en BF16, proyecciones densas en INT8-ConvRot y bancos de expertos MoE en EXL3 a 2,556 bits por peso.

La relevancia de esta release es de despliegue: el perfil `ud-exl3-2.5` está calibrado con Hessianos multi-timestep y busca conservar la calidad del modelo base mientras permite ejecutar un DiT de casi medio billón de parámetros en GPUs CUDA de consumo y profesional (RTX 30/40, Hopper y Blackwell), con soporte nativo para `sm_86`, `sm_89`, `sm_90`, `sm_120` y `sm_121`. Es, por tanto, una ficha de interés para equipos que quieran evaluar generación de vídeo con audio en infraestructura propia sin recurrir a clústeres de memoria.

El modelo se distribuye en 41 shards `.safetensors` autocontenidos con `config.json`, el índice de pesos y las estadísticas de latente de audio incluidas, y requiere assets auxiliares externos (encoder de texto Qwen3.5-27B, VAE de vídeo y códec de audio EAR-VAE) para su ejecución completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT audio-vídeo híbrido Dense-MM + Sparse-MoE, 40 capas (4 densas multimodales + 36 MoE) |
| Parámetros totales | 482,26 mil millones (modelo base); 93.551.407.376 según metadatos del Hub para esta derivada |
| Parámetros activos | No disponible (4.096 expertos por capa MoE; ratio de activación no publicado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Precisión mixta: BF16 (480 tensores críticos), INT8-ConvRot (304 proyecciones densas, ~8,24 bpw), EXL3 MCG con Viterbi trellis y LDLQ (72 bancos MoE, 2,556 bpw de media; 3b/4b en capas 2-5 y 34-37, 2b/3b en capas 6-33) |
| Idiomas soportados | No disponible |
| Licencia | magi-model-community-license (licencia `other` en el Hub) |
| Formato de pesos | safetensors (41 shards, 169,56 GB / 157,91 GiB) |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer para generación conjunta de audio y vídeo con 40 capas: 4 capas densas multimodales en los extremos (0-1 y 38-39) y 36 capas de MoE disperso en el interior (2-37), cada una con 4.096 expertos. Incluye adaptadores de modalidad separados para vídeo, audio y texto, proyecciones de hyperconexión de manifold de 4 streams (`mhc_attn`, `mhc_mlp`), attention sinks y proyecciones de gating (`attention.linear_g`), además de proyecciones `split`/`merge` y MLP compartidas y de modalidad dentro de las capas MoE.

La cuantización se realizó directamente desde los pesos BF16 oficiales de `sand-ai/MAGI-2` mediante el perfil `ud-exl3-2.5` de `tela` (`native/src/models/magi2/quant_plan.cpp`, `tools/magi2_quantize_modal.py`), calibrada con Hessianos empíricos multi-timestep `H_tri` capturados en 24 clips estratificados del dataset `sfumato-ai/tela-calibration-suite`. Los expertos MoE (`W_gate_up` y `W_down`, que representan el 96,18 % de los parámetros) se cuantizan con búsqueda Viterbi trellis EXL3 por lotes y feedback de error LDLQ. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens, composición ni si se empleó RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video), con condicionamiento por `--first-frame` o `--ref` usando el VAE de Wan2.2.
- Generación conjunta de audio sincronizado con el vídeo (audio-video generation), con códec de audio EAR-VAE a 44 kHz.
- Control de resolución, relación de aspecto, fps y duración mediante parámetros de render (ejemplo documentado: 540p, 9:16, 25 fps, 5 segundos).
- Modo Turbo con pasos reducidos (16 pasos documentados en el ejemplo de la model card).
- Condicionamiento multimodal mediante entrada de referencia de imagen (`--ref`).
- Ajuste fino del muestreo mediante `--shift`, `--audio-shift` y `--spark`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del inglés en los prompts de ejemplo.

## Casos de uso

- Publicidad y contenido vertical para redes: render de clips 9:16 a 25 fps con audio generado en la misma pasada, usando el modo turbo de 16 pasos para reducir el coste por iteración.
- Prototipado de escenas con personaje fijo: condicionamiento por imagen de referencia (`--ref`) para mantener la identidad de un rostro entre planos, útil en storyboards animados.
- Doblaje y sonorización automatizada: al generar audio y vídeo conjuntamente con el códec EAR-VAE, se evita el pipeline separado de TTS y muxing.
- Investigación en difusión audio-vídeo: la cuantización EXL3 permite reproducir experimentos del modelo base en una sola máquina con 192-256 GiB de RAM, sin streaming NVMe (`tier2:0`).
- Evaluación comparativa de cuantizaciones: sirve como punto de referencia frente a `MAGI-2-Dynamic-NVFP4` y a la variante W3A8 de 3 bits para medir el compromiso calidad/huella en tareas concretas.
- Demos interactivas en estación de trabajo: con hasta un 56,9 % de las piezas residentes en una GPU de 96 GiB, es viable un servicio de generación bajo demanda con tiempos de paso del orden de segundos.
- Análisis de calidad de VAE y codecs: intercambiando `wan2.2_vae`, `turbo_vaed` y `ear_vae_44k` se pueden aislar los efectos del decodificador sobre el resultado final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados son operativos: el modelo cabe hasta en un 56,9 % (351/617 piezas) residente en una GPU de 96 GiB, funciona sin streaming NVMe en una estación con 192-256 GiB de RAM, y la variante NVFP4 del mismo autor alcanza 15,5 s/paso en Blackwell, dato que no corresponde a esta cuantización EXL3.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 157,91 GiB; con 351 de 617 piezas residentes en una GPU de 96 GiB queda demostrado un reparto parcial, pero no se publica el mínimo de VRAM para carga completa.
- GPU recomendadas: RTX 30-series (`sm_86`), RTX 40-series (`sm_89`), Hopper (`sm_90`), Blackwell (`sm_120` en RTX 5090, RTX PRO 6000 y B200; `sm_121` en DGX Spark GB10).
- GPU de consumo: sí, con soporte explícito para RTX 30 y 40 series; se requiere RAM del sistema de 192-256 GiB para evitar streaming desde disco.
- Opciones de despliegue: runtime `tela` (versión `>= 8cf87984`) del propio autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que se trata de un modelo de difusión y no de un LLM.
- Assets auxiliares obligatorios: encoder de texto `qwen3.5_27b_w4a8_int.safetensors` con su tokenizer, `wan2.2_vae.safetensors`, `turbo_vaed.safetensors`, `ear_vae_44k.safetensors` y `audio_latent_stats.safetensors`.
- Latencia y throughput: no disponibles para esta cuantización; el único dato de referencia del autor es 15,5 s/paso para la variante NVFP4 en Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-UD-EXL3-2.5 | 93,55 B (metadatos Hub); base de 482,26 B | No disponible | Mixta BF16/INT8/EXL3, 169,56 GB | magi-model-community-license | Hugging Face, runtime `tela` |
| sand-ai/MAGI-2 (base) | 482,26 B | No disponible | BF16, 965,09 GB | Licencia del modelo base | Hugging Face |
| MAGI-2-Dynamic-NVFP4 | No disponible | No disponible | NVFP4, ~280 GB (110,6 GB mayor que esta) | magi-model-community-license | Hugging Face (mismo autor) |
| MAGI-2 W3A8 (3 bits) | No disponible | No disponible | 3-bit, ~214,8 GB (45,2 GB mayor que esta) | No disponible | No disponible en la información proporcionada |

Las tres variantes del mismo autor se posicionan por huella y precisión: EXL3-2.5 es la más compacta y de mayor compatibilidad CUDA; NVFP4 prioriza throughput en Blackwell a costa de 110,6 GB adicionales; W3A8 ocupa 45,2 GB más. No se han publicado comparativas de calidad frente al modelo base BF16.

## Limitaciones y advertencias

- Licencia `magi-model-community-license` (campo `other` en el Hub): es necesario revisar el archivo LICENSE antes de cualquier uso comercial; la licencia no es estándar tipo Apache o MIT.
- Es un modelo derivado cuantizado: la cuantización introduce pérdida potencial de calidad frente a BF16, especialmente en las capas MoE a 2 bits y en las 36 capas del bloque interior (6-33); no se ofrece medición de degradación.
- El modelo es de difusión y no un LLM: no soporta tool calling, agentes ni razonamiento multi-paso, y muchos parámetros del Hub (contexto, idiomas) no están documentados.
- Requiere un ecosistema cerrado: funciona exclusivamente con `tela` y sus assets auxiliares, lo que limita la portabilidad a otros motores de inferencia.
- Riesgo de alucinación visual y de desincronización audio-vídeo inherente a modelos generativos de este tipo; no se documentan tasas de fallo.
- El despliegue completo exige 192-256 GiB de RAM del sistema además de la GPU; un servidor de gama media no bastará sin streaming desde NVMe, con el impacto de latencia asociado.
- No se publican idiomas soportados ni si los prompts admiten castellano; el único ejemplo de la model card está en inglés.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no existe evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sfumato-ai/MAGI-2-UD-EXL3-2.5
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Variante NVFP4: https://huggingface.co/sfumato-ai/MAGI-2-Dynamic-NVFP4
- Runtime tela: https://github.com/sfumato-ai/tela
- Dataset de calibración: https://huggingface.co/datasets/sfumato-ai/tela-calibration-suite
