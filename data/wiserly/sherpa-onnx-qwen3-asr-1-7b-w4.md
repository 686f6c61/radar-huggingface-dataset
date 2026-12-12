# wiserly/sherpa-onnx-qwen3-asr-1.7B-w4

## Resumen

sherpa-onnx-qwen3-asr-1.7B-w4 es una compilacion ONNX cuantizada del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B de Alibaba Qwen, preparada por el usuario wiserly para su uso con el runtime sherpa-onnx a traves de la clase `OfflineQwen3ASRModel`. El objetivo es claro: llevar un modelo ASR de 1.700 millones de parametros a dispositivos moviles, en concreto iPhone, manteniendo una precision cercana a la version original en fp16. El repositorio ocupa 2,3 GB e incluye los grafos ONNX del encoder, decoder y frontend convolucional, ademas del tokenizer sin modificar.

La cuantizacion es weight-only: los pesos se reducen a enteros de 4 y 8 bits, pero las activaciones permanecen en coma flotante. Segun la model card, esta decision es deliberada, ya que la cuantizacion dinamica de activaciones a int8 aproximadamente duplicaba el error en las pruebas del autor. El resultado medido sobre un conjunto privado de 132 clips de dictado en ingles y mandarin es un 10,0 % de tasa de error, frente al 9,7 % del modelo fp16 de origen y el 16,0 % de una exportacion int8-dinamica publicada.

El modelo es relevante porque demuestra que un ASR de casi dos mil millones de parametros puede ejecutarse en tiempo real en hardware de telefono: entre 0,3 y 0,45 segundos por segundo de audio en un iPhone 16 Pro Max con cuatro hilos de CPU. La licencia Apache-2.0 del modelo base se mantiene, lo que facilita su integracion comercial. No obstante, la informacion publicada es muy escasa: no hay datos sobre idiomas soportados mas alla de la mencion al conjunto de evaluacion, ni benchmarks estandar, ni detalles del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-1.7B; grafo ONNX con encoder, decoder y conv_frontend) |
| Parametros totales | 1.700 millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | weight-only: MatMul del decoder en 4 bits (bloque 32), lm_head del decoder y encoder en 8 bits, activaciones en float |
| Idiomas soportados | no disponible (la evaluacion cubre ingles y mandarin) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (sherpa-onnx), con tokenizer incluido |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base Qwen3-ASR-1.7B ni su proceso de entrenamiento: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se describe con precision es el proceso de conversion y cuantizacion realizado por wiserly. Se parte de la exportacion fp16 de Sporer (`Sporer/sherpa-onnx-qwen3-asr-1.7B-fp16`, commit `b47ba5d`) y se aplica `MatMulNBitsQuantizer` de onnxruntime en modo simetrico con `accuracy_level=4`. Los MatMul del decoder se reducen a 4 bits con bloque de 32, mientras que el `lm_head` del decoder y el encoder se mantienen en 8 bits. El `conv_frontend.onnx` y el tokenizer no se tocan.

La innovacion tecnica principal es la estrategia de cuantizacion mixta combinada con la decision de no cuantizar activaciones. El autor reporta que la cuantizacion dinamica de activaciones a int8 duplicaba aproximadamente el error, por lo que opto por mantener las activaciones en float y comprimir solo los pesos. El resultado es un grafo que conserva casi toda la precision del fp16 (10,0 % frente a 9,7 % de error) con un coste computacional y de memoria notablemente menor, apto para ejecucion en CPU de telefono.

## Capacidades

- Reconocimiento automatico del habla (ASR) offline: transcripcion de audio a texto mediante el runtime sherpa-onnx.
- Ejecucion en dispositivo (on-device) sin conexion a red, orientada a telefonos.
- Evaluado en dictado en ingles y mandarin, aunque la lista oficial de idiomas no esta publicada.
- Integracion con la API `OfflineQwen3ASRModel` de sherpa-onnx.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del propio ASR.
- No se documenta modo de razonamiento ni etiquetas think en esta compilacion.

## Casos de uso

