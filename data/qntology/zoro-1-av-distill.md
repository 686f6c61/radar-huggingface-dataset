# Qntology/zoro-1-av-distill

## Resumen

Qntology/zoro-1-av-distill es un conjunto de pesos complementarios ("sidecars") de destilación sintética audio-visión que extienden el modelo de visión-lenguaje trillionlabs/Zoro-1, un VLM de 4B parámetros con backbone único, proyector multimodal (mmproj) y una cabeza puntero de generación cero. El paquete lo publica el usuario Qntology y su objetivo es incorporar la evaluación conjunta de telemetría acústica, de vibración y de ultrasonidos de banda completa (0-50 kHz) junto con visión y telemetría estructurada, manteniendo la restricción de backbone único del modelo base.

El artefacto no es un modelo autónomo: son tres ficheros safetensors (un extractor STFT sub-banda FISHER de 21,7 MB, un puente de atención cruzada acústica de 13,1 MB y una cabeza puntero AV bilineal de 5,2 MB) que se colocan junto a los pesos GGUF del Zoro-1 para habilitar la modalidad acústica. Está orientado a seguridad industrial y diagnóstico de maquinaria, con los repositorios zoro-gravity (runtime y librería de destilación) y blueprint-sandbox (aplicación de consumo industrial) como ecosistema de integración.

