# Stavion-Colquitt/DAW_Vocal_Denoiser_v1b

## Resumen

DAW Vocal Denoiser v1b es un modelo de reduccion de ruido y mejora de voz cantada disenado para integrarse en flujos de produccion musical (DAW). Lo desarrolla Stavion-Colquitt como una variante de su familia de denoisers causales en tiempo real, y se distribuye como modelo ONNX de 10,1 MB con licencia MIT. El modelo resuelve un problema concreto: limpiar tomas vocales ruidosas manteniendo la fase original y una latencia algorítmica de 10 ms, lo que permite su uso en monitorizacion y grabacion en directo.

Tecnicamente es una red recurrente (GRU) que opera sobre magnitud comprimida del espectrograma y predice una mascara sigmoide, conservando la fase ruidosa de entrada. La version v1b amplia la anchura de la GRU de 256 a 384 unidades (2.514.435 parametros) respecto a v1c, manteniendo la misma receta de datos y 108.779 pasos de entrenamiento. Es relevante porque demuestra que en esta arquitectura el aumento de capacidad aporta mejoras medibles en calidad percibida (PESQ) y en cantantes no vistos, a costa de duplicar el coste de CPU por bloque.

El modelo se publica junto a una auditoria transparente de una fuga de datos de entrenamiento detectada el 25 de noviembre de 2026 (una copia no dividida de VocalSet), con un reentrenamiento de control (`v1_clean`) que muestra que el efecto medido es inferior a 0,15 dB de SI-SDR y no altera las conclusiones principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (GRU) con mascara espectral; ventanas asimetricas de 32 ms de analisis / 10 ms de sintesis, hop de 5 ms |
| Parametros totales | 2.514.435 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesamiento por bloques de 5 ms en streaming) |
| Tipos de cuantizacion | no disponible (se distribuye un unico fichero ONNX de 10,1 MB) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (exportado desde PyTorch; el repositorio PyTorch esta en GitHub) |

## Arquitectura y entrenamiento

El modelo es un denoiser causal en dominio espectral. La entrada es la magnitud comprimida del espectrograma con ventana de analisis de 32 ms y ventana de sintesis de 10 ms, con hop de 5 ms; la red GRU de 384 unidades predice una mascara de magnitud con activacion sigmoide y la fase ruidosa se conserva sin modificar. Esta combinacion permite streaming estricto con 10 ms de latencia algorítmica y un coste de 0,47 ms de CPU por bloque de 5 ms en ONNX Runtime sobre CPU de escritorio (factor de tiempo real 0,094).

El entrenamiento parte de cero durante 108.779 pasos con AdamW y EMA 0,999, durante 7,7 horas en una RTX 5070 entre el 18 y el 19 de noviembre de 2026. Los datos son identicos a los de v1c: el dataset de v1 mas aproximadamente 202 minutos de canto del propio autor. El checkpoint publicado corresponde al paso 100.000 (menor perdida de validacion). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reduccion de ruido y mejora de voz cantada en tiempo real, con latencia algorítmica de 10 ms.
- Procesamiento causal en streaming por bloques de 5 ms, apto para monitorizacion en directo.
- Prediccion de mascara de magnitud manteniendo la fase original de la senal.
- Funcionamiento a 48 kHz segun la model card.
- Inferencia via ONNX Runtime en CPU con paridad numerica respecto a PyTorch de 113,0 dB en el motor de streaming.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de audio-to-audio especializado.
- No dispone de modo thinking ni de vision ni audio generativo.

## Casos de uso

- Limpieza de tomas vocales en produccion musical: el modelo se inserta en la cadena de un DAW para reducir ruido de fondo en grabaciones de voz cantada antes de la mezcla, conservando la fase y con una latencia que no obliga a renderizar offline.
- Monitorizacion durante la grabacion: con 10 ms de latencia y 0,47 ms de CPU por bloque, el cantante puede escuchar su voz denoised en tiempo real mientras graba, sin necesidad de hardware dedicado.
- Preprocesado para pipelines de transcripcion o analisis musical: la mejora de SI-SDR de +2,79 dB en el conjunto de desarrollo facilita etapas posteriores de reconocimiento o separacion.
- Limpieza de material de archivo: aplicable a grabaciones historicas o de campo con ruido estacionario, siempre que la senal objetivo sea voz.
- Herramienta ligera en plugins de audio: el fichero ONNX de 10,1 MB y su coste de CPU permiten empaquetarlo en plugins de escritorio o en aplicaciones de edicion sin GPU.
- Prototipado e investigacion en mejora de voz: al ser MIT y estar acompanado de codigo en GitHub, sirve como linea base reproducible para comparar arquitecturas recurrentes con lookahead (v1d) o mayor anchura (v1b).
- Integracion en demos web: existe un Space publico de demostracion en tiempo real que ilustra el despliegue del modelo en el navegador mediante ONNX.

## Benchmarks y rendimiento

