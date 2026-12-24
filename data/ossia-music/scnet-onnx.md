# ossia-music/scnet-onnx

## Resumen

SCNet ONNX (Ossia) es una exportación independiente a ONNX en precisión FP32 (opset 17) del modelo SCNet (Sparse Compression Network for Music Source Separation, arXiv:2401.13276), preparada por el usuario ossia-music para inferencia local en CPU dentro de la aplicación Ossia. El modelo parte del checkpoint oficial de PyTorch entrenado sobre MUSDB18-HQ (`scnet_checkpoint_musdb18.ckpt`), distribuido a través de ZFTurbo/Music-Source-Separation-Training. La exportación mantiene paridad numérica con el modelo PyTorch original y expone un contrato de grafo fijo y sencillo de integrar.

La relevancia de esta ficha radica en que ofrece separación de fuentes musicales (batería, bajo, otros y voz) en un único fichero ONNX de 42,8 MB, sin dependencias de PyTorch en tiempo de ejecución, con tiempos de inferencia en CPU del orden de 2 a 3 segundos para segmentos de 11 segundos a 44,1 kHz estéreo. La arquitectura subyacente es una red de compresión dispersa (SCNet) con separación en el dominio de la frecuencia, entregando directamente los espectrogramas complejos de las cuatro pistas.

Al tratarse de un artefacto de exportación más que de un modelo nuevo, la ficha se centra en el contrato de entrada/salida, la validación numérica frente al modelo original y las implicaciones prácticas de despliegue. La licencia MIT del código y de los pesos facilita su uso comercial, siempre que se respete la atribución correspondiente al proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCNet (Sparse Compression Network for Music Source Separation), red en dominio STFT con compresión dispersa |
| Parametros totales | no disponible (peso del fichero `scnet.onnx`: 42.826.832 bytes en FP32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; segmento de audio de 11 s a 44,1 kHz estéreo (485.100 muestras, rellenado a 486.400 = 475 × 1024) por invocación |
| Tipos de cuantizacion | no disponible (exportación en FP32; el autor no publica variantes INT8/FP16) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); fichero único `scnet.onnx` |

## Arquitectura y entrenamiento

SCNet es una red neuronal diseñada específicamente para la separación de fuentes musicales en el dominio tiempo-frecuencia. El grafo ONNX recibe el espectrograma STFT de la mezcla estéreo con forma `[1, 4, 2049, 476]` (canales `[L_re, L_im, R_re, R_im]`, `n_fft=4096`, `hop=1024`, ventana rectangular de unos, escalado por `1/sqrt(4096)` y relleno reflectante centrado) y devuelve un tensor `[1, 16, 2049, 476]` correspondiente a los espectrogramas complejos de las cuatro pistas (`drums`, `bass`, `other`, `vocals`). La exportación no altera la arquitectura interna del modelo; simplemente fija la topología en un grafo ONNX estático.

El entrenamiento original se realizó sobre el conjunto MUSDB18-HQ, según indica el checkpoint de procedencia (`scnet_checkpoint_musdb18.ckpt` con SHA-256 `1bc0d1abb20bfdf966dcd07637bafd03e4bc13653d09ef18bc9b3e342eafe2aa`). No se dispone en la información proporcionada de detalles sobre número de tokens, composición exacta del dataset, uso de RLHF/DPO (no aplica a un modelo de audio) ni innovaciones adicionales de entrenamiento más allá de las descritas en el paper arXiv:2401.13276.

## Capacidades

- Separación de audio musical en cuatro pistas: batería, bajo, otros instrumentos y voz.
- Operación en dominio STFT con representación compleja de doble canal (estéreo).
- Inferencia en CPU sin dependencias de PyTorch en tiempo de ejecución (solo runtime ONNX).
- Procesamiento por segmentos de 11 segundos con solapamiento y reflexión de bordes; los scripts del autor validan 14 trozos solapados sobre una grabación de 30 segundos.
- No soporta generación de texto, razonamiento ni tool calling (modelo puramente de audio a audio).
- No dispone de modo thinking, visión ni capacidades multilingües.

## Casos de uso

