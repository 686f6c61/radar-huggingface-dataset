# Stavion-Colquitt/DAW_Vocal_Denoiser

## Resumen

DAW Vocal Denoiser es un modelo de reduccion de ruido para voces cantadas en produccion musical, disenado para integrarse en el flujo de trabajo de una estacion de audio digital (DAW). Lo desarrolla Stavion-Colquitt, un autor individual, y esta publicado en Hugging Face con licencia MIT. El modelo resuelve un problema concreto: limpiar tomas de voz grabadas en home studio que arrastran ruido de sala, siseo, zumbido de red electrica y sangrado de auriculares, sin degradar las tomas ya limpias.

Tecnicamente es una red neuronal causal y de baja latencia que opera a 48 kHz en mono, con 1,25 millones de parametros y una latencia algoritmica de 10 ms. Usa ventanas de analisis/sintesis asimetricas, una GRU de dos capas y una mascara de magnitud, manteniendo la fase ruidosa original. Se distribuye en formato ONNX para inferencia en tiempo real y como checkpoint PyTorch para reentrenamiento.

Su relevancia radica en el equilibrio entre latencia muy baja (0,19 ms de CPU por bloque de 5 ms, factor de tiempo real 0,038) y calidad de mejora: en las pruebas del autor, mejora el SI-SDR en +3,91 dB y el PESQ en +0,68 sobre cantos con ruido. La model card documenta ademas una fuga de datos de entrenamiento detectada tras la publicacion y un reentrenamiento de control que no mostro diferencias medibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal causal con STFT de ventanas asimetricas, capa Linear, LayerNorm, GRU de 2 capas (256) y mascara de magnitud sigmoide |
| Parametros totales | 1,25 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesamiento por tramas de 5 ms con estado recurrente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (procesamiento de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (`daw_denoiser.onnx`) y PyTorch (`daw_denoiser.pth`) |

## Arquitectura y entrenamiento

El modelo procesa audio a 48 kHz mono mediante un motor de streaming con ventanas de analisis de 32 ms y sintesis de 10 ms, con salto de 5 ms. Las ventanas asimetricas (Wang et al. 2021) permiten resolucion frecuencial de ventana larga (bins de 31 Hz, suficiente para armonicos graves del canto) con la latencia de una ventana corta. Por cada trama de 5 ms: magnitud comprimida, capa Linear, LayerNorm, GRU de dos capas de 256 unidades y mascara de magnitud sigmoide. La fase ruidosa se conserva sin modificar.

El entrenamiento duro 108.773 pasos con lotes de 32 y segmentos de 4 s en una RTX 4060, con mejor checkpoint de validacion en el paso 77.000. La funcion de perdida combina perdida espectral comprimida (Braun y Tashev) y STFT multirresolucion, optimizada con AdamW, calentamiento y decaimiento coseno, y EMA de 0,999. Los datos limpios se reparten al 35 % tomas propias del autor, 35 % VocalSet y 30 % habla limpia de DNS Challenge, con mezcla de ruido al vuelo. El autor documento una fuga de datos: unos 334 de 360 archivos de los cantantes de test de VocalSet acabaron en entrenamiento; un reentrenamiento de control (`v1_clean`) mostro variaciones de -0,15 ± 0,24 dB en SI-SDR, sin evidencia de inflado de metricas.

## Capacidades

- Reduccion de ruido en tiempo real sobre voz cantada y hablada: ruido de sala, siseo, zumbido de red y sangrado de auriculares.
- Procesamiento causal por bloques de 240 muestras (5 ms de salto) con estado recurrente mantenido entre bloques.
- Preservacion de tomas limpias: SI-SDR de paso directo de 45,6 dB en tomas sin ruido.
- Inferencia en streaming y procesamiento offline de archivos completos mediante `process_file`.
- Paridad entre streaming y offline de 111,9 dB.
- No soporta tool calling, function calling, agentes, vision, audio generativo ni capacidades multilingues en el sentido de texto.

## Casos de uso

- Limpieza de pistas vocales en un DAW: el modelo se inserta como plugin o proceso externo en la cadena de una pista de voz y elimina ruido de fondo manteniendo la interpretacion intacta, gracias a su latencia de 10 ms compatible con monitorizacion.
- Grabacion casera con auriculares: el modelo esta entrenado especificamente para sangrado de auriculares simulado a partir de instrumentales propios, por lo que reduce la fuga del click o de la mezcla en la toma vocal.
- Postproduccion de podcasts y locuciones musicales: procesamiento offline de archivos completos con `process_file` para limpiar tomas antes de mezclar.
- Integracion en herramientas de audio en tiempo real: el ONNX con estado GRU explicito permite incrustarlo en aplicaciones nativas o web con ONNX Runtime sin dependencias de framework pesado.
- Preprocesado para otros modelos de audio: una toma limpia mejora la transcripcion, el analisis tonal o la sintesis de voz posterior.
- Investigacion en mejora de voz: el codigo, la receta de entrenamiento y los checkpoints estan publicos bajo MIT, lo que permite reproducir, reentrenar o adaptar el modelo a otros dominios de ruido.
- Demostracion A/B en vivo: el Space publico permite comparar el modelo con otras variantes del mismo autor antes de adoptarlo.

## Benchmarks y rendimiento

Cantos retenidos (una cancion propia y cantantes de VocalSet retenidos, con ruido de particion dev a 0-40 dB SNR, 200 elementos, motor de streaming):

| Metrica | Entrada ruidosa | Mejorada | Cambio |
|---|---|---|---|
| SI-SDR (dB) | 19,04 | 22,95 | +3,91 |
| PESQ (WB, a 16 kHz) | 2,37 | 3,05 | +0,68 |
| SI-SDR de paso directo (dB) | | 45,6 | tomas limpias practicamente intactas |

| Propiedad en tiempo real | Valor |
|---|---|
| Frecuencia de muestreo | 48 kHz mono |
| Latencia algoritmica | 10 ms (ventanas de 32 ms de analisis / 10 ms de sintesis, salto de 5 ms) |
| CPU por bloque de 5 ms (ONNX Runtime, CPU de escritorio) | 0,19 ms (factor de tiempo real 0,038) |
| Paridad streaming frente a offline | 111,9 dB |

No se han publicado resultados de benchmarks estandar de texto (MMLU, HumanEval, GSM8K) en la informacion disponible, por no ser aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es de 1,25 M de parametros y funciona en CPU, por lo que no requiere GPU para inferencia.
- GPU recomendadas: no necesarias para inferencia; el entrenamiento original se hizo en una RTX 4060.
- Cabe en cualquier GPU de consumo e incluso en CPU de escritorio: 0,19 ms de CPU por bloque de 5 ms con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime con el motor `stream.py` incluido; el checkpoint PyTorch permite reentrenamiento.
- Latencia y throughput: latencia algoritmica de 10 ms; factor de tiempo real de 0,038 en CPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Latencia | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| DAW Vocal Denoiser | 1,25 M | 10 ms | MIT | ONNX, PyTorch | Denoising causal de voz cantada en DAW |
| Variantes del mismo autor (v1b, v1c, v1d) | no disponible | 5 ms (v1d) | MIT | ONNX, PyTorch | Mismo enfoque con GRU mayor, mas datos propios o lookahead |
| Modelos de DNS Challenge | no disponible | variable | por modelo | variable | Supresion de ruido en habla, no especificos de canto |

No se dispone de datos comparativos con otros modelos de denoising vocal en la informacion proporcionada; las comparaciones cuantitativas con alternativas externas no estan disponibles.

## Limitaciones y advertencias

- Fuga de datos de entrenamiento documentada: parte de los cantantes de test de VocalSet estuvo en entrenamiento; el reentrenamiento de control no mostro diferencias medibles, pero solo se reentreno v1 y con una sola semilla.
- El modelo esta especializado en voz cantada y habla con ruido de home studio; su comportamiento con otros tipos de ruido o fuentes no esta documentado.
- Procesa audio mono a 48 kHz; no se documenta soporte de estereo ni de otras frecuencias de muestreo.
- No hay datos publicados sobre sesgos, alucinacion o comportamiento multilingue, por no ser un modelo de texto.
- La licencia MIT permite uso comercial, pero el autor advierte que las tomas propias de entrenamiento no se han publicado y que los datos de terceros (VocalSet, DNS Challenge) tienen sus propias licencias.
- El proyecto se construyo con asistencia de IA para codigo y documentacion, segun declara el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser
- Variante v1c: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1c
- Variante v1b: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1b
- Variante v1d: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1d
- Demo A/B en vivo: https://huggingface.co/spaces/Stavion-Colquitt/Realtime_Denoisers
- Repositorio GitHub: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser
- Auditoria de la fuga de datos: https://github.com/Stavion-Colquitt/Daw-Vocal-Denoiser#known-issue-a-training-data-leak-and-how-big-it-was
- Tablero del proyecto: https://github.com/users/Stavion-Colquitt/projects/2
- Dataset VocalSet: https://zenodo.org/records/1442513
- DNS Challenge: https://github.com/microsoft/DNS-Challenge
