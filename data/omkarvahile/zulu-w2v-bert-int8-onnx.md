# OmkarVahile/zulu-w2v-bert-int8-onnx

## Resumen

Zulu w2v-BERT 2.0 ASR (INT8 ONNX) es un export cuantizado del modelo `badrex/w2v-bert-2.0-zulu-asr`, una versión de w2v-BERT 2.0 ajustada para reconocimiento automático del habla (ASR) en zulú (`zu`). Lo publica el usuario OmkarVahile como conversión para `sherpa-onnx >= 2.0.3` en formato `w2v-bert-ctc` con pesos int8, pensada para reconocimiento de voz offline en Android y escritorio dentro del proyecto Phravia (VoiceFlow-Android).

El paquete contiene un único archivo `model.int8.onnx` de 813.278.845 bytes (aproximadamente 0,81 GB) y el vocabulario `tokens.txt`, con licencia CC-BY-4.0 heredada del modelo original. Es relevante para desarrolladores que necesiten ASR en zulú ejecutable en dispositivo, sin dependencias de servidor y con un runtime ligero como sherpa-onnx.

No se han publicado datos de arquitectura detallados, número de parámetros, contexto de audio ni métricas de benchmarks en la información disponible; la ficha se limita a los datos verificables del repositorio y de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | w2v-BERT 2.0 (transformer auto-supervisado con decodificación CTC); exportada a `w2v-bert-ctc` de sherpa-onnx |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE en la información disponible) |
| Longitud de contexto | no disponible (entrada de audio; ventana exacta no indicada) |
| Tipos de cuantización | int8 (ONNX, archivo `model.int8.onnx`) |
| Idiomas soportados | zulú (`zu`) |
| Licencia | CC-BY-4.0 (heredada del modelo base) |
| Formato de pesos | ONNX int8 (`model.int8.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un export de `badrex/w2v-bert-2.0-zulu-asr`, basado en w2v-BERT 2.0 y adaptado a tareas de reconocimiento automático del habla mediante decodificación CTC. El export se realiza al formato `w2v-bert-ctc` de `sherpa-onnx`, verificado con la versión `2.0.4` del runtime.

El repositorio fija el commit upstream `9855bac28489def178407fb385710e8cc519a87f` como procedencia. No se documentan el número de tokens de entrenamiento, la composición del dataset, el proceso de ajuste supervisado, el uso de RLHF/DPO ni innovaciones técnicas específicas del runtime más allá de la cuantización int8 y del soporte CTC en sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla (ASR) en zulú (`zu`), tarea `automatic-speech-recognition`.
- Inferencia offline en Android y escritorio mediante `sherpa-onnx >= 2.0.3`.
- Decodificación CTC con vocabulario en `tokens.txt`.
- Ejecución con pesos cuantizados int8 para reducir huella en memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni traducción.

## Casos de uso

- Reconocimiento de voz en dispositivos Android sin conexión: el modelo se integra en aplicaciones nativas con sherpa-onnx y permite dictado o transcripción en zulú sin enviar audio a servidores, gracias al formato ONNX int8 y al runtime ligero.
- Transcripción de notas de voz en aplicaciones de productividad para usuarios zulú-parlantes: la conversión int8 reduce el tamaño del binario y facilita su empaquetado en apps APK.
- Asistentes por voz locales en escritorio: sherpa-onnx ofrece bindings para varias plataformas, por lo que el modelo se puede usar en pipelines de dictado offline en Linux, Windows o macOS.
- Sistemas de accesibilidad para personas con discapacidad motora: el dictado por voz en zulú permite a usuarios introducir texto con comandos hablados sin red.
- Grabación y transcripción de reuniones o entrevistas en campo, donde no hay conectividad: el modelo se ejecuta localmente y produce transcripciones en zulú para posterior procesamiento.
- Integración en aplicaciones de educación o salud en comunidades zulú-parlantes: el ASR offline permite capturar formularios o notas clínicas por voz en entornos con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo `model.int8.onnx` ocupa 813.278.845 bytes (aproximadamente 0,81 GB); el consumo en ejecución será igual o superior al tamaño del modelo más buffers del runtime, que no se especifican.
- GPU recomendadas: no disponible en la información proporcionada; el modelo está orientado a ejecución CPU/offline en Android y escritorio vía sherpa-onnx.
- Encaje en GPU de consumo: no se documenta; por tamaño (0,81 GB) es compatible con GPUs de consumo, pero no hay datos de latencia ni throughput que lo confirmen.
- Opciones de despliegue: `sherpa-onnx >= 2.0.3` (verificado con 2.0.4) con backend `w2v-bert-ctc` y archivo int8 ONNX. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmkarVahile/zulu-w2v-bert-int8-onnx | ASR w2v-BERT 2.0 int8 | ONNX (`sherpa-onnx` `w2v-bert-ctc`) | zulú (`zu`) | CC-BY-4.0 | Hugging Face, 0 descargas, 0 likes |
| badrex/w2v-bert-2.0-zulu-asr | ASR w2v-BERT 2.0 (modelo base) | no disponible | zulú (`zu`) | CC-BY-4.0 | Hugging Face (modelo base de esta conversión) |
| Otros modelos ASR en zulú de la familia w2v-BERT | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es un export cuantizado int8: la cuantización puede degradar ligeramente la precisión frente al modelo upstream en fp32/fp16, aunque no se han publicado métricas comparativas.
- Solo admite zulú (`zu`); no hay evidencia de soporte multilingüe.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni resultados de evaluación publicados.
- Riesgo de alucinación en ASR: como cualquier modelo CTC de gran tamaño, puede producir transcripciones plausibles pero incorrectas, especialmente con ruido, acentos o vocabulario fuera de dominio.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribución al modelo base `badrex/w2v-bert-2.0-zulu-asr`; no se documentan restricciones adicionales del autor del export.
- Requiere `sherpa-onnx >= 2.0.3` con soporte `w2v-bert-ctc`; versiones anteriores no son compatibles.
- No se documentan ventana de audio máxima (por ejemplo, segmentos de 30 s), métricas WER, ni procedimiento de entrenamiento, lo que limita la evaluación en producción.
- El contenido de la model card son datos del autor; conviene verificar los hashes SHA-256 y la procedencia del commit upstream antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/OmkarVahile/zulu-w2v-bert-int8-onnx
- Modelo base: https://huggingface.co/badrex/w2v-bert-2.0-zulu-asr
- Repositorio del proyecto: https://github.com/Omkar-glitch/VoiceFlow-Android
- Commit upstream fijado: `9855bac28489def178407fb385710e8cc519a87f`
- Runtime: `sherpa-onnx` (versión verificada 2.0.4; requisito mínimo 2.0.3)
