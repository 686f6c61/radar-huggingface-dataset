# sriv95/mel-band-roformer-duality-short-chunk

## Resumen

Mel-Band RoFormer Duality short-chunk es un modelo de separación de fuentes musicales (extracción de voz) derivado por ajuste fino (finetune) del modelo Mel-Band-Roformer_Duality de Aname-Tommy. Lo publica el usuario sriv95 y esta pensado para separar la pista vocal de fragmentos cortos de audio en directo, es decir, en streaming o en tiempo real. La salida es una unica pista, la voz; el instrumental se obtiene restando la voz a la mezcla.

Arquitectonicamente emplea una variante de RoFormer con atencion en bandas Mel, heredada del trabajo BS-RoFormer/Mel-Band RoFormer, y mantiene la arquitectura del modelo base sin cambios. El repositorio incluye un checkpoint de PyTorch en float32 y un export ONNX (opset 18) solo del nucleo transformer con pesos fp16 y con soporte de memoria entre fragmentos (caches K/V por capa). Es relevante ahora porque resuelve un cuello de botella practico de la separacion vocal: mantener calidad con ventanas de audio muy cortas y solapamiento minimo, que es el regimen habitual en extensiones de navegador como All-Mixer.

El modelo se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 1,4 GB. No dispone de metadatos de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoFormer con atencion en bandas Mel (Mel-Band RoFormer), transformer con memoria entre fragmentos |
| Parametros totales | no disponible (el checkpoint float32 ocupa parte del repo de 1,4 GB) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | maximo 1100 frames por bloque (caches + frames nuevos); entrenado con recortes de 175 frames (1,74 s) |
| Tipos de cuantizacion | float32 en el checkpoint PyTorch; float16 en los pesos del ONNX |
| Idiomas soportados | no disponible (tarea de audio, sin dependencia de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state_dict (`.ckpt`, float32) y ONNX (opset 18, core transformer en fp16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mel-Band RoFormer de Duality v1 (`duality_v1.ckpt`) sin modificaciones. En la practica, el transformer opera sobre las magnitudes complejas del STFT seleccionadas en 3958 posiciones (frecuencia y canal) agrupadas en bandas Mel, y produce mascaras complejas que se reparten de vuelta al espectro. El procesado de audio externo al transformer (STFT con `n_fft` 2048, hop 441, ventana Hann periodica, padding reflectante, 44,1 kHz estereo) es responsabilidad del usuario; el ONNX solo contiene el nucleo transformer.

El ajuste fino se hizo con destilacion del modelo becruily/mel-band-roformer-deux (salida vocal de fragmentos largos). Como datos de entrenamiento se usaron las 100 canciones de entrenamiento de MUSDB18-HQ, con salida del profesor y la pista vocal real ponderada a 0,25. La perdida combina L1 sobre la forma de onda y L1 sobre los STFT complejos con varias ventanas. Se entrenaron 5.841 pasos de AdamW (lr 1e-5 con decaimiento coseno, batch 1, 4 pasos de acumulacion), con recortes de 175 frames (1,74 s), ganancia aleatoria de hasta 6 dB e intercambio de canales. Los pesos publicados corresponden al paso 1590; la memoria entre fragmentos se desactivo durante el entrenamiento.

## Capacidades

- Separacion de voz a partir de mezclas musicales estereo a 44,1 kHz.
- Extension ONNX con caches K/V (6 capas) para procesado incremental por fragmentos con memoria.
- Export del nucleo transformer con pesos fp16 listo para inferencia en entornos ligeros (navegador, WebAssembly, WebGPU).
- Compatible con el modelo base Duality y con el ecosistema All-Mixer.
- No dispone de capacidades de generacion de texto, lenguajes o vision; no hay tool calling ni modo thinking.

## Casos de uso

- Extensiones de navegador tipo karaoke o separacion en tiempo real: el modelo consume los tensores ONNX con caches K/V y produce mascaras de voz por fragmento, lo que permite operar con latencias de decenas o cientos de milisegundos. Es el escenario para el que se ajusto.
- Eliminacion de voz en reproductores web y apps de DJ: al exportarse a ONNX fp16 con un unico transformer y STFT externo, se puede ejecutar la separacion en cliente sin GPU dedicada.
- Procesamiento offline de cortes de pista: para clips de 1-3 s (entrenados con recortes de 1,74 s) el modelo mantiene calidad frente al base original.
- Integracion en pipelines de edicion de audio con requisitos de baja latencia: la memoria entre fragmentos evita discontinuidades en los bordes de los bloques.
- Preprocesado de voz para transcripcion o mezcla: extraer la voz y restarla puede servir para limpiar ruido musical antes de un ASR.
- Herramientas de grabacion en directo para cantantes: monitorizacion de voz o pista de acompanamiento en tiempo real.
- Investigacion y prototipado en separacion musical: el modelo puede usarse como referencia de ajuste fino por destilacion y就跑 cualquier tarea basada en STFT bandas Mel.

## Benchmarks y rendimiento

Vocal SDR en dB (mas alto mejor) sobre 49 de las 50 canciones de test de MUSDB18-HQ, con una ventana de 30 s por cancion. La metrica compara la version fine-tuned con el modelo original Duality en las mismas condiciones de fragmento y memoria.

| Ajuste | Chunk | Memoria | Original | Fine-tuned | Ganancia | IC 95% | Canciones mejor / peor |
|---|---|---|---|---|---|---|---|
| 3 s | 166 frames, 1,65 s | off | 12,308 | 12,900 | +0,592 | +0,290 a +0,894 | 45 / 4 |
| 3 s | 166 frames, 1,65 s | on | 12,801 | 13,170 | +0,369 | +0,026 a +0,712 | 34 / no disponible |

El paso 1590 se eligio por SDR en 4 clips de canciones de test de MUSDB18-HQ. Esas canciones estan incluidas en las 49 del conjunto de evaluacion, por lo que el conjunto de test no quedo completamente reservado.

## Requisitos de hardware

- Inferencia en CPU: viable con el ONNX fp16 porque la extension de navegador lo ejecuta en cliente sin GPU; el autor no publica cifras de latencia.
- Inferencia con checkpoint PyTorch float32: depende del tamano efectivo del modelo; el repo ocupa 1,4 GB y conviene una GPU con al menos 8-10 GB de VRAM.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecutarse en entornos tan ligeros como un navegador, por lo que cualquier GPU consumer con paso por WebGPU o CUDA seria suficiente.
- Opciones de despliegue: ONNX Runtime (escritorio o navegador via WebGPU/WASM), PyTorch para el checkpoint. El autor no documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican aqui.
- Latencia y throughput: no disponibles, aunque el ajuste a fragmentos de 1,65 s sugiere uso en tiempo real con retardos en el entorno del segundo.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sriv95/mel-band-roformer-duality-short-chunk | Voz de corta duracion (ONNX + ckpt) | no disponible | hasta 1100 frames, entrenado en 175 frames | Apache 2.0 | HF (0 descargas, 0 likes) |
| Aname-Tommy/Mel-Band-Roformer_Duality | Modelo base, separacion vocal general | no disponible | sin restriccion documentada | Apache 2.0 | HF |
| becruily/mel-band-roformer-deux | Profesor usado en destilacion, fragmentos largos | no disponible | no disponible | no disponible | HF |

La principal diferencia frente al modelo base es el ajuste fino especifico para fragmentos cortos, que aporta una mejora de SDR de +0,592 dB con memoria desactivada y +0,369 dB con memoria activada en las condiciones evaluadas.

## Limitaciones y advertencias

- Solo produce la pista vocal; la instrumental se obtiene por sustraccion, con los artefactos de cancelacion que ello conlleva.
- El modelo esta optimizado para fragmentos cortos: su uso sobre pistas completas sin trocear no esta documentado por el autor.
- Restriccion tecnica: la suma de frames cacheados y frames nuevos no puede superar 1100.
- Sesgo de evaluacion: el paso 1590 se selecciono sobre 4 canciones que tambien forman parte del conjunto de test de 49 canciones, por lo que las metricas pueden estar ligeramente optimistas.
- Requiere implementar STFT, seleccion de bandas Mel, reparto de mascaras e iSTFT; el export ONNX solo cubre el transformer.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar avisos de terceros del codigo vendido (lucidrains/BS-RoFormer, MIT, y musetric/lab).
- No hay informacion sobre sesgos por genero, estilo musical o calidad de grabacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sriv95/mel-band-roformer-duality-short-chunk
- Modelo base: https://huggingface.co/Aname-Tommy/Mel-Band-Roformer_Duality
- Configuracion del base (`config_v1.yaml`): https://huggingface.co/Aname-Tommy/Mel-Band-Roformer_Duality/blob/main/config_v1.yaml
- Profesor de destilacion: https://huggingface.co/becruily/mel-band-roformer-deux
- Repo All-Mixer (codigo de inferencia PyTorch y ONNX en JS/TS): https://github.com/sriv95/All-Mixer
- Codigo PyTorch del modelo: https://github.com/sriv95/All-Mixer/blob/main/spike/duality/mel_band_roformer.py
- Inferencia ONNX de referencia: https://github.com/sriv95/All-Mixer/blob/main/src/ml/roformer.ts
- Script de entrenamiento: https://github.com/sriv95/All-Mixer/blob/main/spike/duality_ft/train_duality.py
- Lista del conjunto de evaluacion: https://github.com/sriv95/All-Mixer/blob/main/spike/finetune/eval_set.json
- Extension Chrome: https://chromewebstore.google.com/detail/all-mixer-karaoke-and-liv/ofgehjbnbibfpedhledkheidigolohpc
- Repositorio de modelos de la extension: https://huggingface.co/sriv95/all-mixer-models
