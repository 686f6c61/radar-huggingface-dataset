# ViolaStuart/canton-bite-jev-finetuned-onnx

## Resumen

Canton Bite es un modelo de verificacion de pronunciacion y clasificacion de errores de percepcion (mishear classification) para cantonés, desarrollado por ViolaStuart como parte del proyecto ludico 《揾食广东：刘看山的一天》 (Canton Bite: A Day with Liu). Se trata de un fine-tuning del modelo base FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny, un modelo de audio de la familia Qwen-Audio, al que se ha aplicado un LoRA fusionado sobre el language model y se han ajustado el audio adaptor y una cabeza de decision especifica (jev_decision_head).

El modelo resuelve una tarea concreta: dado un audio de una palabra del vocabulario del juego (27 entradas de vocabulario cantones), determinar si la pronunciacion es correcta (pass) o incorrecta (reject), distinguiendo ademas pronunciaciones en mandarin que deberian rechazarse. Alcanza un balanced accuracy de 93,8 % en la evaluacion reportada por el autor.

La relevancia actual del modelo es doble: por un lado, demuestra un caso practico de fine-tuning de un modelo de audio para una tarea de evaluacion de pronunciacion en una lengua de bajos recursos como el cantonés; por otro, su exportacion a ONNX con opset 18 y paridad verificada frente a PyTorch lo hace desplegable en CPU y en multiples backends (CPUExecutionProvider, CUDAExecutionProvider, DmlExecutionProvider, CoreMLExecutionProvider), lo que facilita su integracion en aplicaciones interactivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen-Audio (encoder de audio + adaptor + decoder basado en Qwen3.5 Gated DeltaNet) con cabezas de decision noul/choice/score |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de audio dinamica en frames; secuencia de texto dinamica) |
| Tipos de cuantizacion | float32 (exportacion ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | yue (cantonés), zh (mandarin), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opset 18) con ficheros externos .data; incluye tokenizer.json, vocab.json, merges.txt, config.json, mel_filters.npz |

## Arquitectura y entrenamiento

El modelo parte de FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny, un modelo de audio de la familia Qwen-Audio. Sobre el se aplico un fine-tuning en dos etapas (Plan A) que combina un LoRA fusionado en el language model con el ajuste del audio adaptor y de una cabeza de decision dedicada (jev_decision_head) que produce las salidas noul, choice y score. La exportacion a ONNX sustituye operaciones no soportadas directamente (linalg_solve_triangular) por una duplicacion nilpotente algebraica exacta y reemplaza tensor_split por un bucle dinamico de ONNX, manteniendo paridad funcional con PyTorch.

El entrenamiento se orienta a una tarea de clasificacion binaria de pronunciacion (pass/reject) sobre 27 entradas de vocabulario cantones del juego, con soporte para palabras objetivo dinamicas. El autor reporta un balanced accuracy de 93,8 % (best_bal_acc) en la evaluacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Verificacion de pronunciacion en cantonés: clasifica un audio como pronunciacion correcta o incorrecta para una palabra objetivo.
- Clasificacion de errores de percepcion (mishear classification): distingue audios en mandarin que deberian rechazarse frente a pronunciaciones cantonesas validas.
- Soporte de vocabulario dinamico: admite palabras objetivo dinamicas ademas de las 27 entradas del vocabulario del juego.
- Procesamiento de audio de longitud dinamica: el encoder acepta entradas speech [1, T_frames, 80] con T variable.
- Salidas estructuradas: produce probabilidad (prob_true), decision (pass/reject) y puntuacion (score) mediante cabezas de decision dedicadas.
- Multilingue en la tarea: maneja audio en yue, zh y en.
- Despliegue multiplataforma via ONNX Runtime en CPU, CUDA, DirectML y CoreML.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes, vision ni modo thinking en la informacion disponible.

## Casos de uso

