# VoidOSS/Cosmic-v0.7-4B-200-min

## Resumen

Cosmic v0.7 (checkpoint `200-min`, Stage 7) es un modelo de lenguaje de 4.132.721.664 parametros totales y 499,41M activos por token, desarrollado por Talmeez Ahmad (repositorio `TerminalDev-1/Cosmic`) y publicado en Hugging Face bajo el identificador `VoidOSS/Cosmic-v0.7-4B-200-min`. Se trata de un MoE disperso entrenado desde cero (sin PyTorch, sin atencion de Transformer, sin KV cache y sin destilacion de modelos externos) en una unica GPU RTX 4060 Ti de 8 GB durante 200 minutos de reloj. La arquitectura sustituye la atencion clasica por una recurrencia por canal con compuerta (ScopedAttention v2, con vidas medias entre 2 y 1.024 tokens) y un bus de recuperacion exacta de tokens (`knowledge.rs`).

El modelo es relevante como ejercicio de transparencia tecnica: todo el codigo Rust y CUDA, los checkpoints intermedios (`50-min`, `75-min`, `100-min`, `150-min`) y el conjunto de datos sintetico estan publicados. Su especialidad declarada son las tareas de generacion de codigo Three.js, mezcladas con ejemplos de codigo, matematicas, logica e identidad en `cosmic_omni_v5`.

