# stellars/voicefixer-onnx

## Resumen

VoiceFixer ONNX es una conversión libre de PyTorch del modelo VoiceFixer 0.1.3 (modo 0) realizada por el usuario stellars. VoiceFixer es un sistema de mejora de voz (speech enhancement) desarrollado por Haohe Liu (ByteDance) que toma una señal de voz degradada y devuelve audio limpio a 44100 Hz. El modelo original se publicó en 2021 y esta conversión permite ejecutarlo sin depender de PyTorch, usando únicamente numpy y onnxruntime.

El paquete incluye dos grafos ONNX: `analysis.onnx` (~282 MB), que predice el log-mel denoised, y `vocoder.onnx` (~133 MB), que reconstruye la forma de onda. Un front-end en numpy reproduce el STFT y la proyección mel de torchlibrosa con una correlación de Pearson ≥ 0.99999 respecto al original. La conversión se exportó a opset 17 sin reentrenamiento ni fine-tuning.

Es relevante para entornos de producción donde no se quiere arrastrar la dependencia de PyTorch (contenedores ligeros, despliegue serverless, pipelines de audio en CPU). El caso de uso declarado por el autor de la conversión es la limpieza de clips de referencia de voz antes de procesos de clonación de voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal para speech enhancement (generador con UNetResComplex + vocoder neuronal), exportada a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa audio por segmentos de 30 s) |
| Tipos de cuantización | no disponible (pesos ONNX en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (el modelo opera sobre señal acústica, no sobre texto) |
| Licencia | pesos CC BY 4.0; código MIT |
| Formato de pesos | ONNX (opset 17) + `mel_fb.npy` (filtro mel) + script Python `voicefixer_onnx.py` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de VoiceFixer 0.1.3 en modo 0: un generador basado en `UNetResComplex_100Mb` que opera sobre representaciones log-mel y un vocoder neuronal que convierte el mel denoised en forma de onda. El pipeline completo incluye un front-end de análisis: lectura de WAV (PCM 16 bits o float 32/64), downmix a mono, remuestreo a 44100 Hz mediante filtro polifásico racional con ventana Kaiser (diseño equivalente a `scipy.signal.resample_poly`), STFT de magnitud con ventana 2048, hop 441, padding reflectivo y ventana Hann periódica, y proyección mel de 1025 a 128 bandas (escala HTK).

La conversión a ONNX se realizó con `torch.onnx.export(dynamo=False)` a opset 17, con eje de frames dinámico. Los checkpoints de origen (`vf.ckpt` y `model.ckpt-1490000_trimed.pt`) coinciden en tamaño y md5 con el registro Zenodo 5600188. No hubo reentrenamiento ni fine-tuning: la conversión solo reexpresa los grafos. El front-end numpy reproduce el STFT y la proyección mel de torchlibrosa con Pearson ≥ 0.99999, y sobre la misma entrada los grafos ONNX reproducen el pipeline de PyTorch con Pearson ≥ 0.999999.

## Capacidades

- Mejora de voz (speech enhancement): elimina ruido y artefactos de grabaciones degradadas, devolviendo audio limpio a 44100 Hz float32.
- Acepta WAV mono o multicanal (hace downmix) en cualquier frecuencia de muestreo de entrada; remuestrea internamente a 44100 Hz.
- Procesa audio por segmentos de 30 s con concatenación y recorte centrado, lo que permite tratar clips largos.
- Ejecución sin PyTorch: solo requiere numpy, onnxruntime y la biblioteca estándar de Python.
- No soporta tool calling, agentes, razonamiento multi-step ni generación de texto: es un modelo puramente de audio.
- No tiene capacidades multilingües en sentido textual; opera sobre señal acústica independientemente del idioma hablado.

## Casos de uso

- Limpieza de clips de referencia para clonación de voz: el modelo elimina ruido de fondo y artefactos de la muestra de referencia antes de pasarla a un sistema de voice cloning, mejorando la calidad del clon resultante. Es el caso declarado por el autor de la conversión.
- Preprocesado en pipelines de ASR: limpiar audio ruidoso antes de alimentar un sistema de reconocimiento automático de voz reduce la tasa de error en entornos con ruido ambiental.
- Restauración de grabaciones históricas o de baja calidad: entrevistas, podcasts antiguos o grabaciones telefónicas pueden mejorarse antes de su publicación o archivo.
- Despliegue en contenedores ligeros o serverless: al no depender de PyTorch, el paquete cabe en imágenes Docker mínimas y arranca en menos de un segundo (carga del modelo en 0.773 s).
- Procesado por lotes en CPU: con un RTF de 0.32–0.37 en un Threadripper PRO 7975WX, es viable procesar horas de audio en máquinas sin GPU.
- Preprocesado para generación de voz (TTS) o doblaje: limpiar el audio de entrada antes de un sistema de conversión de voz o síntesis mejora la naturalidad del resultado.
- Limpieza de audio para datasets de entrenamiento: normalizar la calidad de un corpus de voz antes de usarlo para entrenar otros modelos.

## Benchmarks y rendimiento

Rendimiento medido por el autor de la conversión en CPU (AMD Ryzen Threadripper PRO 7975WX, 32 núcleos, 4 hilos intra-op, 1 inter-op). RTF = segundos de pared por segundo de audio de salida.

| Clip | Entrada (s) | Salida (s) | Pared (s) | RTF | RSS pico (MiB) |
|---|---:|---:|---:|---:|---:|
| clip 1 | 8.02 | 8.02 | 2.81 | 0.350 | 1582 |
| clip 2 | 8.12 | 8.12 | 3.02 | 0.371 | 1623 |
| clip 3 | 18.55 | 18.55 | 5.97 | 0.322 | 3059 |
| clip 4 | 17.91 | 17.91 | 5.98 | 0.334 | 3062 |

Carga del modelo: 0.773 s. RSS pico del proceso completo: 3061.6 MiB.

Fidelidad respecto a la salida de PyTorch (sobre audio remuestreado con soxr de librosa frente al remuestreo polifásico del runtime):

| Clip | Pearson | Máx. abs | Pearson magnitud STFT |
|---|---:|---:|---:|
| clip 1 | 0.908767 | 0.111130 | 0.983071 |
| clip 2 | 0.962205 | 0.493535 | 0.993033 |
| clip 3 | 0.591992 | 0.627225 | 0.975624 |
| clip 4 | 0.310732 | 1.482106 | 0.965168 |

La caída de Pearson en forma de onda se debe a la diferencia de fase introducida por el remuestreo distinto; la magnitud STFT (contenido espectral) se mantiene por encima de 0.965 en todos los clips. Sobre la misma entrada, los grafos ONNX reproducen PyTorch con Pearson ≥ 0.999999.

No se han publicado resultados de benchmarks estándar de speech enhancement (PESQ, STOI, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, los dos grafos suman ~415 MB de pesos, por lo que caben en cualquier GPU con al menos 2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna (RTX 3060 o superior, A100, H100) para acelerar la inferencia; el modelo es pequeño y no requiere GPU de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM.
- RAM en CPU: ~1.6 GB de RSS pico para clips de ~8 s; ~3.1 GB para clips de ~18 s.
- Opciones de despliegue: onnxruntime (CPU o GPU), con el script `voicefixer_onnx.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de audio).
- Latencia y throughput: RTF de 0.32–0.37 en CPU de 32 núcleos con 4 hilos intra-op; la carga del modelo es de 0.773 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / segmento | Licencia | Formato |
|---|---|---|---|---|---|
| VoiceFixer ONNX (esta ficha) | Speech enhancement | no disponible | segmentos de 30 s | CC BY 4.0 (pesos) + MIT (código) | ONNX |
| VoiceFixer 0.1.3 (original) | Speech enhancement | no disponible | segmentos de 30 s | MIT (código) / CC BY 4.0 (pesos) | PyTorch |
| no disponible | — | — | — | — | — |

No se dispone de datos de benchmarks comparativos con otros modelos de speech enhancement (Demucs, DeepFilterNet, RNNoise) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado para voz humana; no se ha validado para música, efectos de sonido u otras señales de audio.
- Riesgo de artefactos y alucinaciones acústicas: como todo modelo generativo de audio, puede introducir contenido espectral no presente en la señal original, especialmente en grabaciones muy degradadas.
- La fidelidad de forma de onda respecto a PyTorch cae en clips largos (Pearson 0.31 en un clip de 17.9 s) por diferencias de fase del remuestreo; si se necesita reproducibilidad exacta con el pipeline original, hay que usar el mismo método de remuestreo (soxr de librosa).
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos de voz, puede comportarse de forma desigual según el idioma, acento, género o calidad de la grabación de origen.
- La licencia de los pesos es CC BY 4.0, que exige atribución a Haohe Liu (ByteDance) y al registro Zenodo 5600188; el código es MIT. Es preciso cumplir ambas condiciones en uso comercial.
- No hay datos publicados de PESQ/STOI ni de rendimiento en GPUs; las cifras de RTF son de una sola máquina y no deben extrapolarse sin medir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/stellars/voicefixer-onnx
- Repositorio original de VoiceFixer: https://github.com/haoheliu/voicefixer
- Modelo base en Hugging Face: https://huggingface.co/haoheliu/voicefixer
- Checkpoints en Zenodo: https://zenodo.org/records/5600188
- DOI de los checkpoints: https://doi.org/10.5281/zenodo.5600188
- Paper (arXiv): https://arxiv.org/abs/2109.13731
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
- Licencia MIT del repositorio original: https://github.com/haoheliu/voicefixer/blob/main/LICENSE
