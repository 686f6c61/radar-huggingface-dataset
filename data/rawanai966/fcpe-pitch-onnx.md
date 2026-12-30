# rawanai966/FCPE-pitch-ONNX

## Resumen

FCPE-pitch-ONNX es un paquete de exportaciones ONNX del modelo FCPE (Fast Context-based Pitch Estimation), un estimador neuronal de tono fundamental (F0) para audio monofonico. Lo desarrollan Yuxin Luo, Ruoyi Zhang, Lu-Chuan Liu, Tianyu Li y Hangyu Liu (repositorio upstream CNChTu/FCPE), y la conversion a ONNX y la cuantizacion las publica el usuario rawanai966 en Hugging Face. Resuelve la deteccion de pitch en voz cantada y habla con un modelo de solo 10,8 millones de parametros, pensado para ejecucion en dispositivo.

El repositorio incluye cuatro grafos con el mismo contrato de entrada y salida: float32, float16, int8 estatico (QDQ per-channel) e int4 weight-only. La version recomendada, `fcpe_mel2f0_int8_static.onnx`, ocupa 11,3 MB y procesa 250 veces tiempo real en un solo nucleo de CPU, con una desviacion de 2,84 cents respecto a RMVPE en voz cantada. Es relevante porque ofrece una alternativa ligera y con licencia MIT a estimadores de pitch mas pesados, sin reentrenamiento de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimacion de pitch basada en contexto (FCPE); arquitectura interna detallada no disponible en la informacion proporcionada |
| Parametros totales | 10,8 millones (checkpoint `fcpe_c_v001.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; trabaja con tramas de 10 ms y ventana de mel de entrada |
| Tipos de cuantizacion | float32, float16, int8 estatico (QDQ per-channel), int4 weight-only (escala float16 por cada 32 pesos) |
| Idiomas soportados | No disponible (es un modelo de audio, independiente del idioma) |
| Licencia | MIT (Copyright (c) 2023 CN_ChiTu) |
| Formato de pesos | ONNX (opset 17), biblioteca onnxruntime |

## Arquitectura y entrenamiento

FCPE es un estimador de pitch monofonico que recibe una representacion mel y produce la F0 a partir de un decodificador de argmax local sobre la saliencia en una ventana. El checkpoint original `fcpe_c_v001.pt` tiene 10,8 millones de parametros y los pesos no se han modificado: no hay fine-tuning ni reentrenamiento en esta publicacion. El modelo upstream se documenta en el paper FCPE: A Fast Context-based Pitch Estimation Model (arXiv:2509.15140).

La conversion a ONNX anade un cambio en el grafo: un `nan_to_num` explicito antes del clamp de salida, porque el decodificador de argmax local divide por la suma de saliencia de la ventana y, en tramas no sonoras, esa suma es cero; la exportacion directa producia 66 tramas NaN de 728 en el primer clip de prueba. La variante int8 estatica usa QDQ per-channel calibrada con audio fuera del conjunto de test, cuantizando pesos y activaciones. La variante fp16 conserva entrada mel y salida F0 en float32. La variante int4 es solo de pesos: descomprime a float antes de cada convolucion y no se ejecuta como int4 en ningun runtime de Android. No se indica en la informacion proporcionada el numero de tokens de audio, la composicion del dataset ni si se utilizo RLHF o DPO.

## Capacidades

- Estimacion de frecuencia fundamental (F0) en audio monofonico, tanto voz cantada como habla.
- Decision de tramas sonoras y no sonoras (voiced/unvoiced).
- Entrada mel y salida F0 a tramas de 10 ms, con clamp de salida a 2000 Hz.
- Ejecucion en CPU: 250 veces tiempo real con int8 en un nucleo y 77 veces con float32.
- Multiples precisiones empaquetadas: fp32, fp16, int8 estatica e int4 weight-only.
- Compatible con onnxruntime como biblioteca de ejecucion.
- No disponible: tool calling, agentes, multilingue o capacidades multimodales, al tratarse de un modelo de audio especializado.

## Casos de uso

- Afinacion vocal en aplicaciones de canto o karaoke: el modelo extrae F0 cada 10 ms y permite calcular la desviacion respecto a la nota de referencia en tiempo real en un dispositivo movil, gracias a los 11,3 MB del grafo int8 y a las 250 veces tiempo real en CPU.
- Correccion de pitch en produccion musical: la salida F0 a 10 ms de resolucion sirve como curva de control para plugins de auto-tune o re-sintesis, con una precision de 2,84 cents respecto a RMVPE en voz cantada.
- Transcripcion melodica y extraccion de partituras: convertir una grabacion monofonica en una secuencia de notas requiere una F0 fiable por trama; el modelo ofrece decision voiced/unvoiced por trama para segmentar silencios.
- Analisis prosodico en investigacion de habla: medir contornos de entonacion, rango tonal y variabilidad de F0 en corpus de voz sin depender de GPU.
- Deteccion de voz y control de calidad de audio: la decision voiced/unvoiced por trama puede usarse como indicador de actividad vocal en pipelines de preprocesado.
- Ejecucion en dispositivo sin GPU (movil, embebido, Raspberry Pi): con 11,3 MB en int8 y 250x tiempo real en un nucleo de CPU, es viable para seguimiento de pitch en vivo dentro de una aplicacion nativa.

## Benchmarks y rendimiento

| Metrica | FCPE float32 | FCPE int8 estatico | FCPE fp16 |
|---|---|---|---|
| Velocidad en 1 nucleo de CPU | 77x tiempo real | 250x tiempo real | Igual que fp32 (la ganancia es de tamano) |
| Desviacion respecto a RMVPE (voz cantada) | No disponible | 2,84 cents | 0,99 cents mediana / 1,67 cents p99 respecto a fp32 |
| Tamano del archivo | 43,3 MB | 11,3 MB | 21,7 MB |

No se han publicado resultados de benchmarks estandar (tipo MMLU o HumanEval) en la informacion disponible. Los datos de precision y velocidad anteriores provienen de la model card del exportador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para CPU y consume memoria del orden de su tamano de pesos (6,3 MB en int4 hasta 43,3 MB en fp32, mas buffers de activacion).
- GPU recomendadas: no disponible; no se documenta una ruta GPU, aunque onnxruntime puede ejecutar los grafos en proveedores CUDA o DirectML si estan disponibles.
- Cabe en cualquier CPU moderna: la model card reporta 250 veces tiempo real en un solo nucleo con int8.
- Opciones de despliegue: onnxruntime (biblioteca declarada), incluido en movil y escritorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: 250x tiempo real en int8 y 77x en fp32 sobre un nucleo de CPU; no se proporcionan valores absolutos en milisegundos ni datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / trama | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FCPE-pitch-ONNX (este) | 10,8 M | 10 ms por trama | 2,84 cents de RMVPE en canto (int8), 250x tiempo real en CPU | MIT | Hugging Face (ONNX) y PyTorch |
| RMVPE | No disponible | No disponible | Referencia de comparacion en la model card | No disponible | No disponible |
| FCPE DDSP_200k.pt (paper checkpoint, ChiTu/FCPE) | No disponible | No disponible | No disponible | CC-BY-NC-SA-4.0 (prohibe uso comercial) | Hugging Face |

No se dispone de datos de otros estimadores de pitch (por ejemplo, CREPE o pYIN) en la informacion proporcionada, por lo que la comparativa se limita a las alternativas mencionadas por el exportador.

## Limitaciones y advertencias

- Solo audio monofonico: no esta disenado para polifonia ni para separar voces simultaneas.
- El decodificador de argmax local divide por la suma de saliencia de la ventana; sobre tramas no sonoras esa suma puede ser cero. Los grafos publicados incluyen `nan_to_num` para devolver 0, pero hay que conservarlo si se reexporta o se reimplementa el decodificador.
- El grafo int4 weight-only no ejecuta operaciones int4 nativas: descomprime a float en el grafo y corre a velocidad de float32, por lo que solo sirve como referencia de tamano y calidad, no como ruta de despliegue.
- La precision reportada se mide frente a RMVPE en voz cantada y frente a float32 en un tono de prueba de 3 s; no se reportan resultados en habla con ruido, susurro u otras condiciones.
- El checkpoint `DDSP_200k.pt` de ChiTu/FCPE es un modelo distinto, con licencia CC-BY-NC-SA-4.0 que prohibe uso comercial, y no es el origen de estos grafos.
- Licencia MIT: permite uso comercial y redistribucion; debe conservarse el aviso de copyright de CN_ChiTu incluido en el fichero LICENSE del repositorio.
- No se ha publicado informacion sobre sesgos ni sobre el dataset de entrenamiento original en la informacion disponible.
- El repositorio no tiene descargas ni likes en el momento de la consulta y la conversion es de un tercero (rawanai966), no de los autores originales; conviene verificar los SHA-256 publicados antes de desplegar en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rawanai966/FCPE-pitch-ONNX
- Checkpoint PyTorch: https://huggingface.co/rawanai966/FCPE-pitch-PyTorch
- Repositorio upstream: https://github.com/CNChTu/FCPE
- Checkpoint original en upstream: https://github.com/CNChTu/FCPE/blob/6a149c1afb1c7e7821b71869dfb31ad50c95b516/torchfcpe/assets/fcpe_c_v001.pt
- Licencia MIT: https://github.com/CNChTu/FCPE/blob/main/LICENSE
- Paper: https://arxiv.org/abs/2509.15140
- Checkpoint del paper (CC-BY-NC-SA-4.0, no usado): https://huggingface.co/ChiTu/FCPE
