# netprojects/SenseNova-Loop-9B-MLX-4bit

## Resumen

SenseNova-Loop-9B-MLX-4bit es una conversion a 4 bits en formato MLX del modelo sensenova/SenseNova-Loop-9B (revision `329a65f`, publicada el 17 de noviembre de 2026), realizada por netprojects (Internet Projects Ltd) para ejecucion en Apple Silicon. Se trata de una cuantizacion afín con tamano de grupo 64 que ocupa 5,1 GB de pesos y se distribuye como el build mas ligero de una familia de cuatro variantes (4, 6, 8 y bf16). El modelo base es un transformer de tipo looped basado en Qwen3.5, con aproximadamente 9B de parametros y dos innovaciones principales sobre la arquitectura original.

El port reproduce fielmente el comportamiento del modelo original: la ejecucion en bucle de las capas 4 a 27 con pesos compartidos (56 pasos de capa por token), el mecanismo mHC de doble flujo residual y el escalado de contexto YaRN de 512K tokens. Ademas, expone la cabeza MTP (multi-token prediction) de SenseNova, que acelera la decodificacion en torno a 1,7x.

Su relevancia actual reside en que permite ejecutar un modelo orientado a tareas agenticas, de codigo y de analisis de datos en equipos Mac de 16 GB de memoria unificada, un perfil de hardware historicamente limitado a modelos mucho mas pequenos. El autor advierte de que existe un build sucesor (SenseNova-Loop-9B-LayerFit-MLX-4bit) con un 20% menos de error KL a igual tamano, por lo que este repositorio se mantiene principalmente por compatibilidad con instalaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped basado en Qwen3.5, con mHC (doble flujo residual) y Gated DeltaNet |
| Parametros totales | 9B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512K tokens (configuracion YaRN, factor 2 sobre 262.144 posiciones) |
| Tipos de cuantizacion | 4-bit afín, group size 64 (tambien disponibles 6-bit, 8-bit y bf16 en otros repos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); ficheros adicionales en float32 para routers y normalizaciones |
| Tamano de pesos | 5,1 GB |
| Tamano del repositorio | 6,5 GB |
| Libreria | mlx-lm >= 0.32, Python >= 3.11 |
| Entrada multimodal | Texto e imagen |

## Arquitectura y entrenamiento

El modelo emplea un transformer de tipo looped derivado de Qwen3.5 con dos modificaciones estructurales. En primer lugar, la ejecucion en bucle: las capas 0 a 3 se ejecutan una vez, las capas 4 a 27 se ejecutan **dos veces** con pesos compartidos y las capas 28 a 31 se ejecutan una vez, lo que suma 56 pasos de capa por token generado. Cada paso dispone de su propia ranura de cache (KV cache para atencion completa; estado convolucional y recurrente para Gated DeltaNet). En segundo lugar, las capas 4 a 27 aplican mHC de doble flujo: el estado oculto se divide en dos flujos residuales enrutados por routers en float32 (gates pre/post y una matriz de mezcla Sinkhorn 2x2 con 20 iteraciones). Los 96 tensores de router y las 81 ponderaciones RMSNorm se mantienen en float32 y no se cuantizan.

El contexto largo se consigue mediante escalado RoPE YaRN con factor 2 sobre 262.144 posiciones, ajustado a la configuracion de SenseNova. El codigo de modelo (`sensenova_loop.py`) se incluye en el repositorio y se carga en mlx-lm con `trust_remote_code=True`. Respecto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card de SenseNova citada solo menciona evaluacion en tareas agenticas, de programacion y de analisis de datos, y un estudio de escalado del bucle en el que tres o cuatro pasadas obtienen puntuaciones superiores en algunas tareas.

## Capacidades

