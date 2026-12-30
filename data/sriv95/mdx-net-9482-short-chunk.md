# sriv95/mdx-net-9482-short-chunk

## Resumen

MDX-Net 9482 short-chunk es un modelo de separacion de fuentes musicales derivado de UVR MDX-Net 9482, un separador de voz desarrollado dentro del ecosistema de Ultimate Vocal Remover (UVR). El autor del repositorio, sriv95, ha reentrenado los pesos originales para mejorar la separacion de voz en fragmentos cortos de audio, orientado a reproduccion en directo y a procesamiento en streaming dentro del navegador. El modelo devuelve el espectro de la voz; el instrumental se obtiene restando la voz de la mezcla original.

El modelo se distribuye en formato ONNX (fp16 y fp32) y como state dict de PyTorch, con un tamano de repositorio de 0,1 GB. Se usa como modelo por defecto de la extension de Chrome All-Mixer, que ejecuta la separacion en WebGPU, y se combina con un modelo Spleeter para construir el instrumental de karaoke. Su relevancia radica en que permite separacion de voz de baja latencia en hardware de consumo y en entorno web, algo poco habitual en modelos de separacion de fuentes.

No se dispone de informacion sobre arquitectura interna detallada, numero de parametros ni licencia de uso de los pesos originales, que UVR no declara. El repositorio no concede derechos sobre los pesos originales ni sobre los reentrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MDX-Net (red convolucional sobre espectrograma STFT); configuracion interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa segmentos de 1,56 s (T=64) a 6,01 s (T=256) |
| Tipos de cuantizacion | fp16 (entrada y salida en fp32) y fp32 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | other; license_name: uvr-mdx-net-9482-no-stated-license (UVR no declara licencia para los pesos originales) |
| Formato de pesos | ONNX (fp16 y fp32) y PyTorch state dict (.pt) |
| Entrada | tensor float32 `[batch, 4, 2048, T]`, canales L real, L imaginario, R real, R imaginario |
| Salida | espectro de voz float32 con la misma forma; factor de compensacion 1.0 |
| STFT | n_fft 4096, hop 1024, ventana Hann periodica, sin centre padding, 44,1 kHz estereo |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de UVR MDX-Net 9482 y mantiene la estructura de un modelo MDX-Net que opera sobre el espectrograma STFT estereo complejo. La entrada tiene 2048 filas (bins 0 a 2047; el bin 2048 debe ponerse a cero antes de la STFT inversa) y un eje temporal T que debe ser multiplo de 32. La salida es directamente el espectro de voz, no una mascara, lo que simplifica la reconstruccion. El modelo no mantiene estado entre segmentos: el procesamiento de una pista completa se realiza solapando segmentos al 50 % y aplicando un cross-fade con ventana Hann periodica.

El reentrenamiento usa como objetivo la voz extraida por un modelo profesor de mayor tamano, Mel-Band RoFormer deux de becruily, y en canciones de MUSDB18-HQ compara tambien con la pista vocal real con peso 0,25. La funcion de perdida es L1 sobre la forma de onda mas L1 sobre la STFT compleja en ventanas de 4096, 2048, 1024, 512 y 256. El batch size fue 2 y T vario entre 64 y 256. Solo se entrenaron pesos y sesgos de las capas convolucionales; la normalizacion por lotes y las capas totalmente conectadas quedaron congeladas. Los pesos liberados provienen de dos ejecuciones: r2, que partio del 9482 original (40.000 pasos efectivos), y r4, que partio del checkpoint de r2 en el paso 40.000 y se libero en el paso 80.000 de 117.580. r4 uso 90 canciones de MUSDB18-HQ y 210 de Song Describer, con tasa de aprendizaje pico de 5e-6, warmup de 500 pasos y decaimiento coseno durante 5 horas.

## Capacidades

