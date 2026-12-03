# puar-playground/visqol

## Resumen

ViSQOL v3 (audio mode) es una reimplementación en NumPy/SciPy pura del métrico objetivo de calidad de audio ViSQOL v3 de Google, publicada por el usuario puar-playground. No es un modelo generativo ni una red neuronal entrenada de nuevo: es un port fiel de la implementación C++ de referencia que compara una señal de audio degradada con su referencia y predice una puntuación MOS-LQO (Mean Opinion Score - Listening Quality Objective) en el rango de 1 (malo) a 5 (excelente). Su relevancia radica en que elimina la dependencia de Bazel, protobuf, C++ y torch, reduciendo el stack a `numpy` y `scipy`.

El paquete reproduce paso a paso el pipeline original: alineamiento global, espectrograma gammatone de 32 bandas, parches de 30 frames con emparejamiento tipo DTW, realineamiento fino por parche, NSIM (Normalized Spectrogram Intersection Measure) y el modelo libSVM nu-SVR por defecto (`libsvm_nu_svr_model.txt`, sin cambios respecto al repositorio original). Está verificado contra la build oficial de C++ con una paridad numérica prácticamente exacta.

Cubre únicamente el modo audio (48 kHz, música). El modo voz (speech) no está implementado. Está pensado para pipelines de evaluación de calidad de audio donde se quiera evitar compilar C++ o instalar frameworks de deep learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Métrico objetivo de calidad de audio (pipeline DSP: gammatone filterbank + NSIM + libSVM nu-SVR); no es un transformer |
| Parametros totales | no disponible (no es un modelo neuronal; el clasificador es un libSVM nu-SVR preentrenado) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica; requiere señales de al menos ~1 s, diseñado para clips de ~5 a 10 s |
| Tipos de cuantizacion | no aplica (operaciones en float32/float64) |
| Idiomas soportados | no disponible (métrica independiente del idioma; modo audio para música) |
| Licencia | Apache 2.0 |
| Formato de pesos | modelo libSVM (`libsvm_nu_svr_model.txt`); código Python puro |

## Arquitectura y entrenamiento

El pipeline sigue la implementación C++ de ViSQOL v3 en modo audio. Primero realiza un alineamiento global entre referencia y degradado, después calcula un espectrograma gammatone de 32 bandas, segmenta en parches de 30 frames con emparejamiento tipo DTW (ventana de búsqueda de 60 por defecto), aplica realineamiento fino por parche, calcula NSIM por banda y finalmente mapea las características a MOS mediante el modelo libSVM nu-SVR incluido, idéntico al del repositorio original de Google.

No hay entrenamiento nuevo: el modelo SVR es el preentrenado de ViSQOL v3. La innovación técnica es la reimplementación en NumPy/SciPy con fidelidad numérica, incluyendo la reproducción de particularidades del original (la envolvente "Hilbert" no es analítica, el padding de `Slice` se añade al principio del parche, los parches sin coincidencia reciben NSIM 0 pero conservan su desviación típica). El remuestreo usa por defecto un FIR sinc con ventana Hann (width 6, rolloff 0.99), coincidente con `torchaudio.functional.resample` hasta ~1e-13.

## Capacidades

- Predicción de MOS-LQO en el rango [1, 5] comparando señal degradada contra referencia.
- Modo audio a 48 kHz para música; remuestreo automático desde otras frecuencias (p. ej. 44,1 kHz) mediante `scipy.signal.resample_poly`.
- Entrada mono `[n]` o multicanal `[channels, n]` / `[n, channels]`, promediada a mono como el cargador C++.
- Acepta tensores de PyTorch (CPU/GPU, con o sin grad) por duck typing, sin importar torch.
- Devuelve detalles opcionales: `vnsim` (NSIM global) y `fvnsim` (32 NSIM por banda).
- Opciones configurables: `search_window`, `disable_global_alignment`, `disable_realignment`, `model_path`, `resampler` (`sinc_hann`, `kaiser` o callable).
- Paralelización del filterbank gammatone con hasta 8 hilos (`VISQOL_THREADS=1` para desactivar).
- No soporta tool calling, agentes ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de códecs de compresión: comparar la salida de un codificador MP3/AAC/Opus contra el original y obtener un MOS objetivo para decidir bitrates en un pipeline de transcodificación.
- Control de calidad en streaming musical: medir degradación percibida en segmentos de 5 a 10 s tras pérdida de paquetes o limitación de ancho de banda, sin depender de escuchas humanas.
- Regresión en pipelines de procesado de audio: integrar `visqol(ref, deg, sr)` como test automático en CI para detectar degradaciones introducidas por cambios en filtros, normalización o remuestreo.
- Evaluación de modelos de restauración o mejora de audio: puntuar la salida de un denoiser o upsampler frente a la referencia limpia y comparar variantes de forma objetiva.
- Investigación en psicoacústica y métricas de calidad: usar los 32 NSIM por banda (`fvnsim`) para analizar en qué bandas frecuenciales se concentra la degradación.
- Benchmarking de herramientas de audio en entornos sin C++: desplegar la métrica en contenedores Python ligeros (solo numpy y scipy) donde compilar ViSQOL con Bazel no es viable.
- Validación de datasets de música: filtrar clips degradados o corruptos en un corpus (p. ej. FMA) antes de usarlos en entrenamiento.

