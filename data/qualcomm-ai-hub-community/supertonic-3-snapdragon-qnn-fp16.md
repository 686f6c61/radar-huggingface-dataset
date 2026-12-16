# qualcomm-ai-hub-community/supertonic-3-snapdragon-qnn-fp16

## Resumen

Supertonic 3 (variante `vector_estimator`) en formato QNN FP16 es un paquete de binarios de contexto precompilados para el NPU Hexagon HTP de Qualcomm, derivado del modelo de sintesis de voz Supertone/supertonic-3. No es un modelo completo, sino el subgrafo `vector_estimator` del pipeline de flow-matching de TTS, compilado para ejecutarse integramente en NPU (871 de 871 capas) en tres generaciones de Snapdragon: 8 Gen 3, 8 Elite y 8 Elite Gen 5.

El objetivo es acelerar la inferencia de texto a voz en dispositivos moviles sin perdida de inteligibilidad: la paridad FP16 en NPU frente a FP32 en host alcanza un SNR de 59,6–59,7 dB y el error de ida y vuelta con ASR pasa de 6,09% a 5,79%. El paquete incluye dos buckets estaticos `(text_length, latent_length)` —`T64_L64` y `T192_L192`— que cubren mas del 99,6% de las emisiones conversacionales si se combinan con troceado por frases.

El modelo base soporta vietnamita, ingles y coreano, y se distribuye bajo licencia Open RAIL-M, con uso comercial permitido sujeto a las restricciones de comportamiento de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching (subgrafo `vector_estimator` de un pipeline TTS) compilado como EPContext ONNX para Hexagon HTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (TTS); buckets estaticos `T64_L64` y `T192_L192` para texto y latente |
| Tipos de cuantizacion | FP16 (QAIRT 2.50) |
| Idiomas soportados | vietnamita (vi), ingles (en), coreano (ko) |
| Licencia | Open RAIL-M (BigScience Open RAIL-M) |
| Formato de pesos | ONNX EPContext (`model.onnx`) + `model.bin` por bucket y SoC |
| Tamano del repo | 0,8 GB |
| SoCs objetivo | Snapdragon 8 Gen 3 (SM8650, HTP v75), 8 Elite (SM8750, HTP v79), 8 Elite Gen 5 (SM8850, HTP v81) |
| Runtime | ONNX Runtime Android QNN EP 1.29 + QAIRT 2.50 |

## Arquitectura y entrenamiento

El componente empaquetado corresponde al `vector_estimator` de un pipeline de sintesis de voz basado en flow-matching, que representa aproximadamente el 95,3% del coste computacional total del TTS. El paquete no contiene el modelo completo: debe combinarse con los componentes ONNX ligeros del repositorio upstream `Supertone/supertonic-3` (`text_encoder.onnx`, `duration_predictor.onnx`, `vocoder.onnx`, `tts.json`, `unicode_indexer.json` y `voice_styles/`).

La compilacion se realizo con Qualcomm AI Hub (QAIRT 2.50) generando binarios de contexto precompilados (`EPContext`) para cada SoC y cada bucket estatico. El resultado es un offload del 100% al NPU Hexagon HTP, sin fallback a CPU, con una paridad numerica frente a FP32 en host de SNR 59,6–59,7 dB (`max_abs = 0,0054`). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Sintesis de voz (text-to-speech) en vietnamita, ingles y coreano.
- Generacion de audio a partir de texto mediante flow-matching con estimador de vector.
- Ejecucion 100% en NPU Hexagon HTP (871/871 capas) en Snapdragon 8 Gen 3, 8 Elite y 8 Elite Gen 5.
- Soporte de dos buckets estaticos de longitud (`T64_L64` y `T192_L192`) para cubrir utterances cortas y largas con troceado por frases.
- Integracion con ONNX Runtime Android mediante QNN Execution Provider 1.29 y QAIRT 2.50.
- No dispone de tool calling, agentes, vision, audio de entrada ni modo de razonamiento: es un componente de inferencia TTS.

## Casos de uso

- Asistentes de voz offline en Android: el paquete permite sintetizar respuestas en el dispositivo sin conexion, con latencia de primer audio p95 de 1.438 ms en Snapdragon 8 Gen 3 (frente a 4.172 ms en CPU), lo que lo hace adecuado para asistentes en modo avion.
- Lectura de notificaciones y mensajes: con el bucket `T64_L64` se cubren utterances cortas tipicas de notificaciones, manteniendo un RTF p50 de 0,288 en 8 Gen 3.
- Navegacion y avisos en vehiculo o movilidad: la reduccion de temperatura de 10–15 °C en soak continuo de 20 turnos en 8 Elite Gen 5 (77–105 °C a 63–92 °C) permite sesiones prolongadas de sintesis sin throttling severo.
- Accesibilidad para personas con discapacidad visual: sintesis local de contenido de pantalla en vietnamita, ingles o coreano sin depender de servicios en la nube.
- Contenido educativo o de aprendizaje de idiomas: generacion de audio en los tres idiomas soportados para ejercicios de pronunciacion y dictado en aplicaciones moviles.
- Integracion en pipelines de voz conversacional: al combinarse con ASR y un LLM local, el `vector_estimator` acelera la fase de sintesis (95,3% del computo TTS) y reduce el RTF global del sistema.
- Demos y prototipos en Qualcomm AI Hub: los binarios precompilados permiten validar el pipeline TTS en Device Cloud sin recompilar.

## Benchmarks y rendimiento

Latencia por paso del `vector_estimator` (Qualcomm AI Hub, `T=64, L=72`, FP16 HTP, QAIRT 2.50):

