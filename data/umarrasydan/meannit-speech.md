# umarrasydan/meannit-speech

## Resumen

Meannit Speech 1.7B es un modelo de reconocimiento automático del habla (ASR) publicado en formato GGUF por el desarrollador umarrasydan para Meannit, una aplicación de grabación y transcripción de reuniones para macOS. Se trata de un ajuste fino (SFT completo) del modelo Qwen3-ASR-1.7B de Alibaba Cloud, orientado específicamente a la transcripción offline en el dispositivo (on-device) de audio conversacional en inglés, malayo de Malasia, manglish (code-switching malayo-inglés), inglés de Singapur, indonesio, mandarín y cantonés.

El modelo resuelve un problema concreto: la transcripción precisa de conversaciones reales con cambio de código lingüístico (code-switching) y acentos regionales del sudeste asiático, donde los modelos ASR genéricos rinden notablemente peor. Con 2.038 millones de parámetros (aproximadamente 2,04 mil millones) y una ventana de contexto propia de la arquitectura Qwen3-ASR, se distribuye como un único fichero GGUF cuantizado a Q8_0 de 2,19 GB, pensado para ejecutarse en la GPU del Mac mediante el motor transcribe.cpp.

Su relevancia actual radica en que demuestra un flujo de trabajo de ajuste fino con preservación de capacidades (WiSE-FT) sobre un modelo base Apache-2.0, con datos de entrenamiento verificados y licencias compatibles con uso comercial, y con benchmarks públicos que cuantifican la mejora en las variedades lingüísticas objetivo frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR (derivada de Qwen3-ASR-1.7B); no se detalla la topologia interna en la informacion disponible |
| Parametros totales | 2.038.078.608 (~2,04 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado); el modelo base se convirtio a BF16 GGUF antes de cuantizar |
| Idiomas soportados | en, ms, id, zh (mandarin simplificado), yue (cantonés); incluye manglish (code-switching ms-en) e ingles de Singapur |
| Licencia | meannit-model-license-1.0 (uso personal y comercial libre con atribucion obligatoria) |
| Formato de pesos | GGUF (fichero `meannit-speech-v1-q8_0.gguf`, 2.185.030.688 bytes, 709 tensores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-1.7B, un modelo de reconocimiento del habla de la familia Qwen3. El ajuste fino se realizó en bfloat16 con SFT completo durante 1,0 época, con un tamano de lote efectivo de 64, tasa de aprendizaje coseno de 1,2e-5 y un 6 % de calentamiento (warmup). El conjunto de entrenamiento consta de 22.738 clips verificados (55,62 horas) que cubren malayo, manglish, inglés, indonesio, mandarín simplificado y silencio no vocal. En el 15 % de los ejemplos se emplearon prompts de vocabulario unidos por espacios para preservar la capacidad de sesgo ortográfico personalizado.

Tras el ajuste fino se aplicó WiSE-FT (Weight-Space Ensembling for Fine-Tuning), combinando los pesos ajustados con los del modelo base en float32 con la formula `0.20 * base + 0.80 * finetuned`, manteniendo `embed_tokens` y `lm_head` atados. Esta técnica preserva las capacidades del modelo original y mitiga el olvido catastrófico en las lenguas no objetivo. Finalmente, los pesos se convirtieron a BF16 GGUF y se cuantizaron a Q8_0 con el motor transcribe.cpp (commit 60bed89dab84f7c1fddc3a17ad7fa8a27ddfba19). Los datos de entrenamiento proceden de fuentes con licencias compatibles con distribución comercial (CC-BY-3.0, CC-BY-4.0, Open Data Licence de Singapur, CC0), y la verificación de alineación del profesor se hizo con whisper-large-v3-turbo.

## Capacidades

- Transcripción de voz a texto (speech-to-text) offline en el dispositivo.
- Reconocimiento multilingue en ingles, malayo de Malasia, indonesio, mandarin simplificado y cantonés.
- Manejo de code-switching malayo-ingles (manglish) e ingles de Singapur.
- Deteccion automatica de idioma (auto language detection), con la posibilidad de forzar el idioma mediante `--language ms`.
- Sesgo ortografico personalizado mediante prompts de vocabulario (space-joined vocabulary prompts).
- Robustez ante silencio y ruido no vocal: 0,00 % de alucinacion en el split `silence_noise` (50 clips).
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones en macOS: el modelo se ejecuta en la GPU del Mac a traves de transcribe.cpp para transcribir reuniones grabadas sin conexion, lo que encaja con la ventana de contexto y el rendimiento (~53x tiempo real en Apple Silicon) descritos por el autor.
- Subtitulado de contenido en malayo y manglish: adecuado para podcasts, entrevistas y videos con cambio de codigo malayo-ingles, donde el modelo base presenta un WER del 43,54 % y este modelo lo reduce al 38,55 %.
- Actas de sesiones parlamentarias y reuniones oficiales en Malasia: el split `malaysia_hansard` muestra un WER del 13,93 % frente al 15,36 % del base, util para transcripcion de actas bilingues malayo-ingles.
- Atencion al cliente en centros de contacto del sudeste asiatico: permite transcribir llamadas en malayo, indonesio e ingles de Singapur para su posterior analisis de calidad o resumen automatico.
- Investigacion linguistica y sociolinguistica: la deteccion de idioma mejorada (82,0 % en `gigaspeech_mys` frente al 75,2 % del base) facilita el etiquetado de corpus con code-switching.
- Transcripcion de contenido en cantonés y mandarin: util para medios y plataformas de la region, con un CER del 15,78 % en cantonés (`gigaspeech_yue`).
- Integracion en aplicaciones de productividad: el fichero GGUF unico de 2,19 GB y su licencia con atribucion permiten incorporarlo a apps de notas, dictado o grabacion de reuniones con distribucion comercial.

## Benchmarks y rendimiento

Evaluacion realizada con el motor Metal de transcribe.cpp (Q8_0, lote de 4, deteccion automatica de idioma, ~53x tiempo real en Apple Silicon) frente al Qwen3-ASR-1.7B-Q8_0.gguf original, sobre 12 splits (1.851 clips, 25.175 palabras de referencia):

| Split | Metrica | Base Qwen3-ASR 1.7B | Meannit Speech 1.7B | Delta | Lang ID base | Lang ID Meannit |
|---|---|---:|---:|---:|---:|---:|
| `gigaspeech_mys` (malayo coloquial / manglish, 250 clips) | WER | 43,54 % | **38,55 %** | -4,99 pp | 75,2 % | **82,0 %** |
| `malaysia_hansard` (malayo + ingles parlamentario, 250 clips) | WER | 15,36 % | **13,93 %** | -1,43 pp | 97,6 % | 97,6 % |
| `fleurs_ms` (malayo, 200 clips) | WER | 10,07 % | **9,46 %** | -0,61 pp | 90,5 % | **91,5 %** |
| 3 splits malayos combinados (11.615 palabras) | WER | 20,04 % | **18,07 %** | -1,97 pp | - | - |
| `gigaspeech_yue` (cantonés, 150 clips) | CER | 18,10 % | **15,78 %** | -2,32 pp | 98,7 % | 98,7 % |
| `gigaspeech_sgp_en` (ingles de Singapur, 150 clips) | WER | 15,55 % | **15,14 %** | -0,41 pp | 97,3 % | **98,0 %** |
| `ami_meetings_en` (reuniones AMI con auricular, 250 clips) | WER | 14,81 % | 14,96 % | +0,15 pp | 99,6 % | **100,0 %** |
| `standup_en` (fixture de standup en ingles) | WER | 1,18 % | 1,18 % | 0,00 pp | 100,0 % | 100,0 % |
| `librispeech_clean` (125 clips) | WER | 1,61 % | 1,73 % | +0,12 pp | 100,0 % | 100,0 % |
| `librispeech_other` (125 clips) | WER | 3,58 % | 3,62 % | +0,04 pp | 100,0 % | 100,0 % |
| `gigaspeech_chn_en` (ingles con acento chino, 150 clips) | WER | 12,33 % | 12,95 % | +0,62 pp | 99,3 % | 99,3 % |
| 6 splits en ingles combinados (13.560 palabras) | WER | 9,90 % | 10,00 % | +0,10 pp | - | - |
| `gigaspeech_idn` (indonesio, 150 clips) | WER | 13,99 % | 15,28 % | +1,29 pp | 95,3 % | 92,7 % |
| `silence_noise` (50 clips) | Alucinacion | 0,00 % | 0,00 % | 0,00 pp | - | - |

Con idioma forzado a malayo (`--language ms`): `gigaspeech_mys` 38,43 % WER / 19,54 % CER (frente a 41,99 % / 20,52 %), `malaysia_hansard` 13,99 % WER (frente a 15,36 %), `fleurs_ms` 9,12 % WER (frente a 9,88 %).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,19 GB para el unico fichero Q8_0 publicado, mas el espacio de trabajo del motor (no detallado).
- GPU recomendadas: el autor evalua con el motor Metal de transcribe.cpp en Apple Silicon (Mac), donde alcanza ~53x tiempo real.
- Cabe en GPU de consumo: si, con 2,19 GB de pesos es compatible con GPUs de consumo; en el ecosistema Apple se ejecuta en la GPU integrada del Mac.
- Opciones de despliegue: transcribe.cpp (motor oficial usado por el autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: ~53x tiempo real en Apple Silicon con Metal, Q8_0 y lote de 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meannit Speech 1.7B | ~2,04 mil millones | no disponible | en, ms, id, zh, yue | meannit-model-license-1.0 (atribucion) | GGUF en Hugging Face |
| Qwen3-ASR-1.7B (base) | ~1,7 mil millones (segun nombre) | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Whisper large-v3-turbo | no disponible | no disponible | no disponible en la informacion | MIT | Hugging Face (usado solo para verificacion) |

No se dispone de datos de rendimiento comparables de otros modelos ASR en la informacion proporcionada, salvo la comparacion directa con el modelo base recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El modelo esta especializado en variedades del sudeste asiatico; en indonesio empeora ligeramente frente al base (+1,29 pp de WER) y en ingles con acento chino (+0,62 pp).
- En ingles general el rendimiento es practicamente identico al base (10,00 % frente a 9,90 % en los 6 splits combinados), por lo que la mejora se concentra en malayo, manglish, cantonés e ingles de Singapur.
- El WER en malayo coloquial y manglish sigue siendo alto (38,55 %), por lo que no es adecuado para transcripcion literal de alta precision en ese registro sin revision humana.
- Riesgo de alucinacion: el split de silencio y ruido muestra 0,00 %, pero no se documentan pruebas de alucinacion en otros escenarios.
- La licencia meannit-model-license-1.0 exige atribucion clara a Meannit con enlaces a meannit.com y al repositorio al usar el modelo en una app, producto o servicio, o al distribuir modelos derivados.
- Solo se publica un fichero Q8_0; no hay variantes de menor cuantizacion para entornos con menos memoria.
- No se documentan sesgos especificos ni limitaciones de contexto en la informacion disponible.
- La fecha de creacion del repositorio (2026-12-01) y el reducido numero de descargas (739) y likes (0) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/umarrasydan/meannit-speech
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Motor transcribe.cpp: https://github.com/umarrasydan/transcribe.cpp
- Sitio de Meannit: https://meannit.com
- Dataset yodas2_sidon: https://huggingface.co/datasets/sarulab-speech/yodas2_sidon
- Dataset IMDA-STT: https://huggingface.co/datasets/mesolitica/IMDA-STT
- Dataset cld-multi-dataset: https://huggingface.co/datasets/williamhtan/cld-multi-dataset
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset tufs_malay: https://huggingface.co/datasets/Raz/tufs_malay
- Dataset sarawak-malay-asr: https://huggingface.co/datasets/SaLTUNIMAS/sarawak-malay-asr
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Whisper large-v3-turbo (verificacion): https://huggingface.co/openai/whisper-large-v3-turbo
