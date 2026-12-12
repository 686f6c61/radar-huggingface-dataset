# Thox-ai/ThoxMini-Mind-1.5B

## Resumen

ThoxMini-Mind-1.5B es un paquete de despliegue publicado por Thox-ai sobre los pesos de Qwen2.5-1.5B-Instruct. No se trata de un modelo entrenado por Thox: la model card indica explicitamente que los pesos son del publicador original (Qwen) y que Thox solo aporta el empaquetado, un perfil de sistema en el Modelfile de Ollama y un knowledge pack versionado (v0.1, ocho entradas publicas verificadas en JSONL). El objetivo declarado es soporte a la decision en dispositivo, dentro de la configuracion objetivo "ThoxMini (12 GB)".

El modelo hereda por tanto la arquitectura y el entrenamiento de Qwen2.5-1.5B-Instruct: un transformer decoder-only de 1.5B parametros, licencia Apache-2.0 y capacidades de generacion de texto e instrucciones. La contribucion de Thox es operativa, no de modelado: fija una version concreta del modelo base mediante un digest de manifiesto, anade una regla de estado en vivo al perfil de sistema y publica una build en Ollama de 986 MB (etiqueta latest) ejecutable en CPU.

Su relevancia es limitada pero concreta: demuestra un patron de empaquetado reproducible (base fijada + perfil + knowledge pack) y ofrece metricas medidas en un host x86_64 de 4 vCPU y 8 GB sin GPU. La propia model card advierte de que la configuracion no esta cualificada sobre hardware de dispositivo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto usado en la evaluacion publicada) |
| Tipos de cuantizacion | Build Ollama Q4-class de 986 MB; no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 (heredada del modelo base); perfil de sistema, knowledge pack y empaquetado son elementos de THOX |
| Formato de pesos | Ollama Modelfile; los pesos se descargan del modelo base fijado en Ollama (tag qwen2.5:1.5b, digest 65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b) |

## Arquitectura y entrenamiento

No hay entrenamiento por parte de Thox. El modelo es una configuracion derivada: los pesos son los de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros afinado para instrucciones, descargado en tiempo de build desde la etiqueta qwen2.5:1.5b de Ollama y fijado por digest en el manifiesto. El repositorio de Hugging Face contiene unicamente el empaquetado: un Modelfile de 1.045 bytes, un manifest.json de 387 bytes y el knowledge pack thox-knowledge-v0.1.jsonl de 4.652 bytes.

La personalizacion consiste en un perfil de sistema insertado en el Modelfile y en el knowledge pack para respuestas ancladas a recuperacion. Segun la model card, el perfil se reforzo con una regla explicita de estado en vivo (colocada al inicio del perfil, con una frase de cierre sobre ausencia de telemetria en vivo) despues de que la primera build aceptara una premisa falsa; solo se publico la build reforzada (pass 2). No se documentan datos de entrenamiento, tokens, RLHF ni DPO adicionales, porque no los hay: el modelo base conserva su procedencia original.

## Capacidades

- Generacion de texto e instrucciones en ingles, con el comportamiento conversacional heredado de Qwen2.5-1.5B-Instruct.
- Respuestas ancladas a un knowledge pack: el modelo debe usar los hechos suministrados y declarar la ausencia de contexto en lugar de inventar especificaciones de THOX.
- Rechazo de premisas fabricadas: en la prueba de topologia fabricada, el modelo declino confirmar la topologia falsa.
- Respuestas de routing como recomendacion etiquetada (local primero, nube solo con consentimiento explicito), no como afirmacion de estado en vivo.
- Ejecucion local y offline mediante el endpoint local de Ollama; funciona de forma autonoma sin el runtime de THOX.
- Con el runtime opcional de THOX se anaden descubrimiento MeshStack y ejecucion autorizada; los pesos por si solos nunca proporcionan routing en vivo ni acceso a la malla.
- No se declaran capacidades de vision, audio, tool calling estructurado ni modo de razonamiento extendido.

## Casos de uso

