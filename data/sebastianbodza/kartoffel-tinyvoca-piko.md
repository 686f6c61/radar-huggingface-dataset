# SebastianBodza/Kartoffel-TinyVoca-Piko

## Resumen

Kartoffel-TinyVoca-Piko es un modelo de síntesis de voz (text-to-speech) en alemán desarrollado por SebastianBodza, publicado en Hugging Face con el identificador `SebastianBodza/Kartoffel-TinyVoca-Piko`. Se trata de la variante más pequeña de la familia Kartoffel-TinyVoca: con 1,92 millones de parámetros (7,7 MB en float32) y un 72 % menos de parámetros que Nano v0.3.3, mantiene las mismas 74 voces, las mismas 4 emociones (neutral, angry, happy, sad) y el mismo frontend de pronunciación alemana incluido en el paquete.

El modelo está pensado para inferencia en CPU: según el autor, alcanza aproximadamente 26,3 veces tiempo real en un único hilo de CPU en PyTorch (sin contar el paso de texto), frente a 15,6 veces tiempo real de Nano v0.3.3. Es relevante por su huella mínima (7,7 MB de pesos) y su capacidad de ejecutarse sin GPU ni nube, lo que lo hace adecuado para dispositivos empotrados, aplicaciones offline y pipelines donde el tamaño y la latencia importan más que la fidelidad máxima de audio.

Es un modelo de fine-tuning derivado de `SebastianBodza/Kartoffel-TinyVoca-Nano`, orientado exclusivamente al alemán (`de`), con licencia CC-BY-4.0, y publicado como v0.1 el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de text-to-speech de dos mitades: componente de habla y vocoder con kernels divididos en depthwise + pointwise) |
| Parametros totales | 1.915.170 (1,92 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; el autor recomienda dividir textos largos en frases) |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en float32 (7,7 MB); no hay versión ONNX todavía |
| Idiomas soportados | Alemán (`de`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna completa del modelo. Sí especifica que se construyó a partir de Nano v0.3.3 en tres fases: primero un pruning sobre la mitad de habla del modelo, conservando las cabezas de atención y las neuronas internas que más mueven la señal, y dividiendo los kernels grandes del vocoder en depthwise + pointwise; después una destilación en la que ambas mitades aprendieron a igualar la salida de Nano; y finalmente un entrenamiento conjunto sobre los mismos clips que usó Nano (voz sintética alemana generada por modelos TTS más grandes, no grabaciones humanas) con pérdidas mel, WavLM y adversarias, manteniendo el ritmo, el tono y las emociones de Nano.

El entrenamiento se realizó en una única RTX 3090. El modelo no se entrenó con UTMOS como parte de su objetivo, a diferencia de Nano. El repositorio incluye un frontend de pronunciación alemana y 74 voces (femeninas `f01`–`f07`, `f11`–`f16`, `f18`–`f21`, `f24`–`f32`; masculinas `m02`–`m04`, `m06`–`m17`, `m20`–`m22`, `m24`–`m27`, `m29`, `m30`, `m32`; y de estudio/narrador `s01`–`s23`).

## Capacidades

- Síntesis de voz en alemán con 74 voces distintas (femeninas, masculinas y de estudio/narrador).
- Control de emoción con cuatro etiquetas: `neutral`, `angry`, `happy` y `sad`.
- Parámetro de intensidad emocional (`strength`) en la API de síntesis.
- Frontend de pronunciación alemana incluido en el paquete.
- Inferencia en CPU sin GPU, con aproximadamente 26,3 veces tiempo real en un hilo de CPU (PyTorch, sin el paso de texto).
- Uso offline: el modelo no depende de servicios en la nube.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS).
- No hay versión ONNX disponible todavía.

## Casos de uso

- **Aplicaciones de accesibilidad offline**: el modelo puede convertir texto en voz en el propio dispositivo con solo 7,7 MB de pesos, lo que permite lectores de pantalla en alemán sin conexión a internet ni GPU.
- **Dispositivos empotrados y sistemas de bajo consumo**: con 1,92 M de parámetros y 26,3 veces tiempo real en un hilo de CPU, cabe en Raspberry Pi, routers o electrónica de consumo para avisos y notificaciones habladas.
- **Generación de avisos y locuciones dinámicas**: el parámetro de emoción y las 74 voces permiten generar mensajes de voz diferenciados (neutral, feliz, enfadado, triste) para sistemas de megafonía, domótica o atención telefónica básica.
- **Prototipado rápido de interfaces de voz**: al instalarse con `pip install torch safetensors soundfile huggingface_hub numpy` y cargarse por `snapshot_download`, sirve para iterar sobre productos de voz en alemán antes de pasar a un modelo mayor como Nano o Small.
- **Pruebas de pipelines TTS en CI/CD**: su reducido tamaño y su velocidad en CPU permiten ejecutar tests de síntesis en entornos de integración continua sin recursos de GPU.
- **Generación de contenido educativo o de ocio en alemán**: los 74 perfiles de voz permiten narrar cuentos, ejercicios de idiomas o material de aprendizaje con distintas voces y matices emocionales.
- **Doblaje de bajo coste y maquetas**: para vídeos internos, prototipos de podcast o demostraciones donde la calidad perceptual no es crítica y se prioriza la velocidad y el tamaño.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son comparaciones frente a Nano v0.3.3:

