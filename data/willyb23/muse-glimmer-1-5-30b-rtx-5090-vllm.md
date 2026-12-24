# willyb23/Muse-Glimmer-1.5-30B-RTX-5090-vLLM

## Resumen
Muse Glimmer 1.5 30B RTX 5090 vLLM es una receta de despliegue, no un modelo nuevo: empaqueta en forma de Dockerfile, dos parches y un juego de pruebas la puesta en marcha en vLLM de los pesos NVFP4 de Meta del modelo Muse Glimmer 1.5 30B junto a su modelo borrador DFlash-2, sobre una unica GPU RTX 5090 de 32 GB (arquitectura Blackwell). El repositorio lo publica el usuario willyb23 y esta bajo licencia Apache 2.0, con los pesos base alojados en meta-models/Muse-Glimmer-1.5-30B-NVFP4 y meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant.

Resuelve un problema muy concreto: servir un modelo de 30B en cuantizacion NVFP4 con decodificacion especulativa, cache KV de 4 bits y ventana de 262.144 tokens en una sola tarjeta de consumo de 32 GB, manteniendo calidades practicamente identicas a las del modo sin borrador (GSM8K 97,6% frente a 98,0%; MMLU-Pro 83,3% frente a 82,3%). La motivacion declarada por el autor es el uso como agente de programacion: con un repositorio de 38.000 tokens en contexto y tres herramientas, la receta completa tareas de codigo en 3,7-3,9 segundos frente a los aproximadamente 83 tok/s del modo sin decodificacion especulativa.

