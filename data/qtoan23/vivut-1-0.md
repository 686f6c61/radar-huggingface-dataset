# qtoan23/ViVut-1.0

## Resumen

ViVút 1.0 es un modelo text-to-speech (TTS) para vietnamita desarrollado por el usuario qtoan23, afinado sobre Chotu-TTS v0.3 de KingNish. Resuelve la sintesis de voz en vietnamita en entornos sin GPU: con 0,9 millones de parametros y un peso de 3,8 MB, funciona en CPU y en navegador mediante WebAssembly, con streaming dentro de la propia frase.

El modelo ofrece cuatro voces predefinidas (dos del norte y dos del sur de Vietnam), salida a 24 kHz y una velocidad medida de 190 veces el tiempo real en un solo hilo de CPU. Su relevancia actual radica en que permite integrar TTS local en aplicaciones web y servidores sin coste de API ni conexion de red, con un formato ONNX y paquetes oficiales en PyPI y npm.

El modelo se distribuye como un grafo ONNX que recibe tokens de fonemas, un vector de voz, la velocidad y el estado del stream; la conversion de texto a tokens (numeros, fechas, abreviaturas, tonos) forma parte de los paquetes cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TTS derivada de Chotu-TTS v0.3 (detalle interno no disponible); grafo ONNX con entrada de tokens de fonemas, vector de voz y estado de stream |
| Parametros totales | 0,9 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Float32 (ONNX para Python y servidores); 12 y 8 bits en los pesos para navegador (`model.bin`, 1,1 MB) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0, tambien para uso comercial |
| Formato de pesos | ONNX (`vivut-1.0.onnx`), JSON de vocabulario (`vocab.json`), vectores de voz, formato binario para web |

| Otro dato | Valor |
|---|---|
| Frecuencia de muestreo | 24 kHz |
| Voces | Cuatro: `mai-anh` (femenina, norte), `duc-tri` (masculina, norte), `kim-thanh` (femenina, sur), `adam` (masculina, sur) |
| Tamano del modelo | 3,8 MB (ONNX float32); 1,1 MB en pesos cuantizados para navegador |
| Biblioteca | `vivut` |
| Modelo base | KingNish/Chotu-TTS-v0.3 |

## Arquitectura y entrenamiento

La arquitectura y los pesos iniciales provienen de Chotu-TTS v0.3 de KingNish (Apache 2.0). El grafo ONNX recibe tokens de fonemas, un vector de voz de 224 numeros, la velocidad y el estado del stream, y produce audio de 24 kHz susceptible de streaming dentro de una misma frase. El detalle interno de la arquitectura (tipo de transformer, capas, atencion) no se especifica en la model card.

El entrenamiento uso 59 horas de voz generada por VieNeu-TTS v3 Turbo (Pham Nguyen Ngoc Bao, Apache 2.0) con cuatro de sus voces predefinidas. Segun la model card de VieNeu-TTS v3 Turbo, los hablantes o titulares de derechos aceptaron el uso de sus voces para entrenamiento de IA y voz sintetica, y el habla generada puede usarse comercialmente. No se usaron grabaciones de otras personas. Las risas, suspiros y respiraciones son clips generados por el mismo modelo con las mismas voces, y los estados de animo se guiaron con VoxCPM2 (Apache 2.0). No se menciona RLHF ni DPO.

## Capacidades

- Sintesis de voz en vietnamita a 24 kHz con cuatro voces (dos norte, dos sur).
- Streaming dentro de la frase: primer audio medido en 5,3 ms.
- Inferencia en CPU sin GPU, sin clave de API y sin conexion de red.
- Ejecucion en navegador mediante WebAssembly (paquete npm `vivut`).
- Control de velocidad del habla mediante parametro del grafo.
- Procesamiento de texto a tokens integrado en los paquetes: numeros, fechas, abreviaturas y tonos.
- Vectores de voz de 224 numeros; incluye estados de animo experimentales, risas breves, suspiros y respiraciones.
- Servidor compatible con las APIs de voz de OpenAI y Google.
- Servidor MCP para asistentes de IA.

