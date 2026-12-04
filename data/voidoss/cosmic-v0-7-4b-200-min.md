# VoidOSS/Cosmic-v0.7-4B-200-min

## Resumen

Cosmic v0.7 (checkpoint `200-min`) es un modelo de lenguaje de 4.132.721.664 parametros totales con 499,41 millones de parametros activos por token, implementado como un mixture of experts (MoE) disperso entrenado completamente desde cero por Talmeez Ahmad (publicado bajo la organizacion VoidOSS). El modelo no utiliza PyTorch ni atencion transformer convencional: cada capa es una recurrencia con compuerta por canal (denominada ScopedAttention v2, con semividas entre 2 y 1.024 tokens) mas un bus de recuperacion exacta de tokens llamado `knowledge.rs`. No hay cache KV.

El checkpoint representa 200 minutos de entrenamiento en una unica GPU consumer de 8 GB (RTX 4060 Ti), correspondientes a la etapa 7 de un plan de entrenamiento por etapas. El modelo esta especializado en la generacion de codigo Three.js y se distribuye con el codigo fuente completo en Rust y CUDA, ademas del tokenizador BPE de 6.144 entradas. Su relevancia es fundamentalmente metodologica: demuestra un pipeline de entrenamiento desde cero sin dependencias de frameworks de deep learning establecidos, ejecutable en hardware muy modesto.

Es importante subrayar que se trata de un checkpoint intermedio y experimental. El propio autor documenta que el modelo ha aprendido el formato de respuesta pero no sigue las instrucciones de forma fiable, y que solo ha visto unos 2.900 de los 77.419 ejemplos de entrenamiento planificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con recurrencia con compuerta por canal (ScopedAttention v2), sin atencion transformer ni cache KV |
| Parametros totales | 4.132.721.664 |
| Parametros activos | 499,41 M por token |
| Longitud de contexto | 1.024 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | Block-64 INT8 en expertos; checkpoint de despliegue de 4 bits (`.ccosmic-cb`) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario: `.ccosmic` (checkpoint completo reanudable, 8,82 GB) y `.ccosmic-cb` (despliegue 4 bits, 3,85 GB); tokenizador `.cbpe` |
| Capas / dimension | L=20, D=1536 |
| Expertos | 24 expertos, top-2, dimension de experto 1792 |
| Tamano del repositorio | 12,9 GB |

## Arquitectura y entrenamiento

La arquitectura abandona por completo la atencion transformer. Cada una de las 20 capas combina una recurrencia con compuerta por canal (ScopedAttention v2) con semividas que van de 2 a 1.024 tokens, lo que proporciona memoria de distinto alcance sin cache KV, y un bus de recuperacion exacta de tokens (`knowledge.rs`) que actua como mecanismo de induction lookup. El tronco compartido se mantiene en BF16, mientras que los expertos del MoE se almacenan en INT8 por bloques de 64. El optimizador es el Cosmic Optimizer v4, con memoria fijada en RAM (pinned-RAM).

El entrenamiento se realizo integramente desde cero, sin destilacion de modelos externos. El dataset `cosmic_omni_v5` contiene 48.000 tareas sinteticas de Three.js construidas a partir de especificaciones explicitas (13 formas, 10 estilos de material, 36 colores con nombre mas hexadecimales, 5 disposiciones, 9 animaciones, iluminacion, sombras, OrbitControls, redimensionado, niebla, objetos compuestos, particulas, InstancedMesh, seleccion por raycast, movimiento por teclado y tareas de edicion y depuracion de codigo). Cada ejemplo fue ejecutado contra three.js real y verificado contra su propio prompt antes de conservarse. A esto se anaden 29.419 ejemplos de repeticion (codigo, matematicas, logica, identidad). La etapa 7 (de 150 a 200 minutos) uso un schedule WSD (5 % de calentamiento, fase plana y decaimiento coseno en el ultimo 30 %) con un LR pico reducido de 2,0e-5, alcanzando 990 tokens/s, 5,78 GB de VRAM pico y 363 pasos (1.472 acumulados).

## Capacidades

- Generacion de codigo Three.js: produce funciones exportadas con formato consistente (lista de requisitos con etiquetas think seguida de codigo limpio).
- Generacion de texto y razonamiento basico en ingles.
- Tareas de codigo, matematicas y logica presentes en los datos de repeticion.
- Respuesta a tareas de "editar este codigo" y preguntas de depuracion.
- Capacidad de planificacion explicita mediante etiquetas think antes de la respuesta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Vision, audio o modo thinking avanzado: no disponible (las etiquetas think son solo formato de salida).

## Casos de uso

