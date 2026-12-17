# ridloabelian/quran-recitation-align-onnx

## Resumen

Quran Recitation Aligner v1 es un modelo compacto de alineamiento forzado (*forced alignment*) para recitacion del Coran en arabe, desarrollado por el usuario de Hugging Face `ridloabelian`. Se construye sobre el encoder de `openai/whisper-base` (6 capas, `d_model=512`) al que se anade una cabeza CTC lineal de 32 tokens (blank, espacio y 30 letras arabes canonicas), dando un total de 20,6 millones de parametros. Su proposito es localizar palabras omitidas y verificar versiculos *Mutasyabihat* en recitacion coranica, todo ello en el navegador del usuario sin enviar audio a servidores externos.

El modelo se distribuye en formato ONNX cuantizado a INT8 (24,87 MB) y en `safetensors` en FP16 (39,31 MB), lo que permite ejecucion en WebGPU/WASM del lado del cliente. Fue entrenado con 6.195 enunciados de 11 recitadores y evaluado sobre 1.687 enunciados de 3 recitadores no vistos, con un CER de 0,0398 y un WER de 0,1767 en la version INT8.

Es relevante ahora porque cubre una tarea muy especifica (alineamiento fonetico arabe coranico) con un modelo de apenas 20 MB cuantizado, disenable en navegador, y con metricas de deteccion de omisiones (AUROC 0,9997) que lo hacen util para aplicaciones de autoevaluacion de memorizacion (*Hifz*). El autor indica que esta version v1 ha sido superada por `quran-recitation-align-v2-onnx`, pero se mantiene por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-Base (6 capas eager, `d_model=512`, stride de frame 20,0 ms) + cabeza CTC lineal FP32 de 32 tokens |
| Parametros totales | 20.607.008 (20,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `T_mel <= 3000` frames de mel (entrada variable; no es contexto textual) |
| Tipos de cuantizacion | INT8 (`int8_qint8_per_channel_fp32_head`) y FP16 (`safetensors`) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`quran-recitation-align-v1-int8.onnx`, 24,87 MB) y `safetensors` (`model.safetensors`, 39,31 MB, FP16) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de `openai/whisper-base` (6 capas, `d_model=512`) y lo combina con una cabeza lineal CTC de 32 tokens: `<blank>`, espacio y 30 letras arabes canonicas. La entrada es un espectrograma mel de 80 canales a 16 kHz (`n_fft=400`, `hop=160`, `T_mel <= 3000`) junto con una mascara `mel_mask` de tipo `int64`. La salida son logits CTC de forma `[B, (T_mel + 1) // 2, 32]`. La cabeza CTC permanece en FP32 incluso en la version cuantizada a INT8.

El entrenamiento se realizo en dispositivo `mps` durante 12 epocas, con un mejor CER de validacion de 0,0494. El conjunto de entrenamiento consta de 6.195 enunciados de 11 recitadores; la validacion usa 1.122 enunciados de 2 recitadores no vistos y el test 1.687 enunciados de 3 recitadores no vistos (sin solapamiento de hablantes). No se menciona en la informacion disponible el uso de RLHF, DPO ni datos adicionales fuera del corpus coranico. La paridad de exportacion esta documentada: diferencia maxima de 8,76e-06 entre el frontend mel y `WhisperFeatureExtractor`, 6,01e-05 entre PyTorch FP32 y ONNX FP32, y 1,50e-05 de invariancia al padding en ONNX FP32.

## Capacidades

- Alineamiento forzado (*forced alignment*) de recitacion coranica en arabe a nivel de palabra y caracter.
- Deteccion y localizacion de palabras omitidas en la recitacion.
- Verificacion de versiculos *Mutasyabihat* (versiculos de texto similar que pueden confundirse).
- Reconocimiento de voz en arabe coranico mediante CTC (tarea `automatic-speech-recognition`).
- Ejecucion 100 % en cliente en navegador mediante ONNX Runtime Web con WebGPU y WASM.
- Entrada de audio de longitud variable (hasta `T_mel <= 3000` frames).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Autoevaluacion de memorizacion (*Hifz*) en el navegador: la aplicacion compara la recitacion del usuario con el texto esperado y localiza omisiones de palabras gracias a la deteccion con AUROC 0,9997, sin enviar audio a ningun servidor.
- Alertas de palabras saltadas en sesiones de *Muraja'ah*: el modelo devuelve alineamientos por palabra con un MAE de frontera de 106,7 ms, suficiente para marcar la palabra omitida en la interfaz.
- Desambiguacion de versiculos *Mutasyabihat*: con AUROC 0,9971 y precision top-1 por pares de 0,99, puede distinguir entre versiculos de texto casi identico durante la recitacion.
- Aplicacion web educativa conforme a privacidad (UU PDP): al ejecutarse integramente en cliente con ONNX Runtime Web, no requiere subir audio ni almacenar datos personales.
- Herramienta de investigacion en procesamiento de habla arabe: el modelo sirve como referencia de alineador CTC compacto (20,6 M parametros) para comparar enfoques de alineamiento fonetico.
- Integracion en pipelines de evaluacion de recitadores: la salida de logits CTC permite calcular CER/WER y metricas de alineamiento sobre grabaciones nuevas de forma reproducible.
- Verificacion de versiculos en tiempo real durante la recitacion: con una latencia p50 de 7,46 ms y RTF de 0,0022 en CPU, es viable la retroalimentacion casi instantanea por ayah.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de test speaker-disjoint de Juz 30 (3 recitadores no vistos, 1.687 enunciados):

