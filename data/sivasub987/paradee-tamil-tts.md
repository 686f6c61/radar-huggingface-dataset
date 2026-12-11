# sivasub987/paradee-tamil-tts

## Resumen

Paradee Tamil TTS es un modelo de síntesis de voz (text-to-speech) en tamil, destilado a partir de Kokoro-82M-Tamil mediante la receta de destilación "half-wise" de Paradee. Lo desarrolla el usuario sivasub987 y su objetivo es ofrecer TTS en tamil de alta velocidad en CPU, sin necesidad de GPU ni de PyTorch en inferencia. El resultado es un modelo de solo 7,88 millones de parámetros que se exporta a un único fichero ONNX int8 de 8,49 MB.

La arquitectura sigue la forma Paradee 1.1: un lado de texto (TextStudent, 4,23 M de parámetros) que predice duraciones, F0, energía y características fonéticas por token IPA, y un decodificador (3,65 M) con una cabeza armónica SourceFilterHead2 que opera a 80 fps sin sobremuestreo. La salida es mono a 24 kHz.

Su relevancia radica en la eficiencia: alcanza entre 27 y 32 veces tiempo real en un solo hilo de CPU, lo que lo hace apto para despliegue en dispositivos sin acelerador. La licencia es Apache 2.0 y el modelo está entrenado exclusivamente para tamil (código `ta`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Paradee 1.1 (TextStudent + VDecoder con SourceFilterHead2), destilada de Kokoro-82M |
| Parámetros totales | 7,88 M (4,23 M lado texto + 3,65 M decodificador) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (fonemas por llamada recomendados: menos de ~400) |
| Tipos de cuantización | int8 (pesos) + fp16 (vectores) en grafo; también fp32 |
| Idiomas soportados | tamil (`ta`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`paradee_int8.onnx`, `paradee.onnx`) y PyTorch `.pt` |

## Arquitectura y entrenamiento

El modelo es una destilación a nivel de secuencia en dos mitades ("half-wise") del profesor Kokoro-82M-Tamil. El lado de texto replica componentes de Kokoro (CustomAlbert, ProsodyPredictor y TextEncoder) con anchuras reducidas: hidden de 256 y 6 capas, más una proyección MLP de 2 capas al espacio asr de 512 dimensiones del profesor, y un vector de estilo aprendido. Este lado predice duraciones, F0, energía y características fonéticas por token IPA. El decodificador combina el tronco AdaIN del decodificador A con la cabeza SourceFilterHead2, que construye un banco de senos a partir de F0 (con fase bloqueada por construcción), ganancia y fase armónicas suaves en 80 puntos espaciados en mel, un desplazamiento de pulso por trama, ruido plano y pulsado por tono, y una ruta de ruido de ráfaga de ventana corta. La rejilla de tramas es de 600 muestras (40 fps) para características y F0 con saltos de 300 muestras (80 fps).

El entrenamiento se realizó en Modal (A10G/L4) siguiendo el calendario de Paradee. Se usaron 12.000 frases de Wikipedia en tamil (500 reservadas) para generar 20,71 horas de audio del profesor con todos los intermedios guardados en 23 fragmentos. Tras un re-render canónico con semillas fijas por frase, el lado de texto se entrenó 8.000 pasos (MAE de duración de 0,139 tramas en reserva), el decodificador A 50.000 pasos con etapas GAN, y la cabeza v1.1 40.000 pasos con `--harm-weight 2 --mod-weight 5 --fine-stft` y GAN posterior. La exportación verificó la cabeza contra PyTorch con una diferencia máxima de 1,9e-07.

## Capacidades

- Síntesis de voz en tamil a partir de texto en escritura tamil, con salida mono a 24 kHz.
- Conversión de grafemas a fonemas (G2P) mediante espeak-ng en tamil, con normalización a un vocabulario IPA de 178 identificadores.
- Control de velocidad mediante el parámetro `speed` de la sesión ONNX.
- Una única voz femenina (`ta_female`, heredada del profesor).
- Inferencia sin GPU y sin PyTorch, solo con ONNX Runtime.
- No soporta tool calling, agentes, visión ni audio de entrada.
- No soporta multilingüismo: únicamente tamil.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Lectura de noticias y artículos en tamil: el modelo convierte texto de Wikipedia o prensa en audio a 24 kHz en tiempo real sobre CPU, adecuado para servicios de lectura por voz en servidores sin GPU.
- Asistentes de voz en dispositivos embebidos: con 8,49 MB en int8 y 27-32× tiempo real en un hilo, cabe en Raspberry Pi o móviles para respuestas habladas en tamil sin conexión.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla que necesiten sintetizar contenido tamil de forma local y con baja latencia.
- Audiolibros y contenido educativo: generación por lotes de narraciones en tamil a partir de textos largos, troceando el texto para mantener los fonemas por debajo de ~400 por llamada.
- Sistemas de anuncios y avisos automatizados: síntesis de mensajes cortos en tamil en centralitas o aplicaciones de mensajería, con control de velocidad para adaptarse al contexto.
- Pruebas de integración en pipelines de CI: validación de G2P y de la salida ONNX con `04_eval.py` (CER frente a IndicConformer) antes de desplegar actualizaciones del modelo.

## Benchmarks y rendimiento

Evaluación en reserva con las mismas frases para profesor y alumno:

| Métrica | Profesor (Kokoro-82M-Tamil, 82 M) | Este alumno (7,88 M int8) |
|---|---:|---:|
| Tamaño de fichero | 327 MB (fp32 .pth) | 8,49 MB |
| Velocidad, 1 hilo de CPU | ~3-8× tiempo real | 27-32× tiempo real |
| Periodicidad (prueba, 3 clips) | 0,74 | 0,77 |
| Energía armónica/ruido 2-4 kHz | 1,84 dB | 2,06 dB |
| Duración media en clips reservados | 5,95 s | 5,93 s |

No se ha realizado aún un estudio de CER ni de MOS por escucha; los scripts `04_eval.py` y `06_listening_test.py` están incluidos para ello.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa 8,49 MB en memoria y el fp32 34,8 MB.
- GPU recomendadas: no necesarias; el entrenamiento usó A10G y L4, pero la inferencia está pensada para CPU.
- Cabe en cualquier GPU de consumo y en CPU de un solo núcleo; también en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27-32× tiempo real en un hilo de CPU; requiere espeak-ng para el G2P en tamil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paradee Tamil TTS (este) | 7,88 M | no disponible | 27-32× RT en 1 hilo CPU | Apache 2.0 | ONNX en HF |
| Kokoro-82M-Tamil (profesor) | 82 M | no disponible | ~3-8× RT en 1 hilo CPU | no disponible en la información | PyTorch en HF |
| Kokoro-82M (base) | 82 M | no disponible | no disponible | Apache 2.0 | HF |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en tamil en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta tamil; no hay capacidades multilingües.
- Una única voz femenina, sin control de hablante.
- No se ha realizado estudio de CER ni de MOS; la calidad perceptual no está validada formalmente.
- El texto debe trocearse para que los fonemas queden por debajo de ~400 por llamada; textos largos requieren segmentación manual.
- El checkpoint del profesor cargado con `pip install kokoro` produce audio estático por incompatibilidad de parametrización (`original0/1` frente a `weight_g/weight_v`); el ONNX exportado no se ve afectado, pero la reproducibilidad del profesor requiere remapeo.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero la síntesis puede producir artefactos en fonemas fuera del vocabulario o en texto no tamil.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset Rasa y del modelo profesor.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sivasub987/paradee-tamil-tts
- Modelo profesor: https://huggingface.co/ragunath-ravi/Kokoro-82M-Tamil
- Modelo base Kokoro: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio Paradee: https://github.com/sahilmahendrakar/paradee
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Paper de referencia (arXiv 2306.07691): https://arxiv.org/abs/2306.07691