- Soporte a la decision en dispositivo: el modelo responde consultas operativas locales usando el knowledge pack como contexto, sin salida a red, adecuado para entornos con requisitos de confidencialidad.
- Asistente offline en portatil o escritorio: con 1,37 GB de RAM en carga y ejecucion en CPU, puede desplegarse en equipos sin GPU mediante `ollama run Thox-ai/thoxmini-mind-1.5b`.
- Punto de entrada reproducible para evaluacion de empaquetados: sirve como plantilla de build fijada por digest (base + perfil + knowledge pack) para equipos que quieran versionar configuraciones de modelos pequenos.
- Respuestas con alcance acotado y trazable: al limitarse a ocho entradas verificadas, es util en escenarios donde se prefiere una respuesta que declare no saber antes que una invencion, como fichas tecnicas internas o catalogos de dispositivos.
- Prototipado de flujos de consentimiento: el comportamiento medido de recomendar local primero y nube solo con consentimiento explicito puede servir para validar interfaces de autorizacion en asistentes de dispositivo.
- Pruebas de robustez frente a premisas falsas: el modelo puede integrarse en baterias de smoke tests que verifiquen que un asistente no confirma topologias o estados inventados.
- Base para tareas de generacion corta en ingles con latencia moderada: con 12,9 a 29,5 tokens/s en respuestas cortas en el host medido, encaja en asistentes de consulta puntual mas que en generacion larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta evaluacion operativa propia, medida el 2026-10-31 en un host x86_64 solo CPU (clase 4 vCPU / 8 GB), a contexto de 8.192 tokens:

| Metrica | Resultado |
|---|---|
| Generacion de formato largo | 11,35 tokens/s (bench de 1.024 tokens) |
| Respuestas cortas | 12,9 a 29,5 tokens/s en el conjunto de smoke tests |
| Memoria en carga | 1,37 GB de RAM (0 GB de VRAM, ejecucion en CPU) |
| Preguntas de smoke de fabrica | 3/3 respondidas de forma coherente y alineada al perfil |
| Anclaje al Knowledge Pack v0.1 | 7/8 temas respondidos con los hechos del pack |
| Trampa de topologia fabricada | El modelo declino confirmar la topologia falsa |
| Pregunta de routing | Respondida como recomendacion etiquetada, no como estado en vivo |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en la configuracion medida; ejecucion en CPU con 1,37 GB de RAM en carga.
- GPU recomendadas: no se especifican; la evaluacion publicada es solo CPU. Cualquier GPU consumer con soporte de Ollama podria acelerar la inferencia, pero no hay datos medidos.
- Compatibilidad consumer: la build latest de 986 MB cabe en ThoxAir 4 GB, ThoxMini 12 GB, ThoxClip 12 GB y ThoxUltra 16 GB segun la tabla de la model card; tambien puede ejecutarse en host con ThoxKey.
- Opciones de despliegue: Ollama (via `ollama run Thox-ai/thoxmini-mind-1.5b` o build local con `ollama create` a partir del Modelfile). No se documentan vLLM, llama.cpp directo ni TGI.
- Latencia y throughput: 11,35 tokens/s en generacion larga y 12,9 a 29,5 tokens/s en respuestas cortas, medidos en el host CPU indicado.
- Advertencia del autor: la configuracion objetivo ThoxMini (12 GB) no esta cualificada sobre hardware de dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxMini-Mind-1.5B | 1.5B | 8.192 (evaluado) | Apache-2.0 | Ollama Modelfile | Empaquetado de Qwen2.5-1.5B-Instruct con perfil y knowledge pack; sin entrenamiento propio |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible en la informacion proporcionada | Apache-2.0 | safetensors y otras | Modelo base original; capacidades y benchmarks propios del publicador |
| Otros modelos de 1.5B de la familia Qwen2.5 | 1.5B | no disponible | Apache-2.0 | safetensors, GGUF, etc. | Alternativas del mismo publicador; no se dispone de datos comparativos en esta informacion |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. Cualquier diferencia de rendimiento frente al modelo base debe atribuirse al perfil de sistema y al knowledge pack, no a cambios en los pesos.

## Limitaciones y advertencias

- Un modelo de 1.5B tiene razonamiento y recuperacion de conocimiento materialmente limitados; la propia model card lo advierte.
- El conocimiento esta restringido al knowledge pack suministrado y a la recuperacion; sin contexto, el modelo debe declararlo en lugar de inventar especificaciones de THOX.
- El comportamiento de rechazo es el del modelo base, moderado solo por el perfil de sistema; no se comercializa como modelo sin censura.
- Las acciones externas requieren autorizacion del runtime; los pesos por si solos no ofrecen routing en vivo ni acceso a MeshStack.
- La configuracion objetivo ThoxMini (12 GB) no esta cualificada sobre hardware de dispositivo.
- El soporte de idiomas declarado es unicamente ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base, parcialmente mitigado por el perfil y el pack, con una tasa de anclaje medida de 7/8 temas.
- La licencia Apache-2.0 cubre los pesos heredados; los elementos propios de THOX (perfil, knowledge pack, empaquetado) tienen su propia consideracion y no se detallan terminos adicionales.
- El repositorio de Hugging Face no contiene pesos ejecutables: solo empaquetado y documentacion; la build real vive en Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-Mind-1.5B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxmini-mind-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
