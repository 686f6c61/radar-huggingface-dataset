# netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF

## Resumen

Qwen4-35B-A3B-opencode-adapted-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B con el adaptador OpenCode de Harness Hub fusionado en los pesos. El modelo original pertenece a Qwen (Qwen4-35B-A3B), un modelo MoE multimodal (image-text-to-text) de 35B parametros nominales; el adaptador lo especializa para actuar como cerebro de OpenCode, un agente de programacion autonomo, en los tres niveles de esfuerzo de razonamiento disponibles (`low`, `high`, `xhigh`). Los cuantizados los publica el usuario netprojects, con 18.141 descargas y licencia Apache 2.0.

Los archivos GGUF, generados con llama.cpp (build b12974 con soporte para Qwen4), cubren desde Q2_K hasta Q8_0 (25,2 GB a 60,0 GB) e incluyen variantes propias "LayerFit" (Q2_K_XL, Q3_K_XL) e imatrix. El paquete incorpora un archivo de proyeccion multimodal (`mmproj-Qwen4-35B-A3B-BF16.gguf`) para entrada de imagenes. Destaca por empaquetar en un solo artefacto un modelo multimodal de razonamiento y un adaptador de agente en formatos ejecutables en Apple Silicon y GPU consumer.

La relevancia actual reside en su especializacion para agentes de codigo: Harness Hub reporta hasta 24-34% menos tokens de salida por intento resuelto en SWE-bench Pro y 30-45% menos en Terminal-Bench 2.1 en el modelo sin cuantizar bajo OpenCode, además de menos llamadas a herramientas. netprojects advierte que no ha medido esos benchmarks sobre los archivos GGUF.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text); union de proyeccion de vision + transformer MoE; detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 en el ejemplo de ejecucion (`-c 32768`); contexto maximo oficial no disponible |
| Tipos de cuantizacion | Q2_K, LayerFit-Q2_K_XL, LayerFit-Q3_K_XL, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0; variante imatrix; mmproj BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Modelo base | harness-hub/Qwen4-35B-A3B-opencode-adapted (a partir de Qwen/Qwen4-35B-A3B) |
| Tamano del repositorio | 405.8 GB |
| Pipeline | image-text-to-text |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) multimodal que procesa imagenes y texto: el pipeline declarado es image-text-to-text y el archivo `mmproj` (0,9 GB, BF16) proyecta las salidas del codificador visual. netprojects indica que el adaptador OpenCode fue fusionado sobre los pesos BF16 de Qwen4-35B-A3B (revision `e45bb952`, con pesos MTP actualizados) mediante la suma W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atencion entrenadas por el adaptador, sin modificar la parte de vision. El adaptador proviene de Harness Hub (revision `2061455f`).

El adaptador OpenCode ajusta el comportamiento del modelo para actuar como agente de codigo, con modos de esfuerzo de razonamiento (`low`, `high`, `xhigh`) seleccionables por peticion mediante `chat_template_kwargs`. El modelo incluye pesos MTP (multi-token prediction), y los GGUF se generaron con llama.cpp b12974, usando imatrix y un esquema propio de cuantizacion por capas llamado LayerFit. No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo controlables por peticion (`low`, `high`, `xhigh`).
- Programacion y edicion de codigo como agente autonomo, optimizado para OpenCode.
- Tool calling / function calling y encadenamiento multi-paso de herramientas: el autor verifica cada archivo con `llama-server` mediante una llamada a herramienta con resultado devuelto.
- Entrada multimodal de imagen y texto mediante `--mmproj` (validado con dos imagenes y una pregunta solo de texto).
- Capacidades multilingues: no disponibles como lista; la evaluacion KL del autor usa texto en cinco idiomas.
- Comportamiento conversacional en plantilla Jinja compatible: `llama-server` con `--jinja`.
- Pesos MTP (multi-token prediction) presentes en el modelo base.
- Capacidades de agente a largo plazo (planificacion, uso reiterado de herramientas) inferidas de su adaptacion a OpenCode; sin detalle adicional disponible.

## Casos de uso