Resultados sobre 180 clips ruidosos retenidos (86 de la voz del autor, 94 de cantantes de VocalSet) mas 20 clips limpios de pass-through, mezclados con ruido del split de desarrollo a 0-40 dB SNR:

| Version | SI-SDR (dB) | SDR (dB) | PESQ-WB | ViSQOL | FAD-MERT (menor mejor) | Pass-through SI-SDR (dB) |
|---|---|---|---|---|---|---|
| Entrada ruidosa | 19,04 | 19,02 | 2,37 | 3,53 | 1,732 | - |
| v1 | 22,95 | 23,70 | 3,05 | 3,97 | **0,419** | 45,6 |
| v1c | 23,27 | 23,85 | 3,03 | 3,98 | 0,485 | **51,1** |
| **v1b (GRU 384)** | **23,46** | **24,07** | 3,10 | **3,99** | 0,448 | 47,6 |
| v1d (5 ms lookahead) | 23,43 | 24,03 | **3,11** | **3,99** | 0,446 | 50,5 |

Comparacion pareada v1b frente a v1c (media ± IC 95 %):

| Clips | SI-SDR (dB) | SDR (dB) | PESQ-WB | ViSQOL |
|---|---|---|---|---|
| 180 clips totales | +0,19 ± 0,25 | +0,22 ± 0,22 | **+0,07 ± 0,02** | +0,01 ± 0,02 |
| Voz del autor (86) | -0,03 ± 0,45 | +0,08 ± 0,39 | **+0,08 ± 0,02** | **+0,02 ± 0,01** |
| Otros cantantes, VocalSet (94) | **+0,38 ± 0,24** | **+0,35 ± 0,23** | **+0,06 ± 0,02** | +0,01 ± 0,03 |

Ganancia de SI-SDR en el conjunto de desarrollo: +2,79 dB para v1b, frente a +2,39 dB de v1 y +2,57 dB de v1c.

## Requisitos de hardware

- Inferencia en CPU: 0,47 ms por bloque de 5 ms en ONNX Runtime sobre CPU de escritorio (factor de tiempo real 0,094); no requiere GPU.
- VRAM estimada: no aplica en el despliegue publicado (ONNX en CPU); no se documenta requisito de VRAM.
- GPU de entrenamiento: RTX 5070, 7,7 horas para 108.779 pasos.
- Cabe en cualquier GPU de consumo si se ejecuta la version PyTorch, dado el tamano de 2,5 M de parametros y 10,1 MB de pesos.
- Opciones de despliegue: ONNX Runtime (soporte documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 10 ms algorítmicos; throughput efectivo superior a 10 veces tiempo real en CPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Latencia algoritmica | SI-SDR (dB) | PESQ-WB | Licencia | Formato |
|---|---|---|---|---|---|---|
| DAW Vocal Denoiser v1b | 2,51 M | 10 ms | 23,46 | 3,10 | MIT | ONNX |
| DAW Vocal Denoiser v1c | 1,25 M | 10 ms | 23,27 | 3,03 | MIT | ONNX |
| DAW Vocal Denoiser v1d | 1,25 M | 15 ms | 23,43 | 3,11 | MIT | ONNX |
| DAW Vocal Denoiser v1 | 1,25 M | 10 ms | 22,95 | 3,05 | MIT | ONNX |

No se dispone en la informacion proporcionada de comparaciones con denoisers externos (por ejemplo, DNS-Challenge o modelos comerciales de restauracion de voz).

## Limitaciones y advertencias

- Fuga de datos de entrenamiento: una copia no dividida de VocalSet introdujo unos 334 de 360 ficheros de los dos cantantes de test (female9, male11) en el lado de entrenamiento; la mitad VocalSet del test no es totalmente no vista. El reentrenamiento de control (`v1_clean`) muestra un efecto de -0,15 ± 0,24 dB en SI-SDR, sin evidencia medible de inflado, pero solo se reentreno v1 y con una semilla.
- La auditoria de la fuga no cubre v1b a v1e; solo v1 fue reentrenado para el control.
- 17 de los 180 clips ruidosos no se puntuaron en la evaluacion.
- El modelo esta especializado en voz cantada y habla; no se documenta su comportamiento en otros tipos de senal (instrumentos, ambiente).
- El pass-through de material limpio degrada la senal (47,6 dB en v1b frente a 51,1 dB en v1c), por lo que conviene conmutar el procesado cuando la entrada ya es limpia.
- No se documentan sesgos demograficos ni de idioma, pero la evaluacion se limita a la voz del autor y a cantantes de VocalSet, lo que reduce la generalidad de las metricas.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- El modelo se entreno con asistencia de IA (Claude) para codigo y documentacion, segun declara el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1b
- Codigo y version v1b en GitHub: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser/tree/main/versions/v1b
- Auditoria de la fuga de datos: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser#known-issue-a-training-data-leak-and-how-big-it-was
- Demo en vivo (Space): https://huggingface.co/spaces/Stavion-Colquitt/Realtime_Denoisers
- Version v1: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser
- Version v1c: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1c
- Version v1d: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser/tree/main/versions/v1d
