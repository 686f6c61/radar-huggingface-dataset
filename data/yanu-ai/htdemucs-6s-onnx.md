# yanu-ai/htdemucs-6s-onnx

## Resumen

HT-Demucs 6-stem ONNX es la exportación a formato ONNX del modelo `htdemucs_6s` de Demucs, una arquitectura híbrida transformer-convolucional para separación de fuentes musicales. Lo publica el usuario `yanu-ai` en Hugging Face y su principal novedad es que añade dos stems adicionales (guitarra y piano) a los cuatro estándar de Demucs (batería, bajo, otros y voz), siendo la primera exportación ONNX de la variante de 6 stems disponible en el Hub.

El modelo está pensado para inferencia sin PyTorch: se ejecuta con `onnxruntime` en CPU por defecto y con proveedores de ejecución CoreML, CUDA o DirectML cambiando una línea de configuración. El repositorio ocupa 0,4 GB e incluye dos variantes de pesos (fp32 de 258 MB y fp16 de 136 MB), un script de inferencia en numpy puro y un paquete Python (`demucs-onnx`) para uso directo desde línea de comandos o API.

Su relevancia radica en cubrir un hueco concreto: la separación de guitarra y piano en entornos de producción (móvil, navegador, servidores sin GPU) donde no se quiere arrastrar la dependencia de PyTorch. La licencia MIT facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HT-Demucs (hibrida transformer-convolucional, variante `htdemucs_6s`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (audio); segmento de entrada fijo de 7,8 s a 44,1 kHz estéreo |
| Tipos de cuantizacion | fp32 (258 MB) y fp16 en pesos (136 MB); no se documentan otras |
| Idiomas soportados | no aplica (modelo de audio); la model card declara `en` como idioma de documentación |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), ejecutable con `onnxruntime` |

## Arquitectura y entrenamiento

El modelo es la variante `htdemucs_6s` de Demucs, una arquitectura híbrida que combina capas convolucionales (encoder/decoder sobre espectrograma) con bloques transformer que modelan dependencias de largo alcance en el dominio temporal-frecuencial. La salida es un tensor `stems` de forma `(1, 6, 2, 343980)` con los stems en el orden `[drums, bass, other, vocals, guitar, piano]`, y la entrada es un tensor `mix` de forma `(1, 2, 343980)` en float32, estéreo a 44,1 kHz, con valores en `[-1, 1]`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con preferencias (RLHF/DPO). La model card sí menciona un dataset de evaluación (`StemSplitio/stem-separation-benchmark-2026`) y verifica paridad numérica frente a la implementación original en PyTorch: la diferencia absoluta máxima es de `2,42 × 10⁻⁴` para la variante fp32 y de `1,06 × 10⁻⁴` para la variante fp16, ambas por debajo del umbral de publicación de `1e-3`. Para audio más largo que 7,8 s, el script `infer.py` implementa fragmentación con solapamiento y suma (overlap-add).

## Capacidades

- Separación de audio en 6 stems: batería, bajo, otros, voz, guitarra y piano.
- Extracción selectiva de stems individuales (por ejemplo, solo guitarra o solo piano) mediante el parámetro `--stems`.
- Inferencia sin PyTorch: solo requiere `onnxruntime`, `numpy` y `soundfile`.
- Ejecución multiplataforma mediante proveedores de ejecución de ONNX Runtime: CPU, CUDA, CoreML (macOS arm64), DirectML (Windows) y WASM (navegador).
- Soporte para despliegue en móvil (iOS vía `onnxruntime_objc`, Android) y en navegador vía `onnxruntime-web`.
- Procesamiento de audio de duración arbitraria mediante fragmentación con overlap-add.
- Dos variantes de pesos intercambiables (fp32 y fp16) con el mismo coste de ejecución en memoria y latencia.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- **Karaoke y eliminación de voz en producción**: el modelo aísla el stem `vocals` con un SDR aproximado de 8,5 dB en MUSDB18-HQ, suficiente para generar pistas instrumentales en servicios web sin necesidad de GPU ni de PyTorch.
- **Aplicaciones móviles de práctica musical**: la variante fp16 de 136 MB cabe en el bundle de una app iOS o Android y se ejecuta con `onnxruntime_objc` o el proveedor DirectML, permitiendo separar guitarra o piano en el dispositivo sin conexión.
- **Demo en navegador**: con `onnxruntime-web` y el proveedor WASM, el modelo puede cargarse en una página web para que el usuario suba una canción y descargue los stems; la model card enlaza una demo de navegador con selector de ficheros y overlap-add por fragmentos.
- **Transcripción y análisis musical**: aislar los stems `guitar` y `piano` facilita el posterior análisis de acordes, transcripción automática o extracción de partituras, ya que reduce la interferencia de batería y voz.
- **Producción musical y remezclas**: obtener stems separados permite remezclar o reeditar pistas (por ejemplo, sustituir la batería o el bajo) sin acceder a las pistas originales del estudio.
- **Procesamiento por lotes en servidores sin GPU**: con el proveedor CPU y un RTF de 0,20 en Apple M4 Pro, un servidor puede procesar audio en cola sin depender de CUDA; los proveedores CUDA, DirectML y CoreML son al menos 5 veces más rápidos en GPU reales.
- **Investigación en separación de fuentes**: la exportación ONNX verificada en paridad numérica sirve como referencia reproducible para comparar implementaciones o para reexportar ajustes finos con `demucs-onnx export`.