Es relevante para desarrolladores que quieren desplegar agentes de codigo y cargas multimodales (pipeline image-text-to-text) con un coste de hardware minimo, sin salir de vLLM. Los pesos base son propiedad de Meta y la receta solo aporta la configuracion y los parches.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (transformer con decodificacion especulativa DFlash-2 y cache KV de 4 bits) |
| Parametros totales | 30B (segun la denominacion del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (pesos y cache KV con flag `nvfp4_swa_fp8`); referencia a cache BF16 como linea base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos NVFP4 de Meta (no se especifica el formato exacto de fichero); receta distribuida como Dockerfile y parches |
| Despliegue | vLLM en contenedor Docker |
| Tipo de pipeline | image-text-to-text |
| Modelo borrador | meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant (DFlash-2) |

## Arquitectura y entrenamiento
El repositorio no aporta informacion sobre el entrenamiento del modelo base: no se detallan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La informacion disponible se limita a la configuracion de inferencia: pesos NVFP4 nativos de Meta, un modelo borrador DFlash-2 que propone hasta 15 tokens por paso, y una cache KV en formato `nvfp4_swa_fp8` que reduce la huella de memoria y habilita la ventana de 262.144 tokens.

Como innovaciones tecnicas de la receta, cabe destacar la decodificacion especulativa con `num_speculative_tokens` configurable (el autor mide 293, 296 y 263 tok/s con 15, 11 y 8 borradores para una peticion en codigo; con ocho peticiones concurrentes el orden se invierte: 625, 675-692 y 773 tok/s totales). Tambien estan disponibles `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer` y `--enable-auto-tool-choice`, ademas de cuatro niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`), con el modelo pensando siempre antes de responder. El autor indica que aumentar el tamano de chunk de prompt no mejora la velocidad de lectura (se mantiene en torno a 8.000 tok/s).

## Capacidades
- Generacion de texto y de codigo (casos de uso medidos: escritura de codigo, escritura de prosa y tareas de agente de codigo).
- Razonamiento configurable en cuatro niveles de esfuerzo: `low`, `medium`, `high` y `xhigh` (predeterminado de Meta).
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text y el autor confirma que las imagenes funcionan.
- Tool calling y function calling con parser dedicado (`muse_glimmer`) y seleccion automatica de herramienta.
- Salida restringida con esquema JSON.
- Agentes multi-paso: probado con un repositorio de 38.000 tokens en contexto, tres herramientas y tareas de leer un modulo, corregirlo y ejecutar las pruebas.
- Contexto largo: ventana de 262.144 tokens con cache KV de 4 bits; prueba de recuperacion de una linea en listas de 7.000 a 95.000 tokens con 30 aciertos de 30.
- Razonamiento matematico y conocimiento general demostrados en GSM8K y MMLU-Pro.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Agente de programacion sobre repositorio completo: con 38.000 tokens en contexto y tres herramientas, la receta resuelve tareas de leer, corregir y ejecutar pruebas en 3,7-3,9 segundos (una instancia) y 4,9-5,2 segundos (cuatro instancias concurrentes), lo que la hace adecuada para bucles de agente interactivos.
- Atencion a desarrolladores con recuperacion sobre codebases grandes: la ventana de 262.144 tokens permite incluir modulos completos; el autor mide 30 aciertos de 30 al localizar una linea en listas de 7.000 a 95.000 tokens.
- Servicio multiusuario de generacion de codigo: con ocho peticiones simultaneas la receta sostiene 675-692 tok/s totales, suficiente para un equipo interno con `temperature 1.0`.
- Asistentes con entrada de imagen: al ser un pipeline image-text-to-text, se puede usar para explicar capturas de interfaz, diagramas o capturas de error y devolver texto o llamadas a herramientas.
- Integracion en CI/CD con herramientas y JSON estricto: el parser de tool calling y la salida con esquema JSON permiten usar el modelo para pasos automatizados de revision, clasificacion de fallos o generacion de parches con formato fijo.
- Razonamiento de varios pasos con nivel ajustable: el parametro `reasoning_effort` permite bajar a `low` para tareas rapidas o subir a `xhigh` para problemas complejos, manteniendo el mismo despliegue.
- Despliegue en estacion de trabajo con una sola GPU de consumo: consume unos 28,4 GiB de una RTX 5090 de 32 GB, por lo que convive con un escritorio y sirve en local sin servidor dedicado.

## Benchmarks y rendimiento
Los datos siguientes los publica el autor de la receta. Las filas de una peticion se midieron a temperatura 0 con prompts cortos y esfuerzo de razonamiento bajo; las de varias peticiones, a temperatura 1. Las diferencias entre modalidades de los benchmarks estan dentro del azar segun el autor (p = 0,69 en ambos).

| Metrica | Sin borrador | Esta receta |
|---|---|---|
| Escritura de codigo, una peticion | 83 tok/s | 296-310 tok/s |
| Escritura de prosa, una peticion | 83 tok/s | 164-167 tok/s |
| Cuatro peticiones simultaneas (total) | No disponible | 517-521 tok/s |
| Ocho peticiones simultaneas (total) | No disponible | 675-692 tok/s |
| GSM8K (500 preguntas) | 98,0% | 97,6% |
| MMLU-Pro (300 preguntas) | 82,3% | 83,3% |
| Recuperacion de una linea en listas de 7K a 95K tokens (30 casos) | No disponible | 30 aciertos |

Rendimiento como agente de codigo (repositorio de 38K tokens, tres herramientas, razonamiento alto):

| Metrica | Un agente | Cuatro agentes |
|---|---|---|
| Segundos por tarea | 3,7-3,9 s | 4,9-5,2 s |
| Espera antes de cada paso | 0,14-0,15 s | 0,18-0,19 s |
| Velocidad de escritura por agente | 295-361 tok/s | 208-232 tok/s |

Todas las tareas (60) se completaron correctamente en tres arranques distintos.

Comparacion con las cifras publicadas por Meta (el autor advierte que los textos son distintos y que su tarjeta esta limitada a 425 W, mientras Meta no declara su consumo; debe leerse como orientacion):

| Entrada | Meta, escritura | Esta receta, temp. 0 | Esta receta, temp. 1 | Meta, lectura | Esta receta, lectura |
|---|---|---|---|---|---|
| 128 tokens | 259 tok/s | 243 tok/s | 193 tok/s | No disponible | No disponible |
| 8K | 246 tok/s | 262 tok/s | 198 tok/s | 11.600 tok/s | 8.600 tok/s |
| 32K | 227 tok/s | 276 tok/s | 188 tok/s | 10.000 tok/s | 7.700 tok/s |
| 128K | 162 tok/s | 199 tok/s | 179 tok/s | 6.800 tok/s | 5.400 tok/s |

## Requisitos de hardware
- GPU: una NVIDIA RTX 5090 de 32 GB (Blackwell) es el hardware objetivo de la receta.
- Consumo: el autor midio con la tarjeta limitada a 425 W (de fabrica 575 W); bajo carga media de 422 W y temperatura igual o inferior a 58 °C.
- Memoria: el despliegue ocupa aproximadamente 28,4 GiB; segun el autor, deja espacio para un escritorio en la misma tarjeta, pero no para un segundo modelo. Los pesos se descargan de un volumen montado en `/srv/models/hub` y el contenedor usa `--shm-size 8g` y `--gpu-memory-utilization 0.85`.
- Opciones de despliegue: vLLM dentro de un contenedor Docker construido con `docker build -t vllm-glimmer glimmer-vllm`. JavaScript y otros runtimes de inferencia no se mencionan en la informacion proporcionada, salvo la comparacion con el paquete FLARE de JMNI-Labs.
- Arranque: el primer inicio compila kernels de GPU y tarda unos cinco minutos; con el volumen `glimmer-cache` los siguientes arranques tardan entre uno y dos minutos.
- Latencia y throughput: ver la seccion de benchmarks (hasta 310 tok/s en codigo a temperatura 0, 692 tok/s agregados con ocho peticiones y unos 8.000-8.600 tok/s de lectura de prompt).
- Configuracion de contexto: `--max-model-len 262144`, `--max-num-seqs 8`, `--max-num-batched-tokens 2048`, `--kv-cache-dtype nvfp4_swa_fp8`, `--kv-cache-memory-bytes 7516192768`.

## Comparativa con modelos similares
| Modelo / paquete | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta receta (willyb23/Muse-Glimmer-1.5-30B-RTX-5090-vLLM) | 30B, pesos NVFP4 | 262.144 tokens | 296-310 tok/s en codigo (temp. 0); 675-692 tok/s con 8 peticiones; 83,3% MMLU-Pro; 97,6% GSM8K | Apache 2.0 | Hugging Face, contenedor vLLM |
| JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE | Mismos pesos, 30B NVFP4 | Cache con espacio para 1,79M de tokens | Mediana de 320,9 tok/s en su test de codigo; 7.009 tok/s leyendo un prompt de 128K; 184 tok/s a temp. 1 con prompts cortos (cifras de esta receta) | No disponible en la informacion proporcionada | Hugging Face |
| Despliegue de Meta de Muse Glimmer 1.5 30B en RTX 5090 | 30B | 128K y mas (mide por longitud de entrada) | 259 tok/s a 128 tokens, 227 tok/s a 32K, 162 tok/s a 128K en escritura; 11.600 tok/s de lectura a 8K | Apache 2.0 (pesos base) | Blog de investigacion de Meta y pesos NVFP4 en Hugging Face |

## Limitaciones y advertencias
- La receta no es el despliegue mas rapido publicado: el paquete FLARE de JMNI-Labs reporta 320,9 tok/s de mediana en su prueba de codigo y 7.009 tok/s leyendo 128K, frente a los 184-310 tok/s de esta receta segun temperatura; los tests no son equivalentes y el autor no ha ejecutado ese paquete.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se ha evaluado de forma especifica en la informacion proporcionada; el autor solo reporta GSM8K y MMLU-Pro.
- Idiomas soportados: no disponibles; no hay datos sobre calidad fuera del ingles.
- La memoria ocupada (unos 28,4 GiB) impide cargar cualquier otro modelo en la misma GPU, aunque permite usar un escritorio.
- Las comparaciones con las cifras de Meta no son una competicion justa: textos de prueba distintos y tarjeta limitada a 425 W por parte del autor, mientras Meta no declara su consumo.
- La decodificacion especulativa con 11 borradores es intermedia: con una sola peticion rinde menos que con 15 y con carga concurrente rinde menos que con 8; hay que ajustar el numero de tokens especulativos segun el patron de trafico.
- El primer arranque tarda unos cinco minutos por compilacion de kernels; sin el volumen de cache, cada arranque paga ese coste.
- La receta incluye dos parches sobre vLLM; actualizaciones de vLLM pueden romperlos y requieren revision.
- La licencia Apache 2.0 cubre el repositorio de la receta; los pesos base pertenecen a Meta y sus condiciones deben comprobarse en el repositorio original.
- El modelo piensa siempre antes de responder, por lo que `reasoning_effort` bajo reduce el consumo pero no lo elimina; los tiempos de la tabla de agente usan razonamiento alto.
- El autor no ha publicado benchmarks de sesgo, seguridad ni calidad en idiomas distintos del ingles.

## Enlaces
- Repositorio de la receta: https://huggingface.co/willyb23/Muse-Glimmer-1.5-30B-RTX-5090-vLLM
- Pesos base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo borrador: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Blog de investigacion de Meta: https://research.meta.ai/blog/muse-glimmer-1-5
- Paquete FLARE de JMNI-Labs: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE
