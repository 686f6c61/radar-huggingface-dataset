# t4t2k1m/metronitor-htdemucs-executorch

## Resumen

htdemucs es un modelo de separación de fuentes musicales (source separation) desarrollado originalmente por Meta AI Research, publicado bajo licencia MIT en el repositorio facebookresearch/demucs. Esta ficha concreta corresponde a una exportación del checkpoint oficial de htdemucs (4 stems) a formato ExecuTorch con el delegado XNNPACK, realizada por el usuario t4t2k1m para su uso en la aplicación Metronitor en Android (arm64). No se trata de un modelo de lenguaje, sino de un modelo de audio que separa una mezcla musical en cuatro pistas: batería, bajo, otros y voz.

La innovación de esta exportación es que la STFT y la iSTFT no forman parte del grafo exportado; la aplicación las ejecuta fuera del modelo siguiendo la lógica de los métodos internos de HTDemucs. Para maximizar la cobertura del grafo por parte de XNNPACK, la atención se reescribe como una capa Linear plana por cabeza (q, k, v), GroupNorm y LayerNorm se escriben explícitamente y los embeddings posicionales sinusoidales se convierten en constantes. El resultado es un programa ExecuTorch de 176,8 MB (float32, con pesos originalmente float16) que procesa segmentos de 7,8 s a 44,1 kHz.

