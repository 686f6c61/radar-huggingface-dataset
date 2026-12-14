# urktv/urktv-separation

## Resumen

urktv-separation es un paquete de dos modelos ONNX para separación de fuentes musicales (voces y acompañamiento), desarrollado por urktv para su sitio de karaoke. Incluye una variante rápida basada en MDX23C (TFC-TDF v3) con 5,96 millones de parámetros entrenada desde cero por el autor, y una variante de mayor calidad basada en Mel-Band RoFormer, ajustada a partir de los pesos publicados por Kimberley Jensen. Ambos modelos operan íntegramente en el navegador del usuario mediante onnxruntime-web (WebGPU o WASM), de modo que el audio nunca sale del dispositivo.

El modelo resuelve el problema de separar voz y acompañamiento de una mezcla estéreo a 44,1 kHz, devolviendo el espectrograma complejo de las voces (el acompañamiento se obtiene por resta). Es relevante porque demuestra que la separación de fuentes de calidad competitiva puede ejecutarse en cliente con ONNX y WebGPU, sin infraestructura de servidor, y porque publica métricas reproducibles (SDR) frente a los modelos previos del sitio (UVR-MDX-NET 9703 y el RoFormer original de Jensen). El repositorio ocupa 0,5 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes: MDX23C (TFC-TDF v3) para la variante fast; Mel-Band RoFormer para la variante best |
| Parametros totales | 5,96 M (fast-v2); no disponible para best-v1 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de procesado de 261.120 muestras (fast, ~5,92 s) y 8 s (best) |
| Tipos de cuantizacion | fast: float32; best: pesos float16 con computo float32 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (`urktv-sep-fast-v2.onnx`, `urktv-sep-best-v1.fp16.onnx`) |

## Arquitectura y entrenamiento

La variante fast emplea MDX23C (TFC-TDF v3), una red convolucional con bloques TFC-TDF, con 5,96 M de parámetros y un coste de 93,2 GFLOP por ejecución. La variante best emplea Mel-Band RoFormer, una arquitectura transformer con atención sobre bandas mel, con un coste de 3107,1 GFLOP por ejecución. Ambas operan sobre el espectrograma complejo: la STFT y la STFT inversa se realizan fuera del modelo. La variante fast usa n_fft 6144, hop 1024, los primeros 2048 bins y 256 frames (261.120 muestras por pasada); la variante best usa n_fft 2048, hop 441, los 1025 bins y 801 frames (8 s por pasada). El orden de canales es L re, L im, R re, R im, con ventana Hann periódica centrada con relleno reflectante y sin normalizar. La salida es el espectrograma complejo de las voces, no una máscara.

El entrenamiento se realizó con canciones en mandarín generadas por IA (ACE-Step 1.5, licencia MIT), cada una con pistas separadas de voz y acompañamiento: 453 canciones de entrenamiento y 50 de test reservadas. Cada canción se remezcló de varias formas (niveles, efectos, masterización y códec con pérdida sobre la mezcla): 3 remezclas por canción para best-v1 y 8 para fast-v2, algunas colocando la voz sobre el acompañamiento de otra canción de entrenamiento. No se usaron grabaciones comerciales en el entrenamiento de URKTV. La variante best-v1 parte de los pesos publicados de Kimberley Jensen; los datos de entrenamiento originales de ese modelo base no están publicados.

## Capacidades

- Separación de fuentes musicales en dos pistas: voces y acompañamiento (este último por resta: mezcla menos voces).
- Procesado de audio estéreo a 44,1 kHz con espectrograma complejo como entrada y salida.
- Ejecución en navegador mediante onnxruntime-web: WebGPU para GPU y WASM para CPU.
- Variante fast apta para CPU o GPU; variante best pensada para GPU (WebGPU).
- Interfaz compatible con modelos existentes: fast replica la de UVR-MDX-NET 9703 y best la de `audiojs/mel-roformer`.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües: es exclusivamente un modelo de audio-a-audio.

## Casos de uso

- Karaoke en navegador: el sitio carga el ONNX en el cliente y separa la canción del usuario sin enviar el audio al servidor; la variante fast permite funcionar en equipos sin GPU y la best aprovecha WebGPU para mayor calidad.
- Eliminación de voz para pistas de acompañamiento: a partir de la salida de voces se calcula el acompañamiento por resta, útil para practicar instrumentos o montar versiones instrumentales.
- Aplicaciones de privacidad por diseño: al ejecutarse en el dispositivo, el audio no se transmite ni se almacena en servidores, lo que encaja con requisitos de privacidad y RGPD.
- Edición de audio en el navegador: integrar la separación en un editor web para aislar voces antes de aplicar efectos, corrección de tono o remezclas.
- Extracción de voces para transcripción o análisis: separar la voz del acompañamiento mejora la relación señal-ruido antes de pasar el audio a un sistema de reconocimiento de voz o de alineación de letras.
- Procesado por lotes en cliente o en edge: la variante fast, con 93,2 GFLOP por pasada, es adecuada para equipos modestos o para procesar muchas pistas en CPU/WASM.
- Prototipado de pipelines de separación: la interfaz documentada (mismos parámetros STFT que UVR-MDX-NET 9703 y `audiojs/mel-roformer`) facilita sustituir modelos existentes sin reescribir el preprocesado.

