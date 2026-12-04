# yasakani-dev/Qwen4-35B-A3B-YASAKANI

## Resumen

Qwen4-35B-A3B-YASAKANI es una compilación cuantizada del modelo base Qwen/Qwen4-35B-A3B, desarrollada por yasakani-dev para su motor de inferencia YASAKANI v0.6.2. Se trata de una arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, orientada a tareas multimodales de imagen-texto a texto y con una ventana de contexto que alcanza hasta 1.048.576 tokens en los perfiles de mayor calidad.

El modelo emplea una técnica de cuantización propia denominada LNORD (12-bit trellis quantization) con rotación Hadamard H512 y calibración Hessiana por experto, lo que permite reducir el peso de los pesos a 4, 3 o 2 bits según el perfil de VRAM objetivo, manteniendo en BF16/FP32 las compuertas del router, las proyecciones Gated DeltaNet, las capas Conv1D y todas las RMSNorm. Se distribuye en cuatro perfiles de calidad/VRAM (Max-Quality 32 GB, High-Quality 24 GB, Quality 16 GB y Speed-Light 12 GB), junto con tablas PLE N-gram en RAM de host y un drafter especulativo DFlash2 opcional.

Su relevancia radica en que ofrece un empaquetado optimizado para hardware de consumo (desde 12 GB de VRAM) con contexto de hasta 1M tokens, decodificación especulativa acelerada y un codificador de visión bajo demanda que libera VRAM tras la codificación de imágenes. La licencia es Apache 2.0 y el repositorio ocupa 20,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con Gated DeltaNet, Conv1D y router con compuertas; modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | Aproximadamente 3.000 millones (segun nombre A3B) |
| Longitud de contexto | 1.048.576 tokens (perfiles Max-Quality y High-Quality); 262.144 tokens (Quality); 131.072 tokens (Speed-Light) |
| Tipos de cuantizacion | LNORD 4-bit (K=8), 3-bit (K=6), 2-bit (K=4); Q8_32 para densas/head; NVFP4 para HC; Q4_0 y FP8-E4M3 para tablas PLE; Q8 para drafter y vision |
| Idiomas soportados | No disponible (la model card menciona calibracion en ingles, japones, codigo y matematicas, pero no una lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.yskn` (formato propio del motor YASAKANI); tablas PLE en `.ple4` y `.ple8` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos por capa y 40 capas, segun los datos de calibracion de la model card. Incorpora componentes Gated DeltaNet con proyecciones `a/b`, capas Conv1D y compuertas de expertos compartidos. La compilacion YASAKANI preserva en BF16/FP32 todas las compuertas del router, las proyecciones Gated DeltaNet, las compuertas de expertos compartidos, las capas Conv1D y todas las RMSNorm, cuantizando unicamente las matrices de pesos de los expertos y las capas densas.

La calibracion se realizo con 32 ventanas diversas de 1.024 tokens en ingles, japones, codigo y matematicas, empleando Hessianos ponderados por enrutamiento por experto (256 expertos x 40 capas). El proceso de cuantizacion LNORD utiliza trellis de 12 bits con rotacion Hadamard H512 y simulacion exacta de motor (`--engine-sim`) con LUT INT8 y cuantizacion de activaciones INT8 rotadas en grupos de 512. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

Como innovaciones tecnicas destacan el drafter especulativo DFlash2 (bloque=8, tap=4) que acelera la decodificacion hasta 2,5 veces, las tablas PLE N-gram en RAM de host (Q4_0 o FP8-E4M3) para reducir el uso de VRAM, y un codificador de vision Q8 bajo demanda que ocupa 0 B de VRAM durante el chat de texto y 0,59 GiB solo durante la codificacion de imagenes.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens en los perfiles de mayor calidad.
- Generacion de codigo, con soporte para tareas de Python y algoritmos (la model card reporta pruebas con Dijkstra en Python).
- Razonamiento matematico, incluyendo modo de razonamiento (`math_think`) con picos de rendimiento medidos.
- Procesamiento de imagen-texto a texto (pipeline `image-text-to-text`) mediante el codificador de vision Q8 opcional.
- Capacidades multilingues: la calibracion cubre ingles y japones, aunque no se detalla la lista completa de idiomas.
- Decodificacion especulativa acelerada mediante el drafter DFlash2 opcional.
- No se menciona soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto en los perfiles Max-Quality y High-Quality, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion.
- Generacion de codigo en produccion: las pruebas con `py_code` y el drafter DFlash2 (hasta 833 tok/s en el perfil Quality) lo hacen adecuado para asistentes de programacion con baja latencia.
- Razonamiento matematico asistido: el modo `math_think` alcanza 952,2 tok/s en el perfil Speed-Light, util para tutoria o resolucion de problemas paso a paso.
- Atencion al cliente multilingue: la calibracion en ingles y japones y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso.
- Descripcion y analisis de imagenes: el codificador de vision bajo demanda (0,59 GiB solo durante la codificacion) permite tareas de imagen-texto sin penalizar el uso de VRAM en chat de texto.
- Despliegue en estaciones de trabajo con GPU de consumo: los perfiles de 12 GB y 16 GB permiten ejecutar un MoE de 35B en tarjetas como RTX 3060, 4070 o 4080, con contexto de 128K o 256K respectivamente.
- Procesamiento por lotes de textos largos en servidores con 32 GB de VRAM: el perfil Max-Quality mantiene 1M de contexto con 24,49 GiB de VRAM medida.

## Benchmarks y rendimiento

La model card proporciona evaluaciones de perplejidad y velocidad, no benchmarks estandar como MMLU o HumanEval.

| Modelo + PLE | PPL global | Delta PPL vs All-NVFP4 | KL vs NVFP4+Q8 | Top-1 | Top-5 | EN / JA / Code / Math PPL |
|---|---:|---:|---:|---:|---:|---|
| Official NVFP4+Q8 + `.ple8` (ref) | 4,83 | -6,90% | — | — | — | 11,98 / 6,80 / 2,60 / 2,57 |
| Official All-NVFP4 + `.ple8` (ref) | 5,19 | 0,00% | 0,1544 | 86,87% | 98,98% | 12,59 / 7,41 / 2,81 / 2,77 |
| YASAKANI Max-Quality (32gb) + `.ple8` | 4,79 | -7,63% | 0,0893 | 90,98% | 99,46% | 11,88 / 6,83 / 2,59 / 2,51 |
| YASAKANI Max-Quality (32gb) + `.ple4` | 4,82 | -7,00% | 0,0972 | no disponible | no disponible | no disponible |

Rendimiento medido en RTX 5090 (32 GB, Windows 11), decodificacion greedy, un solo request:

| Perfil | VRAM base (sin/con DFlash2) | VRAM a 1M ctx | Decode M=1 | Media DFlash2 (5 tareas) | Pico DFlash2 (`math_think`) | Codigo (`py_code`) |
|---|---:|---:|---:|---:|---:|---:|
| Max-Quality (32gb) | 18,53 / 18,98 GiB | 24,49 GiB | 244,7 tok/s | 414,3 tok/s | 580,9 tok/s | 491,4 tok/s |
| High-Quality (24gb) | 17,09 / 17,54 GiB | 23,05 GiB | 338,5 tok/s | 561,2 tok/s | 764,5 tok/s | 686,7 tok/s |
| Quality (16gb) | 13,28 / 13,73 GiB | no disponible (objetivo 256K) | 350,5 tok/s | 619,0 tok/s | 862,7 tok/s | 833,1 tok/s |
| Speed-Light (12gb) | 9,36 / 9,82 GiB | no disponible (objetivo 128K) | 371,9 tok/s | 631,6 tok/s | 952,2 tok/s | 836,6 tok/s |

Las 20 ejecuciones de chat superaron las comprobaciones automaticas de calidad (0 NaN, 0 caracteres de reemplazo, 0 colapso por repeticion).

## Requisitos de hardware

- VRAM estimada: 8,72 GiB (Speed-Light), 12,64 GiB (Quality), 16,44 GiB (High-Quality), 17,89 GiB (Max-Quality) para los pesos; anadir 0,46 GiB si se usa el drafter DFlash2 y 0,59 GiB durante la codificacion de vision.
- RAM de host: 9,84 GiB para `qwen4.ple4` (recomendado) o 19,07 GiB para `qwen4.ple8`.
- GPU recomendadas: RTX 5090 para el perfil Max-Quality; RTX 3090 o 4090 para High-Quality; RTX 4080, 5080 o 5060 Ti 16G para Quality; RTX 3060, 4070 o 5070 para Speed-Light.
- Cabe en GPU de consumo: si, desde 12 GB de VRAM con el perfil Speed-Light.
- Opciones de despliegue: exclusivamente el motor YASAKANI v0.6.2 (formato `.yskn` propietario); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos en RTX 5090 entre 244,7 y 371,9 tok/s en decodificacion simple, y entre 414,3 y 631,6 tok/s con DFlash2 segun perfil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-YASAKANI | 35B totales / ~3B activos | Hasta 1M tokens | Apache 2.0 | Hugging Face (formato `.yskn`, motor YASAKANI) | Cuantizacion LNORD propia, cuatro perfiles de VRAM |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | No disponible | Hugging Face | Modelo original sin cuantizar; referencia de calidad |
| Official NVFP4 + Q8 (referencia en la model card) | 35B totales / ~3B activos | No disponible | No disponible | No disponible | Referencia de cuantizacion NVFP4+Q8; PPL 4,83 con `.ple8` |

No se dispone de datos de benchmarks estandar para comparar con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La calibracion se limita a ingles, japones, codigo y matematicas; el rendimiento en otros idiomas no esta verificado.
- El contexto maximo de 1M tokens solo esta disponible en los perfiles Max-Quality y High-Quality; Quality se limita a 256K y Speed-Light a 128K.
- El formato `.yskn` es propietario y requiere el motor YASAKANI v0.6.2; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Los perfiles de menor cuantizacion (Speed-Light, 2-bit) degradan la perplejidad y no se han publicado sus metricas completas de calidad.
- Las tablas PLE requieren RAM de host adicional (9,84 o 19,07 GiB) que no se contabiliza en la VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automaticos complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yasakani-dev/Qwen4-35B-A3B-YASAKANI
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor YASAKANI: https://github.com/yasakani-dev/yasakani
