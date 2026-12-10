# ridloabelian/quran-recitation-align-onnx

## Resumen

El modelo `quran-recitation-align-onnx`, publicado por el usuario ridloabelian, es un alineador forzado (forced alignment) especializado en recitación coránica en árabe. Se construye sobre el encoder de `openai/whisper-base` y añade una cabeza CTC lineal que emite 32 tokens (blank, espacio y 30 letras árabes canónicas), lo que permite mapear audio a texto a nivel de letra y palabra. Con solo 20,6 millones de parámetros, está pensado para ejecutarse íntegramente en el navegador del cliente mediante ONNX Runtime Web (WebGPU/WASM), sin que el audio salga del dispositivo.

El modelo resuelve tres tareas concretas dentro de la aplicación quran.uno: verificación de recitación (Tasmi'), localización de palabras omitidas y desambiguación de versículos mutasyabihat (pasajes con inicio idéntico). Se distribuye en dos artefactos: un ONNX INT8 de 24,87 MB y un `model.safetensors` en FP16 de 39,31 MB. La licencia es Apache 2.0 y el único idioma declarado es el árabe.

Su relevancia actual radica en el despliegue 100 % local con requisitos mínimos (RTF de 0,0022 en CPU), lo que lo hace apto para aplicaciones educativas de memorización del Corán que deben cumplir normativas de privacidad como la UU PDP indonesia. No es un modelo generativo ni un transcriptor general: es una herramienta de alineación y verificación léxico-fonética.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-Base (6 capas eager, d_model=512, stride de frame 20,0 ms) + cabeza CTC lineal FP32 |
| Parametros totales | 20.607.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | T_mel <= 3000 frames mel (ventana variable; no se declara un máximo en segundos) |
| Tipos de cuantizacion | INT8 (qint8 per-channel, cabeza FP32); FP16 en safetensors; FP32 en PyTorch/ONNX de referencia |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`) y safetensors (`.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura reutiliza el encoder de Whisper-Base (6 capas transformer, dimensión 512, stride de frame de 20,0 ms) y le superpone una cabeza lineal CTC de 32 tokens: blank, espacio y 30 letras árabes canónicas. La entrada es un log-mel de 80 canales a 16 kHz con `n_fft=400` y `hop=160`, con máscara de padding; la salida son logits CTC con resolución temporal de `(T_mel + 1) // 2`. El frontend mel replica `WhisperFeatureExtractor` con una diferencia máxima de 8,76e-06, y la exportación ONNX mantiene paridad con PyTorch (diferencia absoluta máxima de 6,01e-05 y invariancia al padding de 1,50e-05).

El entrenamiento se realizó en dispositivo `mps` durante 12 épocas, con mejor CER de validación de 0,0494. Los datos proceden de recitaciones de 11 qaris para entrenamiento (6.195 utterances), 2 qaris no vistos para validación (1.122 utterances) y 3 qaris no vistos para test (1.687 utterances), con separación estricta de hablante (0 solapamiento). El conjunto de evaluación es el Speaker-Disjoint Juz 30 Test Suite (suras 78-114) del dataset `ridloabelian/quran-mutashabihat-lahn-bench`. No se documenta el uso de RLHF ni DPO, algo coherente con una tarea de alineación supervisada por CTC.

## Capacidades

- Alineación forzada a nivel de letra y palabra entre audio de recitación coránica y texto árabe de referencia.
- Detección y localización de palabras omitidas durante la recitación (Word-Omission Detection y Localization Recall@1).
- Verificación de versículos mutasyabihat (pasajes con comienzo idéntico) mediante comparación pairwise.
- Emisión de logits CTC con 30 letras árabes canónicas, lo que permite reconstruir la secuencia fonética recitada.
- Inferencia en navegador mediante ONNX Runtime Web con WebGPU o WASM.
- Procesamiento de audio de longitud variable con máscara de padding.
- No soporta tool calling, function calling, agentes, visión, audio generativo ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al árabe; no se declaran otros idiomas.

## Casos de uso

- Autoevaluación de memorización (Hifz/Muraja'ah) en el navegador: el usuario recita un pasaje del Juz 30 y el modelo alinea el audio con el texto esperado, señalando palabras omitidas o saltadas. La latencia p50 de 7,46 ms en CPU permite retroalimentación casi instantánea.
- Alertas de palabras omitidas en tiempo de recitación: la AUROC de 0,9997 en detección de omisión y el Recall@1 de 0,96 permiten resaltar en la interfaz la palabra exacta que falta.
- Desambiguación de mutasyabihat: cuando dos versículos comienzan igual, el modelo compara la recitación con ambas referencias y selecciona la correcta con una precisión top-1 de 0,99.
- Aplicaciones educativas con privacidad estricta: al ejecutarse 100 % en cliente (WebGPU/WASM), cumple normativas como la UU PDP indonesia sin enviar audio a servidores.
- Integración en plataformas web de aprendizaje del Corán: el artefacto INT8 de 24,87 MB se carga una vez y se reutiliza para múltiples recitaciones sin coste de servidor.
- Verificación de secuencia léxico-fonética en pipelines de control de calidad de grabaciones: permite descartar automáticamente recitaciones con omisiones antes de su publicación.
- Herramienta de apoyo para profesores de recitación: genera marcas temporales de límites de palabra (MAE de 106,7 ms) que sirven para señalar desviaciones sin sustituir la corrección humana.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el Speaker-Disjoint Juz 30 Test Suite con 3 qaris no vistos y 1.687 utterances:

| Metrica (qaris no vistos) | PyTorch / ONNX FP32 | ONNX INT8 |
|---|---:|---:|
| Character Error Rate (CER) | 0,0400 | 0,0398 |
| Word Error Rate (WER) | 0,1777 | 0,1767 |
| MAE de límite de palabra (Sudais QUL, ms) | 106,8 | 106,7 |
| AUROC detección de omisión | 0,9997 | 0,9997 |
| Recall@1 localización de omisión | 0,9700 | 0,9600 |
| AUROC verificación mutasyabihat | 0,9969 | 0,9971 |
| Precisión top-1 pairwise mutasyabihat | 0,9900 | 0,9900 |

Desglose por qari no visto (INT8 ONNX):

| Qari no visto | Utterances | CER | WER |
|---|---:|---:|---:|
| Abdurrahmaan_As-Sudais_192kbps | 564 | 0,0376 | 0,1703 |
| Husary_128kbps | 561 | 0,0608 | 0,2788 |
| Yasser_Ad-Dussary_128kbps | 562 | 0,0213 | 0,0818 |

Latencia en CPU con ONNX Runtime para una muestra de una azora: p50 de 7,46 ms, p95 de 9,44 ms, RTF de 0,0022.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantización; el artefacto INT8 ocupa 24,87 MB y el FP16 39,31 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para aceleración en navegador, cualquier GPU compatible con WebGPU (integradas incluidas) es suficiente.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles; no se necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: ONNX Runtime (CPU), ONNX Runtime Web con WebGPU o WASM, y el script `inference_example.py` incluido en el repositorio.
- Latencia y throughput: p50 de 7,46 ms y p95 de 9,44 ms por muestra de una azora en CPU, con RTF de 0,0022 (unas 450 veces más rápido que tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quran-recitation-align-onnx | 20,6 M | T_mel <= 3000 | Alineación forzada coránica + CTC | Apache 2.0 | ONNX + safetensors en HF |
| openai/whisper-base (modelo base) | 74 M | 30 s de audio | ASR multilingüe | MIT | PyTorch/safetensors en HF |
| Whisper-small | 244 M | 30 s de audio | ASR multilingüe | MIT | PyTorch/safetensors en HF |

La comparación con modelos de alineación forzada específicos para árabe coránico no está disponible en la información proporcionada. Frente a su modelo base, este modelo reduce parámetros (20,6 M frente a 74 M), sustituye la decodificación generativa por una cabeza CTC de 32 tokens y añade las tareas de detección de omisión y verificación de mutasyabihat, que Whisper no cubre.

## Limitaciones y advertencias

- No sustituye la corrección certificada (Talaqqi/Musyafahah) con un muqri' cualificado ni las resoluciones del Dewan Hakim MHQ para makharij, ghunnah y qalqalah finos.
- Verifica presencia léxico-fonética y límites de palabra, no la corrección completa del tajweed.
- El rendimiento es desigual entre qaris: el WER en Husary (0,2788) es notablemente superior al de Yasser Ad-Dussary (0,0818), lo que indica sensibilidad al estilo y calidad de grabación.
- Solo cubre árabe y el Juz 30 (suras 78-114); no se declara cobertura del resto del Corán.
- Riesgo de alucinación bajo en la tarea de alineación, pero la salida CTC puede producir secuencias incorrectas ante audio ruidoso o recitaciones muy alejadas de la distribución de entrenamiento.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper tiene licencia MIT, que debe respetarse en la redistribución.
- El límite de `T_mel <= 3000` frames restringe la duración máxima de audio procesable por invocación; no se especifica en segundos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/quran-recitation-align-onnx
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/quran-mutashabihat-lahn-bench
- Aplicación quran.uno: https://quran.uno