## Benchmarks y rendimiento

Resultados sobre 50 canciones reservadas, ejecutadas con el mismo STFT, troceado y unión que usa el sitio; SDR en dB (media por canción, mayor es mejor):

| Modelo | Voces (SDR dB) | Acompañamiento (SDR dB) | Trabajo por ejecución |
|---|---|---|---|
| UVR-MDX-NET 9703 (fast anterior del sitio) | 12,40 | 12,46 | 224,9 GFLOP |
| urktv-sep-fast-v2 | 12,92 (mejor en 39/50 canciones) | 12,71 (30/50) | 93,2 GFLOP |
| Mel-Band RoFormer, pesos originales de Kim (best anterior) | 13,94 | 13,77 | misma red |
| urktv-sep-best-v1 | 14,57 (mejor en 50/50 canciones) | 14,02 (39/50) | 3107,1 GFLOP |

Verificación en Chromium con onnxruntime-web 1.31.1 frente a onnxruntime en CPU: fast-v2 en WebGPU con SNR de 123 dB y en WASM con 98 dB; best-v1 en WebGPU con SNR de 123 dB y aproximadamente 0,4 s por pasada de 8 s en una RTX 5070 Ti. El archivo publicado coincide con la red PyTorch equivalente entre 127 y 130 dB de SNR en 3 fragmentos de test.

## Requisitos de hardware

- Variante fast: puede ejecutarse en CPU mediante WASM o en GPU mediante WebGPU; el repositorio completo ocupa 0,5 GB.
- Variante best: requiere GPU con WebGPU para un rendimiento práctico; en una RTX 5070 Ti procesa 8 s de audio en aproximadamente 0,4 s.
- VRAM estimada: no disponible de forma explícita; los pesos de best se almacenan en float16 y el cómputo es float32.
- Cabe en GPU de consumo con WebGPU (probado en RTX 5070 Ti); no se han publicado pruebas en GPUs de datacenter (A100, H100) ni en otras consumer.
- Opciones de despliegue: onnxruntime-web (WebGPU o WASM) en navegador; onnxruntime en CPU como referencia de verificación. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de audio).
- Latencia y throughput: solo se conoce el dato de aproximadamente 0,4 s por pasada de 8 s en RTX 5070 Ti para best-v1 en WebGPU; el resto no está disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | SDR voces (dB) | SDR acompañamiento (dB) | Licencia |
|---|---|---|---|---|---|
| urktv-sep-fast-v2 | MDX23C (TFC-TDF v3) | 5,96 M | 12,92 | 12,71 | MIT |
| urktv-sep-best-v1 | Mel-Band RoFormer | no disponible | 14,57 | 14,02 | MIT |
| UVR-MDX-NET 9703 | MDX-NET | no disponible | 12,40 | 12,46 | no disponible en la información proporcionada |
| Mel-Band RoFormer (Kimberley Jensen) | Mel-Band RoFormer | no disponible | 13,94 | 13,77 | MIT (según etiqueta del modelo base) |

## Limitaciones y advertencias

- El entrenamiento de URKTV se hizo exclusivamente con canciones sintéticas en mandarín generadas por ACE-Step 1.5; el rendimiento en grabaciones comerciales reales, otros idiomas o géneros no está validado en la información disponible.
- La variante best-v1 hereda las características y posibles sesgos del modelo base de Kimberley Jensen, cuyos datos de entrenamiento no están publicados.
- La salida es el espectrograma complejo de las voces; el acompañamiento se obtiene por resta, por lo que los errores de la estimación de voces se trasladan al acompañamiento.
- La variante fast aplica en el sitio un factor de 1,03 a las voces; no se documenta si ese ajuste es necesario fuera del sitio.
- La variante best tiene un coste de 3107,1 GFLOP por pasada y está pensada para GPU con WebGPU; en CPU o WASM su uso práctico no está documentado.
- Licencia MIT, pero el archivo LICENSE nombra a Kimberley Jensen como titular de los pesos base de best-v1 y recoge las líneas de copyright de Phil Wang (Mel-Band RoFormer) y KUIELab (MDX23C / TFC-TDF v3) según el empaquetado de ZFTurbo; conviene revisar esas atribuciones antes de uso comercial.
- No se han publicado datos de sesgo, alucinación ni evaluación fuera del conjunto de test de 50 canciones sintéticas.

## Enlaces

- Hugging Face: https://huggingface.co/urktv/urktv-separation
- Modelo base: https://huggingface.co/KimberleyJSN/melbandroformer
- Repositorio de entrenamiento citado (Music-Source-Separation-Training, ZFTurbo): no se proporciona URL en la información disponible
- Scripts citados (`onnx_flops.py`, `roformer_onnx.py`): no se proporciona URL en la información disponible
