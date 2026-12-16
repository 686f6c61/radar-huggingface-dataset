# Stavion-Colquitt/DAW_Vocal_Denoiser_v1e

## Resumen

DAW Vocal Denoiser v1e es un modelo de reduccion de ruido para voz cantada y hablada, disenado para integrarse en cadenas de produccion musical (DAW) con requisitos de baja latencia. Lo desarrolla Stavion-Colquitt como proyecto personal y lo publica en Hugging Face bajo licencia MIT, con el codigo fuente en GitHub. El problema que resuelve es la eliminacion de ruido en tiempo real sobre senales vocales, un caso especialmente exigente porque la voz cantada tiene caracteristicas armonicas y dinamicas distintas del habla convencional.

Tecnicamente es una red neuronal recurrente (GRU) de 2,51 millones de parametros que opera sobre ventanas de audio de 10 ms con un hop de 5 ms y 5 ms de lookahead, lo que da una latencia algoritmica de 15 ms. El modelo se distribuye en formato ONNX para inferencia en CPU y se evalua con metricas objetivas de calidad de senal (SI-SDR, SDR, PESQ-WB, ViSQOL y FAD-MERT) frente a versiones anteriores del mismo proyecto.

Su relevancia actual es acotada pero clara: demuestra que un modelo de menos de 3 millones de parametros puede alcanzar calidad perceptual competitiva en denoising vocal con latencia de 15 ms y un coste de CPU de 0,26-0,32 ms por bloque de 5 ms, lo que lo hace viable en cadenas de seguimiento en vivo. La model card documenta de forma transparente una fuga de datos de entrenamiento detectada a posteriori y su impacto medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente GRU (ancho 384) con procesamiento por tramas |
| Parametros totales | 2.514.435 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio por tramas; ventana de 10 ms, hop de 5 ms, 5 ms de lookahead) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (inferencia); entrenamiento en PyTorch |

## Arquitectura y entrenamiento

El modelo es una red recurrente con capas GRU de ancho 384 que procesa el audio en tramas cortas (ventanas de 10 ms con hop de 5 ms) y anade 5 ms de lookahead, lo que resulta en una latencia algoritmica total de 15 ms. Esta version v1e combina dos cambios introducidos en versiones previas: el modelo mas grande de v1b (GRU 384 frente a GRU 256) y el lookahead de 5 ms de v1d, sobre el conjunto de datos de v1c.

El entrenamiento se realizo durante 108.779 pasos (checkpoint publicado en el paso 103.000, con la menor perdida de validacion) en aproximadamente 9 horas sobre una RTX 4060, repartidas en cinco sesiones entre el 22 y el 23 de noviembre de 2026. Los datos de entrenamiento combinan un pool de habla (aproximadamente una cuarta parte del cual provenia de VocalSet) y grabaciones de voz del propio autor, con ruido del split de desarrollo mezclado a relaciones senal-ruido de 0 a 40 dB. La model card documenta una fuga de datos: unos 334 de los 360 archivos de los dos cantantes de test de VocalSet (female9, male11) acabaron en el lado de entrenamiento. El autor reentreno v1 sin esa copia y midio diferencias de -0,15 ± 0,24 dB en SI-SDR sobre cantantes de VocalSet y -0,12 ± 0,45 dB sobre su propia voz, sin evidencia medible de inflado de resultados, aunque reconoce las limitaciones de esa comprobacion (un solo reentrenamiento, una sola semilla, solo v1 reentrenado).

## Capacidades

- Reduccion de ruido en tiempo real sobre voz cantada y hablada, con latencia algoritmica de 15 ms.
- Procesamiento por tramas de 5 ms, adecuado para cadenas de audio en vivo.
- Preservacion de tomas limpias: 53,1 dB de SI-SDR en pass-through de audio limpio, el mejor valor de todas las versiones.
- Inferencia en CPU mediante ONNX Runtime con paridad frente a PyTorch de 107,5 dB en el motor de streaming.
- Factor de tiempo real de 0,05-0,07 en CPU de escritorio (0,26-0,32 ms por bloque de 5 ms).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling; es exclusivamente un modelo audio-a-audio.
- No se documenta soporte multilingue ni modo de pensamiento.

