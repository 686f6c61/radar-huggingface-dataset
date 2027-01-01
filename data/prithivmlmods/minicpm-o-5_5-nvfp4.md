# prithivMLmods/MiniCPM-o-5_5-NVFP4

## Resumen

MiniCPM-o-5_5-NVFP4 es una build cuantizada en NVFP4 de MiniCPM-o-5_5, el modelo agente omni-modal nativo full-duplex de OpenBMB con arquitectura MoE de 35B de parámetros totales y 3B activos (35B-A3B). La cuantización la ha realizado prithivMLmods y convierte los pesos del modelo base a formato NVFP4A16 con `compressed-tensors` (`nvfp4-pack-quantized`, `group_size=16`, escalado simétrico `tensor_group`), reduciendo el payload de pesos de 66,95 GiB en BF16 a 23,29 GiB, aproximadamente un 65 % menos (factor de reducción de 2,87x).

El modelo es relevante ahora porque habilita la inferencia local de un agente multimodal completo (texto, visión, audio y síntesis de voz a 24 kHz) en GPUs NVIDIA de arquitectura Blackwell (RTX Pro 6000, GB202, B200, B300, SM120), donde los kernels NVFP4 de cuarta generación permiten aprovechar el formato de 4 bits con activaciones en BF16. La cuantización se aplicó únicamente a los pesos de los expertos MoE enrutados y a las proyecciones densas de atención, manteniendo en BF16 los codificadores de audio y visión, el decodificador TTS, las capas de atención lineal Gated DeltaNet y los routers, para preservar la percepción en tiempo real y la fidelidad de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (transformer con capas de atención completa + Gated DeltaNet linear attention), multimodal omni (visión, audio, TTS) |
| Parametros totales | 35B (35B-A3B según la model card del modelo base) |
| Parametros activos | 3B (según denominación 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, `nvfp4-pack-quantized`, group_size=16, simétrico); activaciones y KV cache en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 shards) + ONNX; 94.121 tensores exportados |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con 3B activos, con 40 capas en el LLM (hidden size 2048) que combinan 30 capas de atención lineal Gated DeltaNet (`linear_attn.*`) con 10 capas de atención completa (`self_attn`, en las capas 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39). Cada capa MoE contiene 256 expertos enrutados más un experto compartido. La parte multimodal incluye un codificador de audio de 24 capas (`apm.*`), un codificador de visión de 27 capas (`vpm.*`) con resampler, y un decodificador TTS con vocoder de 20 capas. El pipeline es `any-to-any` con soporte full-duplex y protocolo de agente omni.

La cuantización NVFP4 se aplicó de forma data-free y weight-only: 30.720 matrices de expertos enrutados y 160 proyecciones densas (expertos compartidos y `self_attn` de las 10 capas de atención completa) quedaron empaquetadas en NVFP4 con grupo de 16, lo que da 30.880 claves `weight_packed`. Los 1.481 tensores restantes permanecen en BF16: codificadores de audio y visión, proyección de audio, resampler, TTS, todas las capas `linear_attn.*`, routers MoE, LayerNorms, `embed_tokens` y `lm_head`. La model card reporta un error de Frobenius relativo de 0,0939 en la comprobación de `llm.model.layers.0.mlp.shared_expert.down_proj.weight`. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Capacidades omni-modales: entrada de visión (imágenes), audio y texto; salida de texto y voz mediante TTS a 24 kHz.
- Interacción full-duplex nativa (conversación simultánea escucha/habla), con scripts `cap_duplex.py`, `cap_fc_duplex.py` y `cap_simplex.py` incluidos.
- Funcionamiento como agente omni (`omni-agent`) con protocolos de agente y tool calling a través de `fc_protocol.py`.
- Procesamiento de audio en streaming con codificador de audio de 24 capas.
- Síntesis de voz (TTS) con vocoder incluido en el checkpoint y assets de voz en `assets/`.
- Atención lineal Gated DeltaNet en 30 de las 40 capas, orientada a eficiencia en secuencias largas y streaming.
- Soporte de `feature-extraction` y `text-generation-inference` según los tags del repositorio.

## Casos de uso