| Metrica (test con recitadores no vistos) | PyTorch / ONNX FP32 | ONNX INT8 |
|---|---:|---:|
| Character Error Rate (CER) | 0,0400 | 0,0398 |
| Word Error Rate (WER) | 0,1777 | 0,1767 |
| MAE de frontera de palabra (Sudais QUL), ms | 106,8 | 106,7 |
| AUROC de deteccion de omision de palabra | 0,9997 | 0,9997 |
| Recall@1 de localizacion de omision | 0,9700 | 0,9600 |
| AUROC de verificacion *Mutasyabihat* | 0,9969 | 0,9971 |
| Precision top-1 por pares *Mutasyabihat* | 0,9900 | 0,9900 |

Desglose por recitador no visto (INT8 ONNX):

| Recitador no visto | Enunciados | CER | WER |
|---|---:|---:|---:|
| `Abdurrahmaan_As-Sudais_192kbps` | 564 | 0,0376 | 0,1703 |
| `Husary_128kbps` | 561 | 0,0608 | 0,2788 |
| `Yasser_Ad-Dussary_128kbps` | 562 | 0,0213 | 0,0818 |

Metricas de exportacion y latencia: diferencia maxima mel vs `WhisperFeatureExtractor` de 8,76e-06; diferencia maxima PyTorch FP32 vs ONNX FP32 de 6,01e-05; latencia CPU de ONNX Runtime para una muestra de 1 ayah: p50 = 7,46 ms, p95 = 9,44 ms, RTF = 0,0022.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el artefacto INT8 ocupa 24,87 MB y el FP16 39,31 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con ONNX Runtime (latencia p50 de 7,46 ms por ayah). En navegador puede acelerarse con WebGPU.
- Cabe en GPU consumer: si, en cualquier GPU moderna e incluso en GPUs integradas, dado el tamano del modelo.
- Opciones de despliegue: ONNX Runtime (Python y Web), WebGPU, WASM; el ejemplo de inicio rapido usa `onnxruntime` + `numpy` con `inference_example.py`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: p50 = 7,46 ms, p95 = 9,44 ms y RTF = 0,0022 en CPU para una muestra de 1 ayah.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ridloabelian/quran-recitation-align-onnx` (v1) | 20,6 M | Audio mel variable, `T_mel <= 3000` | CER 0,0398, WER 0,1767 (INT8, test no visto) | Apache 2.0 | Hugging Face (ONNX + safetensors) |
| `ridloabelian/quran-recitation-align-v2-onnx` | no disponible | no disponible | no disponible | no disponible | Hugging Face; version que el autor indica como sucesora de v1 |
| `openai/whisper-base` (modelo base) | ~74 M (modelo completo; encoder ~20 M) | Audio 30 s | no disponible para alineamiento coranico | MIT (segun el modelo base) | Hugging Face |

La comparativa con `openai/whisper-base` se ofrece como referencia del backbone; no se dispone de resultados de alineamiento coranico para ese modelo en la informacion proporcionada. No se han identificado otros alineadores coranicos comparables en la informacion disponible.

## Limitaciones y advertencias

- Version superada: el autor indica que v1 ha sido reemplazada por `quran-recitation-align-v2-onnx`; este repositorio se mantiene solo por reproducibilidad y referencia legacy.
- Alcance limitado: el modelo esta entrenado y evaluado para Juz 30 (suras 78-114); su comportamiento fuera de ese ambito no esta documentado.
- Unico idioma soportado: arabe coranico; no se garantiza su uso con arabe dialectal ni con otros idiomas.
- No sustituye la evaluacion humana: el propio autor advierte que el alineador verifica la secuencia lexica/fonetica y las fronteras de palabra, pero no es sustituto de *Talaqqi / Musyafahah* con un *Muqri'* cualificado ni de las resoluciones de *Makharij*, *Ghunnah* y *Qalqalah*.
- Riesgo de alucinacion: no aplica en el sentido generativo (es un modelo CTC de reconocimiento/alineamiento), pero si existe riesgo de errores de alineamiento o de deteccion en recitaciones con ruido o recitadores fuera de la distribucion de entrenamiento.
- Variabilidad entre recitadores: el WER en el recitador no visto `Husary_128kbps` (0,2788) es notablemente superior al de `Yasser_Ad-Dussary_128kbps` (0,0818), lo que indica sensibilidad al estilo y calidad de la grabacion.
- Metricas no verificadas: los resultados del `model-index` figuran con `verified: false`, es decir, son declarados por el autor y no han sido auditados de forma independiente.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de distribucion de la licencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/quran-recitation-align-onnx
- Version sucesora v2: https://huggingface.co/ridloabelian/quran-recitation-align-v2-onnx
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/quran-mutashabihat-lahn-bench
- Aplicacion mencionada por el autor: https://quran.uno