| Metrica | Piko | Nano v0.3.3 |
|---|---:|---:|
| Parametros | 1,92 M | 6,84 M |
| Pesos (float32) | 7,7 MB | 27,4 MB |
| Velocidad, 1 hilo de CPU, PyTorch, sin el paso de texto | 26,3x tiempo real | 15,6x tiempo real |
| Distancia espectral a 480 clips originales no vistos, relativa | 103,4 | 100 |
| Lo mismo para el peor 5 % de los sonidos | 104,9 | 100 |
| Word error rate (Whisper large-v3-turbo, 168 frases) | 2,7 % | 2,7 % |
| Similitud de voz con el clip original (WavLM) | 0,926 | 0,921 |
| UTMOS | 4,10 | 4,33 |

No se han publicado resultados de benchmarks en la información disponible más allá de esta comparativa interna. Los "clips originales" son clips retenidos del conjunto de entrenamiento de Nano: voz sintética alemana en las 74 voces, generada por modelos TTS más grandes, no grabaciones humanas. La distancia espectral se midió con las longitudes y el tono de esos clips (menor es mejor).

## Requisitos de hardware

- **VRAM estimada**: no requerido; el modelo está diseñado para ejecutarse en CPU. Los pesos en float32 ocupan 7,7 MB, por lo que la memoria necesaria es mínima (RAM del sistema, no VRAM).
- **GPU recomendadas**: no se requieren GPU; el autor reporta el entrenamiento en una RTX 3090, pero la inferencia se publicita como CPU-only.
- **Consumer GPU**: cabe en cualquier GPU consumer, aunque su ventaja es precisamente no necesitarla.
- **Opciones de despliegue**: librería PyTorch propia incluida en el repositorio (`kartoffel_tinyvoca_piko.KartoffelTinyVocaPiko`), cargable mediante `huggingface_hub.snapshot_download`. No hay versión ONNX todavía; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de estas características).
- **Latencia y throughput**: aproximadamente 26,3 veces tiempo real en un hilo de CPU con PyTorch, sin contar el paso de texto; equivale a sintetizar un segundo de audio en unos 38 ms de cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Emociones | Velocidad (1 hilo CPU) | UTMOS | Licencia |
|---|---:|---:|---:|---:|---|
| **Kartoffel-TinyVoca-Piko** | 1,92 M | 4 | 26,3x tiempo real | 4,10 | CC-BY-4.0 |
| Kartoffel-TinyVoca-Nano v0.3.3 | 6,84 M | 4 | 15,6x tiempo real | 4,33 | CC-BY-4.0 |
| Kartoffel-TinyVoca-Small | 13,06 M | 8 | No disponible | No disponible | No disponible |

La comparativa disponible se limita a los modelos de la propia familia Kartoffel-TinyVoca. No hay datos publicados en la información proporcionada sobre modelos comparables de otros autores.

## Limitaciones y advertencias

- La calidad es inferior a la de Nano: cabe esperar más artefactos audibles, por ejemplo en exclamaciones cortas. El propio autor recomienda usar Nano si el tamaño no es un problema.
- La emoción `sad` presenta menos movimiento de tono que en Nano (4,8 semitonos frente a 5,8).
- La banda alta (6–11 kHz) es aproximadamente 0,5 dB más silenciosa que en Nano.
- El modelo está entrenado sobre voz sintética generada por modelos TTS más grandes, no sobre grabaciones humanas; esto puede introducir sesgos y limitaciones propias de la distribución sintética.
- Solo soporta alemán (`de`); no hay soporte multilingüe.
- No hay versión ONNX todavía y el autor recomienda dividir textos largos en frases.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribución.
- Es un modelo v0.1 de reciente publicación (0 descargas y 0 likes en el momento de la consulta), sin validación de terceros conocida.
- Riesgo de alucinación o de pronunciación incorrecta en entradas no vistas: no hay métricas de robustez fuera de las 168 frases evaluadas con Whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko
- Modelo base (Nano): https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano
- Modelo Small: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Small
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Ejemplos de audio: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko/resolve/main/examples/m10_neutral.wav , https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko/resolve/main/examples/f01_happy.wav , https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko/resolve/main/examples/m22_angry.wav , https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko/resolve/main/examples/f29_sad.wav , https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko/resolve/main/examples/s01_neutral.wav , https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Piko/resolve/main/examples/f29_neutral.wav
- Imagen del modelo: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano/resolve/main/kartoffel.webp
