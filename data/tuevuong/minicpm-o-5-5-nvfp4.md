# tuevuong/MiniCPM-o-5.5-NVFP4

## Resumen

MiniCPM-o-5.5-NVFP4 es una versión cuantizada en NVFP4 del modelo openbmb/MiniCPM-o-5_5, desarrollado por OpenBMB. Se trata de un modelo omni-modal de arquitectura MoE (35B parámetros totales, 3B activos) que procesa y genera texto, imagen y audio en modalidad full-duplex. Esta variante ha sido producida por el usuario tuevuong mediante llm-compressor con cuantización PTQ data-driven W4A4 y empaquetada en formato compressed-tensors `nvfp4-pack-quantized`, lista para servirse en vLLM.

El modelo resuelve el problema de servir un backbone MoE de gran tamaño en GPU con soporte nativo de FP4 (Blackwell / SM120). Al cuantizar los expertos enrutados y los módulos de atención a FP4 (grupo 16 + escalas FP8-E4M3 por bloque y globales), el checkpoint queda en unos 24 GB, lo que permite cargarlo en GPUs de 16 GB mediante offload parcial a CPU, manteniendo intactos los módulos omni (encoders de audio y visión, TTS, resampler) en BF16.

Es relevante ahora porque NVFP4 es el formato nativo de las GPUs Blackwell y el checkpoint sigue la receta oficial de Qwen3.5/3.6 para MoE, además de conservar el código custom del modelo base (modeling, config, processing, tokenizer y assets del vocoder TTS) como reemplazo directo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE full-duplex omni-modal (backbone de texto `qwen3_5_moe_text`, con capas de full-attention y `linear_attn` Gated DeltaNet); encoders de audio (`apm`), visión (`vpm`), `tts`, `resampler` y `audio_projection_layer` |
| Parámetros totales | 35B (modelo base MiniCPM-o 5.5); A3B activos por token |
| Parámetros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (FP4 W4A4, grupo 16, escalas de bloque FP8-E4M3 + escalas globales); módulos clave y no-LLM en BF16; tags adicionales: 8-bit, fp4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors `nvfp4-pack-quantized`); también tag onnx |

## Arquitectura y entrenamiento

El backbone de texto es un MoE de la familia `qwen3_5_moe_text` con 256 expertos enrutados a lo largo de 40 capas, más expertos compartidos y 10 capas de atención completa (`self_attn`). El resto de capas usan `linear_attn` con Gated DeltaNet, fusionado y mantenido en BF16 porque NVFP4 no es compatible con esa proyección. Sobre ese backbone se añaden los módulos omni-modáles del modelo base: encoder de audio `apm`, encoder de visión `vpm`, `resampler`, `audio_projection_layer` y módulos TTS con vocoder causal (`assets/token2wav_causal_vocoder/`).

La cuantización NVFP4 se ha realizado con `llmcompressor.oneshot` aplicando `QuantizationModifier(targets="Linear", scheme="NVFP4")` con `moe_calibrate_all_experts=True` — la receta equivalente a la oficial de Qwen3.6 NVFP4-MoE. Se calibraron 16 muestras solo de texto (≤2048 tokens) procedentes de `mit-han-lab/pile-val-backup` más un set de respaldo diverso. Se cuantifican a FP4 los expertos enrutados (claves empaquetadas por experto `…mlp.experts.N.{gate,up,down}_proj.weight_packed`), los expertos compartidos y las proyecciones de full-attention (`q, k, v, o`). Permanecen en BF16: `lm_head`, `embed_tokens`, los routers `…mlp.gate` y `…shared_expert_gate`, las `linear_attn` y todos los módulos no-LLM (apm, vpm, tts, resampler, audio_projection_layer). El propio modelo base (MiniCPM-o 5.5) ya viene entrenado; no se ha reentrenado en esta variante.

## Capacidades

- Generación de texto conversacional multi-turno con el modelo base omni-modal.
- Procesamiento de imagen: el pipeline declarado es `image-text-to-text` (con soporte de etiqueta `image-text-to-audio-text`).
- Entrada y salida de audio: el modelo integra encoder de audio y módulos TTS con vocoder causal para respuestas habladas.
- Modo full-duplex: capacidad del modelo base para conversación simultánea de entrada/salida de audio.
- Generación de respuestas multimodales encadenadas imagen-texto-audio-texto.
- Soporte de cuantización NVFP4 para decodificación de alta eficiencia en GPU Blackwell (SM120).
- Integración con runtimes de servicio vLLM-Omni / SGLang-Omni (no vLLM mainline para la versión 5.5).
- Capacidades de tool calling / function calling / agentes / multi-step reasoning: no disponibles explícitamente en la información proporcionada (heredadas del modelo base si las hubiera).

## Casos de uso

