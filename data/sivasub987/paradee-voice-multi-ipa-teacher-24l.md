# sivasub987/paradee-voice-multi-ipa-teacher-24l

## Resumen

Paradee Voice multi-IPA teacher (24 capas, 336M) es un modelo de texto a voz (TTS) de tipo research preview desarrollado por el usuario sivasub987, derivado mediante fine-tuning de `gabrione/pocket-tts-phonemes-multilang`. Su objetivo era extender el soporte multilingue del modelo base anadiendo datos de IPA y tonos para tamil, malayo, mandarin y cantonés, ademas de replay de los 14 idiomas originales. La arquitectura es un FlowLM de 24 capas (d_model 1024, 16 cabezas, flow depth 6/dim 512) acoplado a un codec Mimi, con 336.067.970 parametros y tokenizador IPA de 4000 entradas con byte fallback.

El propio autor ha marcado el experimento como concluido y roto: tras escuchar las muestras, la evaluacion indica que el tamil y el resto de idiomas no funcionan correctamente ni en este teacher de 24 capas ni en el estudiante podado de 7M. Los artefactos se mantienen publicados unicamente como registro negativo y la model card advierte explicitamente de que no deben usarse para clonacion de voz. Es relevante ahora como caso documentado de fracaso en entrenamiento multilingue de TTS con presupuesto reducido (2000 pasos), no como herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlowLM de 24 capas (d_model 1024, 16 cabezas, flow depth 6/dim 512) + codec Mimi |
| Parametros totales | 336.067.970 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | tamil (ta), malayo (ms), mandarin (zh), cantonés (yue), ingles (en); replay de 14 idiomas del modelo base |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.34 GB fp32), `model_config.yaml`, `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS: un FlowLM de 24 capas con d_model 1024, 16 cabezas de atencion y flow depth 6 con dimension 512, acoplado al codec neuronal Mimi. Conserva la misma arquitectura que el checkpoint base `eu14-s9-15000` de gabrione y el tokenizador IPA de 4000 entradas con byte fallback. El front-end (`g2p_multilingual.py`) convierte texto a IPA y tonos: reglas especificas para contrastes tamil (ழ ɻ, ழா ɻaː, ள ɭ, ல l, ன n, ந n̪, ண ɳ, ற r, ர ɾ), `ms_g2p` para malayo, pinyin a IPA con letras de tono Chao para mandarin, Jyutping a IPA con letras de tono para cantonés y espeak IPA para el replay en ingles.

El entrenamiento uso 8909 filas de train y 380 de validacion (aproximadamente 19 horas de audio nuevo mas replay), con 2000 pasos totales a learning rate 1e-4, batch 8x8 sobre GPU L4 y funcion de perdida LSD flow. Los primeros 500 pasos usaron digitos de tono y se reanudo de 500 a 1000 con letras de tono, continuando hasta 2000. La perdida de validacion fue .315 (500 pasos), .274 (1000), .243 (1500) y .217 (2000). Los datos provienen de FLEURS (CC-BY-4.0), LCV (CC0) y replay de la validacion de FLEURS del modelo base; no se uso Breeze, ni baseline de 18m, ni datos restringidos.

## Capacidades

- Generacion de voz a partir de texto con representacion fonetica IPA y tonos (letras de tono Chao, no digitos).
- Soporte de clonacion de voz (voice cloning), condicionado al consentimiento del hablante.
- Cobertura multilingue nominal: tamil, malayo, mandarin, cantonés e ingles, mas replay de los 14 idiomas del modelo base.
- Front-end G2P multilingue con reglas especificas para contrastes foneticos del tamil.
- Capacidad de investigacion: pensado como teacher para destilacion hacia un estudiante compacto de 7M.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Registro negativo de investigacion: documentar que 2000 pasos y unas 3,5-3,9 horas por idioma no bastan para aprender mandarin o cantonés en esta arquitectura, sirviendo de referencia para disenar futuros experimentos con mas datos y pasos.
- Estudio de front-ends G2P: reutilizar `g2p_multilingual.py` para convertir texto tamil, malayo, mandarin y cantonés a IPA con tonos en otros pipelines de TTS o de evaluacion fonetica.
- Base para destilacion: partir de este teacher de 336M para generar respuestas teacher-answer y entrenar un estudiante compacto de 7M, como ya se hizo con el estudiante `paradee-voice-multi-ipa-7m`.
- Analisis de contrastes foneticos del tamil: evaluar si el modelo preserva sonidos especiales (ழ ɻ, ள ɭ, ன/ந/ண, ற/ர) en un contexto de investigacion linguistica.
- Reproduccion de experimentos: replicar el protocolo de entrenamiento (8909/380 filas, 2000 pasos, batch 8x8, L4) para comparar con configuraciones con mas datos o pasos.
- Evaluacion comparativa de codecs: usar el checkpoint como punto de partida para medir el impacto del codec Mimi en la calidad de sintesis multilingue.
- No es adecuado para atencion al cliente, generacion de codigo, agentes ni ningun uso en produccion, segun la propia advertencia del autor.

## Benchmarks y rendimiento

Evaluacion rapida con 3 hablantes de test de FLEURS por idioma y ASR Whisper large-v3 automatico:

| Idioma | Metrica | Resultado | Nota |
|---|---|---|---|
| Tamil | CER | 0.456 | ASR kannada/telugu transliterado a tamil; sonidos especiales preservados |
| Malayo | WER | 0.746 | 2/3 reconocidos como malayo; una salida fallida |
| Mandarin | CER | 1.00 | no aprendido con 2000 pasos / 3.9 h |
| Cantonés | CER | 0.913 | no aprendido con 2000 pasos / 3.5 h |
| Ingles | WER | 0.984 | el modelo base gabrione tambien falla estos items largos de FLEURS |

Evaluacion completa de 100 clips del estudiante podado de 7M: CER 1.0 (cmn/yue/ta), WER 1.00-1.01 (ms/en), ECAPA 0.01-0.03. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos en fp32 ocupan 1.34 GB, por lo que en fp16/bf16 se situarian en torno a 0.7 GB mas el overhead del codec Mimi y del runtime.
- GPU recomendadas: el entrenamiento se realizo en GPU L4; para inferencia cabe en cualquier GPU consumer moderna con al menos 4 GB de VRAM.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamano reducido de pesos.
- Opciones de despliegue: requiere la libreria `pocket-tts` (MIT) y una build que lea `tokenizer.json` al estilo `tokenizers<=0.21`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paradee Voice multi-IPA teacher (24L) | 336M | no disponible | CER .456 en tamil, CER 1.00 en mandarin; no usable | CC-BY-4.0 | Hugging Face |
| gabrione/pocket-tts-phonemes-multilang | no disponible | no disponible | base de 14 idiomas; falla items largos de FLEURS en ingles | CC-BY-4.0 | Hugging Face |
| sivasub987/paradee-voice-multi-ipa-7m | 7M (estudiante) | no disponible | CER 1.0 (cmn/yue/ta), WER 1.00-1.01 (ms/en) | no disponible | Hugging Face |
| FireH2O/MrJMThaiTTS_CT-7M | 7M | no disponible | teacher de 24 capas con 250k pasos y ~293 h de datos | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo roto segun el propio autor: ni el teacher de 24 capas ni el estudiante de 7M son usables como clonador multilingue; no debe usarse para clonacion.
- El mandarin (CER 1.00) y el cantonés (CER 0.913) no se aprendieron con el presupuesto de entrenamiento empleado.
- El malayo solo se reconoce parcialmente (WER 0.746) y el ingles presenta WER 0.984 en los items evaluados, aunque el modelo base tambien falla esos items.
- Riesgo de alucinacion y artefactos de audio: no se han medido metricas de fidelidad de voz mas alla de ECAPA 0.01-0.03 en el estudiante.
- Restricciones de licencia: CC-BY-4.0 obliga a mantener los avisos de atribucion de gabrione, Kyutai, FLEURS y LCV; el codigo upstream Pocket TTS es MIT.
- La clonacion de voz requiere el consentimiento del hablante; prohibido el uso para suplantacion o fines enganosos.
- Requiere una build especifica de Pocket TTS compatible con `tokenizer.json` (estilo `tokenizers<=0.21`); no hay garantia de compatibilidad con versiones actuales.
- No hay endorsement por parte de gabrione ni de Kyutai.
- No usar digitos de tono en la entrada: deben usarse letras de tono Chao.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sivasub987/paradee-voice-multi-ipa-teacher-24l
- Modelo base: https://huggingface.co/gabrione/pocket-tts-phonemes-multilang
- Estudiante de 7M: https://huggingface.co/sivasub987/paradee-voice-multi-ipa-7m
- Demo de escucha: https://sivasub987-paradee-voice-demo.static.hf.space/samples/multi_ipa_final/index.html
- Informe tecnico: https://github.com/siva-sub/paradee-voice/blob/main/docs/MULTILINGUAL_TEACHER_PRUNE.md
- Repositorio: https://github.com/siva-sub/paradee-voice
- Linea UPB (referencia): https://huggingface.co/gabrione/pocket-tts-upb
- Modelo Thai comparado: https://huggingface.co/FireH2O/MrJMThaiTTS_CT-7M