- Separacion de voz e instrumental en audio musical estereo a 44,1 kHz.
- Procesamiento de fragmentos cortos (de 1,56 s a 6,01 s segun T), adecuado para reproduccion en directo y streaming.
- Inferencia sin estado entre segmentos, lo que facilita pipelines de solapamiento y cross-fade.
- Ejecucion en navegador mediante ONNX Runtime Web con WebGPU; tambien disponible en Python.
- Doble precision: fp16 para GPU compatibles y fp32 como alternativa en hardware sin soporte fp16.
- No soporta tool calling, generacion de texto, vision ni capacidades de agente.
- No tiene entrada de memoria (no aplica el modo memory de otros modelos UVR).

## Casos de uso

- Karaoke en tiempo real en el navegador: la extension All-Mixer usa este modelo como opcion por defecto para separar voz e instrumental durante la reproduccion, con segmentos de 64 a 256 frames STFT y cross-fade Hann al 50 %.
- Eliminacion de voz en directo para DJ y streaming: al procesar segmentos de 1,56 s con solapamiento, la latencia es compatible con reproduccion en vivo en WebGPU.
- Creacion de pistas de acompanamiento: el instrumental se obtiene restando el espectro de voz estimado de la mezcla original, util para ensayos y covers.
- Pipelines de procesamiento por lotes en Python: la funcion `separate()` de `spike/finetune/mdx_torch.py` permite procesar pistas completas fuera del navegador usando los mismos pesos.
- Extraccion de voz para transcripcion y analisis: al aislar la voz, se facilita el trabajo posterior de reconocimiento de voz y de alineacion de letras.
- Extensiones de navegador y aplicaciones web de audio: el paquete de 0,1 GB y los modelos ONNX permiten incluir el modelo fp16 dentro del propio paquete de la extension y descargar solo el fp32 cuando el hardware no soporta fp16.
- Investigacion sobre separacion de fuentes: el reentrenamiento con destilacion desde Mel-Band RoFormer deux y datos de Song Describer documenta una receta reproducible para adaptar un modelo existente a fragmentos cortos.

## Benchmarks y rendimiento

Los resultados publicados en la model card miden SDR vocal sobre 49 canciones de test de MUSDB18-HQ, con una ventana de 30 s por cancion. Las ganancias son diferencias pareadas en dB con intervalo de confianza al 95 %. Las filas de este modelo se ejecutaron con el archivo fp16 mediante el codigo de streaming de la extension en WebGPU en Chrome; los registros de r2 y del 9482 original no indican la precision usada.

| Comparativa | Longitud de segmento | SDR antes a despues | Ganancia (IC 95 %) | Canciones mejores / peores |
|---|---|---|---|---|
| Este modelo frente al 9482 original | 6,01 s | 8,05 a 10,12 | +2,07 [+1,63, +2,50] | 48 / 1 |
| r2 frente al 9482 original | 2,30 s | 7,43 a 9,82 | +2,39 [+1,79, +2,99] | 47 / 2 |
| r2 frente al 9482 original | 6,01 s | 8,05 a 9,95 | +1,90 [+1,45, +2,36] | 47 / 2 |
| Este modelo frente a r2 | no disponible en el extracto | no disponible | no disponible | no disponible |

El modelo no tiene entrada de memoria, por lo que las comparativas con memoria activada o desactivada no aplican.

## Requisitos de hardware

- No se indica el numero de parametros ni la VRAM exacta; el repositorio completo ocupa 0,1 GB, de modo que el modelo fp16 cabe holgadamente en cualquier GPU de consumo actual.
- GPU compatibles con fp16: se usa `mdx_net_9482_short_chunk_fp16.onnx`; en GPU sin soporte fp16, la extension descarga `mdx_net_9482_short_chunk_fp32.onnx`.
- Ejecucion en navegador mediante WebGPU en Chrome; no requiere instalacion de CUDA ni de entorno Python.
- Despliegue en servidor o escritorio: ONNX Runtime (WebGPU o CUDA/CPU) o PyTorch tras reconstruir el modelo con `mdx_torch.load` a partir del grafo ONNX `v1/compat-mdx.onnx`.
- El modelo original procede del repositorio de UVR, por lo que es compatible con las utilidades de esa aplicacion.
- Latencia y throughput no publicados; con segmentos de 1,56 s y solapamiento del 50 %, la latencia de streaming queda acotada por el tamano del segmento y la velocidad de inferencia en WebGPU.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MDX-Net 9482 short-chunk (este) | Separacion de voz | no disponible | Segmentos STFT de 1,56 a 6,01 s | other, sin licencia declarada por UVR | ONNX fp16/fp32 y PyTorch .pt en Hugging Face |
| UVR MDX-Net 9482 original | Separacion de voz | no disponible | Ventanas de mayor longitud; 2,30 s en las pruebas de r2 | sin licencia declarada por UVR | Release `all_public_uvr_models` de TRvlvr/model_repo |
| Mel-Band RoFormer deux (becruily) | Separacion de voz | no disponible | Pista completa | no disponible | Hugging Face |
| Spleeter | Separacion de fuentes | no disponible | Pista completa estereo | no disponible en esta ficha | Usado por All-Mixer junto a este modelo |

