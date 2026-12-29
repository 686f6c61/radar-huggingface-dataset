# zerodram/DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM

## Resumen

DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM es una reempaquetado comprimido del modelo deepseek-ai/DeepSeek-R1-0528-Qwen3-8B, publicado por el usuario zerodram el 24 de diciembre de 2026. No contiene los pesos originales: los pesos han sido redondeados y reajustados por el compresor de ZeroDRAM para reducir el tamaño del repositorio de 16,4 GB a 3,6 GB en un unico fichero `.zdram`.

El modelo conserva la naturaleza de razonamiento del original (matematicas, logica y codigo) con 8.000 millones de parametros, y esta pensado para ejecutarse en equipos sin GPU con aproximadamente 4 GB de memoria. La utilidad practica depende del runtime propietario ZeroDRAM (version 2.1 o superior): el fichero no es compatible con llama.cpp, Transformers ni otros motores de inferencia.

La relevancia es doble: demuestra un metodo de compresion con perdida que reduce el almacenamiento un 78 % manteniendo una precision equivalente en MMLU (69,2 % frente a 68,9 % del original sobre 979 preguntas), y ofrece una alternativa de despliegue en local para portatiles y servidores sin acelerador grafico. La licencia MIT permite uso comercial, aunque el modelo no ha sido fabricado ni verificado por DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de DeepSeek-R1-0528-Qwen3-8B) |
| Parametros totales | 8.000 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compresion propietaria ZeroDRAM (fichero `.zdram` de 3,6 GB); no se detallan esquemas de bits por peso |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | `.zdram` (propietario, solo ZeroDRAM >= 2.1); no compatible con safetensors, GGUF ni otros |

## Arquitectura y entrenamiento

El modelo subyacente, DeepSeek-R1-0528-Qwen3-8B, es un transformer denso de 8.000 millones de parametros ajustado en la familia Qwen3 y orientado a razonamiento explicito antes de responder. Sobre ese base, zerodram aplica el compresor de su proyecto ZeroDRAM: los pesos se redondean y se reajustan para caber en un unico fichero de 3,6 GB, lo que introduce una divergencia medible de 0,096 respecto a las probabilidades del modelo original en textos no usados durante la compresion.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias en el modelo base; esos datos quedan fuera de la informacion proporcionada. La innovacion destacable del empaquetado es doble: por un lado, el ahorro de almacenamiento y memoria, que permite ejecutar el modelo en unos 4 GB de RAM; por otro, la preservacion de la precision en tareas de razonamiento, con un resultado en MMLU ligeramente superior al reportado por el modelo original (69,2 % frente a 68,9 %), medida que, segun el autor, se realizo sobre las mismas 979 preguntas.

## Capacidades

- Generacion de texto y razonamiento explicito en modo chat con etiquetas think, heredado del modelo base.
- Resolucion de problemas de matematicas y logica.
- Generacion y asistencia en programacion.
- Conversacion multi-turno en formato chat.
- Soporte bilingue en ingles y chino.
- Ejecucion en CPU sin tarjeta grafica, con un limite de memoria configurable (`--memory` en MB) que afecta a la velocidad pero no a la respuesta.
- Modo servidor con interfaz estilo OpenAI (`serve --open`) para integrarse en otros programas.
- Aplicacion de escritorio para macOS que descarga el fichero automaticamente.
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente; no disponible.

## Casos de uso

- Asistencia en resolucion de problemas matematicos en local: el modelo razona antes de responder y puede ejecutarse en portatiles sin GPU, util para estudiantes y profesionales que trabajan con datos sensibles y no quieren depender de la nube.
- Generacion de codigo en entornos aislados: al correr en CPU con 4 GB de RAM, puede desplegarse en contenedores o estaciones sin acelerador para autocompletar y revisar snippets, siempre dentro del runtime ZeroDRAM.
- Chat de atencion interna en ingles o chino: la interfaz estilo OpenAI (`serve --open`) permite integrar el modelo en aplicaciones de empresa que ya hablan ese protocolo, con la restriccion de idiomas en y zh.
- Prototipado academico de tecnicas de compresion: el fichero `.zdram` y las mediciones de divergencia y MMLU permiten reproducir experimentos de compresion con perdida frente al modelo original.
- Despliegue en equipos sin tarjeta grafica: como servidor de pruebas en una maquina de desarrollo con un Intel Xeon de 8 hilos y 2,2 GHz, donde el autor mide 8,7 tokens por segundo.
- Integracion en aplicaciones de escritorio para macOS: la aplicacion distribuida descarga y ejecuta el modelo sin configuracion manual, adecuada para herramientas de escritorio con IA embebida en entornos sin GPU.

