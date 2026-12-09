# ridloabelian/nusavoice-whisper-small-onnx

## Resumen

NusaVoice v1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en indonesio e inglés-indonesio con code-switching, desarrollado por el usuario ridloabelian y publicado bajo licencia MIT. Se trata de un fine-tune de `openai/whisper-small` que añade normalización inversa de texto (ITN) orientada a dominios financieros y fiscales, y que se distribuye como grafos ONNX cuantizados en QUInt8 autocontenidos para inferencia 100% en navegador vía WASM y en Python puro con NumPy, sin dependencias de PyTorch, torchaudio, librosa ni scipy.

El modelo aborda un problema concreto: la transcripción de audio indonesio coloquial, incluyendo el registro "Jaksel tech" (mezcla id/en urbana) y audio telefónico ruidoso de pequeñas empresas (UMKM), con conversión automática de entidades numéricas y financieras a formato escrito correcto. Los pesos suman aproximadamente 0.4 GB en el repositorio, con un encoder de 93.5 MB y un decoder de 300.23 MB en QUInt8.

Su relevancia actual radica en la combinación de un caso de uso muy específico (ASR financiero indonesio con ITN) con un despliegue extremadamente ligero (WASM en navegador, NumPy en CPU), lo que lo hace adecuado para aplicaciones cliente-side sin infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a ONNX |
| Parametros totales | no disponible (base: whisper-small, ~244M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio Whisper estándar de 30 s) |
| Tipos de cuantizacion | QUInt8 (MatMul-QUInt8 ONNX); también disponible FP32 ONNX |
| Idiomas soportados | indonesio (id), inglés (en), code-switching id-en |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_quantized.onnx`), sin sidecars `.data` externos |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Whisper-small de OpenAI (transformer encoder-decoder con atención estándar) y se fine-tunea durante 2 épocas y 200 pasos de optimizador con `lr=3e-5` sobre una Tesla T4, con un tiempo total de entrenamiento de 414.4 s. La `val_loss` evoluciona de 0.3168 en la época 1 a 0.2973 en la época 2. El dataset de entrenamiento combina 1,810 clips multi-hablante de creación propia (7.634 horas, sin solapamiento de entidades ni hablantes entre splits) con 300 clips reales de `google/fleurs` (`id_id`) como anclaje humano. La evaluación se realiza sobre 560 clips no vistos: 360 de dominio (financiero/gobierno, code-switching Jaksel tech, telefonía ruidosa UMKM) y 200 de FLEURS reales.

La innovación técnica principal no está en la arquitectura sino en el pipeline de despliegue: exportación a grafos ONNX MatMul-QUInt8 autocontenidos, extracción de características log-Mel implementada en NumPy puro (STFT propia con `max_abs_diff = 2.068e-05` frente a `WhisperFeatureExtractor`), y decodificación greedy con listas de supresión embebidas en `voice_config.json`, junto con un filterbank mel Slaney de 201×80. La paridad FP32 ONNX vs PyTorch es de `8.278e-04` en encoder y `2.670e-05` en decoder. No se menciona RLHF ni DPO; el ajuste es supervisado sobre transcripciones con formato ITN.

## Capacidades

- Reconocimiento automático del habla en indonesio e inglés, incluyendo code-switching id-en del registro "Jaksel tech".
- Normalización inversa de texto (ITN) para entidades financieras y fiscales: conversión de números hablados a formato escrito (montos, fechas, identificadores).
- Transcripción robusta en audio telefónico ruidoso (suite UMKM).
- Inferencia en navegador vía WASM y en CPU Python puro con NumPy + onnxruntime, sin PyTorch.
- Verificación de integridad de pesos, tokenizer y configuración mediante `checksums.sha256`.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio más allá del ASR.
- Capacidades multilingües limitadas a id y en; no se declaran otros idiomas.

## Casos de uso

- Transcripción de llamadas de atención al cliente en indonesio: el modelo está entrenado específicamente sobre la suite `test_noisy_telephony_umkm` y logra `norm_wer` del 21.00% en audio telefónico ruidoso, adecuado para volcar conversaciones de soporte a texto estructurado.
- Procesamiento de audio financiero y fiscal: la suite `test_clean_financial_gov` con `norm_wer` del 14.29% y recall de entidades ITN del 85.42% lo hace apto para extraer montos, fechas e identificadores fiscales dictados por voz.
- Aplicaciones web cliente-side sin backend GPU: gracias al despliegue WASM y a los 93.5 MB + 300.23 MB de los grafos ONNX, se puede integrar dictado por voz en el navegador sin enviar audio a servidores.
- Herramientas de accesibilidad en dispositivos de gama baja: la inferencia NumPy pura en CPU permite subtitulado en tiempo casi real sin dependencias pesadas.
- Preprocesamiento de audio para pipelines de datos en indonesio: transcripción por lotes con ITN ya aplicada, reduciendo pasos posteriores de normalización.
- Prototipado rápido en investigación ASR: el repositorio `nusastack` y el Space de playground permiten evaluar el modelo sin montar infraestructura.
- Transcripción de reuniones con mezcla id-en: la suite `test_codeswitch_jaksel_tech` con `norm_wer` del 15.76% respalda este escenario en entornos urbanos indonesios.

## Benchmarks y rendimiento

Resultados verificados sobre 560 clips no vistos (fuente: model card):

| Suite | Clips | Base norm_wer | NusaVoice norm_wer | Base formatted_wer | NusaVoice formatted_wer | Base ITN recall | NusaVoice ITN recall |
|---|---:|---:|---:|---:|---:|---:|---:|
| test_clean_financial_gov | 120 | 65.56% | 14.29% | 77.97% | 16.74% | 9.38% | 85.42% |
| test_codeswitch_jaksel_tech | 120 | 77.28% | 15.76% | 88.33% | 17.10% | 8.64% | 91.64% |
| test_noisy_telephony_umkm | 120 | 70.34% | 21.00% | 83.97% | 23.96% | 4.31% | 99.24% |
| test_real_human_fleurs (id_id) | 200 | 17.23% | 18.68% | 26.48% | 24.93% | — | — |
| Overall (n=560) | 560 | 53.98% | 17.41% | 64.71% | 20.99% | 7.54% | 91.65% |

Paridad CPU QUInt8 ONNX vs PyTorch FP32 (60 clips de sonda): PyTorch FP32 `norm_wer = 16.34%` / `entity_itn_recall = 93.38%` frente a QUInt8 ONNX `norm_wer = 15.97%` / `formatted_wer = 19.54%` / `entity_itn_recall = 93.38%`. Paridad de logits FP32 ONNX vs PyTorch: encoder `8.278e-04`, decoder `2.670e-05`. STFT log-Mel en NumPy vs `WhisperFeatureExtractor`: `max_abs_diff = 2.068e-05`.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está pensado para CPU y WASM. En FP32 ONNX ocuparía del orden de 1 GB; en QUInt8 los grafos suman ~394 MB.
- GPU recomendadas: no aplica para el despliegue objetivo; el fine-tune se realizó en una Tesla T4.
- Cabe en cualquier GPU consumer (RTX 4090, etc.) e incluso en CPU y navegador; el caso de uso declarado es WASM y NumPy.
- Opciones de despliegue: onnxruntime (Python), WebAssembly en navegador, NumPy puro; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR Whisper ONNX).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| NusaVoice v1.0 (este) | ~244M (base whisper-small) | ventana Whisper 30 s | id, en (code-switching) | MIT | ONNX QUInt8, WASM, NumPy |
| openai/whisper-small | ~244M | ventana Whisper 30 s | multilingüe (99 idiomas) | MIT | PyTorch, ONNX, GGUF vía terceros |
| openai/whisper-base | ~74M | ventana Whisper 30 s | multilingüe | MIT | PyTorch, ONNX |
| whisper-large-v3 | ~1.55B | ventana Whisper 30 s | multilingüe | MIT | PyTorch, ONNX, vLLM |

Frente a `whisper-small` original, NusaVoice mejora drásticamente en dominios indonesios específicos (de 65.56% a 14.29% en `norm_wer` financiero, de 77.28% a 15.76% en code-switching) y añade ITN, a costa de perder cobertura multilingüe amplia y de empeorar ligeramente en FLEURS real (17.23% → 18.68%). Frente a `whisper-large-v3`, NusaVoice es mucho más ligero y desplegable en navegador, pero no se dispone de comparación directa de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Cobertura lingüística restringida a indonesio e inglés; no es un modelo multilingüe general.
- En la suite `test_real_human_fleurs` el `norm_wer` empeora ligeramente respecto a la base (18.68% vs 17.23%), lo que sugiere cierto sobreajuste a los dominios de entrenamiento.
- El entrenamiento es muy corto (2 épocas, 200 pasos, 414.4 s en T4); el dataset propio es de 7.634 horas, pequeño para ASR, lo que puede limitar la generalización a acentos y condiciones no representadas.
- Riesgo de alucinación en audio ruidoso o fuera de dominio, inherente a los modelos Whisper.
- No se documentan sesgos específicos; al estar entrenado sobre datos indonesios, puede reflejar sesgos demográficos y dialectales de esa población.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni se documenta un proceso de auditoría más allá de `checksums.sha256`.
- El modelo está empaquetado para ONNX/WASM; no se declaran pesos PyTorch nativos en el repositorio, lo que limita el reentrenamiento directo.
- No se dispone de información sobre latencia, throughput ni consumo energético en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusavoice-whisper-small-onnx
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusavoice-bench
- Space de demostración WASM: https://huggingface.co/spaces/ridloabelian/nusavoice-playground
- Código fuente: https://github.com/ridloabelian/nusavoice
- SDK del ecosistema: https://github.com/ridloabelian/nusastack
- Modelo base: https://huggingface.co/openai/whisper-small