Su relevancia actual reside en el enfoque: extiende un VLM compacto de 4B a un dominio muy específico (ultrasonidos industriales) mediante destilación sintética y sidecars ligeros, sin reentrenar el backbone, y publica verificaciones de paridad numérica entre implementaciones Rust y PyTorch, además de latencias end-to-end en ROCm y Vulkan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sidecars sobre VLM de backbone único (Zoro-1 4B + mmproj + cabeza puntero); STFT sub-banda ViT (FISHER) + atención cruzada acústica + cabeza bilineal AV |
| Parámetros totales | No disponible (sidecars: 21.764.224 + 13.073.740 + 5.245.300 bytes de pesos; el backbone Zoro-1 es de 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos sidecar en bf16 (lineales) y f32 (normalizaciones); FISHER con cuantización rowwise u8 + escala; runtime con Q8_0 para Zoro-1 y BF16 para mmproj |
| Idiomas soportados | No disponible |
| Licencia | qntology-dual-upstream-apache-mit (sidecars bajo licencia propia Qntology; upstream Apache 2.0 y MIT) |
| Formato de pesos | safetensors (fisher_stem, zoro_av_bridge, jev_av_head); requiere además GGUF del backbone (zoro-q8.gguf, mmproj-zoro-bf16.gguf) |

## Arquitectura y entrenamiento

El paquete se compone de tres módulos. fisher_stem.safetensors implementa un ViT sub-banda basado en STFT derivado de jiangab/FISHER-small-0723, con representación de 384 dimensiones y cuantización rowwise u8 más escala. zoro_av_bridge.safetensors aporta atención cruzada acústica y un puente residual de dos ranuras con dimensión 2560 y MRL de 768/256 dimensiones, con lineales en bf16 y normalizaciones en f32. jev_av_head.safetensors es una cabeza puntero AV bilineal calibrada con escala 0,08. El conjunto mantiene la restricción de backbone único del Zoro-1 original.

El entrenamiento se basa en destilación sintética sobre siete dominios industriales (B/D/E/F/P/S/W), con rondas de evaluación clean y stress (SNR 0-15 dB, deriva de ±15 %, señuelos). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; la model card describe el proceso como destilación sintética y evaluación contrafactual, no como un ajuste por preferencias. Como innovación destacable, el watchdog de normas acota los valores entre 0,3296 y 1,4293, y se publican comprobaciones de paridad numérica entre la implementación Rust y PyTorch.

## Capacidades

- Evaluación conjunta de telemetría acústica, de vibración y de ultrasonidos de banda completa (0-50 kHz) con visión y telemetría estructurada.
- Extracción de características STFT sub-banda mediante el stem FISHER destilado.
- Fusión multimodal mediante atención cruzada acústica y puente residual de dos ranuras.
- Puntero AV bilineal calibrado para localización o señalización sobre la representación multimodal.
- Diagnóstico zero-shot en dominios industriales con contrafactuales (P1-CF, BOUNDARY-P4-CF) y pruebas de reversión de orden.
- Integración con el pipeline de 5 puertas de blueprint-core y el bucle autónomo physics_mode.
- Soporte de sonda de campo KioskView para inspección en planta.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, multilingüismo general ni modo thinking.

## Casos de uso

- Diagnóstico de maquinaria rotativa: el puente acústico y la cabeza AV permiten clasificar estados de fallo a partir de vibración y ultrasonidos de 0-50 kHz, con validación en dominios B/D/E/F/P/S/W y robustez a ruido de 0-15 dB de SNR.
- Inspección de planta en campo: el KioskView de blueprint-sandbox actúa como sonda de campo que combina la lectura acústica con la visión del mmproj para verificar equipos in situ.
- Detección de anomalías con deriva de sensor: la evaluación stress con ±15 % de deriva y señuelos demuestra que el modelo mantiene precisión del 0,9911, adecuada para entornos con calibración imperfecta.
- Monitorización de seguridad industrial: el bucle physics_mode de blueprint-core permite un ciclo autónomo de comprobación de umbrales físicos y señalización de incidencias.
- Auditoría de decisiones contrafactuales: las pruebas P1-CF y BOUNDARY-P4-CF permiten verificar que el sistema responde de forma coherente ante perturbaciones sintéticas, útil en validación de sistemas críticos.
- Despliegue en hardware de consumo con ROCm o Vulkan: la latencia medida (unos 2,27 s por petición en ROCm gfx1032 y unos 6,42 s en Vulkan) hace viable la inferencia local en GPUs de gama media para inspección no crítica en tiempo real.

## Benchmarks y rendimiento

| Split / etapa | Muestras | Precisión | Rev-Order Agree | ECE | Hi-95 Acc (n) | P1-CF | BOUNDARY-P4-CF | Probe AUROC | Residual Gap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Round 1 -> Round 2 stress (diagnóstico zero-shot) | 112 | 0,9554 | 0,9286 | 0,0441 | — | 0,6429 | — | 0,6779 | +0,0807 |
| Final en Round 1 clean test | 84 | 1,0000 | 0,9881 | 0,0011 | 1,0000 (83) | 1,0000 | — | 0,9554 | +0,3537 |
| Final en Round 2 stress test (SNR 0-15 dB, deriva ±15 %, señuelos) | 112 | 0,9911 | 0,9821 | 0,0084 | 1,0000 (109) | 0,9286 | 1,0000 | 0,9299 | +0,3723 |

Paridad numérica y latencia:

| Prueba | Resultado |
|---|---|
| Rust CPU FisherStem vs PyTorch FISHER (F32) | max_abs_diff = 1,654029e-6; min_cos = 1,000000; 63,04 ms |
| Rust CPU FisherStem vs PyTorch FISHER (U8) | max_abs_diff = 9,868547e-3; min_cos = 0,999350; 59,77 ms |
| Rust AvBridge vs PyTorch | max_abs_diff = 1,937e-7; min_cos = 1,000000; 3,20 ms |
| ROCm E2E (gfx1032, n=16) | 16/16 used_mm=true; avg_total_ms = 2270,51 ms |
| Vulkan E2E (gpu_id=0, n=8) | 8/8 used_mm=true; avg_total_ms = 6422,11 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone Zoro-1 se ejecuta en Q8_0 con mmproj en BF16 y los sidecars suman unos 40 MB de pesos.
- GPU validadas: AMD gfx1032 en ROCm (unos 2,27 s por petición) y Vulkan con gpu_id=0 (unos 6,42 s por petición).
- No se documenta compatibilidad con A100, H100 ni RTX 4090 en la información disponible; la latencia publicada sugiere que el paquete cabe en GPUs de consumo de gama media, aunque no se confirma el modelo concreto.
- Opciones de despliegue: runtime propio zoro-gravity (zoro-model, zorogravity-ai) con backend ROCm y Vulkan; requiere los GGUF zoro-q8.gguf y mmproj-zoro-bf16.gguf junto a tokenizer.json y block_diffusion.json.
- Throughput: aproximadamente 0,44 req/s en ROCm gfx1032 y 0,16 req/s en Vulkan, según las medias publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qntology/zoro-1-av-distill | Sidecars sobre Zoro-1 4B | No disponible | Audio-visión + ultrasonidos industriales | qntology-dual-upstream-apache-mit | Hugging Face, 17 descargas |
| trillionlabs/Zoro-1 | 4B | No disponible | VLM de backbone único con mmproj y cabeza puntero | Apache 2.0 | Hugging Face |
| google/embeddinggemma-2 | No disponible | No disponible | Embeddings multimodales | Apache 2.0 | Hugging Face |
| jiangab/FISHER-small-0723 | No disponible | No disponible | Extracción STFT sub-banda | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada; la comparativa se limita a los modelos base y componentes del ecosistema.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el backbone Zoro-1 y los GGUF asociados; sin ellos los sidecars no son funcionales.
- El dominio está acotado a siete dominios industriales (B/D/E/F/P/S/W) y a telemetría acústica de 0-50 kHz; no se documenta comportamiento fuera de ese ámbito.
- Riesgo de alucinación no cuantificado en la información disponible; las métricas publicadas son de clasificación y contrafactuales, no de generación abierta.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- La licencia es dual y personalizada (qntology-dual-upstream-apache-mit): los sidecars propios quedan bajo LICENSE de Qntology, mientras que los modelos upstream son Apache 2.0 y MIT; es necesario revisar NOTICE y LICENSE antes de uso comercial.
- El rendimiento depende del backend: la latencia en Vulkan (unos 6,42 s por petición) puede ser insuficiente para aplicaciones de tiempo real estricto.
- El watchdog de normas acota el rango [0,3296, 1,4293]; valores fuera de ese intervalo pueden indicar inestabilidad numérica.
- Con solo 17 descargas y 0 likes, la validación comunitaria es prácticamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Qntology/zoro-1-av-distill
- Runtime y librería de destilación: https://github.com/Qntology/zoro-gravity
- Aplicación industrial: https://github.com/Qntology/blueprint-sandbox
- Modelo base Zoro-1: https://huggingface.co/trillionlabs/Zoro-1
- Modelo base EmbeddingGemma-2: https://huggingface.co/google/embeddinggemma-2
- Modelo base FISHER: https://huggingface.co/jiangab/FISHER-small-0723
