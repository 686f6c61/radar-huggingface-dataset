# timbuksu/Hy4-flash-NVFP4

## Resumen

Hy4-flash-NVFP4 es una cuantización de precisión mixta del modelo multimodal `tencent/Hy4-flash`, publicada por el usuario timbuksu. Se trata de un checkpoint de aproximadamente 146.000 millones de parámetros totales con arquitectura Mixture-of-Experts (MoE) y capacidad de entrada imagen-texto, orientado a su despliegue eficiente en GPUs Blackwell (SM120/SM121) mediante vLLM y SGLang. El objetivo es reducir la huella de VRAM del modelo original en BF16 sin perder calidad apreciable, combinando NVFP4 para los expertos enrutados, MXFP8 para las proyecciones de atención de la columna vertebral y FP8 por fila para las tablas Engram.

La relevancia de esta ficha radica en que documenta una de las primeras cuantizaciones mixtas calibradas de un modelo MoE multimodal de gran tamaño lista para servir en hardware consumer profesional (por ejemplo, RTX PRO 6000 Blackwell de 96 GiB). El checkpoint ocupa 149,76 GiB en disco repartidos en 30 shards safetensors y unas 253.916 decenas de tensores, con cerca de 88,6 GiB de pesos residentes en GPU y 60,24 GiB de tablas Engram que pueden descargarse a memoria UVA del host.