- Asistente telefónico o de voz full-duplex: el modelo base MiniCPM-o 5.5 es full-duplex y esta cuantización mantiene intactos los módulos de audio (apm, tts, vocoder), permitiendo conversaciones habladas bidireccionales con latencia reducida al cuantizar el LLM a FP4.
- Servicio multimodal interactivo en RTX 5070 Ti (16 GB): con `--cpu-offload-gb 12` y `--gpu-memory-utilization 0.90` se despliega sobre Blackwell con NVFP4 nativo; útil para prototipos y demos con imagen + audio + texto.
- Transcripción y descripción de imágenes con salida hablada: entrada de imagen y/o audio produciendo descripción textual y audio sintetizado por el TTS integrado; adecuado para cadenas de accesibilidad.
- Chat conversacional multilingüe con adjuntos visuales: pipeline conversacional con `image-text-to-text`, integrando el resampler y projection layer del modelo base.
- Sustitución directa (drop-in) del modelo base en entornos con soporte compressed-tensors: al conservar `auto_map` y todos los ficheros custom-code, se puede cambiar `openbmb/MiniCPM-o-5_5` por `tuevuong/MiniCPM-o-5.5-NVFP4` en servicios vLLM-Omni / SGLang-Omni sin cambios en la aplicación.
- Investigación en cuantización FP4 de MoE: sirve como referencia reproducible para cuantizar backbones de la familia Qwen3.5/3.6 MoE con `moe_calibrate_all_experts=True` sobre `pile-val-backup`.
- Evaluación de latencia/throughput de NVFP4 frente a BF16 en SM120: el checkpoint permite medir el impacto real de W4A4 en un MoE 35B-A3B con módulos multimodales intactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 26,4 GB (checkpoint NVFP4 ~24 GB en disco).
- VRAM estimada: ~24 GB para carga íntegra en GPU; en GPU de 16 GB requiere offload parcial a CPU (`--cpu-offload-gb 12`).
- Hardware utilizado para cuantizar: 1× RTX 5070 Ti (Blackwell, SM120), 16 GB VRAM y 123 GB de RAM, PTQ en pipeline secuencial.
- Recomendaciones por GPU: GPUs Blackwell SM120 (RTX 5070 Ti y superiores) para aprovechar NVFP4 nativo; GPU con ≥24 GB (A10G, L40S, A100, H100) pueden cargar el checkpoint completo en VRAM. En GPUs no Blackwell la compatibilidad con NVFP4 depende del runtime.
- Opciones de despliegue: vLLM-Omni y SGLang-Omni. Ejemplo: `vllm serve tuevuong/MiniCPM-o-5.5-NVFP4 --quantization compressed-tensors --trust-remote-code --cpu-offload-gb 12 --gpu-memory-utilization 0.90`.
- vLLM mainline: no soportado para la arquitectura 5.5 (su implementación `MiniCPMO` es anterior).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| tuevuong/MiniCPM-o-5.5-NVFP4 | 35B-A3B | no disponible | Apache-2.0 | NVFP4 (W4A4) | HF (0 descargas, 0 likes) | Requiere vLLM-Omni o SGLang-Omni |
| openbmb/MiniCPM-o-5_5 | 35B-A3B | no disponible | Apache-2.0 | BF16 (original) | HF | Modelo base, más VRAM (~4× mayor) |
| nvidia/Qwen3.6-35B-A3B-NVFP4 | 35B-A3B | no disponible | no disponible | NVFP4 | HF | Solo texto; mismo layout de claves de expertos |
| Qwen3.5/3.6 MoE (familia base) | 35B-A3B | no disponible | no disponible | FP4/BF16 | HF | Familia del backbone de texto; sin módulos omni |

## Limitaciones y advertencias

- La cuantización W4A4 NVFP4 introduce error comparado con el BF16 original; no se han reportado métricas de degradación.
- Calibración limitada: 16 muestras solo de texto (≤2048 tokens) de `pile-val-backup`; los módulos omni se mantienen en BF16 sin calibrar, pero la distribución de activaciones para el LLM en dominios multimodales puede diferir del set de calibración.
- Compatibilidad restringida: requiere runtimes con soporte de compressed-tensors NVFP4 y de la arquitectura MiniCPM-o 5.5 (vLLM-Omni, SGLang-Omni). vLLM mainline no sirve este modelo.
- No cabe en GPU de 16 GB sin offload parcial a CPU (`--cpu-offload-gb 12`), lo que penaliza la latencia.
- Licencia Apache-2.0 heredada del modelo base; el autor del fork no añade restricciones adicionales, pero conviene revisar la licencia del modelo base en `openbmb/MiniCPM-o-5_5`.
- Idiomas soportados no documentados en esta ficha; no hay información propia del fork.
- Riesgo de alucinación: no medida en este fork.
- Repositorio sin descargas ni likes ni benchmarks publicados; considerado una variante experimental.
- Requiere `--trust-remote-code` por usar código custom (modeling, config, processing, tokenizer) heredado del modelo base.
- No se han incluido los assets de demostración (vídeos, muestras de audio) del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/tuevuong/MiniCPM-o-5.5-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Repositorio llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibración: `mit-han-lab/pile-val-backup` (referencia en la model card)
- Modelo de referencia de receta NVFP4-MoE: https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4