- Dictado por voz en aplicaciones moviles iOS: el modelo transcribe audio en local con una latencia de 0,3-0,45 s por segundo de audio en un iPhone 16 Pro Max, lo que permite una experiencia de dictado casi en tiempo real sin enviar datos a la nube.
- Asistentes de voz offline: al ejecutarse integramente en el dispositivo, encaja en asistentes que deben funcionar sin conectividad o en entornos con requisitos de privacidad estrictos, donde el audio no puede salir del telefono.
- Notas de voz y transcripcion de reuniones en movilidad: la ventana de contexto y el tamano del modelo permiten procesar fragmentos de audio de forma secuencial en el propio dispositivo, sin coste de API.
- Aplicaciones de accesibilidad: subtitulado en vivo de conversaciones para personas con discapacidad auditiva, aprovechando la ejecucion local y la baja latencia.
- Integracion en pipelines de sherpa-onnx ya existentes: cualquier proyecto que use `OfflineQwen3ASRModel` puede sustituir el modelo fp16 por esta version w4 para reducir el consumo de memoria y el tamano del binario desplegado.
- Prototipado y evaluacion de ASR en dispositivos de gama alta: util para equipos que quieran medir la viabilidad de un ASR de 1.700 millones de parametros en hardware movil antes de comprometerse con un despliegue mayor.

## Benchmarks y rendimiento

La model card solo aporta una evaluacion propia sobre un conjunto privado de 132 clips de dictado en ingles y mandarin. No hay resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que ademas no aplican a un modelo ASR.

| Metrica | Resultado |
|---|---|
| Tasa de error (conjunto privado, 132 clips EN/ZH) | 10,0 % |
| Tasa de error del modelo fp16 de origen | 9,7 % |
| Tasa de error de la exportacion int8-dinamica publicada | 16,0 % |
| Latencia en iPhone 16 Pro Max (4 hilos CPU) | 0,3-0,45 s por segundo de audio |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,3 GB; al ser una compilacion ONNX para CPU movil, el consumo en memoria es del orden de esa cifra o algo inferior en ejecucion, aunque no se publica un dato exacto.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. No se documenta soporte GPU.
- Cabe en GPU de consumo: no es el objetivo del build; esta pensado para CPU de telefono.
- Despliegue: runtime sherpa-onnx mediante `OfflineQwen3ASRModel`; los grafos ONNX son compatibles con onnxruntime.
- Latencia y throughput: 0,3-0,45 s por segundo de audio en iPhone 16 Pro Max con 4 hilos de CPU, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Error reportado | Licencia |
|---|---|---|---|---|---|
| sherpa-onnx-qwen3-asr-1.7B-w4 (este) | 1.700 M | ONNX | 4/8 bits weight-only | 10,0 % | apache-2.0 |
| sherpa-onnx-qwen3-asr-1.7B-fp16 (Sporer) | 1.700 M | ONNX | fp16 | 9,7 % | apache-2.0 |
| Exportacion int8-dinamica (mencionada en la model card) | 1.700 M | ONNX | int8 dinamico | 16,0 % | no disponible |

No se dispone de informacion sobre otros modelos ASR comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se limita a 132 clips privados en ingles y mandarin; no hay validacion publica ni reproducible, por lo que la cifra del 10,0 % debe tomarse con cautela.
- La lista de idiomas soportados no esta publicada; el rendimiento en otras lenguas es desconocido.
- La cuantizacion weight-only mantiene las activaciones en float, lo que limita la reduccion de memoria frente a esquemas con activaciones cuantizadas.
- No se documentan sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion inherente a los modelos generativos de ASR: el decoder puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no vistos.
- El repositorio no tiene descargas ni likes en el momento de la ficha, lo que reduce la evidencia de uso en produccion.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-ASR-1.7B por si anaden restricciones adicionales.
- El modelo esta pensado para CPU movil; no se documenta su comportamiento en GPU ni en servidores de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/wiserly/sherpa-onnx-qwen3-asr-1.7B-w4
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Exportacion fp16 de origen: https://huggingface.co/Sporer/sherpa-onnx-qwen3-asr-1.7B-fp16
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