Es relevante para desarrolladores que necesiten ejecutar separación de stems en dispositivos móviles de gama baja sin depender de ONNX Runtime: en un Galaxy A20 (Exynos 7884) procesa un segmento en 31-33 s con 8 hilos y un pico de 916 MB, frente a los 37 s y 1351 MB de ONNX Runtime con el modelo completo. La fidelidad de los stems respecto a ONNX Runtime se sitúa entre 42 y 71 dB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Transformer Demucs (htdemucs), transformer híbrido con rama temporal y espectral |
| Parametros totales | no disponible (pesos float16 almacenados como float32; fichero descomprimido de 176.803.488 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa segmentos de 7,8 s a 44,1 kHz (entrada `mix` de forma [1, 2, 343980]) |
| Tipos de cuantizacion | float32 en el programa ExecuTorch; pesos originales en float16 (sin pérdida declarada) |
| Idiomas soportados | no aplica (modelo de audio) |
| Licencia | MIT |
| Formato de pesos | `.pte` (ExecuTorch), empaquetado como `htdemucs-core.pte.shuf.gz` (byte-plane shuffle + gzip) |

## Arquitectura y entrenamiento

htdemucs es un modelo híbrido que combina una rama en el dominio temporal (procesamiento directo de la forma de onda) con una rama en el dominio espectral (espectrograma de magnitud y fase obtenido mediante STFT). La atención del transformer se aplica sobre representaciones internas, y la salida se compone sumando la contribución de la rama temporal (`wave`) con la iSTFT del espectrograma estimado (`spec`). En esta exportación, la atención se ha reescrito como una capa Linear independiente por cabeza para q, k y v, y las normalizaciones (GroupNorm, LayerNorm) se han materializado explícitamente para que XNNPACK pueda ejecutar la práctica totalidad del grafo.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre si hubo ajuste por RLHF o DPO (no aplica en un modelo de audio de este tipo). La model card no detalla la composición del corpus musical utilizado por Meta para entrenar el checkpoint original. La innovación técnica destacable de esta ficha es el proceso de exportación: separación de STFT/iSTFT fuera del grafo, conversión de embeddings posicionales a constantes y empaquetado con byte-plane shuffle que reduce el fichero de descarga de 177 MB a 79 MB aprovechando que el byte bajo de los pesos float16 es cero.

## Capacidades

- Separación de fuentes musicales en cuatro stems: batería (drums), bajo (bass), otros (other) y voz (vocals).
- Procesamiento de audio a 44,1 kHz en segmentos de 7,8 s (343.980 muestras por canal).
- Entrada estéreo (`mix` de forma [1, 2, 343980]) más el espectrograma STFT precalculado (`mag` de forma [1, 4, 2048, 336], n_fft 4096, hop 1024, normalizado, parte real e imaginaria como canales).
- Salida doble: espectrograma por stem (`spec`, forma [1, 4, 4, 2048, 336]) y rama temporal (`wave`, forma [1, 4, 2, 343980]); el stem final se obtiene como `wave + iSTFT(spec)`.
- Ejecución en Android arm64 mediante ExecuTorch v1.6.0 con delegado XNNPACK.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente audio.
- No dispone de modo thinking, visión ni audio generativo; su única tarea es la separación de stems.

## Casos de uso

- Aplicaciones móviles de karaoke o práctica musical: el modelo separa la voz del resto de la mezcla en el propio dispositivo, permitiendo silenciar la pista vocal sin enviar el audio a un servidor, gracias a su ejecución vía ExecuTorch en Android arm64.
- Edición de audio en apps de creación musical: extracción de la pista de batería o de bajo para sampleado o remezcla, procesando segmentos de 7,8 s de forma iterativa y concatenando los stems resultantes.
- Herramientas de transcripción asistida: aislar la pista vocal antes de pasarla a un motor de reconocimiento de voz, mejorando la relación señal-ruido en grabaciones musicales.
- Aplicaciones de DJ y mashup en tiempo real: separación de stems en dispositivo para aplicar efectos o ecualización por pista sin depender de conectividad.
- Análisis musicológico o educativo: obtención de pistas aisladas para estudiar arreglos, líneas de bajo o patrones rítmicos en un dispositivo de gama baja.
- Pipelines de postproducción en campo: procesamiento de audio en dispositivos sin GPU dedicada, donde el consumo de memoria (916 MB de pico en un Exynos 7884) y la ausencia de servidor son requisitos, aceptando latencias de 31-33 s por segmento.
- Prototipado de investigación en separación de fuentes sobre Android: validación de la paridad numérica frente a ONNX Runtime (42-71 dB de diferencia en los stems) antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (SDR, SIR, SAR) en la información disponible. La model card únicamente reporta métricas de ejecución en dispositivo:

| Métrica | ExecuTorch + XNNPACK | ONNX Runtime (htdemucs completo) |
|---|---|---|
| Tiempo por segmento (Galaxy A20, Exynos 7884, 8 hilos) | 31-33 s | 37 s |
| Pico de memoria de la app | 916 MB | 1351 MB |
| Tiempo de carga del modelo | ~1 s | no disponible |
| Diferencia de stems respecto a ONNX Runtime | 42-71 dB | referencia |
| Tamaño del fichero | 78.996.438 B (gz) / 176.803.488 B (pte) | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de 916 MB reportado para la app completa en Android (Exynos 7884), incluyendo el modelo cargado.
- GPU recomendadas: no aplica GPU dedicada; el delegado XNNPACK está pensado para CPU. En escritorio podría ejecutarse en CPU; no se documenta soporte CUDA.
- ¿Cabe en GPU de consumo? El modelo está exportado para Android arm64 con XNNPACK; no se proporciona una build para GPU de consumo. En CPU de móvil de gama baja ya funciona según las métricas reportadas.
- Opciones de despliegue: ExecuTorch v1.6.0 con delegado XNNPACK (única opción documentada); el modelo original htdemucs puede desplegarse con PyTorch o exportarse a ONNX Runtime como referencia.
- Latencia y throughput: 31-33 s por segmento de 7,8 s en Exynos 7884 con 8 hilos (aproximadamente 4 veces más lento que tiempo real); carga en ~1 s. No se reportan métricas en hardware superior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| htdemucs (esta exportación) | no disponible | segmento de 7,8 s a 44,1 kHz | MIT | ExecuTorch, Android arm64 | 4 stems; 31-33 s/segmento en Exynos 7884 |
| htdemucs original (Meta) | no disponible | segmento configurable | MIT | PyTorch, ONNX | Referencia; 37 s/segmento en el mismo dispositivo vía ONNX Runtime |
| Demucs v3 | no disponible | segmento configurable | MIT | PyTorch | Versión previa de la familia Demucs, sin rama transformer híbrida |
| Spleeter (Deezer) | no disponible | espectrogramas | MIT | TensorFlow | Modelo más ligero, menor calidad de separación según la literatura habitual |

No se dispone de datos de benchmarks comparativos (SDR/SIR/SAR) en la información proporcionada para establecer una comparación cuantitativa de calidad entre estos modelos.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en separación de audio; no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- La STFT y la iSTFT no están incluidas en el programa ExecuTorch: la aplicación debe implementarlas con la misma configuración (n_fft 4096, hop 1024, normalización) para que la inferencia sea correcta.
- El fichero de descarga está empaquetado con byte-plane shuffle y gzip; es necesario descomprimirlo con el procedimiento documentado (gunzip y reordenación de bytes) antes de usarlo.
- Solo se documenta soporte para Android arm64 con ExecuTorch v1.6.0; no hay builds para iOS, Linux, macOS ni GPU.
- La latencia en hardware de gama baja (31-33 s por segmento de 7,8 s) impide uso en tiempo real en esos dispositivos.
- No se documentan sesgos del modelo original ni tasas de alucinación (no aplica), pero la calidad de separación puede degradarse en mezclas con instrumentación atípica o fuentes superpuestas; no se aportan métricas objetivas de calidad en la model card.
- La licencia MIT permite uso comercial, pero se recomienda conservar la atribución al proyecto original de Meta y al autor de la exportación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-01; no hay evidencia de mantenimiento ni de validación por terceros.
- El tamaño del repo es de 0,1 GB, coherente con el fichero comprimido de ~79 MB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t4t2k1m/metronitor-htdemucs-executorch
- Repositorio original de Demucs (Meta): https://github.com/facebookresearch/demucs
- ExecuTorch: https://github.com/pytorch/executorch
- XNNPACK: no disponible enlace directo en la información proporcionada