La licencia es `tencent-hy-license` (no estándar, requiere revisión para uso comercial) y los idiomas soportados no están declarados en la información disponible. El modelo base es `tencent/Hy4-flash` en la revisión `b2498eba6a1a3f9bbcab4190bc1313a3c7010c2f`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con LatentMoE, atención MLA y tablas Engram |
| Parametros totales | 145.961.689.510 (~146 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuración de servicio verificada (límite real del modelo base no disponible) |
| Tipos de cuantizacion | NVFP4 (expertos), MXFP8 (atención), FP8 por fila (Engram), BF16/FP32 (densas, visión, draft) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license |
| Formato de pesos | safetensors (30 shards, ~253.916 tensores) |

## Arquitectura y entrenamiento

El modelo base Hy4-flash emplea una arquitectura MoE con 41 capas LatentMoE que contienen 20.992 expertos y 62.976 proyecciones enrutadas, combinadas con atención de tipo MLA (Multi-head Latent Attention) y un componente Engram de tablas de embeddings n-gram. Incluye además un codificador de visión SigLIP2 y capas draft DFly2 para decodificación especulativa. La cuantización preserva en BF16/FP32 todas las proyecciones densas, el encoder de visión, embeddings, `lm_head`, normas y routers, y solo cuantiza los componentes de mayor peso.

El proceso de calibración se realizó con 772 documentos mult longitud (528.759 tokens válidos en buckets de 1024, 2048 y 4096 tokens), con una composición de 75,3 % en modo thinking y 24,7 % en modo `no_think`. El corpus cubre chat general en inglés (29,9 %), código en seis lenguajes (30,3 %), razonamiento y STEM (15,9 %), uso de herramientas multiturno (10,0 %), prosa legal de contexto largo (8,1 %) y texto en chino (6,0 %). Para los expertos NVFP4 se aplicó GPTQ por bloques de 16 con Cholesky, headroom Four-Over-Six (1,5×), shrinkage empírico-bayesiano H1 de 0,15 y H2 fuera de diagonal de 0,05, logrando cero expertos con impactos nulos en las 41 capas. Las tablas Engram pasan de 119,22 GiB en BF16 a 60,24 GiB en FP8 por fila, con un error RMS relativo del 2,58–2,60 %.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Razonamiento multi-paso con modo thinking y modo `no_think` (etiquetas think gestionadas por el parser `hy_v4`).
- Generación de código en Python, Rust, Java, JavaScript, Go y C++.
- Soporte de tool calling y function calling (`--enable-auto-tool-choice`, parser `hy_v4`).
- Automatización de terminal y flujos agénticos multiturno.
- Procesamiento de contexto largo (hasta 32.768 tokens en la configuración verificada).
- Capacidades multilingües: inglés y chino confirmados en el corpus de calibración; otros idiomas no disponibles.
- Visión mediante encoder SigLIP2 (una imagen por prompt en la configuración verificada).

## Casos de uso

- Asistencia conversacional multimodal: el modelo puede recibir una imagen junto a una consulta de texto y responder con razonamiento detallado, aprovechando el encoder SigLIP2 y la ventana de 32.768 tokens para conversaciones multi-turno con historial extenso.
- Generación de código en producción: soporta tool calling y parser dedicado, lo que permite integrarlo en pipelines de CI/CD para autocompletar, revisar y refactorizar código en seis lenguajes, con cuantización NVFP4 que reduce el coste de VRAM por instancia.
- Agentes autónomos de terminal: el modelo está calibrado con un 10 % de datos de uso de herramientas y automatización de terminal, lo que lo hace adecuado para agentes que ejecutan comandos, interpretan salidas y encadenan pasos multi-step.
- Análisis de documentos legales largos: con 32.768 tokens de contexto y calibración específica en prosa legal (8,1 % del corpus), puede resumir, extraer cláusulas y comparar contratos extensos.
- Razonamiento STEM y tutoría técnica: el 15,9 % del corpus de calibración es razonamiento y STEM, lo que respalda su uso en resolución de problemas matemáticos y explicaciones paso a paso con modo thinking.
- Despliegue en hardware Blackwell de 96 GiB: al caber en una RTX PRO 6000 Blackwell con offload de tablas Engram a CPU UVA, permite servir el modelo en una sola GPU profesional para prototipos y entornos de investigación.
- Servicio multi-GPU con TP=2: en 2×96 GiB o H200/B200, los pesos se reparten a ~44,3 GiB por GPU, habilitando mayor concurrencia y eliminando la necesidad de `--enforce-eager`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~88,57 GiB de pesos residentes en GPU en la configuración de una sola GPU; las tablas Engram (60,24 GiB) se descargan a memoria UVA del host con `EngramConfig(cpu_offload=True)`.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GiB, SM120) para TP=1; H200 o B200 para TP=2; se requiere arquitectura Blackwell (SM120/SM121) para las rutas NVFP4 y FlashInfer.
- Cabe en GPU consumer: no en RTX 4090 (24 GiB) ni en GPUs de 48 GiB; sí en GPUs profesionales Blackwell de 96 GiB.
- RAM del host: 128 GiB o más para TP=1 con offload de Engram; existe una variante FLARE-src con tablas Engram de 33,19 GiB en 4 bits para hosts de 64 GiB.
- Opciones de despliegue: vLLM (nightly con FlashInfer 0.7.4+ y PR #68387 aplicado) y SGLang; el checkpoint se autodetecta sin pasar `--quantization`.
- Latencia y throughput: no disponibles; la configuración verificada usa `--max-num-seqs 4`, `--max-num-batched-tokens 512` y KV cache de 1.610.612.736 bytes en TP=1.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-NVFP4 (este) | ~146 B | 32.768 (config. servida) | NVFP4/MXFP8/FP8 mixta | tencent-hy-license | Hugging Face |
| tencent/Hy4-flash (base) | ~146 B | no disponible | BF16 | tencent-hy-license | Hugging Face |
| Hy4-flash-NVFP4-FLARE | ~146 B | no disponible | NVFP4 + Engram 4-bit | tencent-hy-license | Hugging Face |
| Hy4-flash-NVFP4-FLARE-src | ~146 B | no disponible | NVFP4 apilado 3D | tencent-hy-license | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Licencia `tencent-hy-license` no estándar: es imprescindible revisar los términos antes de cualquier uso comercial; no es una licencia open source permisiva.
- Idiomas soportados no declarados oficialmente; el corpus de calibración solo confirma inglés y chino, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a modelos generativos de este tamaño; no se han publicado evaluaciones de fidelidad.
- La cuantización NVFP4 de expertos y MXFP8 de atención introduce error numérico; las tablas Engram en FP8 presentan un error RMS relativo del 2,58–2,60 % frente a BF16.
- Requiere builds nightly de vLLM y la aplicación manual del PR #68387 hasta que se fusione upstream; no funciona con versiones estables sin parchear.
- Dependencia de hardware Blackwell (SM120/SM121) y de FlashInfer 0.7.4+ con compilación JIT de kernels; en drivers CUDA 13.0 con wheels cu132 puede requerirse `--mm-encoder-attn-backend TORCH_SDPA`.
- La configuración verificada limita a una imagen por prompt y desactiva vídeo (`--limit-mm-per-prompt '{"video": 0, "image": 1}'`).
- El contexto servido verificado es de 32.768 tokens; no se confirma el máximo real del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timbuksu/Hy4-flash-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Variante FLARE source: https://huggingface.co/timbuksu/Hy4-flash-NVFP4-FLARE-src
- Variante FLARE runtime: https://huggingface.co/timbuksu/Hy4-flash-NVFP4-FLARE
- PR de vLLM #68387: https://github.com/vllm-project/vllm/pull/68387
- Diff del PR #68387: https://patch-diff.githubusercontent.com/raw/vllm-project/vllm/pull/68387.diff
- Wheels nightly de vLLM: https://wheels.vllm.ai/nightly
