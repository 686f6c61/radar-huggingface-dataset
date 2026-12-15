# semfence/pingo-ptbr-edge

## Resumen

Pingo-ptbr-edge es una edición ultraligera del modelo de síntesis de voz pingo-ptbr, desarrollada por semfence y orientada a microcontroladores como el ESP32-S3. El modelo completo cuenta con 379.814 parámetros, de los cuales 270.081 corresponden al modelo acústico (cuantizado a 4 bits) y 109.733 a un vocoder FARGAN reducido denominado xxs (int8, 107 KiB). Frente al pingo-ptbr original (1.086.678 parámetros, con un vocoder de 816.597 parámetros), el vocoder se reduce 7,4 veces y el coste computacional baja de unos 299 MMAC/s a aproximadamente 39,6 MMAC/s.

El modelo está diseñado para ejecutarse en C puro (solo libm), sin PyTorch ni red, y también dispone de implementaciones en PyTorch, MLX, JavaScript y WebAssembly. Genera voz sintética en portugués de Brasil con una calidad descrita por el autor como de "llamada telefónica", ligeramente metálica. Es relevante porque demuestra la viabilidad de síntesis de voz neuronal en hardware embebido con recursos muy limitados, aunque el propio autor advierte que el firmware, aunque compila para esp32s3, nunca se ha ejecutado en una placa real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico transformer + vocoder FARGAN reducido (xxs) |
| Parametros totales | 379.814 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por tokens de texto; límite de 64 tokens sin PSRAM, 256 con PSRAM) |
| Tipos de cuantizacion | Acústico: 4 bits (simétrica, por línea); vocoder: int8 |
| Idiomas soportados | Portugués de Brasil (pt-BR) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | C puro, PyTorch, MLX, JavaScript, WebAssembly |

## Arquitectura y entrenamiento

El modelo acústico (270.081 parámetros) transforma texto en características acústicas y se cuantiza a 4 bits mediante cuantización post-entrenamiento simétrica por línea (valores −7..7, escala float por línea, dos pesos por byte). Solo los pesos 2D se cuantizan; los vectores permanecen en float. El vocoder es un FARGAN reducido (xxs) con capas más estrechas (C=24, d1=32, d2=48, F=48, H1=48, H2=40, H3=40, S=40), entrenado desde cero con la receta de Opus: pérdida STFT multirresolución más 0,03 × coseno, AdamW y cuantización suave de 8 bits durante el entrenamiento. Se entrenó sobre 500.000 secuencias de habla sintética durante 45 épocas (mejor en la 38) en una RTX 3090 alquilada durante 133 minutos.

La cuantización a 4 bits del acústico produce un efecto medido: las duraciones previstas se acortan un 2,2% en total en 21 frases (12.286 frente a 12.560 cuadros del pingo-ptbr original), con variación por frase de −7% a +1%. En 5 bits las duraciones suben un 2-5%, en 6 bits caen ~1,5% y en 8 bits ±0,6%. El autor señala que la elección de 4 bits se hizo de oído, no por métrica objetiva. El vocoder xxs obtuvo una pérdida espectral de validación de 0,2656 en float y 0,2661 en int8 simulado, frente a 0,2814 del xs y 0,2487 del s; no obstante, el xxs se entrenó con el doble de datos que el xs, por lo que la comparación arquitectónica no es directa.

## Capacidades

- Síntesis de voz (text-to-speech) en portugués de Brasil a partir de texto.
- Generación de audio mediante vocoder FARGAN reducido con cuantización int8.
- Ejecución en C puro sin dependencias externas más allá de libm, sin PyTorch ni red.
- Implementaciones en PyTorch, MLX, JavaScript y WebAssembly además del runtime en C.
- Ejecución en microcontrolador ESP32-S3 (firmware compilado, no ejecutado en placa).
- Control de velocidad de habla mediante parámetro ajustable para compensar el acortamiento de duraciones.
- Soporte de PSRAM opcional para ampliar el límite de entrada de 64 a 256 tokens.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Síntesis de voz en dispositivos embebidos con ESP32-S3: el modelo cabe en 443-448 KB de firmware y 148-151 KB de RAM interna fija, lo que permite integrar avisos hablados en portugués de Brasil en dispositivos IoT sin conexión a red.
- Sistemas de megafonía y anuncios automáticos en transporte público o comercios: el modelo puede generar mensajes pregrabados o dinámicos en pt-BR con coste computacional de ~39,6 MMAC/s, adecuado para hardware de bajo consumo.
- Juguetes interactivos y dispositivos de asistencia: la ventana de contexto de hasta 256 tokens con PSRAM permite frases cortas de respuesta hablada en tiempo casi real si se cumple el presupuesto de cómputo.
- Prototipado de interfaces de voz en navegador: la implementación en JavaScript y WebAssembly permite probar la síntesis en cliente sin servidor, útil para demos y validación de UX.
- Investigación en TinyML de audio: el modelo sirve como referencia reproducible de síntesis neuronal en microcontroladores, con variantes s (262 mil parámetros, 90 MMAC/s) y xs (160 mil parámetros, 56 MMAC/s) para estudiar el compromiso tamaño-calidad.
- Generación de voz offline en aplicaciones de kiosco o punto de venta: al no requerir red ni PyTorch, el runtime en C puede integrarse en firmware de terminales con recursos limitados.
- Evaluación de cuantización en modelos de voz: las muestras comparativas de acústico en float, 8, 6, 5 y 4 bits y de vocoders xs frente a xxs permiten estudiar el impacto de la cuantización en calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER) en la información disponible. El autor proporciona métricas internas:

