# zerodram/Nemotron-Cascade-8B-ZeroDRAM

## Resumen

Nemotron-Cascade-8B-ZeroDRAM es una version comprimida y reempaquetada del modelo nvidia/Nemotron-Cascade-8B, un modelo de lenguaje de 8.000 millones de parametros orientado a razonamiento, matematicas, codigo y ciencia. La publica el usuario zerodram dentro del ecosistema ZeroDRAM, un runtime de inferencia en CPU disenado para ejecutar modelos grandes con poca memoria. El archivo resultante ocupa 4,3 GB frente a los 16,4 GB de los pesos originales, lo que permite ejecutarlo en unos 5 GB de RAM en un ordenador convencional sin GPU dedicada.

El modelo conserva la capacidad de "pensar antes de responder" o de contestar de forma directa, segun se active el modo de razonamiento (`--think` en el cliente ZeroDRAM o el boton correspondiente en la interfaz de chat). Se distribuye como un unico archivo en formato propio `.zdram` y solo funciona con ZeroDRAM 2.1 o superior.

Su relevancia es practica: demuestra que un modelo de 8B puede ejecutarse en equipos de consumo con un presupuesto de memoria de 5 GB, con una perdida medible de calidad (69,7 % frente a 70,8 % en MMLU sobre 979 preguntas) respecto al original de NVIDIA. No obstante, la compresion es mas agresiva que en otras alternativas del mismo ecosistema, y el autor recomienda Qwen3-30B-A3B para escenarios con muy poca memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 8B; no se detalla en la informacion proporcionada) |
| Parametros totales | 8.000 millones (aproximadamente 8B; 16,4 GB en pesos originales) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (compresion propietaria del compresor de ZeroDRAM; archivo de 4,3 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Open Model License (licencia "other" en metadatos) |
| Formato de pesos | `.zdram` (formato propietario de ZeroDRAM; no compatible con GGUF, safetensors, llama.cpp ni Transformers) |

## Arquitectura y entrenamiento

El modelo base es nvidia/Nemotron-Cascade-8B, de NVIDIA, con 8.000 millones de pesos. La informacion proporcionada no detalla la arquitectura interna (atencion, capas, datos de entrenamiento ni proceso de alineacion como RLHF o DPO). El modelo esta etiquetado como `base_model_relation: quantized`: la version ZeroDRAM se obtiene redondeando y reajustando los pesos originales mediante el compresor propio del proyecto ZeroDRAM (directorio `large` del repositorio).

La innovacion tecnica clave reside en el formato de almacenamiento y en el runtime: cada token requiere todos los pesos del modelo, pero gracias a la compresion el archivo pasa de 16,4 GB a 4,3 GB. El autor documenta que la divergencia de probabilidades frente al original es de 0,169, la perdida mas alta entre los modelos comparados en su suite. El reajuste de pesos hace que las respuestas difieran de las del modelo original.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento opcional (etiquetas think activables con `--think` o mediante la interfaz de chat).
- Razonamiento matematico y cientifico.
- Generacion y analisis de codigo.
- Soporte de conversacion de chat multi-turno.
- Ejecucion en CPU sin tarjeta grafica mediante ZeroDRAM.
- Interfaz compatible con la API de OpenAI a traves del comando `serve`, para integracion con aplicaciones externas.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistente local en portatiles y equipos de escritorio sin GPU: ZeroDRAM permite ejecutar el modelo en unos 5 GB de RAM, con un rendimiento aproximado de 7,8 tokens por segundo sobre un Intel Xeon de 2,2 GHz y 8 hilos, o sobre una NVIDIA A100 si se usa `--gpu`. Es adecuado para usuarios que priorizan privacidad y no quieren depender de la nube.
- Resolucion de problemas matematicos y cientificos fuera de linea: el modelo esta entrenado para problemas de matematicas, codigo y ciencia, y el modo de razonamiento permite mostrar el proceso antes de dar la respuesta final.
- Apoyo a programadores en entornos con restricciones de memoria: generacion y revision de codigo en equipos modestos con ZeroDRAM, usando el comando `serve` para exponer una API compatible con OpenAI y conectarla a editores o scripts.
- Portabilidad entre sistemas operativos: se ofrece binario para macOS, Windows 10/11 y Linux (x86-64 y arm64), lo que permite desplegar el mismo archivo en flotas heterogeneas con un gestor de descargas integrado (`zerodram get nemotron-cascade-8b`).
- Pruebas de concepto de investigacion sobre compresion y cuantizacion de modelos: la divergencia de 0,169 y la caida de MMLU de 70,8 % a 69,7 % sirven como referencia para comparar esquemas de compresion.
- Educacion y experimentacion: el modo sin pensamiento reduce latencia para tareas simples, mientras que el modo con etiquetas think permite explicar el razonamiento a estudiantes.
- Ejecucion en terminal para scripting y automatizacion: el comando `chat` con `--memory 5000` permite fijar un limite de memoria y obtener respuestas reproducibles en pipelines de procesamiento de texto en ingles.

## Benchmarks y rendimiento

| | Tamano | Divergencia | MMLU (979 preguntas) |
|---|---|---|---|
| Original (nvidia/Nemotron-Cascade-8B) | 16,4 GB | 0 | 70,8 % |
| Nemotron-Cascade-8B-ZeroDRAM | 4,3 GB | 0,169 | 69,7 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor indica que la comparacion con archivos para llama.cpp y todas las mediciones estan en `docs/results.md` del repositorio de ZeroDRAM.

## Requisitos de hardware

- VRAM/RAM estimada: unos 5 GB de RAM para inferencia rapida; con menos memoria el modelo sigue funcionando pero a velocidad limitada por la lectura del archivo en disco por token.
- GPU recomendada: NVIDIA A100 75 (usando el flag `--gpu`); el autor no documenta otras GPU.
- CPU: funciona en un Intel Xeon de 2,2 GHz con 8 hilos, con un rendimiento de 7,8 tokens por segundo.
- Caben en GPU de consumo: no se indican modelos concretos de GPU de consumo, aunque el caso de uso principal es CPU sin tarjeta grafica.
- Opciones de despliegue: exclusivamente ZeroDRAM 2.1 o superior (aplicaciones de escritorio para macOS, Windows y Linux, o compilacion desde el codigo fuente); el comando `serve` expone una interfaz tipo OpenAI. No compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 7,8 tokens por segundo con 8 hilos de Xeon a 2,2 GHz. El parametro `--memory` afecta a la velocidad pero no a las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Cascade-8B-ZeroDRAM | ~8B | no disponible | MMLU 69,7 % | NVIDIA Open Model License | Solo en ZeroDRAM |
| nvidia/Nemotron-Cascade-8B (original) | ~8B | no disponible | MMLU 70,8 % | NVIDIA Open Model License | Hugging Face (pesos originales) |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30B totales (activos no disponibles) | no disponible | no disponible | no disponible en la informacion | Solo en ZeroDRAM |
| Archivos para llama.cpp del mismo modelo | 8B | no disponible | no disponible (referenciados en `docs/results.md`) | NVIDIA Open Model License | llama.cpp |

El autor recomienda Qwen3-30B-A3B-Instruct-2507-ZeroDRAM si el usuario tiene poca memoria, porque aunque es mas grande, cada token solo necesita una parte pequeña de sus pesos (es una variante con parametros activos reducidos). La comparacion cuantitativa con llama.cpp esta enlazada pero no se incluyen cifras en la informacion proporcionada.

## Limitaciones y advertencias

- No son los pesos originales de NVIDIA: los pesos se redondearon y reajustaron, por lo que las respuestas difieren del modelo base.
- La compresion pierde mas calidad que en otros modelos del mismo ecosistema segun el propio autor (divergencia 0,169).
- Solo funciona con ZeroDRAM 2.1 o superior y en el formato `.zdram`; no es compatible con llama.cpp, Transformers ni otras herramientas.
- No esta fabricado ni verificado por NVIDIA, pese a heredar su licencia.
- Cada token necesita todos los pesos, por lo que la inferencia es lenta si no se dispone de aproximadamente 5 GB de RAM.
- Soporte exclusivo de ingles (`en`), con limitada aplicabilidad multilingue.
- No se documentan sesgos conocidos, limites de contexto, capacidad de tool calling ni riesgos de alucinacion especificos en la informacion disponible; el riesgo general de alucinacion propia de los modelos de lenguaje no se cuantifica.
- El uso comercial esta sujeto a la NVIDIA Open Model License; debe revisarse el texto completo en el enlace de licencia. El repositorio incluye copias en `LICENSE.txt` y `NOTICE.txt`.
- El checksum SHA-256 del archivo se publica para verificar integridad: `bfaa733a052b7d1c0dc0dda1e8e8eaca5093fb9a849f369a478c37e29374548b`.
- El modelo tiene un uso publico practicamente nulo en el momento de la redaccion (0 descargas, 0 likes), por lo que no hay evidencia de campo sobre su estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/zerodram/Nemotron-Cascade-8B-ZeroDRAM
- Modelo base: https://huggingface.co/nvidia/Nemotron-Cascade-8B
- Repositorio ZeroDRAM: https://github.com/zerodram/zerodram
- Documentacion de resultados: https://github.com/zerodram/zerodram/blob/main/docs/results.md#large-models
- Compresor ZeroDRAM: https://github.com/zerodram/zerodram/tree/main/large
- Version relacionada: https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Descargas de la aplicacion: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip, https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip, https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz, https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
