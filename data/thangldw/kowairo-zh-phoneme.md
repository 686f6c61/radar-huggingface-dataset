# thangldw/kowairo-zh-phoneme

## Resumen

Kowairo zh phoneme es un modelo de reconocimiento fonetico del mandarin que transcribe audio de voz en una secuencia de iniciales y finales en pinyin con tono, en lugar de caracteres chinos. Lo publica el desarrollador thangldw como parte de Kowairo, una aplicacion gratuita de entrenamiento de pronunciacion para hablantes vietnamitas, y su funcion es indicar al usuario que inicial, final o tono se ha percibido en cada instante del audio.

Es un ajuste fino con CTC de `TencentGameMate/chinese-wav2vec2-large` (familia wav2vec2 de tipo base, encoder convolucional mas transformer), sobre aproximadamente 300 horas de corpus chinos abiertos (THCHS-30, AISHELL-3 y AISHELL-1). El objetivo es dar retroalimentacion fonetica a nivel de segmento de 20 ms, algo que un ASR de caracteres no ofrece directamente.

Su relevancia practica es doble: por un lado, publica las metricas de deteccion de tono e inicial/final en habla nativa (FLEURS Mandarin) frente al modelo anterior del proyecto; por otro, se distribuye como un unico `model_q4.onnx` de pesos de 4 bits, pensado para ejecutarse en navegador con onnxruntime-web. El tamaño total del repositorio es de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (encoder convolucional + transformer) con cabeza CTC; fine-tuned desde `TencentGameMate/chinese-wav2vec2-large` |
| Parametros totales | no disponible (el repo solo contiene el ONNX cuantizado; el modelo base es de tipo large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; frames de 20 ms y decodificacion CTC sobre la ventana de audio de entrada |
| Tipos de cuantizacion | 4 bits en los pesos de MatMul (`model_q4.onnx`); precision del resto de operadores no disponible |
| Idiomas soportados | zh (mandarin) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`model_q4.onnx`), compatible con onnxruntime y onnxruntime-web; vocabulario en `vocab.json` |

## Arquitectura y entrenamiento

El modelo parte de `TencentGameMate/chinese-wav2vec2-large` y se ajusta con una cabeza CTC que emite etiquetas de pinyin (inicial, final con tono) a una resolucion de 20 ms por frame. La transcripcion de salida es fonetica, no ortografica: interesa saber que sonido se pronuncio, no que palabra se dijo.

Los datos de entrenamiento son THCHS-30 (OpenSLR 18), AISHELL-3 (OpenSLR 93) y AISHELL-1 (OpenSLR 33), bajo Apache-2.0, con unas 300 horas en total. Las etiquetas son el pinyin de dichos corpus con los tonos reales del habla, aplicando sandhi tonal mediante pypinyin. La entrada esperada es audio mono a 16 kHz, normalizado a media cero y varianza unitaria, con 0,2 s de silencio a ambos lados. El codigo de entrenamiento esta en `tools/zh-train/` del repositorio Kowairo.

## Capacidades

- Reconocimiento fonetico de mandarin: decodifica iniciales y finales en pinyin con tono, no caracteres.
- Emision a nivel de segmento de 20 ms, adecuada para localizar donde se produce cada sonido dentro del audio.
- Deteccion de errores de tono e inicial/final mediante umbrales calibrados, tal como los usa la aplicacion.
- Funcionamiento en navegador y en servidor mediante ONNX, incluido onnxruntime-web.
- No se documentan capacidades de traduccion, generacion de texto, vision, tool calling, agentes ni modo de razonamiento; el modelo es exclusivamente de ASR fonetico.

## Casos de uso

- Entrenador de pronunciacion: comparar la salida fonetica del modelo con la secuencia esperada de un ejercicio y avisar al alumno del tono o la inicial concreta que fallo.
- Aplicacion web sin backend: el ONNX de 4 bits se ejecuta con onnxruntime-web en el navegador del usuario, de modo que el audio no sale del dispositivo.
- Evaluacion automatica de lecturas en clase de mandarin: detectar iniciales, finales y tonos por debajo del umbral en grabaciones de alumnos de nivel basico.
- Herramientas de investigacion fonetica: extraer alineamientos de inicial, final y tono a 20 ms sobre corpus de habla chino para analizar variacion tonal.
- Control de calidad de locucion o doblaje: comprobar que la locucion de un guion pinyin respeta las iniciales, finales y tonos previstos.
- Filtro de datos para entrenar ASR de caracteres: descartar o etiquetar segmentos cuya transcripcion fonetica no casa con el texto de referencia.
- Deteccion de fractura de tono en tiempo cuasi real: burbuja de correccion sobre el audio mientras el usuario repite una palabra en una aplicacion movil o web.

