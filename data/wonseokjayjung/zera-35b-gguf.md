# WonseokJayJung/ZERA-35B-GGUF

## Resumen

ZERA v2 · 35B es una cuantizacion en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario WonseokJayJung bajo la marca ZERA y orientada al ecosistema OPCT OS × ELDO Browser · Guardian AI. El modelo esta disenado para ejecutarse en local con llama.cpp, con soporte explicito para Apple Silicon, vision (image-text-to-text) y decodificacion especulativa MTP (multi-token prediction). Su pipeline declarado es image-text-to-text y los idiomas soportados son coreano e ingles.

La relevancia de esta publicacion radica en que empaqueta, junto con los pesos cuantizados, un adaptador LoRA especifico (`ZERA-35B-ELDO-LoRA.gguf`) para automatizacion de navegador y un proyector de vision (`mmproj-ZERA-35B-BF16.gguf`), lo que permite levantar un servidor multimodal con tool calling mediante un unico comando de `llama-server`. El modelo declara un benchmark propio de 10 tareas con 10/10 (100 %) y una velocidad media de 88,4 tok/s con `draft-mtp`, aunque se trata de cifras autoinformadas por el autor y no verificadas de forma independiente.

El repositorio ocupa 71,5 GB y acumula 20.178 descargas y 35 likes en el momento de la consulta. La licencia declarada es `zera-sf-1.1` (etiquetada como "other" en Hugging Face), con avisos de licencia tanto en la cabecera de la model card como en el badge, lo que exige revisar los terminos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen4-35B-A3B (con soporte MTP y vision) |
| Parametros totales | 35B (segun el ID del modelo; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de la model card) |
| Tipos de cuantizacion | UD-Q4_K_M (GGUF), BF16 para el proyector de vision, LoRA GGUF |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | zera-sf-1.1 (etiquetada como "other"; el badge menciona ZERA NC-1.0) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del base model Qwen/Qwen4-35B-A3B, por lo que hereda la arquitectura de este ultimo. La model card no documenta detalles del proceso de entrenamiento del modelo base ni del proceso de cuantizacion, y tampoco indica numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. No dispone de informacion sobre parametros activos ni sobre la naturaleza exacta (densa o MoE) de la arquitectura interna.

Las innovaciones tecnicas que si aparecen documentadas son de despliegue: el cuantizado `ZERA-35B-v2-UD-Q4_K_M.gguf` incorpora MTP (multi-token prediction) integrado para decodificacion especulativa (`--spec-type draft-mtp --spec-draft-n-max 2`), y se acompanian de un adaptador LoRA (`ZERA-35B-ELDO-LoRA.gguf`, con configuracion `qwen4exp` y `alpha 22.4`) y un proyector de vision BF16 (`mmproj-ZERA-35B-BF16.gguf`). El comando de ejemplo usa `-ngl 99` (offload completo a GPU) y `--jinja` para plantillas de chat.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles.
- Vision: el pipeline declarado es image-text-to-text y se incluye un proyector `mmproj` en BF16 para entrada de imagenes.
- Tool calling / function calling, destacado en los tags del repositorio.
- Uso orientado a agentes y automatizacion de navegador mediante el adaptador ELDO LoRA.
- Decodificacion especulativa con MTP (`draft-mtp`) para aumentar el throughput.
- Ejecucion local en Apple Silicon y en GPU via llama.cpp.
- Integracion con el ecosistema OPCT OS × ELDO Browser · Guardian AI segun la model card.

## Casos de uso

- Automatizacion de navegador con agentes: el adaptador `ZERA-35B-ELDO-LoRA.gguf` esta especificamente entrenado para tareas de navegacion (ELDO Browser), de modo que el modelo puede encadenar pasos de tool calling para completar flujos en paginas web.
- Asistentes locales multimodales en Apple Silicon: al incluir el proyector de vision BF16 y estar empaquetado en GGUF, permite procesar imagenes y texto en un Mac sin depender de servicios en la nube.
- Atencion al cliente en coreano e ingles con contexto de 32.768 tokens, suficiente para historiales de conversacion largos junto con documentacion de apoyo.
- Extraccion de informacion de capturas de pantalla o imagenes en pipelines de back office, aprovechando el pipeline image-text-to-text.
- Prototipado de agentes con tool calling en entornos controlados, dado que el autor declara una tasa de exito del 100 % en su benchmark propio de 10 tareas (no verificado).
- Evaluacion y comparacion de cuantizaciones GGUF: el repositorio incluye `SHA256SUMS.txt` y `Modelfile`, lo que facilita la verificacion de integridad y la carga en Ollama.
- Inferencia acelerada en local mediante decodificacion especulativa MTP, adecuada para escenarios que requieren baja latencia (88,4 tok/s autoinformados).

