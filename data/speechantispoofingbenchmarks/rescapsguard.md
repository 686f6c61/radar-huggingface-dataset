# SpeechAntiSpoofingBenchmarks/ResCapsGuard

## Resumen

ResCapsGuard es un contramedida de anti-spoofing de audio (detección de deepfakes de voz) basada en redes capsulares, propuesta en el artículo "Capsule-based and TCN-based Approaches for Spoofing Detection in Voice Biometry" (Borodin et al., ETASR 2024). Lo publica la organización SpeechAntiSpoofingBenchmarks dentro de su iniciativa de evaluación comparativa de sistemas de detección de voz sintética. El modelo recibe una forma de onda de voz en bruto y devuelve una puntuación donde un valor más alto indica mayor probabilidad de que la muestra sea bona fide (voz real) frente a spoofing.

El modelo resuelve el problema de la verificación de autenticidad en biometría de voz: distinguir grabaciones genuinas de ataques de síntesis (TTS) y conversión de voz (VC), incluyendo ataques presentados en entornos de reto como ASVspoof. Es relevante porque la detección de deepfakes de audio se ha convertido en una necesidad de seguridad para sistemas de autenticación biométrica, atención al cliente telefónica y verificación de identidad remota. El repositorio ocupa 0,2 GB y se distribuye en formato ONNX con licencia MIT.

La información disponible no detalla el número de parámetros, la longitud de contexto ni los idiomas soportados. La model card se limita a la descripción arquitectónica y a una batería extensa de resultados EER sobre múltiples conjuntos de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red capsular (capsule network) para anti-spoofing de audio |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa formas de onda de voz en bruto) |
| Tipos de cuantización | no disponible (distribución en ONNX) |
| Idiomas soportados | no disponible (independiente del idioma en principio) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura se basa en redes capsulares, un paradigma que codifica entidades mediante vectores de activación (cápsulas) en lugar de neuronas escalares, lo que permite modelar relaciones parte-todo y jerarquías espaciales en la señal. El modelo es el hermano capsular de Res2TCNGuard, la variante basada en TCN del mismo trabajo, y opera directamente sobre la forma de onda de voz en bruto, sin necesidad de un extractor de características acústicas externo explícito.

No se dispone de información sobre el número de tokens o muestras de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). El artículo de referencia es Borodin et al., ETASR 2024. El modelo se distribuye como grafo ONNX, lo que facilita su despliegue en entornos de producción sin dependencia de frameworks de entrenamiento.

## Capacidades

- Detección de audio deepfake: clasifica una forma de onda como bona fide o spoofing.
- Anti-spoofing en biometría de voz: pensado para integrarse como contramedida en sistemas de verificación de hablante.
- Funcionamiento sobre forma de onda en bruto: no requiere pipeline de extracción de características manual.
- Evaluación multi-dominio: la model card reporta resultados sobre más de veinte conjuntos de evaluación distintos.
- Despliegue en ONNX: compatible con runtimes de inferencia estándar (ONNX Runtime, etc.).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un clasificador de audio, no un modelo generativo.
- Capacidades multilingües: no documentadas; al operar sobre señal acústica, la detección es en principio independiente del idioma.

## Casos de uso

- Verificación de identidad por voz en banca telefónica: el modelo actúa como contramedida que puntúa la autenticidad de la grabación antes de aceptar una autenticación biométrica, bloqueando intentos de suplantación con voz sintética.
- Filtrado de deepfakes en centros de contacto: se puede insertar en la cadena de procesamiento de audio para marcar llamadas generadas por TTS o VC antes de que lleguen a un agente humano.
- Protección de sistemas ASV (automatic speaker verification): integrado como módulo de detección de ataques de presentación, complementa al verificador de hablante frente a ataques de síntesis y conversión.
- Moderación de contenido en plataformas de audio: análisis de clips subidos por usuarios para detectar voces generadas artificialmente.
- Investigación en seguridad de voz: referencia de comparación en benchmarks de anti-spoofing gracias a su batería publicada de resultados EER.
- Despliegue en dispositivos con recursos limitados: al distribuirse en ONNX y ocupar 0,2 GB, puede ejecutarse en entornos de inferencia ligeros sin GPU dedicada, aunque el rendimiento real no está documentado.