- Agente de programacion en terminal: usado como modelo de OpenCode para resolver tareas de repositorio con edicion de codigo, ejecucion de comandos y uso de herramientas, reduciendo tokens de salida por tarea resuelta segun las medidas de Harness Hub.
- Asistente de revision de codigo en CI/CD: integrado mediante `llama-server` con tool calling y modo de esfuerzo `high` para revisar pull requests, proponer parches y justificar decisiones.
- Depuracion de errores con imagen: analisis de capturas de pantalla, diagramas o fotos de salida de consola en combinacion con texto, gracias al archivo `mmproj` BF16.
- Automatizacion de tareas de desarrollo en local (offline) en equipos Apple Silicon de 48-64 GB, ejecutando Q4_K_XL o Q6_K con 16K-32K de contexto sin depender de la nube.
- Evaluacion e investigacion de MoE cuantizados: el autor publica divergencia KL respecto al BF16 y una prueba de 50 preguntas GSM8K, util para comparar impacto de cuantizacion.
- Generacion de codigo con razonamiento bajo demanda: alternar `low`/`high`/`xhigh` por peticion permite ajustar coste y latencia en pipelines con presupuesto de tokens.
- Despliegue en endpoint compatible con OpenAI: el tag `endpoints_compatible` y `llama-server` permiten integrarlo en aplicaciones existentes que consumen la API.

## Benchmarks y rendimiento

El autor no ha benchmarkeado los archivos GGUF en SWE-bench ni Terminal-Bench; cita las cifras de Harness Hub medidas sobre el modelo sin cuantizar bajo OpenCode.

| Prueba | Esfuerzo | Cambio de tokens de salida | Cambio de precision | Fuente |
|---|---|---|---|---|
| SWE-bench Pro | low | -24% a -34% por intento resuelto | -2,6 p.p. | Harness Hub |
| SWE-bench Pro | high | -24% a -34% por intento resuelto | -2,6 p.p. | Harness Hub |
| SWE-bench Pro | xhigh | -24% a -34% por intento resuelto | +1,3 p.p. | Harness Hub |
| Terminal-Bench 2.1 | low | -30% a -45% por intento resuelto | -3,0 p.p. | Harness Hub |
| Terminal-Bench 2.1 | high | -30% a -45% por intento resuelto | -1,4 p.p. | Harness Hub |
| Terminal-Bench 2.1 | xhigh | -30% a -45% por intento resuelto | +2,4 p.p. | Harness Hub |

Medidas propias del cuantizador (llama.cpp b12974):

| Archivo | Tamano | KL vs BF16 (8 dominios) | GSM8K (aciertos/50) | Memoria pico (ctx 16K) | Encaje |
|---|---|---|---|---|---|
| Q2_K | 25,2 GB | no disponible | no disponible | 15 GB | Mac 24 GB |
| LayerFit-Q2_K_XL | 28,0 GB | 0,154 | no disponible | 18 GB | Mac 32 GB |
| LayerFit-Q3_K_XL | 30,9 GB | 0,094 | no disponible | 20 GB | Mac 32 GB |
| Q4_K_M | 35,2 GB | 0,060 | 48 | 24 GB | Mac 48 GB |
| Q4_K_XL (recomendado) | 38,8 GB | no disponible | no disponible | 25 GB | Mac 48 GB |
| Q5_K_M | 41,0 GB | no disponible | no disponible | 26 GB | Mac 48 GB |
| Q6_K | 51,3 GB | no disponible | no disponible | 30 GB | Mac 48 GB |
| Q8_0 | 60,0 GB | no disponible | no disponible | 38 GB | Mac 64 GB |
| mmproj BF16 | 0,9 GB | – | – | ~1 GB adicional | – |

