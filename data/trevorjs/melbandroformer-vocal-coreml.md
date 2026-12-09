# TrevorJS/MelBandRoformer-Vocal-CoreML

## Resumen

MelBandRoformer-Vocal-CoreML es una conversión a Core ML del modelo de separación de fuentes vocales Mel-Band RoFormer, publicado por TrevorJS. El modelo original, desarrollado por Ju-Chiang Wang, Wei-Tsung Lu y Minz Won (ByteDance) y con checkpoint de Kimberley Jensen, es un transformer especializado en separar la pista vocal de una mezcla musical estéreo. Esta versión empaqueta el modelo en un `.mlpackage` de Core ML con precisión float16 para ejecutarse en la GPU de equipos Apple con macOS 15 o superior.

El interés de esta ficha radica en que traslada un modelo de separación de fuente de 228 millones de parámetros al ecosistema on-device de Apple, eliminando la dependencia de PyTorch en tiempo de inferencia. El grafo incluye la STFT y la inversa como multiplicaciones matriciales DFT constantes, de modo que el host solo debe gestionar el overlap-add. El resultado es un componente listo para aplicaciones de karaoke, remezcla o limpieza de audio en Mac.

La licencia MIT del modelo base y de la conversión facilita su integración comercial. El repositorio ocupa 0,5 GB, con un peso de 490 MB en float16, y se distribuye junto con un fragmento de audio de referencia y su salida vocal esperada para autodiagnóstico del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con atención sobre bandas mel), conversión a grafo Core ML |
| Parametros totales | 228 M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa fragmentos de 8 s a 44,1 kHz (352 800 muestras) |
| Tipos de cuantizacion | float16 (Core ML ML Program); el modelo base PyTorch en float32 |
| Idiomas soportados | no aplica (audio; sin dependencia de idioma) |
| Licencia | MIT |
| Formato de pesos | `.mlpackage` (Core ML ML Program), `weight.bin` de 490 MB |
| Entrada | `frames` `[1, 2, 801, 2048]`, tramas de 2048 muestras sin ventana, hop 441, con padding reflectivo de 1024 |
| Salida | `recon` `[1, 2, 801, 2048]`, tramas IDFT ventaneadas de la voz |
| Frecuencia de muestreo | 44,1 kHz, estéreo |
| Requisito de plataforma | macOS 15 o superior, ejecución en GPU |

## Arquitectura y entrenamiento

El modelo base es un Mel-Band RoFormer, una variante de RoFormer orientada a separación de fuentes que aplica atención sobre bandas mel en lugar de sobre el espectrograma completo. Consta de 228 millones de parámetros y fue entrenado por Kimberley Jensen con el código de entrenamiento de ZFTurbo sobre la implementación BS-RoFormer de lucidrains. El checkpoint original se distribuye en PyTorch y este repositorio lo convierte a Core ML.

La conversión, basada en la receta de coreai-model-zoo de Daisuke Majima, reescribe el grafo para eliminar operaciones dinámicas: el scatter de promediado por bandas se convierte en una multiplicación matricial constante, la multiplicación por máscara compleja pasa a aritmética real, los ángulos rotatorios se fijan como constantes y la atención se delega en `scaled_dot_product_attention`. El trazado se realiza con `torch.jit.trace` y la exportación con coremltools 9.0 a un ML Program en float16. La fidelidad medida frente al modelo PyTorch en el fragmento de referencia es de coseno 0,9999984 para el grafo float32 reescrito y coseno 0,999946 (39,6 dB SDR) para el modelo Core ML float16.

## Capacidades

- Separación de la pista vocal de una mezcla musical estéreo a 44,1 kHz.
- Obtención de la instrumental por resta de la voz respecto a la mezcla original (responsabilidad del host).
- Procesamiento por fragmentos de 8 segundos con overlap-add a hop 441 y crossfades lineales entre fragmentos solapados al 50 %.
- STFT e ISTFT integradas en el grafo como multiplicaciones DFT constantes, incluida la ventana Hann periódica.
- Ejecución en GPU de Apple mediante Core ML, sin dependencia de PyTorch en inferencia.
- Incluye `golden_raw.f32` y `golden_vocals.f32` para autodiagnóstico del host.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto; es un modelo puramente audio-a-audio.

## Casos de uso

