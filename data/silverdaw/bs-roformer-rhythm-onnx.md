# silverdaw/bs-roformer-rhythm-onnx

## Resumen

BS-RoFormer (ONNX) es un export del checkpoint de separacion de fuentes musicales BS-RoFormer, empaquetado en formato ONNX para su ejecucion con onnxruntime. Lo publica el usuario silverdaw como parte del paquete "Rhythm Quality Pack" de su aplicacion de escritorio Silverdaw, y deriva de los pesos MIT de ZFTurbo (`model_bs_roformer_ep_17_sdr_9.6568`, config `config_bs_roformer_384_8_2_485100`) entrenados sobre MUSDB18-HQ. El modelo separa una mezcla musical en pistas (stems): bateria, bajo, voz y "other", con un export reducido de dos stems (bateria y bajo) y otro de cuatro.

El problema que resuelve es la separacion offline de stems en un DAW de escritorio, sin depender de servicios en la nube. La particularidad de este export es que el calculo de la STFT lo hace la aplicacion anfitriona: el grafo ONNX recibe espectrogramas complejos y devuelve espectrogramas complejos, lo que permite usar operadores ONNX estandar (opset 17) y ejecutar en CPU o en GPU compatible mediante Windows ML o DirectML. El repositorio ocupa 0,4 GB y los grafos llevan los pesos FP16 incrustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (transformer con atencion rotatoria de bandas y frecuencias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventana fija de 8 s (801 frames, 352.800 muestras a 44,1 kHz) |
| Tipos de cuantizacion | FP16 (pesos incrustados en los grafos ONNX) |
| Idiomas soportados | no disponible (modelo de audio, no textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), con pesos FP16 embebidos; no requiere `.onnx.data` |

Archivos incluidos: `bs_roformer_2stem_rhythm_fp16.onnx` (170.385.471 bytes, 162 MiB; bateria y bajo) y `bs_roformer_4stem_rhythm_fp16.onnx` (269.457.840 bytes, 257 MiB; export original de cuatro stems).

## Arquitectura y entrenamiento

BS-RoFormer es una arquitectura de separacion de fuentes basada en transformer de audio, cuyo diseño original publica lucidrains en `lucidrains/BS-RoFormer` (MIT). El export mantiene la arquitectura del checkpoint de ZFTurbo `model_bs_roformer_ep_17_sdr_9.6568`, correspondiente a la configuracion `config_bs_roformer_384_8_2_485100`, entrenado sobre MUSDB18-HQ. El export de dos stems conserva los pesos originales de bateria y bajo y elimina las ramas de voz y `other` no utilizadas.

La innovacion de este paquete es la frontera de entrada/salida: el modelo no incluye la STFT. El anfitrion calcula `torch.stft(audio, n_fft=2048, hop_length=441, win_length=2048, window=hann, center=True, normalized=False)` y pasa las partes real e imaginaria como tensores `float32 [1, 2, 1025, 801]` (batch, canal, bin de frecuencia, frame). El modelo devuelve `out_spec_real` y `out_spec_imag` de forma `float32 [1, S, 2, 1025, 801]`, con orden de stems `drums, bass` (S=2) o `drums, bass, other, vocals` (S=4); el bin DC se anula dentro del grafo. La reconstruccion del audio se hace con STFT inversa y overlap-add con ventana normalizada. El grafo esta trazado a una ventana fija de 8 s porque la cache del embedding rotatorio depende de la longitud de secuencia; por tanto, el llamante debe trocear el audio y solapar.

No se documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, aunque por la naturaleza de la tarea (regresion de espectrogramas) no es habitual en este tipo de modelos.

## Capacidades

- Separacion de fuentes musicales en bateria, bajo, voz y `other`, en modo offline (no en tiempo real).
- Export reducido de dos stems (bateria y bajo) con menor coste y peso (162 MiB frente a 257 MiB).
- Modo de cuatro stems: cuando se solicitan los cuatro, `other` se calcula como mezcla menos voz, bateria y bajo; una seleccion parcial que incluya `other` recurre al modelo `other` de htdemucs en la aplicacion anfitriona.
- Entrada y salida en dominio espectral: el modelo opera sobre STFT y devuelve espectrogramas complejos, dejando la reconstruccion al anfitrion.
- Ejecucion en CPU o en GPU compatible mediante Windows ML o DirectML a traves de onnxruntime.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, razonamiento, tool calling ni agentes.

## Casos de uso

- Extraccion de bateria para remezclas en un DAW: el export de dos stems devuelve el espectrograma de bateria para reconstruir la pista aislada con STFT inversa, con el peso reducido de 162 MiB y sin ramas innecesarias.
- Extraccion de linea de bajo para transcripcion o estudio armonico: el modelo separa el bajo de la mezcla y permite analizar la linea con tecnicas de deteccion de tono y transcripcion.
- Limpieza de bateria y bajo en produccion de audio: se puede restar la pista separada de la mezcla original para obtener versiones sin un instrumento concreto sin necesidad de integrar un modelo de cuatro stems.
- Kits de practica para bateria: al aislar la bateria (o el resto) se generan pistas de acompanamiento para ensayo con la mezcla menos un instrumento.
- Procesado por lotes de una biblioteca musical: el modelo es offline y se ejecuta en hilo de trabajo, lo que encaja con un pipeline que separa cientos de pistas de forma programada sin callback de audio en tiempo real.
- Integracion en herramientas de escritorio multiplataforma: al usar onnxruntime con operadores ONNX estandar (opset 17), se puede desplegar en Windows con DirectML, en CPU o en GPU compatible sin stack de PyTorch.
- Uso en entornos sin GPU: el grafo corre en CPU y sirve para estaciones de trabajo modestas, a costa de mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El identificador del checkpoint original (`model_bs_roformer_ep_17_sdr_9.6568`) sugiere un SDR de 9,6568 en la metrica de entrenamiento, pero no se aporta la tabla ni la metrica exacta en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano de los grafos es de 162 MiB (dos stems) y 257 MiB (cuatro stems) con pesos FP16; la memoria de trabajo adicional depende de la activacion y del tamano del lote, que no se documenta.
- GPU recomendadas: no se especifican modelos concretos. La model card indica ejecucion en CPU o en GPU compatible mediante Windows ML o DirectML.
- Cabe en GPU de consumo: la model card no confirma modelos concretos; por el peso de los grafos es compatible con GPUs de consumo con soporte DirectML u onnxruntime-GPU, pero no hay datos de prueba publicados.
- Opciones de despliegue: onnxruntime (CPU) y onnxruntime con Windows ML o DirectML; dentro de la aplicacion Silverdaw. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: no disponibles. Se indica que es para uso offline (no en tiempo real) y debe ejecutarse en un hilo de trabajo, no en un callback de audio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/ventana | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| BS-RoFormer (este export ONNX) | Separacion de fuentes, transformer | no disponible | 8 s por ventana fija | MIT | SDR de entrenamiento 9,6568 segun nombre del checkpoint | Hugging Face (silverdaw) |
| htdemucs | Separacion de fuentes, redes U | no disponible | no disponible | MIT (segun la model card) | no disponible | Uso citado como referencia por el autor |
| ZFTurbo BS-RoFormer (checkpoint original) | Separacion de fuentes, PyTorch | no disponible | no disponible | MIT | SDR de entrenamiento 9,6568 | GitHub ZFTurbo/Music-Source-Separation-Training |
| BS-RoFormer (lucidrains) | Implementacion de arquitectura | no disponible | no disponible | MIT | no disponible | GitHub lucidrains/BS-RoFormer |

## Limitaciones y advertencias

- No es un modelo en tiempo real: la model card indica explicitamente uso offline y ejecucion en hilo de trabajo o en segundo plano.
- Ventana fija de 8 s (801 frames): la cache del embedding rotatorio depende de la longitud de secuencia, por lo que el llamante debe trocear y aplicar overlap-add; no admite longitudes de audio arbitrarias sin ese proceso.
- `other` no se calcula con una rama propia en el export de dos stems: cuando se piden los cuatro stems, `other` es la mezcla menos voz, bateria y bajo; en una seleccion parcial con `other` se usa el modelo `other` de htdemucs.
- Licencia: el export es MIT, pero los pesos proceden de un entrenamiento sobre MUSDB18-HQ, cuyos terminos son de investigacion; la propia model card reconoce que si esos terminos alcanzan a los pesos resultantes es una cuestion abierta en la industria. Conviene revisarlo antes de uso comercial.
- Sesgos conocidos: no disponible.
- Riesgo de artefactos o alucinacion: no documentado; en separacion de fuentes los errores tipicos son sangrado entre stems y artefactos espectrales, pero no hay datos publicados para este export.
- Idiomas: no aplica; es un modelo de audio, no de texto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un export reciente sin validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/silverdaw/bs-roformer-rhythm-onnx
- Aplicacion Silverdaw: https://github.com/irarainey/silverdaw
- Pesos y entrenamiento originales (ZFTurbo): https://github.com/ZFTurbo/Music-Source-Separation-Training
- Arquitectura BS-RoFormer: https://github.com/lucidrains/BS-RoFormer
- Pipeline de export ONNX de referencia: https://github.com/elicwhite/bs-roformer-web