La KL se midio sobre 49 ventanas de 512 tokens en cinco idiomas; GSM8K es una muestra de 50 preguntas, por lo que diferencias de 1-2 aciertos no son significativas. La memoria pico aprovecha `--lazy-mode on`, que mantiene la tabla n-gram en SSD.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 15 GB (Q2_K) a 38 GB (Q8_0), medidos por el autor a 16K de contexto; capturas mayores de contexto incrementan la memoria.
- Recomendado: Q4_K_XL (38,8 GB de archivo, 25 GB de memoria pico en las pruebas del autor).
- Apple Silicon: Q2_K/Q2_K_XL/Q3_K_XL caben en Mac de 24-32 GB; Q4_K_M/Q4_K_XL/Q5_K_M/Q6_K en Mac de 48 GB; Q8_0 en Mac de 64 GB.
- GPU NVIDIA: no hay cifras oficiales para este repo; por tamano de archivo, Q4_K_M (35,2 GB) requiere al menos una GPU de 40 GB o dos de 24 GB (p. ej., 2x RTX 4090/A6000), y Q8_0 (60 GB) una A100/H100 de 80 GB. No confirmado en la informacion proporcionada.
- Opciones de despliegue: `llama.cpp` (build con soporte Qwen4, probado con b12974) y las aplicaciones basadas en el, como `llama-server`. No se mencionan vLLM, Ollama ni TGI para esta repo.
- Ejemplo de arranque: `llama-server -m Qwen4-35B-A3B-opencode-adapted-Q4_K_XL.gguf --mmproj mmproj-Qwen4-35B-A3B-BF16.gguf --jinja --lazy-mode on -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles (solo se reportan tiempos de memoria, no velocidades).

## Comparativa con modelos similares

No hay datos completos de parametros activos ni benchmarks propios para comparar con otras familias MoE; se listan los artefactos relacionados y sus diferencias verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF | 56,4 B totales (activos no disponibles) | 32K en ejemplo | KL y GSM8K parciales; sin SWE-bench propio | Apache 2.0 | GGUF en Hugging Face |
| netprojects/Qwen/Qwen4-35B-A3B (base BF16) | 56,4 B totales | no disponible | Sin adaptador OpenCode | Apache 2.0 | Safetensors |
| harness-hub/Qwen4-35B-A3B-opencode-adapted | 56,4 B totales | no disponible | 24-45% menos tokens en SWE-bench Pro/Terminal-Bench 2.1 (Harness Hub) | Apache 2.0 | Safetensors + adaptador |
| netprojects/Qwen4-35B-A3B-GGUF | 56,4 B totales | no disponible | Sin adaptador OpenCode; misma mmproj | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- Las cifras de SWE-bench Pro y Terminal-Bench 2.1 provienen de Harness Hub sobre el modelo sin cuantizar; netprojects no ha reproducido esos benchmarks en GGUF, por lo que la precision real cuantizada no esta confirmada salvo Q4_K_M en GSM8K.
- El archivo Q2_K presenta un KL de 0,154 frente a 0,060 de Q4_K_M; esperese degradacion notable en razonamiento con cuantizaciones bajas.
- Los idiomas soportados no estan listados oficialmente; la evaluacion KL usa cinco idiomas, pero no hay garantias por idioma.
- Riesgo de alucinacion en tareas de codigo y afirmaciones factuales: no hay datos de calibracion ni del adaptador (el ajuste a OpenCode cambia el comportamiento de salida, no elimina errores).
- Sesgos conocidos del modelo base Qwen4: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador y el modelo base tienen su propia documentacion; revisar las licencias de harness-hub y Qwen antes de produccion.
- El repositorio ocupa 405,8 GB: la descarga individual es grande y las variantes mas pequenas sacrifican precision.
- Requiere una build de llama.cpp con soporte especifico Qwen4 (b12974 o posterior); versiones antiguas pueden no cargar los pesos MTP ni el adaptador fusionado.
- `--lazy-mode on` mantiene la tabla n-gram en SSD: en discos lentos puede afectar a los tiempos de respuesta (no cuantificado).
- La salida multimodal depende de `--mmproj`; sin el archivo de vision solo se procesa texto.

## Enlaces

- [netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF (Hugging Face)](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF)
- [harness-hub/Qwen4-35B-A3B-opencode-adapted (adaptador)](https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted)
- [Qwen/Qwen4-35B-A3B (modelo base)](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [netprojects/Qwen4-35B-A3B-GGUF (sin adaptador)](https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF)
- [OpenCode](https://opencode.ai)
- [Rama older-files con versiones anteriores](https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF/tree/older-files)
