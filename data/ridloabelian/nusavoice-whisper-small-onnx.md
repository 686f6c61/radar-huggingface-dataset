# ridloabelian/nusavoice-whisper-small-onnx

## Resumen

NusaVoice v1.0 (`ridloabelian/nusavoice-whisper-small-onnx`) es un modelo de reconocimiento automático del habla (ASR) para indonesio y para habla con cambio de código indonesio-inglés (el llamado "Jaksel tech"), desarrollado por Ridlo Abelian y fine-tuneado a partir de `openai/whisper-small`. Además de la transcripción, integra normalización inversa de texto (ITN) orientada a entidades financieras y fiscales, de modo que cifras, importes y términos contables se emiten en su forma escrita formal.

El modelo se distribuye exclusivamente como grafos ONNX cuantizados en QUInt8 (encoder de 93,5 MB y decoder de 300,23 MB, sin ficheros `.data` externos), pensados para inferencia WASM en navegador y para CPU con NumPy puro, sin dependencias de `torch`, `torchaudio`, `librosa` ni `scipy`. El repositorio ocupa 0,4 GB y se publica bajo licencia MIT.

Su relevancia actual radica en que cubre un nicho poco atendido (ASR indonesio con code-switching y ITN de dominio financiero) con un despliegue extremadamente ligero, y en que el autor publica un benchmark propio, NusaVoice-Bench, con 560 clips de test sin solapamiento de entidades ni de hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), exportado a ONNX |
| Parametros totales | No disponible de forma explicita (modelo base `openai/whisper-small`, ~244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estandar de Whisper, 30 s) |
| Tipos de cuantizacion | QUInt8 (MatMul-QUInt8) en ONNX; se menciona tambien paridad con FP32 ONNX |
| Idiomas soportados | Indonesio (id) e ingles (en), con cambio de codigo EN-ID |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_quantized.onnx`), tokenizer JSON y `voice_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con entrada de log-mel spectrograma. La exportacion se realiza como grafos ONNX autocontenidos cuantizados en QUInt8, acompanados de un `voice_config.json` con el banco de filtros mel Slaney de 201x80 y listas de supresion para decodificacion greedy. El autor reporta paridad numerica entre la extraccion de caracteristicas en NumPy puro y `WhisperFeatureExtractor` (diferencia absoluta maxima de 2,068e-05) y entre los logits FP32 de ONNX y PyTorch (8,278e-04 en encoder, 2,670e-05 en decoder).

El fine-tuning se realizo durante 2 epocas (200 pasos de optimizador, `lr=3e-5`, 414,4 s) sobre una Tesla T4, con `val_loss` de 0,3168 en la epoca 1 y 0,2973 en la epoca 2. Los datos de entrenamiento provienen de `ridloabelian/nusavoice-bench` (1.810 clips multi-hablante, 7,634 horas, sin solapamiento de entidades ni hablantes entre particiones) mas 300 clips reales de `google/fleurs` (`id_id`). No se menciona uso de RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en indonesio y en ingles.
- Manejo de cambio de codigo indonesio-ingles (registro "Jaksel tech").
- Normalizacion inversa de texto (ITN) para entidades financieras y fiscales: conversion de cifras habladas a su forma escrita formal.
- Robustez declarada frente a audio ruidoso de telefonia en contextos de pymes (suite `test_noisy_telephony_umkm`).
- Inferencia en navegador mediante WASM y en CPU con NumPy puro + ONNX Runtime, sin PyTorch.
- No se mencionan soporte de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Atencion al cliente en indonesio: transcripcion de llamadas con cambio de codigo frecuente (terminos tecnicos en ingles), con WER normalizado del 15,76 % en la suite `test_codeswitch_jaksel_tech`.
- Procesamiento de grabaciones telefonicas de pymes: el modelo obtiene un WER normalizado del 21,00 % en `test_noisy_telephony_umkm`, adecuado para entornos con ruido de linea.
- Documentacion fiscal y financiera dictada: la ITN de entidades alcanza un recall del 91,65 % en las suites de dominio, lo que permite generar importes y cifras ya formateados.
- Aplicaciones web sin backend pesado: los grafos ONNX QUInt8 (93,5 MB + 300,23 MB) permiten ejecutar ASR en WASM en el navegador, como demuestra el Space `nusavoice-playground`.
- Pipelines en CPU sin PyTorch: util en entornos con restricciones de dependencias (solo `numpy` y `onnxruntime`), por ejemplo servidores ligeros o contenedores minimos.
- Transcripcion de audio real de dominio general en indonesio: en `google/fleurs` (`id_id`) obtiene un WER formateado del 24,93 %, lo que lo hace util para dictado general aunque con menor margen que en las suites de dominio.
- Verificacion de integridad en produccion: el repositorio incluye `checksums.sha256` para validar pesos, tokenizer y configuracion antes del despliegue.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Suite | Clips | Base norm_wer | NusaVoice norm_wer | Base formatted_wer | NusaVoice formatted_wer | Base Entity ITN Recall | NusaVoice Entity ITN Recall |
|---|---:|---:|---:|---:|---:|---:|---:|
| `test_clean_financial_gov` | 120 | 65,56 % | 14,29 % | 77,97 % | 16,74 % | 9,38 % | 85,42 % |
| `test_codeswitch_jaksel_tech` | 120 | 77,28 % | 15,76 % | 88,33 % | 17,10 % | 8,64 % | 91,64 % |
| `test_noisy_telephony_umkm` | 120 | 70,34 % | 21,00 % | 83,97 % | 23,96 % | 4,31 % | 99,24 % |
| `test_real_human_fleurs` (`id_id`) | 200 | 17,23 % | 18,68 % | 26,48 % | 24,93 % | — | — |
| Overall (`n = 560`) | 560 | 53,98 % | 17,41 % | 64,71 % | 20,99 % | 7,54 % | 91,65 % |