## Benchmarks y rendimiento

Resultados de EER (%) reportados en la model card. Menor EER es mejor; en LRLspoof y EmoSpoofTTS la métrica es 1-SRR (%) y mayor es mejor.

| Conjunto de evaluación | Métrica | Resultado |
|---|---|---|
| ASVspoof2019_LA | EER | 1,86 |
| ASVspoof2021_LA | EER | 18,70 |
| ASVspoof2021_DF | EER | 17,00 |
| ASVspoof5 | EER | 41,29 |
| InTheWild | EER | 55,92 |
| CD-ADD | EER | 54,55 |
| SONAR | EER | 42,11 |
| LibriSeVoc | EER | 42,22 |
| CFAD | EER | 37,83 |
| CVoiceFake_small | EER | 57,34 |
| DeepVoice | EER | 38,71 |
| ArAD | EER | 48,55 |
| DECRO | EER | 21,72 |
| J-SPAW_LA | EER | 41,58 |
| ODSS | EER | 51,96 |
| HABLA | EER | 38,68 |
| DFADD | EER | 41,73 |
| PyAra | EER | 33,27 |
| XMAD | EER | 48,00 |
| ADD22_eval_31 | EER | 23,55 |
| ADD2023_track12_test_r1 | EER | 43,21 |
| EmoFake_test | EER | 24,27 |
| LRLspoof | 1-SRR | 27,26 |
| EmoSpoofTTS | 1-SRR | 95,86 |

El rendimiento es muy bueno en el dominio de entrenamiento (ASVspoof2019_LA, 1,86 % EER) pero se degrada notablemente en conjuntos fuera de dominio, con EER superiores al 40 % en la mayoría de los benchmarks modernos. No se dispone de comparación numérica directa con otros sistemas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (0,2 GB) sugiere un modelo compacto que probablemente cabe en cualquier GPU consumer, pero no se confirma.
- GPU recomendadas: no disponibles; al ser ONNX, puede ejecutarse en CPU o GPU genérica.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, aunque no está documentado.
- Opciones de despliegue: ONNX Runtime, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ResCapsGuard | Red capsular | no disponible | MIT | ONNX | EER 1,86 % en ASVspoof2019_LA |
| Res2TCNGuard | TCN | no disponible | MIT | no disponible | Hermano del mismo trabajo (Borodin et al., 2024) |
| Otros sistemas del arena | no disponible | no disponible | no disponible | no disponible | Comparables vía SpeechAntiSpoofingArena |

No se dispone de datos numéricos de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Degradación severa fuera de dominio: EER superiores al 40 % en la mayoría de benchmarks modernos (ASVspoof5, InTheWild, CD-ADD, CVoiceFake_small), lo que limita su uso en producción frente a ataques no vistos en entrenamiento.
- Riesgo de falsos negativos y falsos positivos: un EER del 1,86 % en el dominio de entrenamiento no se traslada a condiciones reales; en entornos abiertos el error puede superar el 50 %.
- Sesgos conocidos: no documentados, pero el rendimiento desigual entre conjuntos sugiere dependencia del dominio de entrenamiento.
- Idiomas: no se especifican; los resultados en conjuntos multilingües (HABLA, ArAD, PyAra) muestran EER elevados.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No es un modelo generativo: no debe emplearse para tareas de texto, código o razonamiento.
- Sin documentación de cuantización ni de latencia: dificulta la planificación de despliegues con requisitos estrictos de tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/ResCapsGuard
- SpeechAntiSpoofingArena (evaluación): https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena?system=rescapsguard
- Modelo hermano Res2TCNGuard: https://huggingface.co/SpeechAntiSpoofingBenchmarks/Res2TCNGuard
- Artículo de referencia: Borodin et al., "Capsule-based and TCN-based Approaches for Spoofing Detection in Voice Biometry", ETASR 2024 (enlace directo no disponible)
