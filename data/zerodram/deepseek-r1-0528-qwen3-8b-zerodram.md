# zerodram/DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM

## Resumen

DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM es una version recomprimida del modelo de razonamiento deepseek-ai/DeepSeek-R1-0528-Qwen3-8B, distribuida por el proyecto zerodram para su propio runtime. El modelo original destila 8.000 millones de pesos con capacidades de razonamiento paso a paso, matematicas, logica y programacion, y esta variante reduce el fichero de pesos de 16,4 GB a 3,6 GB mediante el compresor propio de ZeroDRAM, que redondea y reajusta los pesos en lugar de aplicar una cuantizacion convencional.

La motivacion es permitir la inferencia en equipos sin GPU dedicada: el autor indica que el modelo se ejecuta en unos 4 GB de memoria RAM en un ordenador convencional. Es relevante ahora porque ofrece un modelo de razonamiento de 8B con una huella de disco y memoria muy reducida, a costa de una divergencia medible respecto a las probabilidades del modelo original y de quedar ligado exclusivamente al runtime ZeroDRAM (version 2.1 o superior).

El repo ocupa 3,6 GB en un unico fichero (`deepseek-r1-8b.zdram`) y la ficha no proporciona detalles propios de la arquitectura del modelo original, como longitud de contexto o composicion exacta del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de DeepSeek-R1-0528-Qwen3-8B (detalles de la arquitectura del base no disponible en la informacion) |
| Parametros totales | 8.000 millones (segun el modelo base DeepSeek-R1-0528-Qwen3-8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato propietario ZeroDRAM (fichero `.zdram` de 3,6 GB, compresion por redondeo y reajuste de pesos); no usa GGUF ni safetensors |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | `.zdram` (propietario, solo ZeroDRAM >= 2.1) |

## Arquitectura y entrenamiento

El modelo es una redistribucion comprimida de DeepSeek-R1-0528-Qwen3-8B, un modelo de 8.000 millones de parametros orientado a razonamiento, con capacidad de "pensar antes de responder" en matematicas, logica y codigo. El autor aclara explicitamente que los pesos no son los originales: el compresor de ZeroDRAM (ubicado en el directorio `large` del repositorio) redondea y reajusta los pesos, por lo que las respuestas difieren respecto al modelo de DeepSeek.

No se incluye en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens, ni si el modelo original utilizo RLHF o DPO. Tampoco se especifican innovaciones tecnicas del modelo base. La innovacion de esta ficha es el propio algoritmo de compresion de ZeroDRAM, cuyo efecto se mide con dos metricas: la divergencia respecto a las probabilidades del modelo original (0,096 sobre textos no usados para construir el fichero) y el resultado en 979 preguntas de MMLU (69,2 % frente a 68,9 % del original).

Esta versión solo funciona con ZeroDRAM, no con llama.cpp, Transformers ni otros programas, y no ha sido revisada ni respaldada por DeepSeek.

## Capacidades

- Generacion de texto, razonamiento paso a paso (etiquetas think), matematicas, logica y codigo.
- Modos de chat y de servidor compatible con la interfaz de OpenAI (`serve deepseek-r1-8b`).
- Ejecucion en CPU mediante el runtime ZeroDRAM, con limite de memoria configurable via `--memory`.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni thinking mode adicional en la informacion disponible.

## Casos de uso

- Inferencia en equipos sin GPU: el fichero de 3,6 GB y la ejecucion en unos 4 GB de RAM permiten usar un modelo de razonamiento de 8B en portatiles o ordenadores de escritorio sin tarjeta grafica.
- Prototipado de asistentes locales de razonamiento: se puede ejecutar el modelo en modo chat via la aplicacion de escritorio o la CLI (`zerodram chat`) para iterar prompts de razonamiento antes de desplegar en produccion.
- Asistencia de razonamiento matemático y logico en entornos aislados: al no requerir conexion a servicios externos, es adecuado para pruebas y tareas de analisis en entornos con restricciones de red.
- Exposición de una API compatible OpenAI a aplicaciones internas: `zerodram serve` expone al modelo de forma local y puede integrarse con herramientas que hablan el protocolo de OpenAI.
- Evaluacion y comparacion frente a la cuantizacion GGUF: el propio autor publica mediciones comparativas frente a ficheros para llama.cpp (docs/results.md), lo que permite evaluar la calidad a menor tamaño.
- Desarrollo de entornos de memoria restringida: con `--memory` por debajo de 4 GB el modelo sigue funcionando a la velocidad de lectura de disco, lo que sirve para pruebas de degradacion controlada en sistemas muy limitados.
- Escenarios de investigacion sobre compresion de modelos: la divergencia KL-esque (0,096) y el examen MMLU (69,2 %) permiten estudiar el efecto de la compression propietaria de ZeroDRAM frente al modelo original.

## Benchmarks y rendimiento

| Modelo | Tamano del fichero | Divergencia vs original | MMLU (979 preguntas) |
|---|---|---|---|
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B original | 16,4 GB | 0 | 68,9 % |
| DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM (esta version) | 3,6 GB | 0,096 | 69,2 % |

Rendimiento de generacion reportado por el autor:

- 8 hilos de una Intel Xeon a 2,2 GHz: 8,7 tokens por segundo.
- Con `--gpu` en una NVIDIA A100: no se indica una cifra concreta en la informacion disponible.

El autor aclara que la velocidad depende del limite `--memory`, no de la respuesta: por debajo de unos 4 GB el modelo funciona aproximadamente a la velocidad de lectura del fichero por cada token. Si hay poca memoria, el propio autor sugiere como alternativa Qwen3 30B-A3B-Instruct-2507-ZeroDRAM, que necesita solo una parte del modelo por token.

No se han publicado resultados de otros benchmarks (HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- Memoria RAM recomendada: aproximadamente 4 GB (`--memory 4000`), o sin limite, para velocidad normal.
- Con menos de 4 GB funciona, pero a la velocidad de lectura de disco por cada token.
- CPU: sin requisitos de GPU; el autor mide 8,7 tok/s con 8 hilos de una Intel Xeon a 2,2 GHz.
- GPU: opcion `--gpu` documentada; el autor cita una NVIDIA A100 aunque sin cifra de throughput en la informacion disponible.
- Descarga y almacenamiento: fichero unico de 3,6 GB (repo de 3,6 GB), frente a los 16,4 GB del original.
- Despliegue: aplicacion de escritorio para macOS, Windows 10/11 y Linux (x86-64 y arm64), o CLI (`zerodram get`, `zerodram chat`, `zerodram serve`) y compilacion desde fuente.
- Compatibilidad: requiere ZeroDRAM version 2.1 o superior; no compatible con llama.cpp, Transformers ni Ollama.
- Latencia y throughput: solo se reporta 8,7 tok/s en CPU Xeon 8 hilos; el resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM | 8B | no disponible | MMLU 69,2 % (979 preguntas); 8,7 tok/s en Xeon 8 hilos | MIT | `.zdram` / solo ZeroDRAM >= 2.1 | Repo en HF, 0 descargas |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B (original) | 8B | no disponible en la informacion | MMLU 68,9 % (979 preguntas) | MIT | Pesos originales (16,4 GB); ejecutable en runtimes estandar | Hugging Face oficial |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30B (A3B MoE segun nombre) | no disponible | no disponible | no disponible | `.zdram` / ZeroDRAM | Repo de zerodram en HF |
| Cuantizaciones GGUF del base para llama.cpp | 8B | no disponible | Comparativa publicada en docs/results.md, sin datos extraidos | MIT (heredada del base) | GGUF / llama.cpp | Repos comunitarios de cuantizacion |

La comparativa directa frente al original es la que mejor cierra: mismo modelo base, misma licencia y MMLU practicamente identico en el conjunto de 979 preguntas, a menos de una cuarta parte del tamaño.

## Limitaciones y advertencias

- Los pesos no son los originales de DeepSeek; son una recombinacion tras compresion, de modo que las respuestas pueden divergir respecto al modelo oficial (divergencia de 0,096).
- Requiere exclusivamente ZeroDRAM 2.1 o superior; no es utilizable con llama.cpp, Transformers, vLLM, Ollama ni otros runtimes, lo que limita la portabilidad y el despliegue en produccion.
- Soporte de idiomas limitado: solo ingles y chino, segun la model card.
- El autor advierte de que el modelo no ha sido creado ni revisado por DeepSeek.
- Con menos de unos 4 GB de memoria disponible el rendimiento cae a la velocidad de lectura del disco por token.
- No se documenta informacion sobre sesgos, alucinacion, longitud de contexto ni comportamiento en produccion en la informacion disponible.
- Licencia MIT: permite uso comercial, pero se hereda del modelo base y conviene revisar los terminos de la distribucion original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y es un proyecto muy reciente (creado el 24 de diciembre de 2026), por lo que carece de validacion comunitaria amplia.

## Enlaces

- [Hugging Face: zerodram/DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM](https://huggingface.co/zerodram/DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM)
- [Repositorio del modelo base](https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B)
- [Repositorio ZeroDRAM (GitHub)](https://github.com/zerodram/zerodram)
- [Compresor de ZeroDRAM (directorio large)](https://github.com/zerodram/zerodram/tree/main/large)
- [Documentacion de resultados y comparativa](https://github.com/zerodram/zerodram/blob/main/docs/results.md)
- [Alternativa sugerida: Qwen3-30B-A3B-Instruct-2507-ZeroDRAM](https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM)
- [Descarga para macOS](https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip)
- [Descarga para Windows](https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip)
- [Descarga para Linux x86-64](https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz)
- [Descarga para Linux arm64](https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz)
