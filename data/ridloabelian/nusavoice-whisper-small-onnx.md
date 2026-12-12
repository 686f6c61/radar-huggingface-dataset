# ridloabelian/nusavoice-whisper-small-onnx

## Resumen

NusaVoice v1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en indonesio y en conmutación de código indonesio-inglés (el registro coloquial conocido como *Jaksel tech*), con normalización inversa de texto (ITN) integrada para entidades financieras y fiscales. Lo desarrolla el autor independiente ridloabelian y parte de `openai/whisper-small` como modelo base, sobre el que se aplica un ajuste fino supervisado y una exportación a grafos ONNX cuantizados en QUInt8.

Su relevancia radica en el objetivo de despliegue: los pesos se distribuyen como dos grafos ONNX autocontenidos (encoder de 93,5 MB y decoder de 300,23 MB, sin ficheros `.data` externos) pensados para inferencia 100 % en navegador vía WASM y en CPU con NumPy puro, sin dependencias de `torch`, `torchaudio`, `librosa` ni `scipy`. El repositorio completo ocupa 0,4 GB.

El modelo cubre dos necesidades poco atendidas en el ecosistema whisper para indonesio: la transcripción de habla con mezcla de inglés y la conversión de cantidades habladas a formato numérico canónico (importes, cifras fiscales). Declara una WER normalizada global del 17,41 % sobre 560 clips no vistos, con una mejora muy marcada frente al modelo base en los dominios específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a grafos ONNX |
| Parametros totales | no disponible (deriva de `openai/whisper-small`, ~244 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper: 30 s por segmento) |
| Tipos de cuantizacion | QUInt8 (MatMul-QUInt8) en ONNX; se menciona tambien FP32 ONNX para paridad |
| Idiomas soportados | indonesio (id), ingles (en), con conmutacion de codigo EN-ID |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_quantized.onnx`), tokenizer JSON y `voice_config.json` |
| Tamano del repositorio | 0,4 GB |
| Libreria de inferencia | onnxruntime |
| Modelo base | openai/whisper-small |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper en su variante *small*: un transformer encoder-decoder con extractor de características log-Mel. El autor sustituye el pipeline habitual de preprocesado por una implementación de STFT log-Mel en NumPy puro, validada contra `WhisperFeatureExtractor` con una diferencia absoluta máxima de 2,068e-05, y exporta el modelo a ONNX con cuantización QUInt8 en las operaciones MatMul, manteniendo paridad de logits frente a PyTorch (encoder 8,278e-04, decoder 2,670e-05).

El ajuste fino se realizó sobre el dataset propio `ridloabelian/nusavoice-bench`: 1.810 clips multicanal limpios, 7,634 horas, sin solapamiento de entidades ni hablantes entre particiones, más 300 clips ancla reales de `google/fleurs` (`id_id`) en entrenamiento y 200 clips de test no vistos. El entrenamiento fue corto: 2 épocas, 200 pasos de optimizador, `lr=3e-5` y 414,4 s en una Tesla T4, con `val_loss` de 0,3168 en la época 1 y 0,2973 en la época 2. No se documenta uso de RLHF ni DPO. La innovación destacable es la integración de ITN para entidades financieras y fiscales dentro del propio flujo de decodificación, con listas de supresión para decodificación greedy embebidas en `voice_config.json`, junto con un banco de filtros mel Slaney de 201×80.

## Capacidades

- Transcripción de voz a texto en indonesio y en inglés, incluyendo habla con conmutación de código EN-ID.
- Normalización inversa de texto (ITN) para entidades financieras y fiscales: conversión de cantidades habladas a formato numérico canónico.
- Procesamiento de audio ruidoso de telefonía y de dominio UMKM (pequeñas y medianas empresas), según los conjuntos de evaluación del autor.
- Inferencia en navegador mediante WASM y en CPU con NumPy puro, sin PyTorch.
- Ejecución con ONNX Runtime, con grafos autocontenidos y verificación de integridad por `checksums.sha256`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de atención al cliente en indonesio: el modelo puede procesar llamadas de soporte con mezcla de términos técnicos en inglés, un patrón habitual en el sector tecnológico de Yakarta, y devolver texto con las cantidades ya normalizadas.
- Dictado de importes y datos fiscales: la ITN integrada convierte cifras habladas en formato numérico, lo que resulta adecuado para captura de datos contables sin postprocesado adicional.
- Procesamiento de audio de telefonía de baja calidad: el conjunto `test_noisy_telephony_umkm` muestra una WER normalizada del 21,00 % y un recall de entidades del 99,24 %, lo que lo hace viable para grabaciones de centralita.
- Transcripción en el navegador: al ejecutarse como ONNX QUInt8 en WASM, permite desplegar dictado o subtitulado sin enviar audio a un servidor, útil por privacidad y por coste.
- Integración en aplicaciones de escritorio o móviles con CPU: la inferencia en NumPy puro elimina la dependencia de PyTorch y reduce el tamaño del despliegue.
- Preprocesado de encuestas o entrevistas en indonesio con fragmentos en inglés: la ventana de 30 s por segmento de Whisper encaja con turnos de conversación cortos.
- Prototipado rápido en entornos sin GPU: el modelo se entrenó y evaluó en CPU y en una T4, lo que permite iterar con recursos modestos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 560 clips no vistos:

| Suite | Clips | Base norm_wer | NusaVoice norm_wer | Base formatted_wer | NusaVoice formatted_wer | Base ITN recall | NusaVoice ITN recall |
|---|---:|---:|---:|---:|---:|---:|---:|
| test_clean_financial_gov | 120 | 65,56 % | 14,29 % | 77,97 % | 16,74 % | 9,38 % | 85,42 % |
| test_codeswitch_jaksel_tech | 120 | 77,28 % | 15,76 % | 88,33 % | 17,10 % | 8,64 % | 91,64 % |
| test_noisy_telephony_umkm | 120 | 70,34 % | 21,00 % | 83,97 % | 23,96 % | 4,31 % | 99,24 % |
| test_real_human_fleurs (id_id) | 200 | 17,23 % | 18,68 % | 26,48 % | 24,93 % | — | — |
| Domain Suites (overall_domain) | 360 | 70,91 % | 16,83 % | 83,27 % | 19,07 % | 7,54 % | 91,65 % |
| Overall (n = 560) | 560 | 53,98 % | 17,41 % | 64,71 % | 20,99 % | 7,54 % | 91,65 % |

Sonda de paridad en CPU con 60 clips:

| Metrica | PyTorch FP32 | QUInt8 ONNX |
|---|---:|---:|
| norm_wer | 16,34 % | 15,97 % |
| formatted_wer | no disponible | 19,54 % |
| entity_itn_recall | 93,38 % | 93,38 % |

## Requisitos de hardware

- VRAM estimada: no disponible con precision; los grafos QUInt8 suman unos 394 MB, por lo que la inferencia en CPU es el escenario principal y una GPU consumer no es necesaria.
- GPU recomendadas: no se especifican; el autor entreno en una Tesla T4, pero la inferencia declarada es en CPU y navegador.
- Cabe en GPU consumer: si, aunque el diseno apunta a CPU y WASM; cualquier GPU con soporte ONNX Runtime podria ejecutarlo.
- Opciones de despliegue: ONNX Runtime (CPU y WASM), con `numpy` y `huggingface-hub` como dependencias minimas; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| nusavoice-whisper-small-onnx | ~244 M (whisper-small) | 30 s por segmento | id, en | MIT | ONNX QUInt8 |
| openai/whisper-small | ~244 M | 30 s por segmento | multilingue | MIT | PyTorch safetensors |
| openai/whisper-base | ~74 M | 30 s por segmento | multilingue | MIT | PyTorch safetensors |

La comparativa de rendimiento frente a `whisper-small` base esta en la tabla de benchmarks: la mejora es muy grande en los dominios financiero, de conmutacion de codigo y de telefonia, mientras que en FLEURS `id_id` el modelo ajustado queda ligeramente por detras (18,68 % frente a 17,23 % en WER normalizada), lo que sugiere un cierto olvido de la distribucion generalista.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- El ajuste fino fue muy corto (2 epocas, 200 pasos, 414 s), lo que limita la confianza en la robustez fuera de los dominios evaluados.
- En FLEURS `id_id`, el modelo ajustado empeora ligeramente la WER normalizada respecto al base (18,68 % frente a 17,23 %), lo que indica posible olvido catastrófico en habla generalista.
- Cobertura limitada a indonesio e ingles; no se documenta soporte de otras lenguas.
- No se documentan sesgos especificos, pero el dataset es de autoria propia y de dominio financiero y UMKM, por lo que puede no representar la diversidad dialectal de Indonesia.
- Riesgo de alucinacion en ASR: Whisper tiende a generar texto plausible en segmentos con ruido o silencio; no se documentan mecanismos de mitigacion mas alla de las listas de supresion.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base y de los clips de FLEURS empleados en el entrenamiento.
- El modelo esta pensado para inferencia en CPU y WASM; no se documenta su comportamiento en GPUs de datacenter ni su throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusavoice-whisper-small-onnx
- Dataset: https://huggingface.co/datasets/ridloabelian/nusavoice-bench
- Demo en navegador (WASM): https://huggingface.co/spaces/ridloabelian/nusavoice-playground
- Codigo fuente: https://github.com/ridloabelian/nusavoice
- SDK del ecosistema: https://github.com/ridloabelian/nusastack
- Modelo base: https://huggingface.co/openai/whisper-small