## Benchmarks y rendimiento

Evaluacion sobre FLEURS Mandarin (no usado en entrenamiento), con umbrales ajustados en una mitad de un split y medidos en la otra, tal como ejecuta la aplicacion (`tools/phoneme-calibrate-zh.py`):

| Medida | dev, este modelo | dev, modelo anterior | test, este modelo | test, modelo anterior |
|---|---|---|---|---|
| Tono reconocido en habla nativa | 97,4% | 85,8% | 96,6% | 85,3% |
| Nativos marcados por error | 2,1% | 10,2% | 2,6% | 10,0% |
| Tono incorrecto detectado (tono objetivo permutado) | 98,8% | 91,4% | 98,4% | 90,7% |
| Iniciales y finales nativas por debajo del umbral | 1,5% | 4,2% | 1,5% | 3,7% |

La propia model card advierte de que estas cifras corresponden solo a habla leida de nativos: la precision sobre habla de aprendientes no se ha medido. No hay datos publicados de MMLU, HumanEval, GSM8K ni similares porque el modelo no es de texto generativo.

## Requisitos de hardware

- Inferencia en CPU: viable con `model_q4.onnx` sobre onnxruntime; el repositorio completo ocupa 0,2 GB, y el ONNX de 4 bits es aun mas pequeno. La VRAM no es necesaria.
- GPU: no disponible informacion de latencia o throughput por GPU. Puede ejecutarse en onnxruntime con ejecucion CUDA o TensorRT si el entorno lo permite, pero el autor no publica cifras.
- Consumer GPU: con el ONNX cuantizado a 4 bits el cuello de botella es la CPU o el motor de inferencia, no la memoria de la GPU; no hay requisito de VRAM documentado.
- Despliegue: onnxruntime (servidor) y onnxruntime-web (navegador). No se publican pesos GGUF, safetensors ni recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia: no disponible mas alla de la resolucion de 20 ms por frame, que es la granularidad de salida del CTC, no una medida de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / granularidad | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| thangldw/kowairo-zh-phoneme | ASR fonetico (pinyin con tono) | no disponible (base tipo large, ONNX 4 bits) | frames de 20 ms | Tono nativo 96,6% y 97,4% (test/dev) en FLEURS Mandarin | apache-2.0 | Hugging Face, ONNX |
| TencentGameMate/chinese-wav2vec2-large | ASR de caracteres en mandarin | no disponible | no disponible | no disponible en esta ficha | MIT | Hugging Face |
| Modelo anterior de Kowairo | ASR fonetico (pinyin con tono) | no disponible | frames de 20 ms | Tono nativo 85,3% test / 85,8% dev | no disponible | no disponible |

## Limitaciones y advertencias

- La evaluacion es solo sobre habla leida de nativos; no hay medicion de precision sobre habla de aprendientes, que es precisamente el caso de uso principal.
- Peligro de falsos positivos y falsos negativos al cambiar el dominio o el microfono: los umbrales se calibraron sobre FLEURS Mandarin y el autor no documenta su robustez fuera de ese reparto.
- Solo soporta mandarin (zh); no hay soporte multilingue ni de otros dialectos.
- Salida fonetica, no ortografica: no conviene usar el modelo para transcripcion de texto final sin un paso adicional de reconocimiento de caracteres.
- No hay datos de sesgo por genero, edad o acento; el entrenamiento se basa en corpus abiertos de habla estandar.
- Advertencia de licencia del autor: el base model fue preentrenado por Tencent con WenetSpeech, cuyos terminos considera el proyecto para uso no comercial, mientras que los pesos liberados del base model llevan MIT; el fine-tuned se publica como Apache-2.0. Conviene revisar esa cadena antes de usarlo comercialmente.
- No se publican parametros totales, contexto ni tiempos de inferencia, lo que dificulta dimensionar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thangldw/kowairo-zh-phoneme
- Modelo base: https://huggingface.co/TencentGameMate/chinese-wav2vec2-large
- Repositorio Kowairo (codigo de entrenamiento y calibracion): https://github.com/thangldw/kowairo
- THCHS-30 (OpenSLR 18): https://www.openslr.org/18/
- AISHELL-1 (OpenSLR 33): https://www.openslr.org/33/
- AISHELL-3 (OpenSLR 93): https://www.openslr.org/93/
