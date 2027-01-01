# prabanta-dev/NVIDIA-Nemotron-Labs-Dory2.0-4B-JNS

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-JNS es la conversion al formato JNS del modelo NVIDIA Nemotron Labs Dory 2.0 de 4.000 millones de parametros, realizada por el autor prabanta-dev para que sea legible por Janas-LLM, el motor de inferencia en C del proyecto Janas. No se ha reentrenado, podado ni cuantizado nada: el archivo es el GGUF BF16 oficial de NVIDIA reescrito en el orden de lectura de Janas-LLM, con los metadatos transferidos.

El modelo pertenece a la familia de modelos con bucles (looped models): ejecuta un bloque de sus 52 capas entre una y cuatro veces, de modo que mas bucles producen mejores respuestas a cambio de mas computo por token. Esta orientado a razonamiento, uso de herramientas y generacion de texto, y NVIDIA recomienda dos bucles como punto de partida y temperatura 1,0 con top-p 0,95.

Su relevancia practica es permitir inferencia local en ordenadores de consumo sin GPU dedicada potente: el autor reporta ejecuciones en CPU, GPU Arc y NPU AI Boost de un Intel Core Ultra 9 185H, con coincidencia del token mas probable frente a la referencia de 299/300 con un bucle y 295/300 con dos. El modelo no es compatible con la version actual de Janas y Brebus (2026-12-28): la arquitectura `dory2` se leera a partir de la siguiente release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques repetidos en bucle (looped model), 52 capas, identificador `dory2` |
| Parametros totales | 4.000 millones (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (unico archivo en este repositorio); el repositorio base GGUF puede ofrecer otras |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW License Agreement 1.1 (licencia del modelo NVIDIA); Janas-LLM bajo GPL-3.0-or-later |
| Formato de pesos | JNS (formato propietario de Janas-LLM), convertido desde GGUF BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer de 52 capas con un mecanismo de bucles: un bloque de capas se ejecuta entre una y cuatro veces por token. El numero de bucles se elige al abrir el modelo (`--loops <n>` en `janas-chat` y `janas-server`, campo `loops` en la API); sin indicarlo se usa el valor del archivo, cuatro. La arquitectura se identifica como `dory2`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

El modelo razona antes de responder salvo que se le indique lo contrario, y NVIDIA recomienda temperatura 1,0 y top-p 0,95, valores que Janas-LLM adopta como ajustes propios del modelo. La conversion a JNS no altera pesos ni metadatos: solo reescribe el GGUF BF16 en el orden de lectura de Janas-LLM mediante `gguf2jns`. La implementacion de Janas incluye dos optimizaciones relevantes: `--loop-cache last-loop`, que mantiene las claves y valores de las atenciones en bucle en un solo lugar con la memoria de un bucle, y `--draft self`, decodificacion especulativa en la que el modelo redacta con un bucle los tokens que luego verifica con los bucles solicitados.

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Razonamiento: el modelo produce un razonamiento previo a la respuesta en su propio formato, con etiquetas think, antes de contestar.
- Uso de herramientas (tool use): una pregunta con una herramienta termina en la llamada y la respuesta de la herramienta en la replica.
- Razonamiento en varios pasos y ejecucion repetida de capas como sustituto de capacidad de computo extra.
- Inferencia local en CPU, GPU integrada (Arc) y NPU (AI Boost), segun las pruebas del autor.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento local sin GPU dedicada: el modelo se ejecuta en CPU a traves de Janas-LLM con el archivo JNS en BF16, lo que permite respuestas con razonamiento en portatiles y equipos con CPU modernas.
- Agentes con tool calling en entornos de escritorio: el soporte de herramientas y el razonamiento previo a la respuesta permiten integrarlo en flujos agenticos que invocan funciones locales sin depender de la nube.
- Aceleracion con decodificacion especulativa: `--draft self` reutiliza el propio modelo con un bucle para redactar tokens y verificar con los bucles solicitados, util en despliegues donde el coste por token es la restriccion principal.
- Ahorro de memoria en inferencia con bucles: `--loop-cache last-loop` reduce el uso de memoria al compartir claves y valores entre bucles, interesante para equipos con VRAM o RAM limitadas.
- Aprovechamiento de NPU y GPU integrada: las pruebas del autor muestran ejecucion con todas las capas en FP16 en la NPU (253/256 tokens coincidentes con dos bucles y 255/256 con cuatro), adecuado para prototipos en portatiles Intel Core Ultra.
- Evaluacion y comparacion de motores de inferencia: el repositorio incluye cifras de coincidencia con la referencia y datos de `llm_eval`, lo que sirve para validar motores alternativos frente a llama.cpp en la rama que soporta `dory2`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta pruebas de coincidencia del token mas probable frente a la referencia de llama.cpp (pull request 32766, abierto el 1 de enero de 2027), sobre una respuesta generada por el propio modelo (su razonamiento sobre un relato corto):

| Dispositivo | Bucles | Coincidencia con la referencia |
|---|---:|---:|
| CPU, token a token | 1 | 299 de 300 |
| CPU, token a token | 2 | 295 de 300 |
| CPU, token a token | 4 | 299 de 300 |
| GPU, pasada completa, token a token | 1 | 299 de 300 |
| GPU, pasada completa, token a token | 2 | 295 de 300 |
| GPU, pasada completa, token a token | 4 | 300 de 300 |
| GPU como tarjeta con memoria propia, token a token | 2 | 295 de 300 |
| CPU, bloques de 64 | 2 | 252 de 256 |
| GPU products, bloques de 64 | 2 | 252 de 256 |
| GPU, pasada completa, bloques de 64 | 2 | 252 de 256 |
| NPU, 52 de 52 capas en FP16, bloques de 64 | 2 | 253 de 256 |
| NPU, 52 de 52 capas en FP16, bloques de 64 | 4 | 255 de 256 |
| GPU y NPU conjuntas, bloques de 64 | 2 | 253 de 256 |

La diferencia media de logits es de 0,033. El tokenizador reproduce los tokens de la referencia en cuatro textos (11.208 de 11.208), y las plantillas de conversacion se renderizan igual que Jinja2 (36 de 36). No se midieron cifras de velocidad.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo BF16 ocupa 8,24 GB en disco, por lo que la inferencia en BF16 requiere al menos esa cantidad de memoria, mas la reservada para la cache de claves y valores (contexto no disponible).
- GPU recomendadas: el autor no publica requisitos mininos; en las pruebas se usan GPU integrada Intel Arc y NPU AI Boost de un Intel Core Ultra 9 185H, ademas de la CPU. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos especificos; con cuantizaciones menores del repositorio base GGUF seria posible, aunque este repositorio solo distribuye BF16.
- Opciones de despliegue: unicamente Janas-LLM (`janas-chat` y `janas-server`), con soporte experimental de la rama `develop` del proyecto Janas. La rama de llama.cpp con soporte `dory2` (PR 32766) existe pero no esta fusionada.
- Latencia y throughput: no disponible; no se midieron cifras de velocidad.

## Comparativa con modelos similares

No hay datos de rendimiento en benchmarks que permitan una comparativa fiable. Se conocen dos referencias relacionadas:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B (BF16 original) | 4B | No disponible | GGUF, safetensors (no confirmado) | OpenMDW 1.1 | Hugging Face, repo NVIDIA |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF | 4B | No disponible | GGUF | OpenMDW 1.1 | Hugging Face, repo NVIDIA |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-JNS (este) | 4B | No disponible | JNS | OpenMDW 1.1 | Hugging Face, solo Janas-LLM |

No se dispone de puntuaciones de MMLU, HumanEval u otros benchmarks para ninguno de ellos.

## Limitaciones y advertencias

- Compatibilidad: el modelo no funciona en la version actual de Janas y Brebus (2026-12-28) ni en anteriores; requiere una compilacion de la rama `develop`.
- Formatos: los archivos JNS solo se leen con Janas-LLM, no con llama.cpp, vLLM, Ollama ni TGI. El soporte oficial de llama.cpp para `dory2` aun no estaba fusionado el 1 de enero de 2027.
- Cifras de evaluacion: las coincidencias reportadas son frente a una rama no fusionada de llama.cpp y se deben volver a medir cuando se integre. No hay mediciones de velocidad.
- Sesgos, alucinacion y seguridad: la model card remite a las notas de sesgo, explicabilidad, privacidad y seguridad de NVIDIA (`bias.md`, `explainability.md`, `privacy.md`, `safety.md`) incluidas en el repositorio, pero sus contenidos no se detallan en la informacion disponible.
- Contexto e idiomas: no se publica la longitud maxima de contexto ni los idiomas soportados, lo que dificulta planificar despliegues en produccion.
- Licencia: el modelo esta bajo OpenMDW 1.1; el motor que lo lee (Janas-LLM) esta bajo GPL-3.0-or-later, lo que condiciona la distribucion conjunta del software.
- Al ser una conversion sin cambios de pesos, la calidad depende enteramente del modelo NVIDIA original y de la fidelidad de la implementacion de `dory2` en Janas-LLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prabanta-dev/NVIDIA-Nemotron-Labs-Dory2.0-4B-JNS
- Modelo base GGUF de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo original BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Proyecto Janas (motor Janas-LLM): https://github.com/prabanta-dev/janas
- Rama develop de Janas: https://github.com/prabanta-dev/janas/tree/develop
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Pull request de llama.cpp con soporte `dory2`: PR 32766 (abierto el 1 de enero de 2027)