- Agente de voz en tiempo real local: el modelo soporta full-duplex nativo (escucha y habla simultáneamente) y TTS a 24 kHz incluido, adecuado para asistentes conversacionales desplegados en una GPU Blackwell sin depender de APIs externas.
- Atención al cliente multimodal: con 3B parámetros activos y 256 expertos por capa, puede gestionar conversaciones de texto y voz en inglés y chino en producción, manteniendo latencia baja al activar solo una fracción del modelo por token.
- Descripción de imágenes y OCR en pipelines documentales: el codificador visual de 27 capas permanece en BF16, lo que preserva la calidad de percepción necesaria para tareas de imagen a texto.
- Transcripción y traducción en streaming: el codificador de audio en BF16 y el protocolo full-duplex permiten alimentar audio continuo y generar texto en inglés o chino en paralelo.
- Agente automatizado con tool calling: el protocolo `fc_protocol.py` y el pipeline `any-to-any` permiten integrar el modelo como agente que invoca herramientas en flujos multi-paso.
- Inferencia en estación de trabajo local: los 23,29 GiB de pesos NVFP4 permiten cargar el modelo en una RTX Pro 6000 (memoria GDDR7 de gran capacidad con soporte SM120) para investigación y desarrollo sin clúster.
- Evaluación de cuantización a 4 bits: útil como caso de estudio para comparar la degradación de un MoE multimodal cuantizado respecto al modelo base en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de calidad reportada es el error de Frobenius relativo de 0,0939 en una matriz de pesos concreta tras la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 23,29 GiB, más activaciones y KV cache en BF16; el total no está cuantificado en la información disponible.
- GPU recomendadas: NVIDIA Blackwell con soporte SM120 (RTX Pro 6000, GB202, B200, B300), requeridas por el kernel Marlin MoE NVFP4A16 de `compressed-tensors`.
- ¿Cabe en consumer GPU? No hay datos de soporte para GPUs de consumo en la información disponible; los tags apuntan exclusivamente a Blackwell.
- Opciones de despliegue: vLLM / vLLM-Omni con soporte de MiniCPM-o 5.5 y el kernel Marlin MoE NVFP4A16; SGLang-Omni (cookbook disponible); `config.json` ya incluye `quantization_config`.
- Dependencias de ejecución: `minicpmo-utils[all]>=2.0.5` y `torchaudio` para la síntesis de voz.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-5_5-NVFP4 (este) | 35B-A3B | no disponible | Apache 2.0 | NVFP4A16 (4 bits) | HF, 16 shards safetensors |
| openbmb/MiniCPM-o-5_5 (base) | 35B-A3B | no disponible | Apache 2.0 | BF16 (66,95 GiB) | HF |
| Otros modelos omni de 35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés y chino (`en`, `zh`); no hay idiomas adicionales declarados.
- La cuantización NVFP4 es data-free y weight-only: puede degradar tareas sensibles a precisión de pesos de expertos MoE; el error de Frobenius de 0,0939 en la matriz comprobada indica una desviación no despreciable.
- Dependencia de kernels NVFP4A16 (Marlin MoE) para vLLM: sin la build adecuada el modelo no se carga correctamente.
- La versión de 4 bits se limita a GPUs Blackwell; no es portable a generaciones anteriores sin recompresión.
- Riesgo de alucinación no cuantificado públicamente; no hay benchmarks publicados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la cuantización requiere mantener los avisos de licencia y la procedencia declarada por el autor de la conversión.
- Los pesos de audio y visión permanecen en BF16, por lo que el ahorro de memoria se concentra en el LLM y no en las partes multimodales.

## Enlaces

- https://huggingface.co/prithivMLmods/MiniCPM-o-5_5-NVFP4
- https://huggingface.co/openbmb/MiniCPM-o-5_5
- https://github.com/OpenBMB/MiniCPM-o
- https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/minicpm_o5dot5/vllm.md
- https://github.com/sgl-project/sglang-omni/blob/main/docs/cookbook/minicpm_o_5_5.md
- https://www.apache.org/licenses/LICENSE-2.0
- arXiv:2604.27393, arXiv:2509.18154, arXiv:2408.01800 (tags del repositorio)
