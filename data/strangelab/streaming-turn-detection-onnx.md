# strangelab/streaming-turn-detection-onnx

## Resumen

Streaming turn detection for ONNX Runtime es una exportación a ONNX del modelo `p99lab/turn-1-mini`, publicada por strangelab, que detecta el final de turno, las interrupciones y la actividad de voz a partir de canales de audio sincronizados a 16 kHz. El modelo original es una red neuronal orientada a agentes de voz conversacionales: consume dos flujos simultáneos (habitualmente el micrófono del usuario y la reproducción del agente) y emite puntuaciones de 20 ms por canal que, combinadas con reglas de decisión, determinan cuándo el agente debe responder o cuándo ha sido interrumpido.

La relevancia de esta versión concreta es la ingeniería de despliegue: elimina la dependencia de PyTorch y ejecuta los grafos en CPU mediante ONNX Runtime. Los grafos FP32 ocupan 21,55 MB en total, lo que permite integrar la detección de turno en entornos ligeros, contenedores pequeños y despliegues de borde donde instalar PyTorch resulta costoso o inviable.

El autor declara una comparación de paridad sobre 46.752 decisiones de salida en diálogos reales y reuniones con habla solapada: todas las decisiones de umbral probadas coincidieron con el runtime PyTorch original, con una diferencia máxima de probabilidad absoluta de 0,0001171. La precisión en dominios nuevos queda explícitamente sin medir. El modelo solo declara soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en streaming exportada a ONNX (dos grafos: `encode` y `decide`); arquitectura interna del modelo base no detallada |
| Parametros totales | No disponible (los grafos FP32 suman 21,55 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica; ventana de historial configurable (`history_samples`) y `rest_lags` definidos en `config.json` |
| Tipos de cuantizacion | Solo FP32 en esta publicacion (el modelo base aparece etiquetado como quantized) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`), mas `config.json`, `frontend.npz` (ventana y banco de filtros) |
| Entrada de audio | 16 kHz, mono por canal, pasos de 160 ms que generan ocho puntuaciones de 20 ms por canal |
| Canales | 1 (mono) o 2 (multicanal sincronizado) |
| Readouts soportados | 0, 2 y 3 |
| Runtime | ONNX Runtime, CPUExecutionProvider, sin PyTorch |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base `p99lab/turn-1-mini`; la model card se centra en el proceso de exportación y en el contrato de inferencia. Lo que sí se detalla es la estructura del pipeline: dos sesiones de ONNX Runtime, `encode.onnx` (que mantiene estado recurrente entre pasos, con tensores de estado inicializados a ceros según `state_shapes`) y `decide.onnx` (que produce las decisiones a partir de las representaciones codificadas). El frontend es explícito y reproducible: ventana y banco de filtros en `frontend.npz`, hop de 160 muestras, FFT real sobre ventanas solapadas, energía por banda, compresión logarítmica `(log(energy)+10)/5` y un filtro paso bajo opcional mediante remuestreo polifásico.

El flujo de streaming procesa bloques de 160 ms y emite ocho puntuaciones de 20 ms por canal. El estado recurrente del codificador y el historial del canal par (peer-channel history) se mantienen entre llamadas, de modo que el modelo puede operar en tiempo real sobre audio continuo. Un paso parcial final queda en búfer hasta completarse. No se proporcionan datos sobre el corpus de entrenamiento, el número de tokens o muestras, ni si hubo ajuste por RLHF o DPO.

La innovación destacable es la verificación de paridad numérica entre la exportación ONNX y el runtime PyTorch original sobre 46.752 decisiones, con coincidencia total en los umbrales probados y una desviación máxima de 1,171e-4 en probabilidad. El autor también reporta que el entorno Python limpio ocupa un 73 % menos de disco que el entorno PyTorch equivalente en un Mac con Apple Silicon, con Python 3.12 y dependencias fijadas (`onnxruntime==1.32.0`, `numpy==2.5.5`, `scipy==1.18.1`, `soundfile==0.14.0`, `huggingface-hub==2.4.0`).

## Capacidades

- Deteccion de final de turno (end-of-turn) a partir de audio sincronizado de dos canales.
- Deteccion de interrupciones del usuario sobre la reproduccion del agente.
- Deteccion de actividad de voz (VAD) con resolucion de 20 ms por canal.
- Modo mono para un unico hablante y modo multical para hablante mas senal de reproduccion.
- Streaming con estado: llamada unica a `model.stream(channels=N)` y empuje de bloques sincronizados con `stream.push([canal_0, canal_1])`.
- Inferencia en CPU sin PyTorch, apta para entornos con dependencias minimas.
- Soporte de tres readouts (0, 2 y 3) seleccionables segun el escenario.
- Capacidades multilingues: no disponibles; solo ingles declarado.
- Tool calling, function calling, agentes multi-paso, vision, audio generativo o modo thinking: no disponibles, fuera del alcance del modelo.

## Casos de uso

- Agentes de voz conversacionales en produccion: el modelo decide cuando el usuario ha terminado de hablar, permitiendo al agente responder sin esperas artificiales ni cortes prematuros. La resolucion de 20 ms y el procesamiento por bloques de 160 ms encajan con bucles de dialogo en tiempo real.
- Deteccion de interrupciones (barge-in): con el canal de reproduccion del agente como segunda entrada, el sistema detecta cuando el usuario empieza a hablar por encima de la respuesta y puede pausar la sintesis de voz de inmediato.
- Centros de atencion telefonicos automatizados: integrado en un pipeline de telefonia sobre CPU, el modelo aporta deteccion de turno sin necesidad de GPU ni de PyTorch, reduciendo el coste por sesion concurrente.
- Transcripcion de reuniones con habla solapada: el ejemplo de la model card usa pistas de auricular del AMI Meeting Corpus para segmentar turnos en grabaciones multihablante; el historial de canal par ayuda a desambiguar solapamientos.
- Despliegue en el borde y dispositivos embebidos: los 21,55 MB de grafos FP32 y la ausencia de PyTorch permiten ejecutar la deteccion de turno en contenedores pequenos, Raspberry Pi o portatiles modestos con ONNX Runtime.
- Preprocesado para sistemas ASR y diarizacion: las puntuaciones de actividad de voz por canal pueden alimentar un segmentador previo que recorte silencios antes de enviar audio a un modelo de reconocimiento de voz, reduciendo coste de inferencia.
- Evaluacion y regresion de agentes de voz: al ser determinista en CPU y reproducible con dependencias fijadas, sirve como componente estable en pruebas automatizadas de sistemas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la paridad de conversion: 46.752 decisiones de salida comparadas con el runtime PyTorch original, con coincidencia total en los umbrales probados y una diferencia maxima de probabilidad absoluta de 0,0001171. La precision en dominios nuevos no se ha medido.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU mediante ONNX Runtime.
- Memoria RAM estimada: el paquete de pesos ocupa 21,55 MB en FP32, mas el estado recurrente y el bufer de historial; el consumo total es de decenas de MB, no disponible con precision.
- GPU: no necesaria. El autor no reporta soporte de CUDAExecutionProvider ni de otros proveedores de aceleracion.
- Consumer GPU: irrelevante para este modelo; funciona en cualquier CPU x86-64 o ARM.
- Despliegue: ONNX Runtime con `CPUExecutionProvider`, hilos configurables mediante `intra_op_num_threads` (por defecto 1) e `inter_op_num_threads` fijado a 1.
- Dependencias: Python 3.12, `onnxruntime==1.32.0`, `numpy==2.5.5`, `scipy==1.18.1`, `soundfile==0.14.0`, `huggingface-hub==2.4.0`.
- Latencia y throughput: no disponibles. El diseno procesa pasos de 160 ms que generan ocho puntuaciones de 20 ms por canal, lo que sugiere operacion en tiempo real en CPU, pero no se publican cifras de latencia.
- Almacenamiento: el entorno limpio con ONNX Runtime ocupa un 73 % menos de disco que el entorno PyTorch equivalente en el Mac Apple Silicon probado por el autor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros detectores de turno, modelos de VAD o sistemas de deteccion de interrupciones. El unico punto de referencia es el modelo base `p99lab/turn-1-mini` en su runtime PyTorch original, respecto al cual esta exportacion mantiene paridad numerica con una huella de disco menor.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el comportamiento en otros idiomas no esta evaluado.
- La precision en dominios nuevos queda explicitamente sin medir; la paridad reportada se limita a las grabaciones de prueba del autor.
- Requiere audio sincronizado a 16 kHz y mono por canal; un desajuste de muestreo o de sincronizacion entre canales puede degradar las decisiones.
- El modo multical asume una senal de reproduccion del agente como segundo canal; su uso con dos hablantes arbitrarios no esta documentado.
- Solo se publican pesos FP32; no hay versiones cuantizadas en este repositorio.
- El modelo base aparece etiquetado como quantized, pero la model card no detalla el esquema de cuantizacion original ni su impacto.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las decisiones de umbral son sensibles a ruido de fondo y a la calidad del microfono; el autor no documenta sesgos por acento, edad o genero.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `p99lab/turn-1-mini` antes de redistribuir.
- El paquete depende de versiones fijadas de `onnxruntime`, `numpy`, `scipy` y `soundfile`; actualizarlas sin validar puede romper la paridad numerica.
- El ejemplo de codigo de la model card esta truncado en el material disponible; la implementacion completa debe obtenerse del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/streaming-turn-detection-onnx
- Modelo base: https://huggingface.co/p99lab/turn-1-mini
- AMI Meeting Corpus (datos y terminos CC BY 4.0): https://groups.inf.ed.ac.uk/ami/corpus/
- Pista de ejemplo AMI, Headset-0: https://groups.inf.ed.ac.uk/ami/AMICorpusMirror/amicorpus/IS1001c/audio/IS1001c.Headset-0.wav
- Pista de ejemplo AMI, Headset-1: https://groups.inf.ed.ac.uk/ami/AMICorpusMirror/amicorpus/IS1001c/audio/IS1001c.Headset-1.wav
- Dataset Perit Duplex Support English (CC BY 4.0): https://huggingface.co/datasets/perit-ai/perit-duplex-support-en
- Grabacion estereo de ejemplo Perit: https://huggingface.co/datasets/perit-ai/perit-duplex-support-en/resolve/2b280ef137530d682212d33916c3b6986d0d72ab/data/96_AGT-Aldo_CUS-Michael_2m22s.wav
