# TheAiCollectiveART/Qwen4-35b-a3b-Anywhere-V2

## Resumen

Qwen4-35b-a3b-Anywhere-V2 es un checkpoint post-entrenado y cuantizado del modelo multimodal Qwen/Qwen4-35B-A3B (TheAiCollectiveART), empaquetado junto a un motor de inferencia propio en C11/SIMD llamado FEQ (Framework-Engine-Quantized). Su objetivo es ejecutar el modelo completo, sin podar capas ni expertos, en hardware de consumo muy modesto —el autor cita un portátil de doble núcleo con 8 GiB de RAM— mediante cuantización agresiva a 2,125 bpw y decodificación especulativa con MTP nativo.

El modelo base es un transformer MoE multimodal con torre de visión de 27 capas, 40 capas y 256 expertos por capa (10.240 expertos enrutados), 56,8B parámetros totales y 105,84 GiB en BF16. La variante V2 añade un entrenamiento DPO anti-bucle sobre 240 pares de `aimar00/OpenFrontier-10K`, aplicado únicamente a 212 módulos LoRA de atención densa y `shared_expert` (16.302.080 parámetros entrenables, el 0,0291%), dejando intactos todos los expertos MoE y las tablas Engram de la capa 1.

Es relevante ahora porque demuestra una vía para llevar modelos MoE multimodales de decenas de miles de millones de parámetros a CPU y dispositivos edge (macOS, Linux, Windows, Android con AVX2/NEON) con una pérdida de calidad medida (SNR de 18,423 dB en los tensores modificados) y tasas de decodificación de 5,8 tok/s en CPU pura. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la mayor parte de las cifras provienen exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), 40 capas, 256 expertos por capa, torre de vision de 27 capas, MTP nativo para decodificacion especulativa |
| Parametros totales | 56,823B (modelo base); 16.302.080 parametros entrenables en el adaptador LoRA V2 (0,0291%) |
| Parametros activos | 35B nominales segun el nombre del modelo base (no disponible el desglose exacto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FEQ-NVQ2F-68 (2,125 bpw, 10,70 dB, 6,13 GB/s), VQ4, Q4_256_FWHT (`dense_q4_256.bin`, 1.148.313.600 B); cuantizacion byte-exact con FWHT |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 69,8 GB) y `weights/q4_256/dense_q4_256.bin` en formato propietario Q4_256_FWHT; API de decodificacion segun el motor FEQ (tags vq4, nvq2f68, fwht) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE multimodal con 40 capas, 256 expertos enrutados por capa (10.240 en total), 128 tablas Engram en la capa 1 (`ngram_embedding`) y una torre de visión de 27 capas. La cuantizacion posterior no elimina capas ni pruna expertos: mantiene las 40 capas, los 10.240 expertos y las 128 tablas Engram. El codec FEQ-NVQ2F-68 emplea 16 codebooks especializados de 16×2D que permanecen en registros SIMD (`vpshufb`/`vtbl`), con mejoras reportadas de 2,86× en kernel y 2,0-2,1× end-to-end en MoE. Junto a él se usa un draft head eDRAM de 65K, MTP adaptativo pre-append y un drafter de 8-gramas (cobertura de vocabulario del 98,90% segun la model card).

El post-entrenamiento V2 se ejecutó en una NVIDIA A100-SXM4-80GB con un esquema híbrido CPU-GPU: las capas 0-33 en GPU, la capa 1 con el `ngram_embedding` de 20,48B fijada en CPU (0 B de VRAM) y las capas 34-39, visión y MTP en CPU. Se aplicó DPO híbrido BF16 anti-bucle sobre los 240 pares `loop_detected:*` de `aimar00/OpenFrontier-10K` (216 de entrenamiento, 24 de validación), con 54 pasos y 6.603 s de entrenamiento. Solo se actualizaron los 212 módulos LoRA de atención densa y `shared_expert` residentes en GPU; los expertos enrutados y la capa Engram quedaron congelados. Los deltas LoRA se fusionaron en FP32 y se parchearon byte-exact en `dense_q4_256.bin`. La model card menciona que las etiquetas think se conservaron en los datos de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base Qwen4-35B-A3B.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión de 27 capas.
- Decodificación especulativa nativa con MTP (Multi-Token Prediction) y drafter de 8-gramas.
- Inferencia en CPU con aceleración SIMD AVX2 y NEON (ARM64), con soporte de macOS, Linux, Windows y Android.
- Mitigación de bucles degenerados mediante el entrenamiento DPO anti-bucle (V2).
- Soporte multilingüe limitado a ingles, chino y uso multilingüe general declarado.
- Tool calling / function calling y modo thinking: no confirmados en la información disponible.

## Casos de uso

- Inferencia local en portátiles o equipos de 8 GiB de RAM: el pack cuantizado a 2,125 bpw permite cargar el modelo completo en memoria sin poda, lo que habilita asistentes privados offline en equipos sin GPU.
- Despliegue en dispositivos edge y Android: el motor C11/SIMD con AVX2 y NEON, y la decodificación a ~5,8 tok/s en CPU, lo hacen apto para aplicaciones móviles o embebidas que requieran un modelo multimodal sin conexión.
- Generación de respuestas controladas en entornos con restricciones de repetición: el DPO anti-bucle reduce estancamientos por repetición, útil en chats de atención al usuario donde los bucles degradan la experiencia.
- Análisis de imágenes con descripción textual en entornos sin GPU: la torre de visión permanece operativa en el pack y puede ejecutarse en CPU junto al modelo, adecuada para clasificación o etiquetado en lotes pequeños.
- Integración en pipelines de escritorio con backend C11: el motor propietario `qmxy-avx2` simplifica la distribución binaria sin depender de PyTorch, útil para aplicaciones nativas de escritorio en Windows, Linux y macOS.
- Evaluación y reproducibilidad de técnicas de cuantización: los recibos de exportación (`v2_export_receipt.json`) y los scripts de evaluación permiten a investigadores replicar el proceso DPO sobre el modelo base y medir el impacto de la cuantización.