- Generacion de texto conversacional en modo base y con modo de razonamiento (thinking), activable mediante `enable_thinking`.
- Razonamiento multi-paso y ejecucion de tareas agenticas (evaluado en AutomationBench, Terminal-Bench 2.1 y GAIA).
- Generacion y manipulacion de codigo, incluyendo tareas de terminal y de generacion de repositorios (NL2Repo).
- Analisis de datos y consultas a bases de datos en lenguaje natural (AIDABench, BIRD).
- Entrada de imagenes: el modelo acepta prompts multimodales de texto e imagen.
- Decodificacion acelerada mediante la cabeza MTP de SenseNova, con aproximadamente 1,7x de mejora.
- Contexto extenso de hasta 512K tokens, util para localizar informacion en prompts largos (verificado por el cuantizador con un codigo oculto en un prompt de 64K).
- Plantilla de chat compatible con el formato Qwen (roles user/assistant y modo thinking).
- Soporte de servidor HTTP mediante `mlx_lm.server`.

## Casos de uso

- **Agentes de automatizacion en macOS**: el modelo puede ejecutar tareas agenticas multi-paso (navegacion, terminal, llamadas a herramientas) directamente en un Mac con 16 GB de memoria unificada, sin depender de la nube, gracias a sus 56 pasos de capa y a su competencia en Terminal-Bench 2.1 y GAIA.
- **Asistente de programacion local en Apple Silicon**: con `mlx_lm.server` se puede exponer como backend compatible con clientes de codigo asistido; la cabeza MTP reduce la latencia de decodificacion, clave en completado interactivo.
- **Analisis de bases de datos en lenguaje natural**: las puntuaciones en BIRD (72,34) y AIDABench (65,31) lo hacen adecuado para generar consultas SQL y responder preguntas sobre esquemas en herramientas internas de BI.
- **Extraccion de informacion en documentos largos**: los 512K tokens de contexto permiten procesar contratos, informes o expedientes completos en una sola pasada, algo poco habitual en modelos ejecutables en portatil.
- **Prototipado multimodal**: al aceptar imagenes, sirve para experimentar con flujos de captura de pantalla, OCR asistido o descripcion de interfaces sin salir del portatil.
- **Evaluacion de arquitecturas looped para investigacion**: el repositorio incluye el codigo y los comparativos de fidelidad entre builds (4/6/8-bit y bf16), lo que facilita estudios sobre el impacto de la cuantizacion en modelos de ejecucion repetida.
- **Desarrollo de herramientas de terminal asistidas**: para tareas de generacion de scripts y comandos en entornos locales donde no se quiere enviar informacion sensible a servicios externos.

## Benchmarks y rendimiento

Cifras publicadas por SenseNova para el modelo original en BF16 (copiadas de su model card; no son mediciones de este build de 4 bits):

| Benchmark | SenseNova-Loop-9B | SenseNova-Loop-9B-Preview | Qwen3.8-27B |
|---|---|---|---|
| AutomationBench | 36,67 | 14,33 | 36,67 |
| Terminal-Bench 2.1 | 59,55 | 40,45 | No disponible |
| GAIA | 69,90 | 37,86 | No disponible |
| AIDABench | 65,31 | No disponible | 65,01 |
| NL2Repo | 41,36 | No disponible | 44,60 |
| BIRD | 72,34 | 71,38 | No disponible |

Fidelidad de la conversion MLX frente al codigo PyTorch original de SenseNova (bf16) en 16 prompts, medido por el autor en un MacBook Pro M5 Max de 128 GB:

| Build | Tamano | Mismo token top que el original | KL en el ultimo token | Texto greedy identico (16 prompts) | Prompts con imagen: mismo token top |
|---|---|---|---|---|---|
| 6-bit | 7,3 GB | 96,7% | 0,0056 | 4 / 16 | 98,0% |
| 8-bit | 9,5 GB | 98,6% | 0,0015 | 11 / 16 | 96,7% |
| **4-bit (este repositorio)** | 5,1 GB | 84,4% | 0,1038 | 2 / 16 | 95,4% |
| bf16 | 17,9 GB | 99,1% | 0,0005 | 12 / 16 | Referencia |

## Requisitos de hardware