## Benchmarks y rendimiento

La model card solo aporta un benchmark propio del autor, sin comparacion con otros modelos ni especificacion del conjunto de tareas:

| Metrica declarada | Valor |
|---|---|
| Live 10-Task Bench | 10/10 (100 %), 0 falsos paros, 100 % en batch |
| Tiempo medio de finalizacion | 3,87 s |
| Velocidad de generacion | 88,4 tok/s con `draft-mtp` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 71,5 GB; el cuantizado principal es `ZERA-35B-v2-UD-Q4_K_M.gguf`, mas el LoRA ELDO y el proyector de vision BF16.
- No se dispone de datos verificados de VRAM; el comando de ejemplo usa `-ngl 99` (carga completa en GPU) y `-c 32768`, lo que implica que el modelo cabe en GPU de gama alta o en memoria unificada de Apple Silicon con capacidad suficiente.
- La model card menciona soporte para Apple Silicon y `llama-cpp` como libreria principal, por lo que se espera ejecucion en Mac con memoria unificada.
- Opciones de despliegue: `llama-server` con `--lora`, `--mmproj`, `--spec-type draft-mtp --spec-draft-n-max 2` y `--jinja`; tambien se incluye un `Modelfile`, lo que apunta a compatibilidad con Ollama. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: 3,87 s y 88,4 tok/s segun el benchmark del autor, sin especificar hardware de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento documentado |
|---|---|---|---|---|
| ZERA v2 · 35B (GGUF) | 35B (no verificado) | 32.768 tokens | zera-sf-1.1 | 10/10 en benchmark propio; 88,4 tok/s |
| Qwen/Qwen4-35B-A3B (base) | 35B | No disponible | No disponible | No disponible |
| Connect-C1-0.8B-v0.1-GGUF (mismo autor) | ~0,8B | No disponible | No disponible | No disponible |
| ZERA-Vision v1 (mismo autor) | No disponible | No disponible | No disponible | No disponible |

No hay datos disponibles en la informacion proporcionada para comparar ZERA frente a modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Las cifras de rendimiento (10/10 en el benchmark y 88,4 tok/s) son autoinformadas por el autor y no han sido verificadas de forma independiente.
- La licencia aparece como `other` en Hugging Face, mientras que la cabecera declara `zera-sf-1.1` y el badge menciona ZERA NC-1.0; la posible clausula no comercial debe revisarse antes de un uso comercial.
- Idiomas declarados: solo coreano e ingles; el soporte multilingue mas alla de estos dos no esta documentado.
- El modelo es una cuantizacion GGUF del base model Qwen4-35B-A3B; el proceso de cuantizacion puede introducir degradaciones respecto al modelo original que no estan cuantificadas.
- No se documenta el proceso de entrenamiento del adaptador LoRA metabolo ELDO ni sus datos; el DPO, RLHF y datos de ajuste estan sin Informacion.
- Riesgo de alucinacion y sesgos no evaluados en la informacion disponible.
- El contexto usado en los ejemplos es de 32.768 tokens; no se confirma si el modelo soporta longitudes mayores.
- La dependencia de MTP y del proyector BF16 condiciona el despliegue a versiones de llama.cpp compatibles con esas opciones.

## Enlaces

- Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-35B-GGUF
- Sitio del proyecto: https://www.ezerai.xyz
- Modelo relacionado (Connect-C1): https://huggingface.co/WonseokJayJung/Connect-C1-0.8B-v0.1-GGUF
- Modelo relacionado (ZERA-Vision LoRA): https://huggingface.co/WonseokJayJung/ZERA-Vision-LoRA
- Base model: https://huggingface.co/Qwen/Qwen4-35B-A3B