- Investigacion en arquitecturas sin atencion: el modelo sirve como banco de pruebas reproducible para estudiar recurrencias con compuerta por canal y buses de recuperacion exacta frente a transformers, con codigo fuente completo en Rust y CUDA.
- Experimentos de entrenamiento en hardware consumer: permite reproducir un pipeline completo de entrenamiento desde cero en una RTX 4060 Ti de 8 GB, util para docencia e investigacion con recursos limitados.
- Generacion de esqueletos de escenas Three.js: a pesar de sus limitaciones de seguimiento de instrucciones, produce el formato de funcion exportada y estructuras de escena basicas que un desarrollador puede completar manualmente.
- Evaluacion de tecnicas de cuantizacion: al incluir checkpoints en BF16/INT8 y 4 bits con metricas de degradacion publicadas (RMSE 0,00127, +0,0046 BPC), es util para comparar estrategias de compresion en modelos MoE pequenos.
- Estudio de schedules de entrenamiento: los checkpoints intermedios (50, 75, 100, 150 y 200 minutos) permiten analizar la evolucion de la perdida y del comportamiento con el tiempo de entrenamiento.
- Prototipado de tooling propio: el binario `cosmic.exe` y el formato `.ccosmic` permiten experimentar con inferencia nativa sin dependencias de PyTorch, util para integrar en entornos Rust.

## Benchmarks y rendimiento

| Metrica | Stage 6 (`150-min`) | Stage 7 (`200-min`) |
|---|---|---|
| BPC de validacion final (12 ejemplos fijos) | 0,3937 | 0,3231 |
| BPC de validacion en 4 bits | 0,3995 | 0,3277 |

Benchmark retenido de Three.js (`bench/threejs_v1`, 10 prompts no vistos, evaluados ejecutando el codigo contra three.js real):

| Muestreo | Tiene codigo | El codigo ejecuta | Cumple el prompt |
|---|:---:|:---:|:---:|
| temperatura 0,25 | 8/10 | 4/10 | 0/10 |
| temperatura 1,0 | 6/10 | 0/10 | 0/10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,78 GB de pico durante el entrenamiento; el checkpoint de despliegue de 4 bits ocupa 3,85 GB en disco, por lo que la inferencia cabe holgadamente en 8 GB.
- GPU recomendadas: RTX 4060 Ti de 8 GB es suficiente (hardware de referencia del autor); cualquier GPU con 8 GB o mas deberia bastar.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: exclusivamente el binario nativo `cosmic.exe` compilado con `cargo build --release --features gpu`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 990 tokens/s durante el entrenamiento en RTX 4060 Ti; no se publica throughput de inferencia.

## Comparativa con modelos similares

No hay modelos directamente comparables en la informacion disponible: Cosmic v0.7 no es un transformer convencional, usa un formato de pesos propietario y esta especializado en un dominio muy estrecho (Three.js). Las comparaciones con modelos transformer de tamano similar (por ejemplo, Qwen3-4B o Llama-3.2-3B) no serian homogeneas en arquitectura, tokenizador ni datos de entrenamiento, y no se dispone de benchmarks comunes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmic v0.7 4B (200-min) | 4,13 B totales / 499 M activos | 1.024 | Apache-2.0 | Hugging Face + codigo fuente |
| Alternativas transformer de ~4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Seguimiento de instrucciones practicamente nulo: 0/10 prompts cumplidos en el benchmark retenido de Three.js, incluso con codigo ejecutable en 4/10 casos a temperatura 0,25.
- Sesgo hacia el patron mas frecuente del entrenamiento (malla dorada unica en el origen), ignorando la forma, el color o el control solicitados.
- Generacion de Python en lugar de Three.js en 2 de cada 10 prompts del benchmark.
- A temperatura 1,0 la sintaxis se rompe en la mayoria de los casos.
- Entrenamiento incompleto: solo unos 2.900 de 77.419 ejemplos vistos; es un checkpoint en progreso, no un asistente usable.
- Contexto limitado a 1.024 tokens, insuficiente para conversaciones multi-turno o archivos de codigo grandes.
- Solo ingles; sin capacidades multilingues.
- Riesgo de alucinacion elevado por el escaso entrenamiento y el dominio estrecho.
- No soporta tool calling, agentes ni integracion con frameworks de inferencia estandar.
- La licencia Apache-2.0 permite uso comercial, pero el estado experimental del modelo desaconseja cualquier despliegue en produccion.
- El BPC de validacion se calcula sobre solo 12 ejemplos fijos con batch 2, por lo que es una senal muy ruidosa y no comparable con checkpoints anteriores a `150-min`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-200-min
- Checkpoint `50-min`: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-50-min
- Checkpoint `75-min`: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-75-min
- Checkpoint `100-min`: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-100-min
- Checkpoint `150-min`: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-150-min
- Codigo fuente: https://github.com/TerminalDev-1/Cosmic
- Demo visor v0.7 200-min: https://github.com/TerminalDev-1/Cosmic/tree/main/demos/v07_200m