Prueba de paridad en CPU con QUInt8 ONNX (`n = 60` clips):

| Metrica | Valor |
|---|---|
| QUInt8 ONNX CPU Probe Normalized WER | 15,97 % |
| QUInt8 ONNX CPU Probe Entity ITN Recall | 93,38 % |
| Pure-NumPy Log-Mel STFT vs WhisperFeatureExtractor | max_abs_diff = 2,068e-05 |
| FP32 ONNX vs PyTorch Logit Parity (encoder) | 8,278e-04 |
| FP32 ONNX vs PyTorch Logit Parity (decoder) | 2,670e-05 |

## Requisitos de hardware

- Inferencia en CPU: los grafos QUInt8 (93,5 MB + 300,23 MB) estan disenados para ejecutarse en CPU con `onnxruntime` y NumPy puro, sin GPU.
- Navegador: ejecutable via WASM, segun el Space `nusavoice-playground`.
- VRAM estimada: no disponible; el modelo no requiere GPU para inferencia cuantizada.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una Tesla T4.
- Cabe en GPU de consumo: no disponible como dato verificado, aunque por tamano (~0,4 GB en repo) seria compatible con tarjetas de consumo si se usa una via compatible con ONNX.
- Opciones de despliegue: ONNX Runtime (CPU), WASM en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaVoice v1.0 (`ridloabelian/nusavoice-whisper-small-onnx`) | whisper-small (~244 M, no explicito) | No disponible | 17,41 % norm_wer global (n=560) | MIT | Hugging Face, ONNX |
| `openai/whisper-small` (base) | ~244 M | No disponible | 53,98 % norm_wer global en el bench del autor | MIT | Hugging Face |
| Alternativas ASR indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; no hay evaluacion independiente.
- El dataset de entrenamiento tiene 7,634 horas, un volumen reducido; el rendimiento puede degradarse en dominios alejados de los cubiertos (financiero, fiscal, telefonia, Jaksel tech).
- En `test_real_human_fleurs` (`id_id`) el WER normalizado empeora ligeramente respecto al base (18,68 % frente a 17,23 %), aunque mejora el formateado.
- Solo se declaran indonesio e ingles; no hay soporte documentado para otras lenguas.
- No se documentan sesgos especificos ni tasas de alucinacion; en ASR conviene validar salidas en produccion.
- Requiere las dependencias `numpy` y `onnxruntime`; el autor indica que no usa `torch`, `torchaudio`, `librosa` ni `scipy`.
- Licencia MIT: permite uso comercial, pero debe revisarse la licencia del modelo base `openai/whisper-small`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusavoice-whisper-small-onnx
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/ridloabelian/nusavoice-bench
- Space de demostracion: https://huggingface.co/spaces/ridloabelian/nusavoice-playground
- Codigo fuente: https://github.com/ridloabelian/nusavoice
- SDK del ecosistema: https://github.com/ridloabelian/nusastack
- Informe tecnico: https://arxiv.org/abs/2612.31735
