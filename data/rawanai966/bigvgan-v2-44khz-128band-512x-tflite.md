# rawanai966/BigVGAN-v2-44khz-128band-512x-TFLite

## Resumen
BigVGAN v2 44 kHz 128 band 512x - TFLite es una conversión a TensorFlow Lite del generador de voz neuronal (vocoder) de NVIDIA BigVGAN v2, publicado por el usuario rawanai966 el 27 de diciembre de 2026. Se trata de una compilación para servir como referencia ni más ni menos: un modelo que recibe un espectrograma mel de 128 bandas y devuelve una forma de onda a 44,1 kHz. El modelo original lo desarrollan Sang-gil Lee, Wei Ping, Boris Ginsburg, Bryan Catanzaro y Sungroh Yoon, con paper arXiv:2206.04658 y repositorio en NVIDIA/BigVGAN.

La conversión no modifica los pesos: no hay cuantización, no hay fine-tuning ni reentrenamiento. El único cambio respecto del ONNX de origen es el formato, y la fidelidad numérica es muy alta: 105,2 dB SI-SDR en canto y 99,2 dB en habla frente a la gráfica float32 de ONNX, con una diferencia máxima de muestra de 1,18e-05. Es interesante para desarrolladores que necesiten verificar el comportamiento de su propia conversión de vocoder o comparar motores de inferencia. No es un artefacto adecuado para despliegues reales en producción.

Es relevante ahora porque la comunidad `tflite`/`litert` está migrando modelos de audio a móviles y el vocoder suele ser la pieza más costosa de convertir. BigVGAN v2 con 122,2 millones de parámetros y 24.222 nodos `TRANSPOSE_CONV` en la gráfica convertida sirve como banco de pruebas de herramientas de conversión, pero su rendimiento de 9 a 24 veces más lento que tiempo real limita por completo su utilidad práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BigVGAN (generador transconvolucional con activaciones Snake, multi-periodo y anti-aliasing); vocoder |
| Parametros totales | 122.152.752 (float32 en el checkpoint de origen) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventana fija de 256 frames de mel (2,97 s de audio por ventana) |
| Tipos de cuantizacion | Sin cuantizar; solo float32 |
| Idiomas soportados | No disponible (depende del modelo TTS que genere el mel) |
| Licencia | MIT (Copyright 2024 NVIDIA CORPORATION) |
| Formato de pesos | TFLite (.tflite), float32, entrada `mel` `[1, 128, 256]`, salida `waveform` `[1, 1, 131072]` |

## Arquitectura y entrenamiento
BigVGAN v2 es un vocoder neuronal universal que transforma espectrogramas mel en formas de onda. La arquitectura del generador emplea bloques de upsampling por transconvolución con activaciones Snake periódicas y filtros anti-aliasing, y está entrenada a gran escala para generalizar a dominios muy variados (voz, canto, música). El modelo original de NVIDIA se publicó en el paper "BigVGAN: A Universal Neural Vocoder with Large-Scale Training" (arXiv:2206.04658). No se detalla en la información disponible el número exacto de tokens de audio, composición del dataset ni si hubo etapas de RLHF o DPO, aunque el entrenamiento a gran escala es el núcleo de la contribución del paper.

Esta publicación no aporta entrenamiento nueva: es una conversión del checkpoint `bigvgan_generator.pt` (489.041.291 bytes, SHA-256 `d9fe7ec6...dccd357`) al formato TFLite mediante `onnx2tf` 2.6.9 con backend `flatbuffer_direct`, TensorFlow 2.21.0, onnx 1.20.1 y `ai-edge-litert`. Se preparó el grafo con `onnxsim` contra la entrada fija de 256 frames, lo que reduce el grafo de 9.931 a 2.164 nodos. La conversión no introduce operaciones personalizadas, pero descompone cada convolución transpuesta en piezas por grupo, generando 24.222 nodos `TRANSPOSE_CONV`, lo que constituye la causa principal de su lentitud.

## Capacidades
- Generación de audio a partir de espectrogramas mel de 128 bandas a 44,1 kHz (vocoder).
- Reconstrucción fiel de voz y de canto, con fidelidad numérica verificada frente a la gráfica ONNX float32: 105,2 dB SI-SDR en canto y 99,2 dB en habla.
- Compatibilidad con el pipeline `audio-to-audio` de Hugging Face.
- No soporta tool calling, function calling ni uso como agente.
- No soporta razonamiento multi-paso, instrucciones en lenguaje natural ni diálogo.
- No incluye capacidades multilingües propias: la salida depende por completo del modelo que genere el mel de entrada.
- No dispone de modo thinking ni de procesamiento de texto; es exclusivamente un módulo de síntesis de audio.

## Casos de uso
- Verificación de conversiones propias: usar este TFLite como línea base numérica (105 dB SI-SDR frente a ONNX) al validar la exactitud de una conversión propia de vocodores de audio a TFLite o LiteRT.
- Comparación de motores de inferencia: medir el comportamiento de `ai-edge-litert` frente a `onnxruntime` sobre el mismo mel y cuantificar diferencias de cordura numérica en un pipeline de CI.
- Pruebas de integración en el grafo de conversión: validar que las herramientas `onnx2tf` y `onnxsim` producen grafos ejecutables sin operaciones personalizadas antes de abordar la exportación cuantizada.
- Prototipado offline de sistemas TTS: generar formas de onda 44,1 kHz en un entorno controlado (por ejemplo, un cuaderno de Kaggle) para escuchar el resultado de variantes del mel sin depender de GPU.
- Referencia para optimizaciones de grafo: investigar la fusión de los 24.222 nodos `TRANSPOSE_CONV` y desarrollar reglas de plegado que reduzcan la latencia en futuras compilaciones.
- Reproducción de resultados: ejecutar `example.py` con un wav a 44,1 kHz para replicar las mediciones publicadas en `verification.json` y disponer de un caso de regresión reproducible.
- Docencia e investigación: ilustrar la cadena mel → vocoder y las dificultades de portar transconvoluciones agrupadas a entornos de ejecución móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad objetiva (MOS, FAD, PESQ) en la información disponible. La model card sí aporta mediciones de **fidelidad numérica** y de **latencia**:

| Audio | Ventana | SI-SDR vs ONNX float32 | Diferencia máxima absoluta | Correlación | Log-mel L1 |
|---|---|---|---|---|---|
| Canto | 131.072 muestras | 105,2 dB | 4,37e-06 | 0,99999999998 | 2,53e-05 |
| Habla | 131.072 muestras | 99,2 dB | 1,18e-05 | 0,99999999994 | 1,06e-05 |

| Condición | Tiempo para generar 2,97 s de audio | Factor vs tiempo real |
|---|---|---|
| 4 hilos de CPU, sin delegado | 81 s | ~27x más lento |
| 4 hilos de CPU, con delegado XNNPACK | 28 s | ~9,4x más lento |

## Requisitos de hardware
- VRAM estimada: no aplica (ejecución en CPU); el fichero TFLite ocupa 509.244.668 bytes (unos 486 MiB), por lo que necesita aproximadamente 0,5 GB de RAM/VRAM si se coloca en GPU.
- GPU recomendadas: no disponible; las mediciones publicadas son en CPU con cuatro hilos.
- Cabe en GPUs de consumo por tamaño (por ejemplo, RTX 4090 o superiores), pero no hay datos publicados de rendimiento en GPU ni delegados GPU probados.
- Opciones de despliegue: `ai-edge-litert` (TFLite) con o sin delegado XNNPACK; el formato ONNX de origen admite `onnxruntime` (1.26.0 en las pruebas).
- Latencia y throughput: 81 s por 2,97 s de audio en 4 hilos sin delegado; 28 s con XNNPACK en las mismas condiciones; es decir, entre 9 y 24 veces más lento que tiempo real. No es apto para síntesis en tiempo real ni en móvil.

## Comparativa con modelos similares

| Modelo | Formato | Parámetros | Escala | Fidelidad / rendimiento | Licencia |
|---|---|---|---|---|---|
| Este fichero (BigVGAN v2 44 kHz 128 band 512x) | TFLite float32 | 122,2 M | 44,1 kHz | 105,2 dB SI-SDR frente a ONNX; 28-81 s por 2,97 s | MIT |
| `rawanai966/BigVGAN-v2-44khz-128band-512x-ONNX` | ONNX float32 | 122,2 M | 44,1 kHz | Gráfica de referencia; el TFLite se compara contra él | MIT |
| `nvidia/bigvgan_v2_44khz_128band_512x` (original) | PyTorch | 122,2 M | 44,1 kHz | Modelo de origen sin convertir | MIT |
| HiFi-GAN (vocoder clásico) | PyTorch | Del orden de decenas de M | 22,05 kHz típico | No disponible | MIT |

Los tres primeros son el mismo modelo en distinto formato; HiFi-GAN se cita como alternativa de vocoder de menor resolución, aunque no hay datos de esta publicación para compararlo en calidad.

## Limitaciones y advertencias
- **Es una referencia de corrección, no un artefacto de despliegue.** La propia model card lo indica: si se necesita un vocoder para un móvil, este fichero no es la solución por su latencia (9 a 24 veces más lento que tiempo real).
- **Ventana fija de 256 frames** de mel (2,97 s de audio). La gráfica no acepta otras longitudes en esta compilación.
- **Solo float32.** No hay variantes cuantizadas en este repositorio; el autor menciona una variante con pesos int8 que no se publica aquí.
- **24.222 nodos `TRANSPOSE_CONV`** sin fusión, que dominan el coste computacional.
- **Dependencia total del modelo de TTS.** El vocoder no genera contenido ni decide el habla: la calidad percibida y la naturalidad dependen de cómo se elabore el mel de entrada.
- **Riesgo de artefactos en condiciones fuera de dominio.** Los datos publicados solo cubren canto y habla; no hay mediciones en música general, ruido ambiente ni voces infantiles o muy agudas.
- **Sin datos de sesgo.** No se ha analizado sesgo de género, dialecto o hablante en esta conversión; el comportamiento hereda el del vocoder original de NVIDIA.
- **Alucinación en el sentido estricto** no aplica (no es un modelo generativo de texto), pero sí es posible que aparezcan artefactos auditivos en entradas fuera de la distribución.
- **Licencia MIT**: uso comercial permitido con atribución. No hay restricciones adicionales documentadas más allá de conservar el texto de LICENSE de NVIDIA.
- No hay información sobre rendimiento en GPU ni en dispositivos Android específicos; las mediciones son exclusivamente en CPU.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rawanai966/BigVGAN-v2-44khz-128band-512x-TFLite
- Repositorio ONNX del mismo autor: https://huggingface.co/rawanai966/BigVGAN-v2-44khz-128band-512x-ONNX
- Checkpoint original de NVIDIA: https://huggingface.co/nvidia/bigvgan_v2_44khz_128band_512x
- Paper: https://arxiv.org/abs/2206.04658
- Código upstream: https://github.com/NVIDIA/BigVGAN
- Licencia MIT del upstream: https://github.com/NVIDIA/BigVGAN/blob/main/LICENSE
- Archivos del repositorio: `bigvgan_v2_44khz_128band_512x_float32_256frames.tflite`, `convert.py`, `example.py`, `verification.json`, `config.json`, `LICENSE`, `README.txt`, `SHA256SUMS.txt`