## Benchmarks y rendimiento

Paridad medida contra la build oficial de C++ (bindings pyvisqol, modo audio, modelo SVR por defecto, `search_window_radius=60`) sobre 166 pares de entradas a 48 kHz (crops de 10 s y 5 s de canciones comerciales y clips FMA con ruido blanco, paso bajo, MP3, cambios de ganancia, desplazamientos temporales, dropouts, etc.):

| Metrica | Valor |
|---|---|
| Rango de MOS cubierto | 1,000 a 4,732 |
| Pearson r | 1,000000 |
| Spearman rho | 1,000000 (0,9972 antes de redondear) |
| Diferencia media absoluta de MOS | 3e-14 |
| Diferencia maxima absoluta de MOS | 3e-13 |
| Diferencia maxima absoluta de FVNSIM por banda | 5e-12 |
| Lag de alineamiento y numero de parches | idénticos en los 166 pares |

Con entradas a 44,1 kHz, `visqol(x, y, 44100)` coincide con la API C++ alimentada con `torchaudio.functional.resample(x, 44100, 48000)` dentro de 7e-6 MOS en 12 pares de ruido, paso bajo y MP3.

Rendimiento: para un clip de 10 s en portátil Apple Silicon (16 núcleos), este port tarda ~1,5 s con 8 hilos de filterbank y ~3 a 5 s con un hilo; la build C++ del wheel pyvisqol tarda ~7 s. La mayor parte del tiempo se consume en el filterbank gammatone (`scipy.signal.sosfilt`).

## Requisitos de hardware

- No requiere GPU: la inferencia es CPU pura con NumPy/SciPy.
- Dependencias mínimas: `numpy` y `scipy`; opcionalmente `huggingface_hub` para descarga sin instalación.
- Memoria: no disponible de forma explícita; un clip de 10 s a 48 kHz en float64 ocupa unos pocos MB, por lo que el consumo es bajo y proporcional a la duración del audio.
- CPU recomendada: cualquier CPU multinúcleo moderna; el filterbank se paraleliza hasta 8 hilos por defecto.
- Latencia estimada: ~1,5 s por clip de 10 s con 8 hilos en Apple Silicon; ~3 a 5 s con un hilo.
- Despliegue: instalación vía `pip install "git+https://huggingface.co/puar-playground/visqol"`, o carga con `snapshot_download` de `huggingface_hub`. No aplican vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Dependencias | Rendimiento |
|---|---|---|---|---|---|
| ViSQOL v3 (C++ original, Google) | Métrico objetivo | Audio 48 kHz (modo audio y voz) | Apache 2.0 | Bazel, C++, protobuf | ~7 s por clip de 10 s (pyvisqol) |
| Este port (puar-playground/visqol) | Métrico objetivo | Audio 48 kHz (solo modo audio) | Apache 2.0 | numpy, scipy | ~1,5 s por clip de 10 s (8 hilos) |
| PESQ / POLQA | Métrico objetivo | Voz | Propietaria (POLQA) / referencia ITU | Implementación de referencia | no disponible |
| TorchAudio SQUIM | Métrico neuronal | Audio | BSD-2 | torch, torchaudio | no disponible |

La ventaja del port es la ligereza de dependencias y la paridad numérica con el original; su limitación es que no implementa el modo voz ni las extensiones del ViSQOL más reciente.

## Limitaciones y advertencias

- Solo cubre el modo audio (48 kHz, música); el modo voz no está implementado.
- Requiere señales de al menos ~1 s; está diseñado para clips de ~5 a 10 s, no para audios muy cortos o muy largos.
- El remuestreador afecta al resultado con entradas a 44,1 kHz: en las bandas gammatone altas (~16 a 24 kHz) la banda de transición puede cambiar el MOS hasta ~0,1 a 0,3. Usar el mismo remuestreador en todas las puntuaciones comparadas o pasar audio a 48 kHz.
- La señal degradada se reescala al nivel de la referencia, por lo que cambios de ganancia absoluta tienen poco efecto.
- Reproduce particularidades del original (envolvente Hilbert no analítica, padding al principio del parche, NSIM 0 con desviación típica conservada) para mantener la paridad; no son errores corregidos.
- Es una métrica objetiva, no una evaluación perceptual humana: puede divergir de juicios subjetivos en contenido no musical o degradaciones atípicas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo SVR subyacente procede del repositorio original de Google, por lo que conviene revisar sus términos.
- No soporta tool calling, agentes ni generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/puar-playground/visqol
- Repositorio original ViSQOL v3 (Google): https://github.com/google/visqol
- Paper ViSQOL (referencia del método): no disponible en la información proporcionada
