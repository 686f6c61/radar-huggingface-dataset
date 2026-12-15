# SonoJot/sonojot-desktop-en-v1

## Resumen

SonoJot Desktop Live v4.2 English es un modelo de reconocimiento automático del habla (ASR) en inglés, desarrollado por SonoJot como un ajuste fino del modelo IBM Granite Speech 5.0 470M TurboCTC. Está orientado a inferencia local en CPU mediante ONNX Runtime, con un paquete de despliegue que incluye un modelo de lenguaje KenLM de 4-gramas y un módulo de formateo denominado SmartFormat v6.4. El repositorio se mantiene con el identificador estable `sonojot-desktop-en-v1`, aunque la versión de release declarada en `config.json` es la 4.2.

El modelo resuelve transcripción de voz a texto en inglés con un enfoque de "clean-room" (entrenamiento con fuentes auditadas y sin solapamiento) y está pensado para ejecutarse íntegramente en local sin GPU. El grafo ONNX `desktop_v42_clean_q4.onnx` contiene 16 capas y 164 nodos `MatMulNBits` de cuatro bits, lo que reduce el peso del paquete a unos 270,69 MB incluyendo el modelo de lenguaje y SmartFormat. La ventana de contexto y el número exacto de parámetros del modelo base no se detallan en la información disponible, aunque el nombre del modelo base indica 470M.

Es relevante porque demuestra que un ASR de calidad razonable puede empaquetarse en menos de 300 MB y ejecutarse en CPU a velocidades superiores a 25x tiempo real con un solo hilo, lo que habilita transcripción en escritorio, dispositivos de borde y entornos sin acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC sobre encoder tipo transformer (base: IBM Granite Speech 5.0 470M TurboCTC); grafo ONNX con 16 capas y 164 nodos `MatMulNBits` de 4 bits |
| Parametros totales | No disponible de forma explícita; el modelo base se denomina 470M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización de 4 bits en los nodos `MatMulNBits` del grafo ONNX (`desktop_v42_clean_q4.onnx`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ONNX Runtime 1.32.0); assets auxiliares JSON y modelo KenLM ARPA comprimido |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `ibm-granite/granite-speech-5.0-470m-turboctc`, un reconocedor CTC de IBM Granite Speech. La inferencia se realiza con un grafo ONNX cuantizado a 4 bits (`desktop_v42_clean_q4.onnx`) que acepta `input_features` en float32 y `attention_mask` en int64, y devuelve logits en float32 sobre un vocabulario de 10.496 tokens. El frontend utiliza 320 características y se documenta en `config.json`; `frontend_assets/frontend_meta.json` enumera los 313 identificadores de tokens especiales de Granite (0 a 312).

