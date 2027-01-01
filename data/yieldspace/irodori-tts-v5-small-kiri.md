# yieldspace/irodori-tts-v5-small-kiri

## Resumen

irodori-tts-v5-small-kiri es un paquete cuantizado del sistema de síntesis de voz Irodori-TTS-v5-Small (desarrollado originalmente por Aratako y empaquetado por yieldspace) listo para su ejecución en el runtime kiri-runtime. Se trata de un bundle autocontenido de 414 MB (395 MiB) que agrupa el modelo TTS principal (descrito como 1,19B de parámetros en la model card, aunque los metadatos del Hub registran 386.125.615 parámetros de pesos) junto con el códec de audio Semantic-DACVAE-Japanese-32dim (107M), comprimidos mediante el formato KIRI con cuantización de 8 bits.

El modelo resuelve el problema de desplegar un sistema TTS japonés/inglés de alta capacidad (voice design, clonación de voz, control de estilo y etiquetas) en hardware de consumo y entornos con memoria limitada, reduciendo el tamaño un 12,4× frente a FP32 y un 6,2× frente a FP16 gracias a técnicas como la reparametrización E8 Lattice, cuantización OBQ y poda de ramas muertas.

Es relevante ahora porque ofrece un bundle único ejecutable en CPU, Apple Metal y NVIDIA CUDA sin asignaciones de heap en tiempo de ejecución (0 heap allocations en las funciones medidas), lo que lo hace apto para incrustar en aplicaciones con requisitos de latencia y memoria estrictos. La licencia MIT y los idiomas soportados (japonés e inglés) facilitan su evaluación y uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS unificado con RF-DiT (Diffusion Transformer), encoders ModernBERT de texto y caption, Speaker/Prefix encoders, Duration Predictor y códec Semantic-DACVAE; compilado a Graph IR v2 |
| Parametros totales | 386.125.615 según metadatos del Hub (1,19B + 107M según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (referencia de clonación de hablante hasta 120 s de audio) |
| Tipos de cuantizacion | 8 bits (E8 Lattice OBQ + sign-FWHT + escalas de embeddings uint8_row), perfil "hero" |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors de 414,16 MB) + kiri_graph.json (3,0 MB) |

## Arquitectura y entrenamiento

El bundle contiene 10 funciones exportadas a Graph IR v2: `text_encode`, `voice_encode`, `style_encode`, `speaker_encode`, `prefix_encode`, `duration_states`, `dit_project_context`, `dit_velocity_step`, `dac_encode` y `dac_decode`. La arquitectura combina un RF-DiT para la generación del audio latente, encoders ModernBERT de texto y caption (tokenizer sbintuitions/modernbert-ja-310m con tokens especiales de Irodori v5), encoders de hablante y prefijo, un predictor de duración y el códec Semantic-DACVAE japonés de 32 dimensiones como decodificador de audio.

La compresión KIRI aplica poda de la rama de marca de agua del códec sin pérdida, reparametrización exacta de Conv1d/ConvTranspose1d a E8 Linear, cuantización OBQ en retícula E8 con sign-FWHT y escalas de embeddings `uint8_row`, además de un pulido validado por etapas con códigos enteros congelados al 100%. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF/DPO del modelo base; no disponible.

## Capacidades

- Síntesis de voz con Voice Design: generación de voz a partir de texto más una descripción de voz en lenguaje natural.
- Clonación de voz (voice cloning): a partir de un audio de referencia de hasta 120 s.
- Control de estilo: caption de estilo independiente o combinado con clonación o diseño de voz.
- Control por etiquetas: `<whisper>`, `<emphasis>`, `<soft>`, `<fast>`, `<slow>`, `<stress>`, `<forceful>` y etiquetas de formato libre entre corchetes.
- Continuación de audio: uso de un prefijo de audio previo sobre un eje temporal de rotación compartido.
- Predicción de duración consciente de etiquetas.
- Soporte multilingüe: japonés e inglés.
- Ejecución sin asignaciones en tiempo de ejecución (0 heap allocations) en las funciones evalúadas.
- Aceleración nativa en Apple Metal y NVIDIA CUDA, con fallback CPU.
- No se indica soporte de tool calling, agentes ni visión.

## Casos de uso