## Casos de uso

- Lectura de articulos y noticias en navegador: el paquete npm con pesos de 1,1 MB permite sintetizar texto vietnamita en el cliente sin descargas pesadas ni backend, con streaming que reduce el tiempo hasta el primer audio.
- Atencion al cliente automatizada: el servidor compatible con las APIs de voz de OpenAI y Google se integra en sistemas de IVR o chatbots existentes sin reescribir el cliente, con voz norte o sur segun el publico.
- Accesibilidad en aplicaciones web vietnamitas: lecturas en voz alta en CPU y WebAssembly para usuarios con discapacidad visual, sin coste de API ni dependencia de servicios externos.
- Asistentes de IA con MCP: el servidor MCP permite que agentes o asistentes reproduzcan respuestas habladas localmente, sin enviar texto a servicios de terceros.
- Generacion de doblaje o locucion de bajo coste: cuatro voces y control de velocidad para producir narraciones de prueba o prototipos en un solo hilo de CPU a 190x tiempo real.
- Sistemas embebidos y sin conectividad: un modelo de 3,8 MB con inferencia exclusiva en CPU encaja en dispositivos con recursos limitados o entornos aislados.
- Aplicaciones educativas de aprendizaje de vietnamita: pronunciacion de frases con voces del norte y del sur para practicar variantes dialectales.

## Benchmarks y rendimiento

La model card publica mediciones de velocidad y claridad (porcentaje de silabas mal reconocidas por Whisper large-v3 en 60 frases no vistas durante el entrenamiento, en silencio y con ruido de igual nivel que la voz). Se ejecutaron el 24 de diciembre de 2026 en un hilo de CPU de una maquina GitHub `ubuntu-latest` (Intel Xeon 6973P-C), leyendo 12 frases por turnos.

| Sistema | Velocidad relativa al tiempo real | Primer audio | Tamano | Silencio | Ruido |
|---|---|---|---|---|---|
| ViVút 1.0 | x190 | 5,3 ms | 3,8 MB | 1,7% | 7,6% |
| sanoTTS vi-nano | x207 | 2,0 ms | 0,2 MB | 4,8% | 32,8% |
| tiny-voca-vi 0.2.1 | x94 | 44 ms | 14 MB | 1,7% | 10,7% |
| Piper vais1000 medium | x16 | 209 ms | 63 MB | 3,9% | 22,1% |
| VieNeu-TTS v3 Turbo int8 | x2,2 | 220 ms | 211 MB | 2,5% | 12,4% |
| ZeroTTS 0.1.5 | x0,8 | 189 ms | 900 MB | 2,9% | 11,3% |

