# verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF

## Resumen

Muse Glimmer 1.5 30B Fable 5.1 Coder Distill LoRA es un adaptador LoRA de aproximadamente 200 MiB publicado por el usuario verycoololiver sobre el modelo base Muse Glimmer 1.5 30B (atribuido en la model card a Meta). Su objetivo es transferir al modelo base el estilo de codigo y razonamiento de las trazas de Claude Fable 5.1, mediante destilacion supervisada sobre datos de trayectorias de programacion y depuracion.

El adaptador se distribuye en formato GGUF para su uso con `llama.cpp --lora`, y existe una version equivalente en formato PEFT para `transformers`. No requiere descargar de nuevo el modelo base: se aplica sobre el GGUF Q4_K oficial de 14,6 GB o sobre el backbone en BF16. El entrenamiento se hizo con QLoRA en 4 bits NF4, r=16 y alpha=32, sobre las 8 proyecciones lineales de las 52 capas del backbone de texto, sin tocar el codificador de vision.

Es relevante porque demuestra un flujo de personalizacion muy ligero (768 ejemplos, unos 1,35M de tokens, 36 pasos de optimizador en 2x Tesla T4) que reduce la perdida en trazas retenidas de 0,6053 a 0,4012 (-34%) con una ganancia minima y no concluyente en HumanEval+. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Muse Glimmer 1.5 30B, arquitectura `muse-glimmer` en llama.cpp) |
| Parametros totales | No disponible para el adaptador (el nombre del modelo base indica 30B; el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (el entrenamiento uso longitud maxima de secuencia de 2560 tokens) |
| Tipos de cuantizacion | Adaptador en F16 GGUF; el modelo base se usa en Q4_K o 4-bit NF4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA) y PEFT para transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el backbone de texto de Muse Glimmer 1.5 30B, que segun la model card tiene 52 capas. El LoRA cubre las 8 proyecciones lineales de cada capa (`q`, `k`, `v`, `o`, `attn_gate`, y las proyecciones `gate`, `up` y `down` del MLP), lo que da 832 tensores LoRA (416 A + 416 B). La conversion a GGUF se verifico comparando cada tensor con el adaptador PEFT: error absoluto maximo en F16 de 0.0, sin NaN ni Inf. El codificador de vision del modelo base no se modifica.

El entrenamiento fue QLoRA con base en 4 bits NF4, r=16, alpha=32, dropout 0.05, tasa de aprendizaje 1.5e-05, batch efectivo de 16, longitud maxima de secuencia 2560 y 36 pasos de optimizador (768 ejemplos, aproximadamente 1,35M de tokens) en 2x NVIDIA Tesla T4. Los datos provienen de dos conjuntos: 429 ejemplos de trayectorias de programacion agentica de `MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x` (Apache-2.0) y 339 ejemplos de trazas de codigo y depuracion de `DSFFGFG456/fable-5-coding-and-debugging-traces` (CC-BY-4.0), en lenguajes como Python, TypeScript, Go, Java, C#, Rust, C/C++ y shell. Los datos se mapearon a la plantilla de chat nativa del modelo base, con etiquetas think para el razonamiento y llamadas a herramientas nativas. El conjunto de entrenamiento se filtro contra los 164 prompts de HumanEval+ y los 378 de MBPP+ para evitar contaminacion.

## Capacidades