El pipeline de inferencia incluye cinco etapas de procesado DSP con rodilla suave (`soft_knee_speech_sweetener_v1`) descritas en `inference_recipe.json`, y la decodificación se apoya en un modelo de lenguaje KenLM de 4-gramas (`kenlm_v35a_clean_mobile.arpa.gz`, 2,80 MB comprimido y 8,01 MB descomprimido) con ancho de haz 16, `top_k_per_frame` 12, `alpha` 0,12, `beta` 0,75, `blank_bias` 0,0, `blank_prior_beta` 0,0 y `blank_skip_prob` 0,99. El autor indica que el entrenamiento es "clean-room" con fuentes auditadas y sin solapamiento (28 conjuntos), y remite a `NOTICE.txt` para atribuciones. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en inglés con audio mono a 16 kHz.
- Decodificación CTC con modelo de lenguaje de 4-gramas y haz de búsqueda configurable.
- Formateo de salida mediante SmartFormat v6.4, con corrección de dígitos, separación por comas y normalización de negativos (según FormatBench-5229).
- Manejo de audio ruidoso y de baja calidad: el paquete reporta resultados en HushBench-90 y en el conjunto `dev_quiet_m38db` (PASS_FULL_QUIET).
- Reconocimiento de códigos de barras leídos en voz alta y de secuencias de dígitos (Barcode val400/test100).
- Compatibilidad con "doubtful words" mediante `review_v1.bin` para marcar palabras de baja confianza.
- Inferencia local en CPU con ONNX Runtime, sin dependencia de GPU.
- Integración en la aplicación SonoJot 0.28.19 o superior (requisito `minAppVersion: "0.28.19"`).
- No dispone de soporte multilingüe (solo inglés), ni de visión, audio generativo, tool calling ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz en escritorio: el modelo procesa audio mono a 16 kHz y puede ejecutarse en CPU a más de 25x tiempo real con un solo hilo, lo que permite transcribir grabaciones largas sin GPU ni servicios en la nube.
- Subtitulado y dictado en aplicaciones locales: al empaquetarse en 270,69 MB con el modelo de lenguaje y SmartFormat, encaja en instaladores de escritorio y en aplicaciones de productividad que necesitan privacidad de datos.
- Atención al cliente con grabaciones telefónicas: los resultados en `FieldBench v2` (SVQ 12,24 %, Phone-8k 10,25 %) indican un rendimiento razonable en audio telefónico de 8 kHz, útil para transcripción de llamadas.
- Procesado de audio de conferencias y micrófonos de sala: los resultados en AMI-SDM (20,708 %) y EDACC (14,083 %) lo hacen apto para diarización asistida y actas automáticas en entornos de reunión.
- Verificación de lecturas de códigos de barras y secuencias numéricas: los resultados en Barcode (87,50 % en val400 y 95,00 % en test100, con 0 % de eliminación de dígitos repetidos) permiten usarlo en flujos de inventario o logística donde el operario dicta códigos.
- Marcado de palabras dudosas para revisión humana: con `review_v1.bin` y umbral ajustable (0,28 a 0,45), se puede construir un pipeline de transcripción con revisión selectiva, priorizando segmentos de baja confianza.
- Transcripción en dispositivos de borde o entornos sin conexión: la inferencia con ONNX Runtime 1.32.0 en CPU con `ORT_ENABLE_ALL`, arena de memoria desactivada y patrón de memoria desactivado permite desplegar en equipos con poca RAM (VmHWM de aproximadamente 1,15 GiB).
- Evaluación de calidad de audio y benchmarking interno: los conjuntos HushBench-90, FormatBench-5229 y VoiceCodeBench-300 permiten usar el modelo como referencia en pruebas de regresión de pipelines ASR.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tamano total del paquete (17 archivos, incluye LM y SmartFormat v6.4) | 270,69 MB |
| `test10` (18.288 utts) OA-7 / Fast-5 / Pooled-8 / Macro-8 | 5,622 % / 5,169 % / 6,012 % / 7,508 % |
| `test10` AMI-SDM / EDACC / FLEURS | 20,708 % / 14,083 % / 4,496 % |
| `FieldBench v2` (SVQ / Phone-8k / Monsoon-IN, +SF6.4) | 12,24 % / 10,25 % / 4,74 % |
| `VoiceCodeBench-300` (+SF6.4 CTEM / WER) | 62,82 % / 8,13 % |
| `Barcode` (120/80 canónico, +SF6.4): val400 / test100 | 87,50 % / 95,00 % (0,00 % rep-digit del, 0/0 dmg) |
| `FormatBench-5229` (SF6.4 digit corr / comma-split / neg mut) | 0 / 0 / 0 |
| `HushBench-90` (RAW / E7 / E7+Silero) | 0 / 0 / 0 (0,00 w/hr) |
| `Full Quiet` (`dev_quiet_m38db`) | PASS_FULL_QUIET (5/5; conv_macro 14,46 %) |
| CPU 4T (ORT 1.32.0 B_all_noarena, Ryzen 9 9900X) | 74,00x (10 s) / 69,67x (60 s), 1.151,58 MiB VmHWM |
| CPU 1T (ORT 1.32.0 B_all_noarena, Ryzen 9 9900X) | 26,00x (10 s) / 25,78x (60 s), 1.146,66 MiB VmHWM |