El checkpoint es explicitamente un trabajo en curso. El propio autor documenta que, en el benchmark held-out de Three.js, el modelo acierta 0/10 prompts tanto a temperatura 0,25 como a 1,0, aunque ha aprendido el formato de respuesta (etiquetas think con checklist de requisitos seguida de una funcion exportada). La ventana de contexto de inferencia es de 1.024 tokens, y solo ha visto unos 2.900 de los 77.419 ejemplos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso sin atencion: recurrencia por canal con compuerta (ScopedAttention v2) + bus de recuperacion exacta de tokens (`knowledge.rs`); L=20, D=1536 |
| Parametros totales | 4.132.721.664 |
| Parametros activos | 499,41M por token |
| Longitud de contexto | 1.024 tokens (ventana de entrenamiento y de inferencia) |
| Tipos de cuantizacion | INT8 block-64 para expertos, BF16 para el tronco compartido; checkpoint de despliegue en 4 bits (formato `.ccosmic-cb`, 3,85 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ccosmic` (checkpoint completo reanudable, 8,82 GB, etiqueta CSK7) y `.ccosmic-cb` (checkpoint de despliegue en 4 bits, 3,85 GB); tokenizador BPE-6144 en `.cbpe` |

## Arquitectura y entrenamiento

El modelo tiene 20 capas y dimension 1536, con un MoE disperso de 24 expertos y enrutamiento top-2 (`F_exp=1792`). No usa atencion de Transformer ni KV cache: cada capa implementa ScopedAttention v2, una recurrencia por canal con compuerta cuyas vidas medias oscilan entre 2 y 1.024 tokens, complementada por un bus de recuperacion exacta de tokens (`knowledge.rs`) orientado a tareas de tipo needle recall. El tronco compartido se mantiene en BF16 y los expertos se almacenan en INT8 con bloques de 64. El entrenamiento se ejecuta con el Cosmic Optimizer v4, que fija paginas en RAM, sobre una implementacion completa en Rust + CUDA.

El entrenamiento parte de cero: 200 minutos de reloj en una RTX 4060 Ti de 8 GB. El Stage 6 (125m a 150m) activo la busqueda de induccion fija de `knowledge.rs` (que elevo el needle recall del 1,56% al 100% en el motor real) y cambio al dataset `cosmic_omni_v5` con ventanas de 1.024 tokens. El Stage 7 (150m a 200m, este checkpoint) mantuvo los datos y aplico un esquema WSD (5% warmup, fase plana, decaimiento coseno en el ultimo 30%) con pico de LR rebajado a `2.0e-5`, 363 pasos (1472 acumulados), `990 tok/s`, 5,78 GB de VRAM pico y unos 2.900 ejemplos vistos, con `past_diff = 0.00e0` y sin picos de perdida. El dataset `cosmic_omni_v5` consta de 48.000 tareas sinteticas de Three.js (13 formas, 10 estilos de material, 36 colores con nombre mas hex, 5 layouts, 9 animaciones, iluminacion, sombras, OrbitControls, redimensionado, niebla, objetos compuestos, particulas, InstancedMesh, raycast picking, movimiento por teclado, tareas de edicion de codigo y Q&A de depuracion), cada una verificada ejecutandola contra three.js real, mezcladas con 29.419 ejemplos de replay de codigo, matematicas, logica e identidad. Ningun modelo externo genero los datos.

## Capacidades

- Generacion de codigo, con especial enfasis en Three.js: funciones exportadas de escenas, formas, materiales, animaciones, controles y depuracion.
- Formatos estructurados de respuesta: genera etiquetas think con una checklist de requisitos antes del codigo final.
- Codigo, matematicas, logica e identidad como dominios de replay mezclados en entrenamiento.
- Recuperacion exacta de tokens en ventanas de hasta 1.024 tokens mediante el bus `knowledge.rs` (needle recall medido al 100% en el motor real).
- Capacidades de agente, tool calling y function calling: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Multilingue: solo ingles.
- Modo de razonamiento explicito: etiquetas think integradas en el formato de salida.
- Decodificacion por muestreo con temperatura configurable (documentada a 0,25 y 1,0).

## Casos de uso

- Exploracion y docencia de arquitecturas sin atencion: el modelo sirve para estudiar el comportamiento de ScopedAttention v2 y de un bus de recuperacion exacta de tokens frente a un Transformer clasico, con todo el codigo Rust/CUDA disponible para reproducir el entrenamiento.
- Desarrollo y depuracion del propio framework Cosmic: el checkpoint es reanudable (`.ccosmic`, 8,82 GB) y permite continuar el entrenamiento desde el Stage 7 en GPUs de 8 GB, validando cambios en el optimizador o en el enrutador de expertos.
- Banco de pruebas de eficiencia de MoE disperso: con 499,41M parametros activos y 990 tok/s en una RTX 4060 Ti, es util para medir sobrecarga de enrutamiento y cuantizacion INT8 block-64 en hardware consumer.
- Generacion de esqueletos de codigo Three.js como punto de partida: a temperatura 0,25 produce 8 de 10 codigos sintacticamente validos en el benchmark held-out, por lo que puede usarse como autocompletado de plantillas para un revisor humano, nunca como asistente autonomo.
- Prototipado de tokenizador BPE-6144: permite evaluar el compromiso entre vocabulario reducido y calidad de codigo en tareas cortas de 1.024 tokens.
- Investigacion sobre needle recall con bus de memoria: el salto documentado del 1,56% al 100% tras corregir la busqueda de induccion lo convierte en una referencia para comparar mecanismos de recuperacion frente a atencion de contexto largo.

## Benchmarks y rendimiento

| Metrica | Stage 6 (`150-min`) | Stage 7 (`200-min`) |
|---|---|---|
| Val BPC final (12 ejemplos fijos) | 0,3937 | 0,3231 |
| Val BPC en 4 bits | 0,3995 | 0,3277 |
| RMSE del checkpoint 4 bits | no disponible | 0,00127 (delta de +0,0046 BPC) |

| Benchmark Three.js held-out (`bench/threejs_v1`, 10 prompts) | Tiene codigo | El codigo ejecuta | Cumple el prompt |
|---|:---:|:---:|:---:|
| Temperatura `0,25` | 8/10 | 4/10 | 0/10 |
| Temperatura `1,0` | 6/10 | 0/10 | 0/10 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El propio autor advierte que la evaluacion integrada solo puntua 12 ejemplos fijos con batch 2, por lo que el BPC es una senal aproximada y no es comparable con checkpoints anteriores a `150-min`.

## Requisitos de hardware

- VRAM para inferencia: 5,78 GB pico documentados durante el Stage 7 en entrenamiento con ventana de 1.024 tokens; el checkpoint de despliegue en 4 bits ocupa 3,85 GB en disco.
- GPU recomendada: RTX 4060 Ti de 8 GB (configuracion usada por el autor); cualquier GPU consumer con 8 GB o mas y soporte CUDA deberia acomodar el checkpoint de 4 bits.
- Cabe en GPUs consumer con 8 GB: si, con el checkpoint `.ccosmic-cb` de 4 bits.
- Opciones de despliegue: motor propio en Rust + CUDA (`cargo build --release --features gpu`, ejecutable `cosmic.exe` con `--gpu --bpe --vocab 6144 --preset 4b --infer --batch 1 --seq 1024`). No disponible para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos no estan en formatos safetensors ni GGUF.
- Rendimiento estimado: 990 tok/s durante entrenamiento en RTX 4060 Ti; latencia de inferencia no disponible.
- Requisitos adicionales: tokenizador `cosmic_bpe_6144.cbpe` y ficheros `train.txt`/`val.txt` pasados como argumentos en la linea de comandos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Disponibilidad |
|---|---|---|---|---|---|
| Cosmic v0.7 4B 200-min | 4,13B totales / 499,41M activos | 1.024 tokens | Apache-2.0 | Motor propio Rust + CUDA | Hugging Face y GitHub |
| Cosmic v0.7 4B 150-min | 4,13B totales / 499,41M activos | 1.024 tokens | Apache-2.0 | Motor propio Rust + CUDA | Hugging Face (regresion declarada) |
| Cosmic v0.7 4B 100-min | 4,13B totales / 499,41M activos | 1.024 tokens | Apache-2.0 | Motor propio Rust + CUDA | Hugging Face |

No se dispone de comparacion directa con modelos de la misma categoria sin atencion o con MoE disperso de tamano equivalente: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no sigue instrucciones: en el benchmark held-out de Three.js obtiene 0/10 en la metrica "cumple el prompt" tanto a temperatura 0,25 como a 1,0.
- Deriva hacia patrones frecuentes del entrenamiento: a 0,25 genera una malla dorada en el origen independientemente de lo solicitado (un icosaedro para "12 crates", una esfera para un cono con control WASD, aunque si acierta el color lavanda), y produce Python en 2 de los 10 prompts de Three.js.
- A temperatura 1,0 la salida rompe la sintaxis en la mayoria de los casos (0/10 codigos ejecutables).
- Entrenamiento incompleto: solo unos 2.900 de los 77.419 ejemplos del dataset han sido vistos, por lo que la calidad no es representativa del modelo objetivo.
- El propio autor lo etiqueta como `[Legacy]` y como trabajo en curso, no como asistente usable de Three.js.
- Contexto limitado a 1.024 tokens: no es apto para tareas de codigo que requieran documentacion o ficheros largos.
- Solo ingles: no hay cobertura multilingue.
- Riesgo de alucinacion en requisitos, colores, formas y API de three.js no presentes en el dataset sintetico.
- La evaluacion publicada se basa en 12 ejemplos fijos de validacion, sin benchmarks estandar, lo que impide comparaciones externas fiables.
- Formato de pesos propietario (`.ccosmic`, `.ccosmic-cb`): no es compatible con ecosistemas estandar (vLLM, llama.cpp, Transformers, TGI) sin adaptacion.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantia de calidad ni de ausencia de sesgos; los datos sinteticos verificados contra three.js mitigan el sesgo de estilo y color, sin estudio de sesgos publicado.
- La cuantizacion INT8 block-64 de los expertos introduce una degradacion medida de +0,0046 BPC y un RMSE de 0,00127 frente al checkpoint completo.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-200-min
- Checkpoint `50-min`: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-50-min
- Checkpoint `75-min`: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-75-min
- Checkpoint `100-min`: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-100-min
- Checkpoint `150-min`: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-150-min
- Repositorio fuente: https://github.com/TerminalDev-1/Cosmic
- Visor en vivo de la demo Three.js: https://github.com/TerminalDev-1/Cosmic/tree/main/demos/v07_200m