## Benchmarks y rendimiento

La model card proporciona SDR aproximados por stem sobre MUSDB18-HQ, marcados como informales:

| Stem | SDR (MUSDB18-HQ, aprox.) |
|---|---:|
| drums | ~9,5 dB |
| bass | ~9,0 dB |
| other | ~5,5 dB |
| vocals | ~8,5 dB |
| guitar | sin baseline público en MUSDB |
| piano | sin baseline público en MUSDB |

Rendimiento medido en un segmento de 7,8 s en CPU de Apple M4 Pro:

| Variante | RAM | Latencia | RTF |
|---|---:|---:|---:|
| `htdemucs_6s.onnx` (fp32) | ~1,1 GB | ~1,6 s | 0,20 |
| `htdemucs_6s_fp16weights.onnx` | ~1,1 GB | ~1,6 s | 0,20 |

Paridad numérica frente a PyTorch fp32 (entrada aleatoria, segmento de 7,8 s): diferencia absoluta máxima de `2,42 × 10⁻⁴` para fp32 y de `1,06 × 10⁻⁴` para fp16 respecto a los pesos fp32.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,1 GB en CPU según la model card; no se especifica el consumo en GPU.
- GPU recomendadas: no se enumeran modelos concretos; se indica que los proveedores CUDA, DirectML y CoreML son al menos 5 veces más rápidos que CPU en GPU reales.
- Cabe en GPU de consumo: sí, con un requisito de memoria en torno a 1,1 GB, cualquier GPU con al menos 2 GB de VRAM debería poder ejecutarlo; no se documentan pruebas en modelos concretos como RTX 4090.
- Opciones de despliegue: `onnxruntime` (CPU, CUDA, CoreML, DirectML, WASM), paquete `demucs-onnx` en PyPI, script `infer.py` con numpy puro, `onnxruntime_objc` en iOS y `onnxruntime-web` en navegador.
- Latencia y throughput: ~1,6 s por segmento de 7,8 s en Apple M4 Pro CPU (RTF 0,20); en GPU se espera al menos 5 veces más rápido, sin cifras concretas publicadas.

## Comparativa con modelos similares

| Modelo | Stems | Formato | Contexto/entrada | Licencia | Notas |
|---|---:|---|---|---|---|
| `yanu-ai/htdemucs-6s-onnx` | 6 (incluye guitarra y piano) | ONNX | segmento de 7,8 s a 44,1 kHz | MIT | Sin PyTorch; proveedores CPU/CUDA/CoreML/DirectML/WASM |
| `StemSplitio/htdemucs-ft-onnx` | 4 (drums, bass, other, vocals) | ONNX | no disponible | no disponible | La propia model card lo recomienda si prima el SDR absoluto de drums y vocals |
| Demucs `htdemucs` original (PyTorch) | 4 | PyTorch | segmento configurable | MIT (proyecto Demucs) | Requiere PyTorch; referencia de calidad |
| Demucs `htdemucs_6s` original (PyTorch) | 6 | PyTorch | segmento configurable | MIT (proyecto Demucs) | Misma arquitectura que este modelo, pero con dependencia de PyTorch |

## Limitaciones y advertencias

- El SDR del stem `other` baja a ~5,5 dB porque el modelo reparte parte de esa energía entre guitarra y piano; si se necesita la mejor calidad posible en los cuatro stems clásicos, la model card recomienda `htdemucs-ft-onnx`.
- No hay baseline público de SDR en MUSDB18-HQ para los stems `guitar` y `piano`; la calidad se describe como "calidad de pista extraída", sin métrica objetiva publicada.
- La entrada está fijada a segmentos de 7,8 s a 44,1 kHz estéreo; audio más largo requiere fragmentación con overlap-add, lo que puede introducir artefactos en las costuras si no se ajusta bien el solapamiento.
- La variante fp16 almacena los pesos en fp16 pero mantiene el mismo consumo de memoria y latencia en ejecución que fp32; la reducción es de tamaño en disco, no de RAM en inferencia.
- No se documentan sesgos, comportamiento en idiomas (no aplica) ni restricciones adicionales de licencia más allá de MIT, que permite uso comercial.
- El modelo no es un modelo de lenguaje: no debe usarse para tareas de texto, razonamiento o agentes.
- La model card declara `inference: false` en los metadatos, aunque el repositorio incluye script de inferencia y paquete de despliegue; conviene verificar la integración real antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/yanu-ai/htdemucs-6s-onnx
- Repositorio `demucs-onnx`: https://github.com/StemSplit/demucs-onnx
- Demo de navegador: https://github.com/StemSplit/demucs-onnx#browser-demos
- Exportación de referencia: https://github.com/StemSplit/demucs-onnx/tree/main/src/demucs
- Modelo comparable (4 stems): https://huggingface.co/StemSplitio/htdemucs-ft-onnx
- Dataset de evaluación: `StemSplitio/stem-separation-benchmark-2026` (referenciado en la model card)