## Benchmarks y rendimiento

| Metric a | Original (16,4 GB) | Este fichero (3,6 GB) |
|---|---|---|
| Divergencia de probabilidades | 0 | 0,096 |
| MMLU (979 preguntas) | 68,9 % | 69,2 % |

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El rendimiento medido en el autor es de 8,7 tokens por segundo con 8 hilos de un Intel Xeon a 2,2 GHz y de 77 tokens por segundo con una NVIDIA A100 (`--gpu`).

## Requisitos de hardware

- VRAM/RAM estimada: unos 4 GB para un rendimiento adecuado; por debajo de ese limite el modelo sigue funcionando pero la velocidad cae al ritmo de lectura del fichero desde disco en cada token.
- GPU recomendadas: NVIDIA A100 (el autor reporta 77 tokens por segundo). No se documentan pruebas en RTX 4090, H100 ni otras GPU.
- Compatibilidad con GPU de consumo: no disponible; el modelo esta disenado para CPU, y no se indica compatibilidad con tarjetas de consumo.
- Opciones de despliegue: exclusivamente ZeroDRAM (version 2.1 o superior), en macOS y Linux, en modo `chat` o `serve`; no funciona con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput estimados: 8,7 tokens por segundo en CPU (Intel Xeon de 8 hilos a 2,2 GHz) y 77 tokens por segundo con A100; para memoria inferior a 4 GB, la velocidad esta limitada por el ancho de banda de lectura del disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B (original) | 8.000 millones | no disponible | 68,9 % | MIT | Hugging Face, compatible con Transformers y llama.cpp |
| DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM (este) | 8.000 millones | no disponible | 69,2 % (979 preguntas) | MIT | Solo runtime ZeroDRAM |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM (sugerido por el autor) | 30.000 millones totales, MoE | no disponible | no disponible | no disponible | Solo runtime ZeroDRAM |

El autor recomienda Qwen3-30B-A3B-Instruct-2507-ZeroDRAM si el equipo tiene poca memoria, porque al ser un modelo MoE solo necesita activar una fraccion de sus pesos por token; no se proporcionan cifras de rendimiento comparativas para justificar la recomendacion.

## Limitaciones y advertencias

- Los pesos no son los originales: son redondeados y reajustados por el compresor de ZeroDRAM, por lo que las respuestas difieren de las del modelo de DeepSeek (divergencia reportada de 0,096).
- El fichero solo funciona con ZeroDRAM 2.1 o superior; no es compatible con llama.cpp, Transformers ni otros programas, lo que limita su portabilidad.
- No ha sido fabricado ni verificado por DeepSeek; la model card lo indica explicitamente.
- No se documenta la longitud de contexto, el dataset de entrenamiento ni el numero de tokens; no es posible evaluar riesgos de alucinacion o sesgos con esos datos.
- El soporte idiomatico se limita a ingles y chino; el espanol no figura entre los idiomas listados.
- Por debajo de 4 GB de memoria el rendimiento cae drasticamente, con la velocidad ligada a la lectura del fichero por cada token.
- La licencia MIT permite uso comercial, pero al no existir benchmarks publicos adicionales (HumanEval, GSM8K) no se puede garantizar su calidad en tareas de codigo o matemeticas mas alla de MMLU.
- El fichero se distribuye con un SHA-256 verificable; conviene comprobar la integridad antes de desplegarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay senales de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zerodram/DeepSeek-R1-0528-Qwen3-8B-ZeroDRAM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Compresor ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Resultados y mediciones: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md#large-models
- Aplicacion para macOS: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Alternativa MoE citada por el autor: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