Evaluación de palabras dudosas (`review_v1.bin`) en 800 clips de 4 corpus (`ls_other`, `ami_ihm`, `vp_test`, `ami_sdm`): AP = 0,4794, R@5 % = 0,3291, log_loss = 0,1486 frente a 0,1518 en Desktop v1; `cal_ratio` = 1,361; los flags con umbral 0,28 aumentan un 23 % con precisión 0,534, y subir el umbral a 0,45 restaura precisión 0,615 con 7,2 % de clips limpios marcados.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado; la inferencia es en CPU con ONNX Runtime.
- Memoria RAM: VmHWM de aproximadamente 1.151,58 MiB con 4 hilos y 1.146,66 MiB con 1 hilo en Ryzen 9 9900X (ORT 1.32.0, `ORT_ENABLE_ALL`, arena de memoria y patrón de memoria desactivados).
- GPU recomendadas: no se documentan; el modelo está diseñado para CPU.
- Cabe en GPU de consumo: no aplica en la configuración oficial; no se proporcionan datos de ejecución en GPU.
- Opciones de despliegue: ONNX Runtime 1.32.0 (CPU) con `ORT_ENABLE_ALL`, arena de memoria desactivada y patrón de memoria desactivado; integración en la aplicación SonoJot 0.28.19 o superior; decodificación con KenLM (`kenlm_v35a_clean_mobile.arpa.gz`).
- Latencia y throughput: 74,00x en audio de 10 s y 69,67x en audio de 60 s con 4 hilos; 26,00x y 25,78x con 1 hilo (Ryzen 9 9900X).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Desktop Live v4.2 English | Base 470M (no confirmado en el repo) | No disponible | WER 5,622 % en test10 (OA-7); 74x en CPU 4T | Apache 2.0 | ONNX en Hugging Face |
| IBM Granite Speech 5.0 470M TurboCTC (modelo base) | 470M (según nombre) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (IBM) |
| Otros ASR ligeros en CPU (p. ej. Whisper small cuantizado) | No disponible en esta ficha | No disponible | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |

La comparación con alternativas concretas no está respaldada por datos en la información proporcionada; solo se dispone de la referencia al modelo base IBM Granite Speech 5.0 470M TurboCTC, del que este modelo es un ajuste fino.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El rendimiento en audio de sala y de conferencias es notablemente peor que en audio limpio: AMI-SDM 20,708 % y EDACC 14,083 % frente a FLEURS 4,496 %.
- El WER en `VoiceCodeBench-300` es del 8,13 %, y el CTEM del 62,82 %, lo que indica que la exactitud en contenido semántico de código no es alta.
- Los umbrales de palabras dudosas requieren calibración: con 0,28 la precisión es 0,534 y con 0,45 sube a 0,615 pero se marcan el 7,2 % de clips limpios.
- El modelo requiere SonoJot 0.28.19 o superior para el enrutado automático de SmartFormat v6.4; versiones anteriores no son compatibles con `Route::BundledSmartFormatV6`.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a `NOTICE.txt` para atribuciones y condiciones de las fuentes de entrenamiento; conviene revisarlo antes de producción.
- El autor exige verificar todos los archivos contra `SHA256SUMS` antes de la inferencia.
- No se documentan sesgos demográficos ni lingüísticos específicos; al ser un modelo entrenado con fuentes auditadas, el riesgo de sesgo no está cuantificado en la información disponible.
- Riesgo de alucinación en transcripciones de audio ruidoso: los resultados en HushBench-90 (0,00 w/hr) sugieren mitigación en silencio, pero no se aportan métricas de inserción de palabras en audio con habla solapada.
- El repositorio tiene 80 descargas y 1 "like", lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SonoJot/sonojot-desktop-en-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