| Metrica | Valor |
|---|---|
| Perdida espectral validacion (vocoder xxs, float) | 0,2656 |
| Perdida espectral validacion (vocoder xxs, int8 simulado) | 0,2661 |
| Perdida espectral validacion (vocoder xs) | 0,2814 |
| Perdida espectral validacion (vocoder s) | 0,2487 |
| Coste vocoder xxs | ~39,6 MMAC/s |
| Coste vocoder xs | 56 MMAC/s |
| Coste vocoder s | 90 MMAC/s |
| Coste vocoder original pingo-ptbr | ~299 MMAC/s |
| Error rms relativo acustico C vs MLX | 0,0000% (30 tokens / 229 cuadros) |
| Error vocoder C float vs PyTorch | 1e-6 |
| Duraciones acustico 4 bits vs original | −2,2% en total (21 frases) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el objetivo principal (microcontrolador); en Mac o CPU el modelo cabe holgadamente en memoria, con pesos de 131 KiB (acústico 4 bits) y 107 KiB (vocoder int8).
- GPU recomendadas: no disponible; el entrenamiento del vocoder se realizó en una RTX 3090.
- Cabe en consumer GPU: sí, en cualquier GPU consumer; también en CPU y en ESP32-S3.
- Opciones de despliegue: C puro (solo libm), PyTorch, MLX, JavaScript, WebAssembly y firmware ESP-IDF para ESP32-S3.
- Latencia y throughput estimados: no medidos en ESP32-S3. La estimación del autor es de ~49 MMAC/s de trabajo por segundo de audio frente a un S3 a 240 MHz ejecutando bucles escalares, lo que sugiere que podría quedar por debajo de 1× tiempo real inicialmente. En Mac, el código en C coincide con la referencia MLX.
- Tamaño en ESP32-S3: firmware de 443 KB sin PSRAM (148 KB de RAM interna fija de 342 KB) y 448 KB con PSRAM (151 KB de RAM interna fija). Pico de RAM interna de trabajo estimado en ~50 KB en la frase de prueba (no medido en placa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pingo-ptbr-edge | 379.814 | 64-256 tokens | val_spect 0,2656 (vocoder xxs) | CC-BY-4.0 | Hugging Face |
| pingo-ptbr | 1.086.678 | no disponible | no disponible | no disponible | Hugging Face |
| pingo-ptbr-edge variante s | 262.000 | no disponible | val_spect 0,2487 | CC-BY-4.0 | En training/sizes.py |
| pingo-ptbr-edge variante xs | 160.000 | no disponible | val_spect 0,2814 | CC-BY-4.0 | En training/sizes.py |

No se dispone de datos de benchmarks de modelos TTS comparables externos en la información proporcionada.

## Limitaciones y advertencias

- El firmware compila para esp32s3 y el código en C coincide con la referencia en Mac, pero nunca se ha ejecutado en una placa real; no hay medidas de tiempo real, uso real de RAM ni WER en ESP32-S3.
- El factor de tiempo real en ESP32-S3 es una estimación no medida y podría quedar por debajo de 1× inicialmente.
- La calidad de voz es de "llamada telefónica", ligeramente metálica; la evaluación auditiva la realizó una sola persona (el autor), no un panel de oyentes.
- La cuantización a 4 bits acorta las duraciones previstas un 2,2% de media (hasta −7% por frase), lo que acelera el habla; el parámetro de velocidad puede compensarlo.
- La pérdida espectral no equivale a calidad percibida; la elección del vocoder xxs y de 4 bits se hizo de oído.
- El vocoder int8 con activaciones int8 diverge muestra a muestra de PyTorch por su naturaleza recursiva; se validó por rms y escucha, no por coincidencia exacta.
- Solo soporta portugués de Brasil; no hay capacidades multilingües.
- El límite de entrada es de 64 tokens sin PSRAM y 256 con PSRAM.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos exactos para productos derivados.
- No se han publicado métricas objetivas de calidad (WER, MOS) ni benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/semfence/pingo-ptbr-edge
- Modelo original pingo-ptbr: https://huggingface.co/semfence/pingo-ptbr
- Dataset de habla sintética: https://huggingface.co/datasets/semfence/ptbr-synthetic-speech
- Dataset de frases: https://huggingface.co/datasets/semfence/ptbr-sentences
- Muestras de audio: https://huggingface.co/semfence/pingo-ptbr-edge/resolve/main/samples/ola_semfence_edge.wav y https://huggingface.co/semfence/pingo-ptbr-edge/resolve/main/samples/startup_edge.wav