- **Memoria unificada necesaria**: el autor recomienda que la descarga ocupe como maximo el 60% de la RAM del equipo. Este build de 4 bits (repositorio de 6,5 GB, pesos de 5,1 GB) es la opcion ligera para Mac de 16 GB; el 6-bit (8,7 GB) tambien se recomienda para 16 GB; el 8-bit (10,9 GB) para 24 GB; el bf16 (19,3 GB) para 48 GB o mas.
- **Plataforma obligatoria**: exclusivamente Apple Silicon con el framework MLX; no es ejecutable en GPU NVIDIA/AMD con las herramientas estandar (vLLM, TGI, llama.cpp). Para esos entornos habria que usar el modelo base original en otro formato.
- **Modelos de Mac evaluados por el autor**: MacBook Pro con M5 Max y 128 GB para los benchmarks de fidelidad; el resto de tamanos de memoria se cubren mediante la tabla orientativa del README.
- **Despliegue**: `mlx_lm` en Python >= 3.11 (>= 0.32) via `load(..., trust_remote_code=True)`, o como servidor con `mlx_lm.server --model netprojects/SenseNova-Loop-9B-MLX-4bit --trust-remote-code`.
- **Latencia y throughput**: no se publican cifras concretas; la unica referencia es que la cabeza MTP proporciona aproximadamente 1,7x de velocidad de decodificacion frente a la decodificacion plana. El autor indica que la salida greedy con MTP coincide con la decodificacion estandar salvo cuando los dos mejores tokens estan empatados a menos de 0,25 logits.
- **Consideracion de consumo durante la carga**: el codigo de modelo se carga con `trust_remote_code=True`, lo que implica ejecutar ficheros Python del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Entorno de ejecucion | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-MLX-4bit (este) | 9B | 512K | Apache 2.0 | MLX / Apple Silicon | KL 0,1038 frente al original; 5,1 GB |
| SenseNova-Loop-9B-LayerFit-MLX-4bit | 9B | 512K | Apache 2.0 | MLX / Apple Silicon | Sucesor recomendado por el autor; 20% menos de error KL a igual tamano |
| SenseNova-Loop-9B-MLX-6bit | 9B | 512K | Apache 2.0 | MLX / Apple Silicon | 96,7% de coincidencia en token top, KL 0,0056, 7,3 GB |
| SenseNova-Loop-9B-MLX-bf16 | 9B | 512K | Apache 2.0 | MLX / Apple Silicon | Practicamente identico al original (KL 0,0005), 17,9 GB |
| Qwen3.8-27B | 27B | No disponible | No disponible | No disponible | Comparable en AutomationBench (36,67) y AIDABench (65,01); superior en NL2Repo (44,60 frente a 41,36) |

## Limitaciones y advertencias

- **Build superado**: el propio autor marca este repositorio como reemplazado por SenseNova-Loop-9B-LayerFit-MLX-4bit, con un 20% menos de error KL. Se mantiene solo por compatibilidad con instalaciones existentes.
- **Perdida de fidelidad por la cuantizacion**: a 4 bits, el modelo coincide con el original en el token top solo el 84,4% de las posiciones y produce texto greedy identico en 2 de 16 prompts. Para usos sensibles a la precision conviene el build de 6 u 8 bits.
- **Riesgo de alucinacion**: como cualquier modelo generativo, puede inventar contenido; la informacion disponible no incluye tasas medidas de alucinacion ni evaluaciones de sesgo.
- **Sesgos**: no hay datos publicados sobre sesgos demograficos, culturales o linguisticos.
- **Idiomas**: no se detallan los idiomas soportados oficialmente; la model card solo describe pruebas en ingles.
- **Dependencia de codigo remoto**: requiere `trust_remote_code=True` con `sensenova_loop.py`, incluido en el repositorio; auditar dicho fichero antes de desplegarlo en entornos controlados.
- **Exclusividad de plataforma**: solo funciona en Apple Silicon via MLX; no hay builds GGUF, vLLM ni TGI en la informacion disponible.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base es de SenseNova/SenseTime y el autor declara no tener afiliacion con ellos; conviene revisar la licencia del modelo original por si impone condiciones adicionales no reflejadas aqui.
- **Contexto efectivo**: aunque la configuracion declara 512K tokens con YaRN, las pruebas de fidelidad del autor se limitaron a prompts de 64K; no hay evidencia de rendimiento a la longitud maxima.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-4bit
- Modelo base original: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build sucesor recomendado (LayerFit 4-bit): https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