## Casos de uso

- Cadena de seguimiento vocal en directo: el modelo procesa bloques de 5 ms con 15 ms de latencia total, lo que permite insertarlo en una cadena de DAW o en un sistema de refuerzo sonoro en vivo sin introducir retardo perceptible para el interprete.
- Limpieza de pistas vocales grabadas: se aplica como efecto de audio-audio sobre pistas de voz cantada para reducir ruido de fondo de sala o de equipo antes de la mezcla, con la ventaja de que las tomas ya limpias apenas se modifican (53,1 dB de pass-through).
- Preprocesado para modelos de reconocimiento o transcripcion: al mejorar la relacion senal-ruido de la voz, sirve como etapa previa a sistemas de ASR o de analisis musical que degradan su precision con ruido.
- Produccion musical en equipos modestos: al ejecutarse en CPU con un coste de 0,26-0,32 ms por bloque, puede integrarse en estaciones de trabajo sin GPU dedicada, lo que reduce el coste de despliegue frente a modelos de denoising basados en redes grandes.
- Prototipado de plugins de audio: el formato ONNX y la licencia MIT permiten embeber el modelo en plugins o aplicaciones de escritorio sin restricciones de uso comercial.
- Evaluacion comparativa de tecnicas de denoising: el proyecto publica metricas pareadas (SI-SDR, SDR, PESQ-WB, ViSQOL, FAD-MERT) sobre el mismo conjunto de clips, lo que lo convierte en una referencia util para comparar arquitecturas recurrentes pequenas en tareas de enhancement vocal.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido (180 clips con ruido a 0-40 dB SNR mas 20 clips limpios de pass-through), ejecutados con el mismo motor de streaming para todas las versiones:

| Version | SI-SDR (dB) | SDR (dB) | PESQ-WB | ViSQOL | FAD-MERT (menor mejor) | Pass-through SI-SDR (dB) |
|---|---|---|---|---|---|---|
| Entrada con ruido | 19,04 | 19,02 | 2,37 | 3,53 | 1,732 | - |
| v1 | 22,95 | 23,70 | 3,05 | 3,97 | 0,419 | 45,6 |
| v1c | 23,27 | 23,85 | 3,03 | 3,98 | 0,485 | 51,1 |
| v1b (GRU 384) | 23,46 | 24,07 | 3,10 | 3,99 | 0,448 | 47,6 |
| v1d (5 ms lookahead) | 23,43 | 24,03 | 3,11 | 3,99 | 0,446 | 50,5 |
| v1e (GRU 384 + lookahead) | 23,45 | 24,08 | 3,12 | 4,00 | 0,445 | 53,1 |

Comparaciones pareadas de v1e frente a las versiones que combina (media ± IC del 95 %):

| Comparacion | SI-SDR (dB) | SDR (dB) | PESQ-WB | ViSQOL |
|---|---|---|---|---|
| v1e vs v1b (anade lookahead), 180 clips | -0,01 ± 0,21 | +0,01 ± 0,17 | +0,02 ± 0,02 | +0,00 ± 0,02 |
| v1e vs v1d (anade GRU 384), 180 clips | +0,01 ± 0,19 | +0,05 ± 0,17 | +0,02 ± 0,02 | +0,01 ± 0,02 |
| v1e vs v1d, voz del autor (86 clips) | -0,02 ± 0,20 | +0,07 ± 0,21 | +0,02 ± 0,02 | +0,01 ± 0,01 |
| v1e vs v1c (ambos cambios), 180 clips | +0,18 ± 0,22 | +0,23 ± 0,19 | +0,09 ± 0,02 | +0,02 ± 0,02 |

Segun el autor, los dos cambios no se suman en SI-SDR: v1e empata con v1b y v1d en precision de forma de onda (plateau en torno a 23,4-23,5 dB), pero mejora en metricas perceptuales (mejor PESQ, ViSQOL y MERT-MSE de todas las versiones) y en preservacion de audio limpio. En la voz del propio autor, v1e supera a v1 en +1,03 ± 0,50 dB de SI-SDR.