- Karaoke automático: se separa la voz de una canción y se reproduce la instrumental resultante de la resta, con la ventaja de que el pipeline completo corre on-device en un Mac sin enviar audio a la nube.
- Remezcla y edición musical: productores que necesitan aislar la voz para aplicar procesado (reverb, compresión, afinación) o sustituirla por otra toma, usando el modelo como primer paso del flujo.
- Limpieza de grabaciones: eliminación de voces de fondo o conversaciones en grabaciones de campo y vídeos, aprovechando el procesamiento por fragmentos de 8 s.
- Aplicaciones de karaoke para macOS: integración en apps nativas que llaman al `.mlpackage` desde Swift, con la referencia `VocalSeparator.swift` de slurper como guía de implementación.
- Preprocesado para transcripción: separar la voz antes de pasar el audio a un sistema ASR para mejorar la relación señal-ruido en entornos musicales.
- Creación de datasets de voz: extracción masiva de pistas vocales de un catálogo musical para entrenamiento o evaluación de modelos de audio, con licencia MIT que permite uso comercial.
- Investigación en separación de fuentes: banco de pruebas on-device para comparar la fidelidad de la conversión float16 frente al modelo PyTorch original mediante las métricas de coseno y SDR documentadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coseno frente a PyTorch, grafo float32 reescrito | 0,9999984 |
| Coseno frente a PyTorch, Core ML float16 | 0,999946 |
| SDR frente a PyTorch, Core ML float16 | 39,6 dB |

No se han publicado resultados de benchmarks estándar de separación de fuentes (SDR, SIR, SAR sobre MUSDB18 u otros) en la información disponible. Las cifras anteriores miden fidelidad de la conversión, no calidad absoluta de separación.

## Requisitos de hardware

- Peso del modelo: 490 MB en `weight.bin` float16; repo total de 0,5 GB.
- VRAM/unified memory estimada: no disponible con precisión; el modelo requiere al menos el espacio de los pesos más las activaciones de un fragmento de 8 s.
- Plataforma: macOS 15 o superior con GPU compatible con Core ML; se ejecuta en la GPU del sistema.
- GPU recomendadas: no disponible; cualquier Mac con macOS 15 y GPU soportada por Core ML debería poder ejecutarlo, incluidos chips Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple con macOS 15; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: Core ML nativo (`.mlpackage`), con un host Swift que gestione overlap-add y crossfades; la referencia es `Sources/SlurperKit/VocalSeparator.swift` del proyecto slurper.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| MelBandRoformer-Vocal-CoreML (este) | 228 M | `.mlpackage` float16 | macOS 15, GPU Apple | MIT | Conversión on-device con STFT integrada |
| KimberleyJSN/melbandroformer | 228 M | PyTorch | Multiplataforma (CPU/GPU) | MIT | Modelo base original, requiere PyTorch |
| mlboydaisuke/MelBandRoformer-Vocal-CoreAI | 228 M | Core AI | Apple (Core AI) | no disponible | Conversión previa; origen de `golden_raw.f32` |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo separa voces; no extrae batería, bajo u otros stems. La instrumental se obtiene por resta y puede arrastrar artefactos de la voz estimada.
- El procesamiento es por fragmentos de 8 s con crossfades; el host debe implementar correctamente el overlap-add, la división por la ventana al cuadrado y el recorte del padding para evitar discontinuidades.
- Requiere macOS 15 o superior y GPU compatible con Core ML; no funciona en versiones anteriores ni en plataformas no Apple.
- La precisión float16 introduce una desviación medible (coseno 0,999946, 39,6 dB SDR) frente al modelo PyTorch; para usos que exijan máxima fidelidad puede ser preferible el checkpoint original.
- No se han publicado evaluaciones de sesgo, robustez frente a géneros musicales concretos ni comportamiento con voces corales o instrumentos que ocupen el rango vocal.
- Riesgo de alucinación en el sentido de artefactos espectrales o voces fantasma en pasajes instrumentales; no hay datos publicados al respecto.
- La licencia MIT permite uso comercial, pero debe respetarse la atribución a los autores originales y a la receta de conversión (BSD-3-Clause de coreai-model-zoo).
- El repositorio tiene un uso muy bajo (21 descargas, 0 likes) y fue creado en septiembre de 2026; la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrevorJS/MelBandRoformer-Vocal-CoreML
- Modelo base: https://huggingface.co/KimberleyJSN/melbandroformer
- Proyecto slurper: https://github.com/TrevorS/slurper
- Receta de conversión coreai-model-zoo: https://github.com/john-rocky/coreai-model-zoo/tree/main/conversion/melband_roformer
- Conversión previa Core AI: https://huggingface.co/mlboydaisuke/MelBandRoformer-Vocal-CoreAI