- **Karaoke y extracción de voz para producción musical**: el modelo entrega la pista `vocals` aislada a partir de la mezcla estéreo en una sola pasada, con fidelidad de reconstrucción de 16 bits (SNR de 82,64 dB sobre pistas activas en la validación del autor), lo que permite alimentar cadenas posteriores de procesado vocal.
- **Remezcla y edición por pistas en aplicaciones de escritorio**: al integrarse como ONNX, cualquier DAW o herramienta de audio (incluido el propio Ossia) puede ejecutar la separación localmente sin instalar PyTorch, con tiempos de 2 a 3 segundos por segmento de 11 segundos en CPU.
- **Creación de bases para DJ y loops**: aislar la pista de batería (`drums`) y bajo (`bass`) permite construir loops y remixes sin necesidad de stems originales del estudio.
- **Análisis musicológico y sistemas MIR**: la disponibilidad de stems limpios facilita tareas posteriores como detección de tempo, transcripción o análisis armónico, que mejoran cuando se aplican sobre fuentes separadas en lugar de la mezcla.
- **Accesibilidad y audiodescripción**: extraer o atenuar la voz permite generar versiones instrumentales o vocales para distintos perfiles de oyentes.
- **Pipelines de CI/CD para pruebas de audio**: el contrato ONNX fijo permite incluir pruebas deterministas de separación en suites automáticas, verificando que los cambios en el pipeline de audio no degradan la calidad de la separación (comparando frente a `validation.json`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (SDR/SIR/SAR sobre MUSDB18) en la información disponible. Sí se incluyen métricas de paridad numérica entre la exportación ONNX y el modelo PyTorch original:

| Caso | Error máximo abs. | Error relativo | SNR total | Tiempo CPU (segmento 11 s) |
| --- | ---: | ---: | ---: | ---: |
| `silence` | 6,22e-7 | 7,97e-6 | 84,80 dB | 3,13 s (RTF 0,29) |
| `noise` | 7,83e-7 | 2,08e-6 | 113,88 dB | 1,99 s (RTF 0,18) |
| `stereo_tones` | 5,51e-7 | 9,83e-7 | 123,67 dB | 2,26 s (RTF 0,21) |

Además, en la validación end-to-end con el worker de Rust sobre una grabación de 30,00 s a 44,1 kHz (14 segmentos solapados con reflexión en los bordes), todos los stems coinciden con PyTorch dentro de ≤ 1 LSB de PCM de 16 bits (99,96 %–99,98 % de muestras idénticas en int16 y 82,64 dB de SNR en pistas activas).

## Requisitos de hardware

- **VRAM estimada para inferencia**: no aplica, el modelo está pensado para CPU; el fichero ONNX ocupa 42,8 MB en FP32.
- **GPU recomendadas**: no disponibles en la documentación; el autor no publica perfiles de aceleración GPU (CUDA, DirectML, TensorRT).
- **Compatibilidad con GPU consumer**: no se indica soporte probado en GPUs como RTX 4090; el objetivo declarado es la inferencia local en CPU.
- **Opciones de despliegue**: runtime ONNX (onnxruntime) en CPU; el autor incluye scripts reproducibles en `scripts/` (`export.py`, `validate.py`) y un worker en Rust con paridad verificada.
- **Latencia y throughput**: RTF de 0,18 a 0,29 en CPU para segmentos de 11 s, es decir, entre 2 y 3 segundos de cómputo para 11 s de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / segmento | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| SCNet ONNX (Ossia) | no disponible (42,8 MB en FP32) | Segmento fijo de 11 s a 44,1 kHz estéreo | Paridad FP32 con PyTorch (SNR 82–124 dB) | MIT | Hugging Face (ossia-music/scnet-onnx) |
| SCNet PyTorch (starrytong) | no disponible | Segmentos variables según el código oficial | Referencia original; validado sobre MUSDB18-HQ | MIT | GitHub y checkpoint MUSDB18-HQ |
| Demucs (Meta) | no disponible en la información | Segmentos configurables | No disponible | MIT (según la información no confirmado) | No disponible en la información |

No se dispone de datos suficientes para una comparación cuantitativa con Demucs, Open-Unmix u otros modelos de separación.

## Limitaciones y advertencias

- **Dependencia del checkpoint original**: la calidad final equivale a la del SCNet oficial entrenado sobre MUSDB18-HQ; no se introduce ningún reentrenamiento.
- **Ventana fija de 11 s**: el grafo ONNX exige exactamente un segmento de 11 s a 44,1 kHz estéreo; para audios más largos hay que segmentar y recomponer con solapamiento y reflexión de bordes, como en el worker del autor.
- **Salida en dominio espectral**: el modelo devuelve espectrogramas complejos (`stems_spec`), no audio; es necesario aplicar una iSTFT posterior con los mismos parámetros (`n_fft=4096`, `hop=1024`, ventana rectangular, escalado 1/√4096) para obtener las formas de onda.
- **Sin cuantizaciones publicadas**: no hay variantes INT8/FP16 que reduzcan huella o mejoren latencia en GPU; solo FP32.
- **Idiomas y etiquetas**: la model card no especifica listas de idiomas ni restricciones regionales; al ser un modelo de audio, la etiqueta de idiomas no aplica pero se mantiene como "no disponible".
- **Riesgo de alucinación**: no aplica en el sentido de modelos de lenguaje, pero sí existe un riesgo de artefactos de separación (sangrado entre pistas, artefactos tonales) cuando las fuentes no encajan con las categorías de MUSDB18 (por ejemplo, instrumentos raros o mezclas monofónicas).
- **Licencia**: MIT en código y pesos upstream, según confirma el repositorio `starrytong/SCNet#35`; se debe conservar atribución y avisos de copyright en redistribuciones.
- **Uso comercial**: permitido bajo MIT, siempre que se cumplan las condiciones de la licencia; conviene verificar el uso comercial de MUSDB18-HQ por parte de terceros, aunque el dataset solo afectó al entrenamiento y no se redistribuye.
- **Producción**: el repo tiene 0 descargas y 0 likes en el momento de la consulta y la última actualización es muy reciente (diciembre de 2026); validar la estabilidad del runtime ONNX en el entorno objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/ossia-music/scnet-onnx
- Repositorio upstream de SCNet: https://github.com/starrytong/SCNet
- Comentario sobre licencia de pesos: https://github.com/starrytong/SCNet/issues/35
- Paper arXiv del modelo: https://arxiv.org/abs/2401.13276
- Distribución del checkpoint (ZFTurbo/Music-Source-Separation-Training, v1.0.6): https://github.com/ZFTurbo/Music-Source-Separation-Training
- Aplicación Ossia: https://github.com/micooz/ossia