Propiedades de tiempo real:

| Propiedad | Valor |
|---|---|
| Latencia algoritmica | 15 ms (ventanas de 10 ms + un hop de 5 ms de lookahead) |
| CPU por bloque de 5 ms (ONNX Runtime, CPU de escritorio) | 0,26-0,32 ms (factor de tiempo real 0,05-0,07) |
| Paridad ONNX vs PyTorch (motor de streaming) | 107,5 dB |
| Parametros | 2.514.435 |

## Requisitos de hardware

- Inferencia en CPU: es el modo previsto; 0,26-0,32 ms por bloque de 5 ms en CPU de escritorio con ONNX Runtime, lo que equivale a un factor de tiempo real de 0,05-0,07.
- VRAM estimada: no disponible; el modelo esta pensado para ejecutarse en CPU y no se documentan requisitos de GPU para inferencia.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizo en una RTX 4060 durante unas 9 horas.
- Cabe en GPU consumer: si, en cualquier GPU consumer, dado el tamano de 2,51 millones de parametros, aunque no se publican medidas de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (formato distribuido); el codigo de entrenamiento y evaluacion esta en PyTorch.
- Latencia y throughput: latencia algoritmica de 15 ms; throughput no disponible de forma explicita, pero el factor de tiempo real de 0,05-0,07 implica capacidad de procesar aproximadamente 14-20 veces el audio en tiempo real en CPU de escritorio.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas frente a modelos de terceros. La unica comparativa documentada es interna, entre versiones del mismo proyecto (v1, v1b, v1c, v1d y v1e), cuyos datos se recogen en la seccion de benchmarks.

| Modelo | Parametros | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| DAW Vocal Denoiser v1e | 2.514.435 | 15 ms | MIT | ONNX en Hugging Face, codigo en GitHub |
| DAW Vocal Denoiser v1b | no disponible (GRU 384) | 10 ms | MIT | ONNX en Hugging Face |
| DAW Vocal Denoiser v1d | no disponible (GRU 256) | 15 ms | MIT | ONNX en Hugging Face |
| DAW Vocal Denoiser v1 | no disponible (GRU 256) | 10 ms | MIT | ONNX en Hugging Face |

## Limitaciones y advertencias

- Fuga de datos de entrenamiento: aproximadamente 334 de los 360 archivos de los dos cantantes de test de VocalSet (female9, male11) estuvieron en el lado de entrenamiento, por lo que la mitad de VocalSet del test retenido no era completamente no vista. El autor midio el impacto con un reentrenamiento (v1_clean) y no encontro evidencia medible de inflado, pero reconoce que un efecto pequeno no puede descartarse (un solo reentrenamiento, una sola semilla, solo v1 reentrenado, 17 de 180 clips con ruido sin puntuar).
- Las tablas de la model card mantienen los numeros originales sin corregir tras la auditoria.
- El modelo esta especializado en voz (cantada y hablada); no se documenta su comportamiento en otros tipos de senal de audio.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo opera sobre audio y no genera texto.
- Licencia MIT: permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright y la licencia.
- La model card declara que el proyecto se construyo con asistencia de IA (Claude, de Anthropic) para codigo y documentacion, con revision humana de todas las decisiones tecnicas.
- El modelo se encuentra en una fase temprana de publicacion (0 descargas y 0 likes en el momento de la consulta), por lo que no hay validacion independiente de terceros.
- El tamano del repositorio aparece como 0.0 GB en los metadatos, lo que no permite verificar el tamano real de los artefactos ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1e
- Codigo en GitHub (version v1e): https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser/tree/main/versions/v1e
- Repositorio principal en GitHub: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser
- Auditoria de la fuga de datos: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser#known-issue-a-training-data-leak-and-how-big-it-was
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/Stavion-Colquitt/Realtime_Denoisers
- Version v1: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser
- Version v1b: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1b
- Version v1c: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1c
- Version v1d: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1d