- Atención al cliente automatizada en japonés e inglés: el modelo permite generar respuestas de voz con un estilo controlado (por ejemplo, `<soft>` o `<emphasis>`) y clonar la voz de un agente concreto a partir de una referencia de hasta 120 s, útil para agentes telefónicos o IVR.
- Producción de audiolibros y locuciones: el control de tags (`<slow>`, `<fast>`, `<whisper>`) y el estilo permiten ajustar la prosodia por fragmentos sin regenerar toda la pista, integrándose en pipelines de TTS por lotes.
- Accesibilidad y lectores de pantalla: el bundle de 414 MB puede desplegarse localmente en equipos Apple Silicon (Metal) o GPU CUDA, ofreciendo una latencia medida de 413 ms en `dac_decode` y 27,8 ms en `dit_velocity_step` en un Apple M4, adecuada para lectura reactiva.
- Personajes sintéticos en videojuegos y avatares: la combinación de voice design, clonación y continuidad de audio sobre un eje temporal compartido permite mantener coherencia de voz entre turnos de diálogo.
- Doblaje y localización expedita: la clonación de voz y el control de estilo permiten adaptar locuciones de un hablante de referencia a nuevos guiones en japonés o inglés con latencias subsegundo por paso de inferencia.
- Integración embebida en aplicaciones nativas: kiri-runtime ofrece bindings en Python, C/C++20, Rust, Metal y CUDA, con 0 asignaciones de heap en `run()`, lo que facilita su uso en clientes de escritorio con restricciones de memoria.

## Benchmarks y rendimiento

Resultados de calidad de síntesis del perfil `hero` (suite de evaluación citada en la model card):

| Métrica | Valor |
|---|---:|
| Round-trip CER (`rt_cer_pct`) | 3,37 % |
| Clone Speaker Cosine (`clone_spk_cos`) | 0,9046 |
| Codec SI-SDR (`codec_sisdr_db`) | 20,18 dB |
| Codec Encoder Cosine (`codec_enc_cos`) | 0,9914 |
| Codec MCD (`codec_mcd_db`) | 2,50 dB |
| Codec STFT L1 (`codec_stft_l1`) | 0,4827 |
| Duration MAE (`dur_mae_frames`) | 3,21 frames |
| Fast / Slow Duration Ratio | 0,588× |
| Whisper HF Ratio | 0,0252 |

Latencia de inferencia en Apple M4 con Metal (kiri-runtime >= 0.2.1):

| Función | Latencia mediana | Latencia mínima | Fallbacks CPU | Allocaciones de heap |
|---|---:|---:|---:|---:|
| `text_encode` | 19,81 ms | 19,60 ms | 0 | 0 |
| `dit_project_context` | 9,82 ms | 9,36 ms | 0 | 0 |
| `dit_velocity_step` | 27,83 ms | 27,26 ms | 0 | 0 |
| `dac_decode` | 413,04 ms | 374,95 ms | 0 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, puesto que el modelo es de síntesis de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB para los pesos cuantizados en 8 bits (bundle de 414 MB) más buffers de activación y audio; no se especifica un valor exacto en la model card.
- GPU recomendadas: Apple Silicon con Metal (medido en M4) y NVIDIA con CUDA; también ejecutable en CPU como fallback.
- Cabe en GPU de consumo: sí, dado el tamaño de 414 MB es compatible con GPUs consumer muy modestas; no se detallan modelos concretos.
- Opciones de despliegue: kiri-runtime >= 0.2.1 con bindings Python, C/C++20, Rust, Apple Metal y NVIDIA CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: `text_encode` 19,81 ms, `dit_project_context` 9,82 ms, `dit_velocity_step` 27,83 ms, `dac_decode` 413,04 ms (medianas en Apple M4 con Metal); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| irodori-tts-v5-small-kiri | 386M (metadatos Hub) | no disponible | MIT | HF + kiri-runtime | Cuantizado 8-bit, bundle de 414 MB |
| Aratako/Irodori-TTS-v5-Small | 1,19B (según model card) | no disponible | no disponible | HF | Modelo base FP32/FP16 sin cuantizar |
| no disponible | — | — | — | — | No se dispone de datos de otros TTS comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero al ser un modelo TTS japonés/inglés entrenado con datos no especificados, puede heredar sesgos de prosodia y acento según el hablante de referencia.
- Riesgo de alucinación: no aplica de forma clásica, aunque errores de pronunciación o artefactos de audio son posibles; el CER de ida y vuelta de 3,37 % indica una tasa residual de errores de contenido.
- Limitaciones de idioma: solo japonés e inglés; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: MIT permite uso comercial; sin embargo, la clonación de voz tiene consideraciones legales y éticas sobre consentimiento del hablante que deben gestionarse fuera del modelo.
- Caveats de producción: requiere obligatoriamente `kiri-runtime>=0.2.1` para los kernels nativos de Metal/CUDA (E8 `uint8_row`, `e8_embedding`, `snake1d`, `concat`, `pad`, `constant`); versiones anteriores no son compatibles. La clonación admite referencias de hasta 120 s de audio, lo que puede incrementar la memoria en tiempo de ejecución. La model card menciona recorte de una rama de marca de agua del códec, por lo que no hay marca de agua embebida en el audio generado.
- Discrepancia de parámetros: los metadatos del Hub indican 386.125.615 parámetros de pesos frente a los 1,19B+107M de la model card; conviene verificar según el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yieldspace/irodori-tts-v5-small-kiri
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Códec base: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Runtime: https://github.com/yieldspace/kiri-runtime
- Tokenizer: sbintuitions/modernbert-ja-310m
