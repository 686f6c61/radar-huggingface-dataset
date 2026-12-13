# Stavion-Colquitt/Call_Denoiser_V4

## Resumen

Call Denoiser V4 es un supresor de ruido de voz en tiempo real desarrollado por Stavion-Colquitt, orientado a llamadas y reuniones. Se trata de un modelo causal de 988.000 parametros que opera a 16 kHz con una latencia algoritmica de 10 ms y un coste de CPU de 0,15 ms por bloque de 5 ms en ONNX Runtime. Es la cuarta iteracion de una familia de denoisers del mismo autor y la primera que supera a la entrada ruidosa en todas las metricas evaluadas sobre VoiceBank-DEMAND.

El modelo resuelve el problema de la supresion de ruido de fondo en comunicaciones de voz en tiempo real sobre hardware modesto: al ser causal y estar exportado a ONNX, puede ejecutarse en CPU con un factor de tiempo real de 0,03, lo que lo hace apto para integrarse en pipelines de telefonia o videoconferencia sin necesidad de GPU. Frente a las versiones anteriores (v2 y v3), reduce la latencia algoritmica de 200 ms a 10 ms y mejora simultaneamente la calidad de la senal.

La relevancia actual reside en que combina una huella computacional minima con un rendimiento que supera al estado ruidoso de entrada en PESQ, STOI y SI-SDR, algo que las versiones previas no lograban. El modelo se distribuye bajo licencia MIT y esta disponible en formato ONNX y como checkpoint de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no; red causal con STFT de ventana asimetrica, capa Linear, LayerNorm y GRU de 2 capas (256 unidades), mascara de magnitud sigmoide |
| Parametros totales | 988.000 (988k) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa bloques de 80 muestras (5 ms) con estado recurrente GRU de [2, 1, 256] |
| Tipos de cuantizacion | No disponible (el autor no documenta variantes cuantizadas) |
| Idiomas soportados | No disponible (procesamiento de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (`call_denoiser_v4.onnx`) y PyTorch (`call_denoiser_v4.pth`, pesos EMA en el paso 26.000) |

## Arquitectura y entrenamiento

La arquitectura es una red causal de supresion de ruido en el dominio espectral. Utiliza ventanas de analisis y sintesis asimetricas (Wang et al. 2021): ventana de analisis de 32 ms, ventana de sintesis de 10 ms y hop de 5 ms, con STFT de 257 bins. Por cada trama, la magnitud comprimida pasa por una capa Linear, una LayerNorm y una GRU de 2 capas con 256 unidades ocultas, que produce una mascara de magnitud sigmoide. La fase ruidosa se conserva sin modificar, ya que la version v3 demostro que una fase aprendida degradaba la calidad. El modelo es estrictamente causal, lo que permite el procesamiento en streaming con paridad practicamente exacta respecto al modo offline (108,3 dB de diferencia).

El entrenamiento se realizo durante 26.208 pasos con batch de 32 y segmentos de 4 segundos en una RTX 2060. La funcion de perdida combina perdida espectral comprimida (Braun y Tashev) y STFT multiresolucion, optimizada con AdamW, warmup y decaimiento coseno, con EMA de 0,999. Los datos de entrenamiento combinan el conjunto de entrenamiento de VoiceBank-DEMAND (11.572 enunciados, unas 9,4 h, 60% de los ejemplos, con los hablantes p226 y p287 reservados para desarrollo) y voz limpia de fullband del DNS Challenge (13.733 clips, unas 9,6 h, 40% de los ejemplos) mezclada al vuelo con ruido del DNS Challenge (8.000 clips, unas 20,5 h) a SNR entre -5 y 20 dB. Todo el audio se remuestreo a 16 kHz mono desde 48 kHz. El conjunto de test de VoiceBank-DEMAND (824 enunciados, 2 hablantes no vistos) se uso exclusivamente para evaluacion final.

## Capacidades

- Supresion de ruido de fondo en tiempo real sobre senal de voz mono a 16 kHz.
- Procesamiento causal en streaming con bloques de 80 muestras (5 ms) de entrada y salida.
- Modo offline de fichero completo mediante la funcion `process_file`.
- Paridad entre streaming y procesamiento offline (diferencia de 108,3 dB).
- Ejecucion en CPU con ONNX Runtime a un factor de tiempo real de 0,03.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido linguistico; opera sobre audio independientemente del idioma.
- No incluye modo thinking, vision ni audio de entrada mas alla del propio audio a denoisar.

## Casos de uso

- Llamadas VoIP y telefonia: el modelo procesa bloques de 5 ms con 10 ms de latencia algoritmica, lo que permite integrarlo en el camino de audio de una llamada sin anadir retardo perceptible.
- Videoconferencia y reuniones: su condicion de causal y su coste de 0,15 ms de CPU por bloque permiten ejecutarlo en el cliente o en el servidor sin GPU, filtrando ruido de fondo de micrófonos domesticos.
- Grabacion de voz para podcast o notas de voz: el modo offline (`process_file`) limpia una grabacion completa mono a 16 kHz antes de su publicacion o transcripcion.
- Preprocesado para ASR: al mejorar el SI-SDR de 8,45 a 17,21 dB, reduce el ruido de entrada a un motor de reconocimiento de voz y puede disminuir errores de transcripcion en entornos ruidosos.
- Integracion en pipelines de atencion al cliente: al ser ONNX y MIT, puede desplegarse en servidores de telefonia existentes sin licencias adicionales ni aceleradores.
- Herramientas de accesibilidad auditiva: la supresion de ruido en tiempo real sobre CPU de bajo coste permite limpiar el audio de entrada en aplicaciones de amplificacion o ayuda a la escucha.
- Sistemas embebidos y edge: con 988k parametros y ejecucion en CPU, cabe en dispositivos con recursos limitados donde no es viable un modelo grande.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test de VoiceBank-DEMAND (824 ficheros, 16 kHz), con el mejor checkpoint de desarrollo:

| Metrica | Entrada ruidosa | v2 | v3 | v4 |
|---|---|---|---|---|
| PESQ (WB) | 1,97 | 1,65 | 1,70 | 2,58 |
| STOI | 0,921 | 0,869 | 0,874 | 0,930 |
| SI-SDR (dB) | 8,45 | 13,36 | 13,17 | 17,21 |
| Latencia algoritmica | — | 200 ms | 200 ms | 10 ms |

Notas del autor: la paridad entre streaming y offline es de 108,3 dB; el coste de CPU por bloque de 5 ms en ONNX Runtime es de 0,15 ms (factor de tiempo real 0,03). El autor advierte que v1-v3 nunca vieron VoiceBank-DEMAND, mientras que v4 entrena con su split de entrenamiento (hablantes distintos del test), que es el protocolo estandar del benchmark y parte de la mejora.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para ejecucion en CPU. Con 988k parametros, la huella de memoria es minima (del orden de unos pocos MB en float32).
- GPU recomendadas: no requiere GPU. El entrenamiento se realizo en una RTX 2060; para inferencia no se documenta uso de GPU.
- Cabe en GPU de consumo: si, en cualquier GPU, aunque su uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (documentado por el autor), con el motor de streaming `stream.py`; el checkpoint PyTorch permite otros backends, pero no se documentan.
- Latencia y throughput: 10 ms de latencia algoritmica; 0,15 ms de CPU por bloque de 5 ms en ONNX Runtime (factor de tiempo real 0,03).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La unica comparacion documentada es interna, con las versiones previas del mismo autor (v2 y v3), recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Call Denoiser V4 | 988k | No aplica (streaming por bloques) | MIT | ONNX y PyTorch en Hugging Face |
| Call Denoiser v3 | No disponible | No aplica | No disponible | No disponible en la informacion |
| Call Denoiser v2 | No disponible | No aplica | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- Solo procesa audio mono a 16 kHz; es necesario remuestrear otras frecuencias antes de usarlo.
- Elimina ruido, no reverberacion; no esta disenado para desreverberar.
- SNR muy bajos (por debajo de -5 dB) y hablantes que compiten entre si quedan fuera del rango de entrenamiento.
- Los sesgos conocidos no estan documentados en la informacion disponible.
- Riesgo de artefactos o sobre-supresion en condiciones acusticas no representadas en el entrenamiento (por ejemplo, ruidos no presentes en DNS Challenge).
- Licencia MIT: permite uso comercial, pero se recomienda revisar las licencias de los datos de entrenamiento (VoiceBank-DEMAND es CC BY 4.0; DNS Challenge tiene licencias por fuente).
- El modelo fue construido con asistencia de IA (Claude, de Anthropic) para codigo y documentacion, segun declara el autor; las decisiones tecnicas y la evaluacion son del autor.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stavion-Colquitt/Call_Denoiser_V4
- Demo en vivo: https://huggingface.co/spaces/Stavion-Colquitt/Realtime_Denoisers
- Codigo y versiones anteriores en GitHub: https://github.com/Stavion-Colquitt/Audio_ML_Noise_Reduction
- Tablero del proyecto Real-Time Audio Denoisers: https://github.com/users/Stavion-Colquitt/projects/2
- DAW Vocal Denoiser v1: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser
- DAW Vocal Denoiser v1c: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1c
- DAW Vocal Denoiser v1b: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1b
- DAW Vocal Denoiser v1d: https://huggingface.co/Stavion-Colquitt/DAW_Vocal_Denoiser_v1d
- VoiceBank-DEMAND: https://datashare.ed.ac.uk/handle/10283/2791
- DNS Challenge: https://github.com/microsoft/DNS-Challenge