- Generacion de codigo en multiples lenguajes (Python, TypeScript, Go, Java, C#, Rust, C/C++, shell) con estilo de traza de razonamiento heredado de Claude Fable 5.1.
- Razonamiento explicito mediante etiquetas think, con esfuerzo de razonamiento configurable (`reasoning_effort=medium` en las evaluaciones).
- Depuracion de codigo y trayectorias de resolucion de errores, segun los datos de entrenamiento empleados.
- Soporte de llamadas a herramientas nativas en la plantilla de chat del modelo base.
- Capacidad multimodal heredada del modelo base: el LoRA no modifica el codificador de vision, por lo que las entradas de imagen se comportan como en el modelo base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de programacion en local con llama.cpp: cargar el GGUF Q4_K oficial de 14,6 GB junto con el adaptador de 200 MiB mediante `--lora` permite disponer de un asistente de codigo con estilo de razonamiento estructurado sin descargar pesos adicionales.
- Depuracion asistida de errores: el adaptador se entreno con trazas de depuracion en varios lenguajes, por lo que es adecuado para analizar mensajes de error y proponer correcciones paso a paso con razonamiento explicito.
- Integracion en servidores de inferencia: `llama-server -m ... --lora ...` expone una API compatible con OpenAI para conectar el modelo a editores o pipelines internos.
- Generacion de codigo en pipelines de CI/CD: con soporte de llamadas a herramientas, el modelo puede invocarse desde scripts para revisar diffs o generar pruebas, siempre que se valide la salida con ejecucion real.
- Agentes de programacion de varios pasos: los datos de trayectorias agenticas y las llamadas a herramientas nativas permiten encadenar pasos de planificacion y ejecucion en tareas de codigo acotadas.
- Experimentacion academica con LoRA y destilacion: el adaptador sirve como ejemplo reproducible de QLoRA sobre un modelo de 30B en hardware consumer (2x T4) con conversion verificada a GGUF.
- Evaluacion de estilos de razonamiento: util para comparar el comportamiento del modelo base frente al adaptador en tareas de codigo con decodificacion greedy y presupuesto fijo de tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificacion greedy, pesos 4-bit NF4, `reasoning_effort=medium`, presupuesto de generacion de 1024 tokens):

| Metrica | Base Muse Glimmer 1.5 30B | Este LoRA |
|---|---|---|
| Perdida en trazas de codigo Fable 5.1 retenidas (64 filas) | 0,6053 | 0,4012 (-0,2041) |
| HumanEval+ pass@1 (subconjunto de 24 tareas) | 18/24 (75,0%) | 19/24 (79,2%) |
| MBPP+ pass@1 (subconjunto de 24 tareas) | 17/24 (70,8%) | 17/24 (70,8%) |
| pass@1 combinado (48 tareas) | 35/48 (72,9%) | 36/48 (75,0%) |

El propio autor advierte que los subconjuntos de codigo son pequenos (24 tareas cada uno), por lo que una diferencia de ±1 tarea esta dentro del ruido; la lectura correcta es "sin regresion y ligera mejora en HumanEval+", no una mejora demostrada. El efecto claro es la reduccion de la perdida en trazas retenidas.

## Requisitos de hardware

- VRAM para inferencia: el modelo base en Q4_K ocupa aproximadamente 14,6 GB; con el adaptador F16 de 200 MiB la huella adicional es despreciable. El autor no publica cifras de VRAM totales.
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo en 2x NVIDIA Tesla T4 (Kaggle); para inferencia con el GGUF Q4_K se necesitan al menos ~15-16 GB de VRAM, lo que queda fuera de la mayoria de GPU consumer de 8-12 GB.
- Opciones de despliegue: `llama.cpp` (requiere una build con soporte `muse-glimmer`, convertida con el commit `79513e8fbb`), `llama-cli` y `llama-server` con `--lora`; version PEFT con `transformers` sobre el backbone BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin adaptador, cuyos resultados aparecen en la tabla de benchmarks anterior (perdida 0,6053 frente a 0,4012; HumanEval+ 75,0% frente a 79,2%; MBPP+ 70,8% en ambos).

## Limitaciones y advertencias

- Checkpoint temprano: el entrenamiento se detuvo por limite de tiempo mientras la perdida retenida seguia bajando; el autor planea una ejecucion mas larga.
- Subconjuntos de benchmark pequenos (24 tareas por conjunto); no se han ejecutado HumanEval+/MBPP+ completos ni benchmarks agenticos tipo SWE.
- Solo texto en el adaptador: el codificador de vision no se toca y las entradas de imagen se comportan como en el modelo base.
- Requiere una build de llama.cpp con soporte `muse-glimmer`; builds sin ese soporte no cargaran el adaptador.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible.
- Idiomas soportados no declarados; el rendimiento fuera de los lenguajes de entrenamiento (Python, TypeScript, Go, Java, C#, Rust, C/C++, shell) no esta verificado.
- Licencia Apache-2.0 declarada, pero los datos de entrenamiento incluyen un conjunto CC-BY-4.0 que exige atribucion a DSFFGFG456.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Version PEFT: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Modelo base GGUF oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
- Dataset de trazas de codigo: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