Notas relevantes de la propia evaluacion: tiny-voca-vi y Piper no pueden hacer streaming dentro de la frase, por lo que su primer audio corresponde a la frase completa. La diferencia de claridad frente a tiny-voca-vi 0.2.1, VieNeu-TTS v3 Turbo int8 y ZeroTTS esta dentro del margen de error de al menos uno de los dos modelos de reconocimiento usados (Whisper large-v3 y PhoWhisper). Ambos modelos de reconocimiento ayudaron a ordenar los datos de entrenamiento de ViVút, por lo que los resultados pueden favorecerle. La tabla no mide naturalidad: en una prueba ciega pequena con un oyente del proyecto, VieNeu-TTS v3 Turbo fue preferido en 4 de 6 pares, 2 fueron iguales y ViVút nunca fue preferido; en dos pruebas ciegas, el mismo oyente prefirio ZeroTTS a ViVút en todos los 6 pares.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo corre en CPU con 3,8 MB de pesos en float32 o 1,1 MB en los pesos cuantizados a 12 y 8 bits del paquete web.
- GPU: no aplica; no se documenta soporte GPU. La evaluacion se realizo en un unico hilo de CPU Intel Xeon 6973P-C.
- Cabe en cualquier equipo, incluidos navegadores mediante WebAssembly y dispositivos embebidos.
- Opciones de despliegue: paquetes oficiales `vivut` (PyPI) y `vivut` (npm), carga directa de los ficheros del repositorio con `huggingface_hub.snapshot_download`, servidor compatible con las APIs de voz de OpenAI y Google, y servidor MCP para asistentes de IA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer audio de 5,3 ms y velocidad de 190x respecto al tiempo real en un hilo de CPU, segun la medicion publicada del 24 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Velocidad (CPU, 1 hilo) | Primer audio | Silencio | Ruido | Licencia |
|---|---|---|---|---|---|---|
| ViVút 1.0 | 0,9 M / 3,8 MB | x190 | 5,3 ms | 1,7% | 7,6% | Apache 2.0 |
| sanoTTS vi-nano | no disponible / 0,2 MB | x207 | 2,0 ms | 4,8% | 32,8% | no disponible |
| tiny-voca-vi 0.2.1 | no disponible / 14 MB | x94 | 44 ms (sin streaming intra-frase) | 1,7% | 10,7% | no disponible |
| Piper vais1000 medium | no disponible / 63 MB | x16 | 209 ms (sin streaming intra-frase) | 3,9% | 22,1% | no disponible |
| VieNeu-TTS v3 Turbo int8 | no disponible / 211 MB | x2,2 | 220 ms | 2,5% | 12,4% | Apache 2.0 |
| ZeroTTS 0.1.5 | no disponible / 900 MB | x0,8 | 189 ms | 2,9% | 11,3% | no disponible |

En pruebas ciegas de naturalidad con un oyente del proyecto, VieNeu-TTS v3 Turbo y ZeroTTS fueron preferidos sobre ViVút en la mayoria o totalidad de los pares comparados. La comparativa de licencias y disponibilidad de los sistemas alternativos no esta detallada en la informacion disponible salvo para VieNeu-TTS v3 Turbo (Apache 2.0).

## Limitaciones y advertencias

- Solo vietnamita: las palabras en ingles se pronuncian con los sonidos vietnamitas mas cercanos.
- Naturalidad inferior a la de modelos grandes; los estados de animo son experimentales y, en la primera prueba, un oyente reconocio 5 de 22 clips, no mas que por azar.
- Las silabas sueltas se entienden peor que las frases y las abreviaturas poco frecuentes pueden leerse mal.
- Riesgo de alucinacion o mala lectura en texto no cubierto por el procesamiento de tokens; el proyecto pide informar de lecturas erroneas mediante issues.
- La evaluacion de claridad puede estar sesgada a favor de ViVút porque los modelos de reconocimiento usados (Whisper large-v3 y PhoWhisper) tambien ayudaron a ordenar sus datos de entrenamiento.
- Restriccion etica: no usarlo para imitar a personas reales ni para enganar, y avisar a los oyentes de que la voz es sintetica cuando sea relevante.
- Licencia Apache 2.0 con uso comercial permitido; los datos de entrenamiento proceden de voz generada por VieNeu-TTS v3 Turbo, cuyos hablantes o titulares aceptaron el uso para entrenamiento de IA y voz sintetica segun su model card.
- La cuantizacion a 12 y 8 bits del paquete web puede degradar la calidad respecto al ONNX en float32; no se publican metricas especificas para esa variante.

## Enlaces

- Hugging Face: https://huggingface.co/qtoan23/ViVut-1.0
- Demo en navegador: https://vivut.org
- Demo en ingles: https://vivut.org/en/
- Documentacion: https://vivut.org/en/docs/
- Codigo fuente: https://github.com/toantranct/vivut-tts
- Evaluacion detallada: https://github.com/toantranct/vivut-tts/blob/main/docs/evaluation.md
- PyPI: https://pypi.org/project/vivut/
- npm: https://www.npmjs.com/package/vivut
- Modelo base Chotu-TTS v0.3: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- VieNeu-TTS v3 Turbo (datos de entrenamiento): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