| SoC | CPU (ms) | Hexagon NPU FP16 (ms) | Speedup | Capas HTP |
|---|---:|---:|---:|---:|
| Snapdragon 8 Elite Gen 5 (SM8850) | 97,4 | 36,4 | 2,7x | 871/871 |
| Snapdragon 8 Elite (SM8750) | 121,3 | 43,3 | 2,8x | 871/871 |
| Snapdragon 8 Gen 3 (SM8650) | 206,8 | 52,8 | 3,9x | 871/871 |

Benchmarks end-to-end en dispositivo (Qualcomm Device Cloud, Android 14/16, modo avion):

| Metrica | Snapdragon 8 Gen 3 (SM8650) | Snapdragon 8 Elite Gen 5 (SM8850) |
|---|---|---|
| TTS RTF p50 | 0,697 -> 0,288 | 0,447 -> 0,188 |
| RTF bajo soak termico | 1,03 -> 0,33 (0/48 > 1,0) | no disponible |
| Primer audio p95 | 4.172 -> 1.438 ms (-65,5%) | no disponible |
| Soak 20 turnos | no disponible | 263 -> 134 s (1,96x), 10–15 °C menos |
| Paridad FP16 NPU vs FP32 host | SNR 59,6–59,7 dB (`max_abs` 0,0054) | SNR 59,6–59,7 dB |
| Error ida y vuelta ASR | 6,09% -> 5,79% | 6,09% -> 5,79% |

## Requisitos de hardware

- VRAM/almacenamiento: ~253 MB por SoC para los dos buckets (`T64_L64` y `T192_L192`) en 8 Gen 3 y 8 Elite; ~254 MB en 8 Elite Gen 5. Repo completo: 0,8 GB.
- GPU/NPU recomendados: Hexagon HTP v75 (Snapdragon 8 Gen 3), v79 (8 Elite), v81 (8 Elite Gen 5). No hay soporte para GPU de escritorio ni para NPU de otras plataformas.
- No cabe en GPU consumer: los binarios son especificos de QNN/Hexagon y no se ejecutan en CUDA, ROCm ni Metal.
- Despliegue: ONNX Runtime Android con QNN Execution Provider 1.29 y QAIRT 2.50; `backend_path = libQnnHtp.so`, `htp_performance_mode = burst`, `ep.context_enable = 1`. Requiere rellenar con ceros `noisy_latent` (`[1,144,L]`), `text_emb` (`[1,256,T]`), `latent_mask` (`[1,1,L]`) y `text_mask` (`[1,1,T]`) al bucket estatico elegido.
- Latencia estimada: 36,4–52,8 ms por paso del `vector_estimator` en NPU segun SoC (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Offload NPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| supertonic-3-snapdragon-qnn-fp16 | Subgrafo TTS compilado (QNN FP16) | vi, en, ko | 871/871 capas en Hexagon HTP | Open RAIL-M | Hugging Face (qualcomm-ai-hub-community) |
| Supertone/supertonic-3 (upstream) | Modelo TTS completo (flow-matching) | vi, en, ko | No precompilado para QNN | Open RAIL-M | Hugging Face |
| supertonic-3-ngoan | Receta externa `qai-hub-models` | vi, en, ko | Si (validada con `qai-hub-models`) | Open RAIL-M | Hugging Face / GitHub |

No se dispone de datos comparativos de benchmarks frente a otros modelos TTS de terceros (por ejemplo, modelos de sintesis en dispositivo de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un componente parcial: no funciona de forma autonoma; requiere los ONNX ligeros del repositorio upstream (`text_encoder`, `duration_predictor`, `vocoder`, `tts.json`, `unicode_indexer.json`, `voice_styles/`).
- Solo cubre tres familias de SoC Snapdragon concretas; no hay binarios para otros chipsets ni para GPU/CPU de escritorio.
- Los buckets son estaticos (`T64_L64` y `T192_L192`); entradas fuera de rango deben trocearse o rellenarse con ceros, lo que anade complejidad de integracion.
- Solo soporta vietnamita, ingles y coreano; no hay soporte de espanol.
- Licencia Open RAIL-M: uso comercial permitido pero sujeto a restricciones de comportamiento (por ejemplo, prohibicion de suplantacion de voz no consentida o usos daninos).
- No se dispone de informacion sobre sesgos, tasas de alucinacion (en TTS, artefactos de pronunciacion) ni evaluaciones subjetivas MOS en la informacion proporcionada.
- El rendimiento depende del estado termico del dispositivo; los datos de soak muestran degradacion en CPU que el NPU mitiga, pero no elimina.
- El paquete no incluye garantias de calidad para voces personalizadas ni para clonacion de voz.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/supertonic-3-snapdragon-qnn-fp16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Receta externa `qai-hub-models`: https://huggingface.co/qualcomm-ai-hub-community/supertonic-3-ngoan
- RFC en `ai-hub-models`: https://github.com/qualcomm/ai-hub-models/issues/384
- Compile jobs (Qualcomm AI Hub):
  - 8 Gen 3: https://workbench.aihub.qualcomm.com/jobs/jgd49z0rg/ y https://workbench.aihub.qualcomm.com/jobs/jg921x8wp/
  - 8 Elite: https://workbench.aihub.qualcomm.com/jobs/j57nw76vp/ y https://workbench.aihub.qualcomm.com/jobs/jp11lv38p/
  - 8 Elite Gen 5: https://workbench.aihub.qualcomm.com/jobs/jp2d64nx5/ y https://workbench.aihub.qualcomm.com/jobs/jprdqojvg/
