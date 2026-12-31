# zerodram/MiniCPM5-15B-A2.5B-ZeroDRAM

## Resumen

MiniCPM5-15B-A2.5B-ZeroDRAM es una cuantizacion especializada del modelo MoE openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario zerodram. Su objetivo es ejecutar un modelo de 15.000 millones de parametros totales (2.500 millones activos por token) en equipos sin GPU y con tan solo 8 GB de RAM, comprimiendo los pesos a 3,8 bits por peso en un archivo de 7,2 GB frente a los aproximadamente 30 GB del original. Para ello utiliza el formato propietario `.zdram` y requiere el runtime ZeroDRAM 4.1 o superior, que gestiona el desalojo a SSD y la carga selectiva de pesos.

El paquete incluye dos ficheros auxiliares: un "scout" de 254 MB derivado de la red DSpark de OpenBMB para decodificacion especulativa y un "sieve" de 52 MB para filtrar el vocabulario de 130.560 tokens antes del calculo exacto. La model card reporta una divergencia media de 0,041 respecto al modelo original y una coincidencia del 94 % en el token mas probable, con un rendimiento de 66 tokens/s en un MacBook Air M4 de 16 GB sin limite de memoria y de 3,5 tokens/s con un limite de 1 GB.

Su relevancia radica en demostrar que un MoE de 15B puede ejecutarse en hardware de consumo extremadamente limitado mediante compresion agresiva y offload a SSD, aunque a costa de perder compatibilidad con el ecosistema estandar (llama.cpp, Transformers, vLLM) y de reducir el contexto de 524.288 a 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de MiniCPM5-15B-A2.5B |
| Parametros totales | 15.000 millones |
| Parametros activos | 2.500 millones |
| Longitud de contexto | 131.072 tokens (el original soporta 524.288) |
| Tipos de cuantizacion | Formato propietario `.zdram` a 3,8 bits por peso; no soporta GGUF ni safetensors |
| Idiomas soportados | Ingles y chino (mejor rendimiento); italiano con mas errores que Qwen4 35B |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zdram` (7,2 GB), `.scout` (254 MB), `.sieve` (52 MB); solo compatible con ZeroDRAM 4.1+ |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 15B parametros totales y 2,5B activos por token. La version ZeroDRAM no reentrena los pesos: los redondea y reajusta mediante el compresor de ZeroDRAM para alcanzar 3,8 bits por peso, lo que reduce el archivo de unos 30 GB a 7,2 GB. La model card indica que todos los pesos fueron redondeados y reajustados, y que una parte de los textos de ajuste procede de los conjuntos UltraData de OpenBMB.

El runtime incorpora dos innovaciones: un fichero `scout` basado en la red DSpark de openbmb/MiniCPM5-15B-A2.5B-DSpark que predice los siguientes tokens para verificar varios en una sola pasada (decodificacion especulativa), y un fichero `sieve` que identifica los pocos tokens probables entre los 130.560 del vocabulario para calcular solo esos con exactitud. Segun la model card, ambos ficheros aceleran la inferencia sin alterar las respuestas. El desalojo a SSD permite fijar un limite de memoria (`--memory`) que afecta a la velocidad pero no a la salida.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento con modo de pensamiento: el modelo puede pensar antes de responder o contestar directamente; la model card menciona etiquetas think.
- Generacion de codigo: la model card reporta 88/90 tareas en Python, 13/15 en JavaScript y 15/15 en SQL (116/120 en tres rondas de 40 tareas con temperatura 0,6).
- Aritmetica: 40/40 calculos correctos segun la model card.
- Uso de herramientas (tool calling): la model card incluye "work with tools" como categoria evaluada en la tabla de divergencia.
- Ejecucion en equipos sin GPU y con 8 GB de RAM mediante offload a SSD y limite de memoria configurable.
- Interfaz compatible con OpenAI mediante el subcomando `serve` de ZeroDRAM.
- No se mencionan capacidades de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatiles sin GPU: con 7,4 GB de memoria el modelo alcanza 66 tokens/s en un MacBook Air M4, lo que permite chat interactivo en equipos de consumo sin tarjeta grafica dedicada.
- Generacion de codigo en entornos con RAM limitada: la tasa de exito de 116/120 tareas en Python, JavaScript y SQL lo hace adecuado para autocompletado y generacion de scripts en estaciones de trabajo modestas, siempre que se acepte el runtime ZeroDRAM.
- Automatizacion de tareas con tool calling: la categoria "work with tools" evaluada en la model card y la interfaz compatible con OpenAI (`serve`) permiten integrarlo como backend de agentes ligeros en local.
- Inferencia en servidores con restricciones de memoria: el parametro `--memory` permite fijar un techo de RAM (por ejemplo 2 GB a 8 tokens/s o 1 GB a 3,5 tokens/s) para convivir con otros procesos en la misma maquina.
- Prototipado de aplicaciones de razonamiento en ingles y chino: el modo de pensamiento y las etiquetas think permiten alternar entre respuestas directas y cadenas de razonamiento segun la tarea.
- Educacion e investigacion sobre cuantizacion extrema: el paquete documenta divergencias por dominio (matematicas 0,007; codigo 0,010; conversacion 0,057) y sirve como caso de estudio de compresion a 3,8 bits con offload a SSD.
- Despliegue en macOS, Windows y Linux sin dependencias de CUDA: los binarios oficiales de ZeroDRAM cubren x86-64, arm64 y Apple Silicon, lo que facilita distribuir el modelo en flotas heterogeneas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Divergencia global respecto al original | 0,041 |
| Divergencia en matematicas | 0,007 |
| Divergencia en codigo | 0,010 |
| Divergencia en uso de herramientas | 0,035 |
| Divergencia en conversacion | 0,057 |
| Divergencia en italiano | 0,068 |
| Divergencia en paginas web | 0,085 |
| Coincidencia del token mas probable | 94 de 100 |
| Tareas de programacion (Python/JS/SQL) | 116 de 120 (88/90, 13/15, 15/15) |
| Calculos aritmeticos | 40 de 40 |
| Comparacion con GGUF Q4_K_M (9,1 GB) en llama.cpp | 39 de 40 en la primera ronda frente a 38 de 40 |

Rendimiento en MacBook Air M4 (16 GB, sin ventilador), mediana de ocho respuestas de hasta 150 tokens:

| Limite de memoria | Tokens por segundo | Primer token tras |
|---|---|---|
| Sin limite (7,4 GB) | 66 | 0,2 s |
| 4 GB | 24 | 1,1 s |
| 2 GB | 8,0 | 1,5 s |
| 1 GB | 3,5 | 1,6 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU con offload a SSD.
- RAM: desde 1 GB con limite `--memory` (3,5 tokens/s) hasta 7,4 GB sin limite (66 tokens/s en M4); la model card lo declara apto para equipos con 8 GB de memoria.
- GPU recomendadas: no aplica; no se documenta soporte de GPU en la informacion disponible.
- Almacenamiento: 7,5 GB de repo (7,2 GB `.zdram` + 254 MB `.scout` + 52 MB `.sieve`), mas espacio temporal para el offload a SSD.
- Despliegue: exclusivamente mediante ZeroDRAM 4.1 o superior (app de escritorio para macOS, Windows 10/11 y Linux x86-64/arm64, o CLI `zerodram get`, `zerodram chat`, `zerodram serve`). No es compatible con llama.cpp, Transformers, vLLM, Ollama ni TGI.
- Latencia y throughput: primer token entre 0,2 s y 1,6 s segun el limite de memoria; throughput de 3,5 a 66 tokens/s en MacBook Air M4 segun la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-ZeroDRAM | 15B totales, 2,5B activos | 131.072 | `.zdram`, solo ZeroDRAM | Apache-2.0 | 7,2 GB, ejecutable sin GPU |
| openbmb/MiniCPM5-15B-A2.5B (original) | 15B totales, 2,5B activos | 524.288 | safetensors, Transformers | Apache-2.0 | ~30 GB, requiere runtime estandar |
| MiniCPM5-15B-A2.5B en GGUF Q4_K_M | 15B totales, 2,5B activos | no disponible | GGUF, llama.cpp | Apache-2.0 | 9,1 GB; 39/40 frente a 38/40 en la primera ronda segun la model card |
| Qwen4 35B | no disponible | no disponible | no disponible | no disponible | Mencionado solo como referencia de calidad en italiano |

## Limitaciones y advertencias

- No son los pesos originales: todos los pesos fueron redondeados y reajustados por el compresor de ZeroDRAM, por lo que las respuestas pueden diferir de las del modelo base.
- Compatibilidad restringida: el archivo solo funciona con ZeroDRAM 4.1 o superior; no carga en llama.cpp, Transformers, vLLM, Ollama ni TGI.
- Contexto reducido: 131.072 tokens frente a los 524.288 del original.
- No esta fabricado ni verificado por OpenBMB, segun la propia model card.
- Riesgo de alucinacion inherente a un modelo de lenguaje; la cuantizacion a 3,8 bits anade divergencia medible (0,041 global, hasta 0,085 en paginas web).
- Multilingue limitado: optimizado para ingles y chino; en italiano comete mas errores que Qwen4 35B.
- Rendimiento dependiente del limite de memoria: con 1 GB baja a 3,5 tokens/s, lo que puede ser insuficiente para uso interactivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de mantenimiento continuado por parte de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero las modificaciones (redondeo y reajuste de pesos, cambio de formato) deben tenerse en cuenta al redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerodram/MiniCPM5-15B-A2.5B-ZeroDRAM
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Red DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Repositorio ZeroDRAM: https://github.com/zerodram/zerodram
- Compresor de ZeroDRAM: https://github.com/zerodram/zerodram/tree/main/large
- Instrucciones de compilacion: https://github.com/zerodram/zerodram#start
- Descarga macOS: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip
- Descarga Windows: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip
- Descarga Linux x86-64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz
- Descarga Linux arm64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