- Aplicacion de aprendizaje de cantonés: el modelo evalua la pronunciacion del usuario palabra a palabra y devuelve pass/reject con una probabilidad, lo que permite dar retroalimentacion inmediata en una app de idiomas.
- Juego interactivo de pronunciacion (Canton Bite): integrado en el servidor HTTP de inferencia del repositorio del juego, valida las respuestas habladas del jugador contra el vocabulario de 27 entradas y palabras objetivo dinamicas.
- Deteccion de interferencia mandarin-cantonés: al rechazar audios en mandarin con probabilidades bajas (0,0318 y 0,0389 en los ejemplos), sirve para distinguir hablantes nativos de cantonés de hablantes que leen la palabra en mandarin.
- Despliegue en dispositivos sin GPU: gracias a la exportacion ONNX en float32 y a la verificacion en CPUExecutionProvider (325-726 ms por enunciado en CPU de Apple Silicon), puede ejecutarse en portatiles y equipos de sobremesa sin acelerador dedicado.
- Servicio de evaluacion de pronunciacion por HTTP: el script jev_onnx_server.py del repositorio del juego ofrece un servidor de inferencia listo para integrarse en backends de aplicaciones educativas.
- Investigacion en lenguas de bajos recursos: sirve como referencia de fine-tuning de un modelo de audio para una tarea de discriminacion fonetica en cantonés, con paridad PyTorch/ONNX documentada en export_manifest.json.
- Validacion de pipelines de audio: el modelo y sus ficheros de preprocesado (mel_filters.npz) permiten construir tests de regresion de front-ends de audio a 16 kHz.

## Benchmarks y rendimiento

El autor reporta los siguientes resultados de verificacion en CPU con ONNX Runtime:

| Muestra | Esperado | prob_true (ONNX Runtime) | Veredicto |
|---|---|---|---|
| Cantonés autentico 虾饺 (haa1 gaau2) | Pass | 0,9423 | Pass |
| Cantonés autentico 叉烧包 (caa1 siu1 baau1) | Pass | 0,9463 | Pass |
| Mandarin 虾饺 | Reject | 0,0318 | Reject |
| Mandarin 金银花 | Reject | 0,0389 | Reject |

Ademas, el autor indica un balanced accuracy de 93,8 % (best_bal_acc) en la evaluacion del fine-tuning. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; la exportacion es float32 y el modelo base es "Tiny", por lo que se espera un consumo moderado, pero no se documenta la cifra.
- GPU recomendadas: no documentadas; el modelo se ha verificado en CPUExecutionProvider y el servidor de inferencia soporta CUDAExecutionProvider, DmlExecutionProvider y CoreMLExecutionProvider.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano "Tiny" del modelo base y la exportacion float32, aunque no se confirma con cifras.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML) mediante el servidor HTTP scripts/jev_onnx_server.py del repositorio del juego; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 325-726 ms por enunciado en CPU de Apple Silicon (CPUExecutionProvider). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Canton Bite (este modelo) | no disponible (base Tiny) | no disponible | Verificacion de pronunciacion en cantonés | apache-2.0 | ONNX en Hugging Face |
| FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny (base) | no disponible | no disponible | Audio general | no disponible en la informacion | Hugging Face |
| Alternativas de evaluacion de pronunciacion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Ambito restringido: el modelo esta entrenado para verificar pronunciacion sobre 27 entradas de vocabulario cantones y palabras objetivo dinamicas; no es un modelo de audio general.
- Riesgo de falsos rechazos o falsos positivos fuera de distribucion: variaciones de acento, ruido ambiental o palabras fuera del vocabulario pueden degradar la clasificacion.
- Sesgos no documentados: no se detalla la composicion del dataset de entrenamiento ni posibles sesgos de hablantes, genero o edad.
- Riesgo de alucinacion: al ser un modelo de clasificacion con cabezas de decision, el riesgo se manifiesta como confianza mal calibrada en la probabilidad prob_true, no como texto inventado.
- Idiomas: aunque la model card declara yue, zh y en, la tarea esta disenada para cantonés; el uso en ingles no esta validado en los ejemplos.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar la licencia del modelo base y de los datos de entrenamiento antes de un despliegue en produccion.
- Exportacion ONNX float32 unicamente: no se documentan versiones cuantizadas (int8, fp16) que reduzcan el coste de inferencia.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ViolaStuart/canton-bite-jev-finetuned-onnx
- Modelo base: https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny
- Repositorio del juego (servidor de inferencia jev_onnx_server.py): https://github.com/MengyaoLiao81192/CantonBiteADaywithLiu