La comparativa cuantitativa disponible se limita a las ganancias de SDR de la seccion de benchmarks: este modelo supera al 9482 original en +2,07 dB con segmentos de 6,01 s y r2 lo supera en +2,39 dB con segmentos de 2,30 s. No se publican metricas frente a Mel-Band RoFormer deux porque este actua como profesor en el entrenamiento.

## Limitaciones y advertencias

- Licencia: UVR no declara licencia para los pesos originales y este repositorio no concede derechos sobre ellos ni sobre los reentrenados. El uso comercial de los pesos queda sin autorizacion expresa; los derechos quedan en manos de los titulares originales.
- No es una publicacion oficial de UVR y UVR no ha avalado este reentrenamiento.
- El modelo solo estima la voz; el instrumental se obtiene por resta, por lo que los artefactos de la voz se trasladan al instrumental.
- No mantiene estado entre segmentos: el procesamiento de pistas completas depende del solapamiento al 50 % y del cross-fade Hann; sin ese pipeline, habra cortes audibles.
- El eje temporal T debe ser multiplo de 32 y el bin 2048 del espectrograma debe ponerse a cero antes de la STFT inversa; ignorar estas condiciones produce reconstrucciones incorrectas.
- El archivo `.pt` requiere el grafo ONNX original convertido con `onnx2torch` para cargarse; no es un modelo autocontenido en PyTorch.
- El entrenamiento se hizo con 100 canciones de MUSDB18-HQ (90 en r4) y 210 de Song Describer; la cobertura de generos y condiciones de grabacion es limitada.
- El checkpoint liberado de r4 es el paso 80.000 de una ejecucion detenida en 117.580, elegido sobre 10 canciones de MUSDB18-HQ reservadas; el riesgo de sobreajuste a ese conjunto no esta cuantificado.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de fuga de instrumental en la voz estimada y de perdida de voz en pasajes instrumentales.
- No se publican datos de sesgo, idioma ni comportamiento en audio mono o con frecuencias de muestreo distintas de 44,1 kHz.

## Enlaces

- Hugging Face: https://huggingface.co/sriv95/mdx-net-9482-short-chunk
- Repositorio de modelos originales de All-Mixer: https://huggingface.co/sriv95/all-mixer-models
- Extension All-Mixer (repositorio): https://github.com/sriv95/All-Mixer
- Extension All-Mixer (Chrome Web Store): https://chromewebstore.google.com/detail/all-mixer-karaoke-and-liv/ofgehjbnbibfpedhledkheidigolohpc
- Codigo de streaming en TypeScript: https://github.com/sriv95/All-Mixer/blob/main/src/ml/mdx.ts
- Codigo de separacion y entrenamiento en Python: https://github.com/sriv95/All-Mixer/blob/main/spike/finetune/mdx_torch.py
- Script de entrenamiento: https://github.com/sriv95/All-Mixer/blob/main/spike/finetune/train_mdx.py
- Grafo ONNX original con eje temporal dinamico: https://huggingface.co/sriv95/all-mixer-models/resolve/main/v1/compat-mdx.onnx
- Ultimate Vocal Remover: https://github.com/Anjok07/ultimatevocalremovergui
- Pesos originales de UVR: https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models
- Modelo profesor Mel-Band RoFormer deux: https://huggingface.co/becruily/mel-band-roformer-deux
- Dataset Song Describer: https://zenodo.org/records/10072001