## Benchmarks y rendimiento

La model card solo documenta métricas del post-entrenamiento DPO, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Antes de DPO (V1) | Despues de DPO (V2) |
|---|---:|---:|
| Precision en preferencias DPO held-out (n=24) | 33,33% | 83,33% (20/24) |
| Margen de recompensa medio held-out | -0,0000 | +1,7283 |
| Precision por token held-out | 70,83% | 70,83% |
| Log-prob medio del token elegido | -1,5799 | -1,5661 |
| `dpo_loss` de entrenamiento (54 pasos, 6.603 s) | 0,6932 | 0,2473 |
| SNR de `dense_q4_256.bin` (212 tensores) | — | 18,423 dB (cos=0,99278) |

Prueba de generación en CPU (motor `qmxy_qwen4_256`, RC=0): prefill de 20 tokens a 11,54 tok/s y decodificación de 47 tokens a 5,806 tok/s en CPU pura, con `LRU hit_rate=78,6%` y RSS máximo de 16.608,6 MiB. La model card también cita 6,40 tok/s de pico en 8 GiB de RAM. No se han publicado resultados de benchmarks estandar en la información disponible.

## Requisitos de hardware

- VRAM estimada: las cuantizaciones de 2,125 bpw permiten, segun el autor, ejecutar el modelo completo en 8 GiB de RAM; el RSS máximo observado en la prueba de CPU fue de 16.608,6 MiB. No se proporcionan cifras de VRAM para GPU.
- GPU recomendadas: el DPO se entrenó en una NVIDIA A100-SXM4-80GB; no se documentan GPU recomendadas para inferencia.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el foco es inferencia en CPU AVX2 (x86) y NEON (ARM64).
- Opciones de despliegue: motor propietario FEQ v4.7.5 (`qmxy-avx2`) sobre C11/SIMD; el repositorio también contiene pesos en safetensors, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y rendimiento estimados: 11,54 tok/s de prefill y 5,806 tok/s de decodificación en CPU pura (47 tokens), 6,40 tok/s de pico en 8 GiB de RAM segun la model card.
- Espacio en disco: el repositorio ocupa 69,8 GB; `dense_q4_256.bin` pesa 1.148.313.600 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen4-35b-a3b-Anywhere-V2 | 56,8B totales, 35B nominales activos | No disponible | 5,8 tok/s decodificacion en CPU pura; 83,33% en DPO held-out | Apache-2.0 | HF (`TheAiCollectiveART`), 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | No disponible | Sin datos de benchmarks en la informacion disponible | Apache-2.0 | HF oficial |
| Alternativas cuantizadas de modelos MoE de ~35B | No disponible | No disponible | No disponible | Variable | Variable |

No se conocen alternativas directas comparables en la información disponible; el modelo base Qwen/Qwen4-35B-A3B es la única referencia inmediata.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un derivado de Qwen4, hereda los sesgos del base, que no especifican.
- Riesgo de alucinación: el DPO anti-bucle actúa sobre repeticiones, no sobre veracidad; la cuantización a 2,125 bpw introduce degradación adicional (SNR de 18,423 dB solo en los tensores modificados).
- La salida documentada en la prueba C11 se corta a mitad de frase: la calidad de generación observada no es representativa de producción.
- Limitaciones de contexto: no se especifica la longitud de contexto; no se recomienda asumir valores del modelo base sin confirmación.
- Idiomas: solo inglés y chino, con uso multilingüe general; el castellano no está declarado de forma explícita.
- Licencia: Apache-2.0, permite uso comercial según la licencia, pero el motor `qmxy-avx2` y el formato de pesos Q4_256_FWHT son propietarios de terceros; revisar las condiciones del código del motor antes de producción.
- Estado precoz: 0 descargas y 0 likes en el momento de la consulta; la mayor parte de las afirmaciones proceden únicamente de la model card.
- Dependencia del motor FEQ: no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que dificulta la integración en infraestructura existente.
- Etiquetas think: si el modelo genera etiquetas think, los pipelines deben gestionarlas; la model card no detalla el comportamiento en producción.
- Reproducción: los resultados del DPO dependen de A100, del dataset concreto y de una configuración híbrida CPU-GPU que no está completamente especificada.

## Enlaces

- Hugging Face: https://huggingface.co/TheAiCollectiveART/Qwen4-35b-a3b-Anywhere-V2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor FEQ v4.7.5: https://github.com/DannyB-bit/Framework-Engine-Quantized/releases/tag/v4.7.5
- Construct U v1.36.0: https://github.com/DannyB-bit/construct-u/releases/tag/v1.36.0
- Paper citado: https://arxiv.org/abs/2612.13386
- Dataset DPO: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Recibos y artefactos citados en la model card: `eval_v2_receipt.json`, `c11_token_proof_v2.json`, `weights/q4_256/v2_export_receipt.json`, `adapter_v2/`, `benchmarks/nvq2f68_2026-12-20/REPORT.md`
