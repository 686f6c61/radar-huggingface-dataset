# rjevans/Muse-Glimmer-1.5-30B-ExecuTorch-CUDA

## Resumen

Muse-Glimmer-1.5-30B-ExecuTorch-CUDA es una distribucion precompilada en formato ExecuTorch CUDA (`model.pte` + `aoti_cuda_blob.ptd`) del modelo base Muse-Glimmer-1.5-30B-INT4 de Meta-Models y de su modelo asistente Muse-Glimmer-1.5-30B-INT4-assistant. El paquete lo publica el usuario `rjevans` y va dirigido a GPU NVIDIA de consumo: Blackwell (`sm_120`), Ada (`sm_89`) y Ampere (`sm_86`).

El problema que resuelve es el despliegue local de un modelo de 30B cuantizado en INT4 con contexto muy largo (hasta 524.288 tokens exportados) en tarjetas de 12 a 32 GB, mediante decodificacion especulativa SAM-in-Tree, atencion dispersa con TidalDecode-3L y XAttention en prefill, y kernels nativos por arquitectura. La relevancia ahora es que los binarios y lanzadores permiten levantar un servidor compatible con la API de OpenAI en GPU de consumo sin exportar el grafico ni compilar kernels manualmente.

Se trata de una derivacion cuantizada y optimizada para inferencia, no de un modelo entrenado desde cero. El modelo base es un transformer de 30.000 millones de parametros en precision INT4, con un asistente DFlash-2 para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dispersa global (TidalDecode-3L + XAttention), densidad exacta en secuencias inferiores a 16K; asistente DFlash-2 para decodificacion especulativa |
| Parametros totales | ~30B (segun la denominacion del modelo base `Muse-Glimmer-1.5-30B-INT4`) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (876.544 exportados en `sm120/`); recall verificado de 128K a 480K |
| Tipos de cuantizacion | Pesos INT4 en el modelo base; KV cache en NVFP4 (`sm120`) o `q4_gs32_zpf16` (`sm89` y `sm86`); ruta INT8 en convs agrupadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con `USAGE_POLICY.md` replicado del upstream) |
| Formato de pesos | ExecuTorch (`.pte` + `.ptd`), con compilacion AOTI para CUDA |

## Arquitectura y entrenamiento

La distribucion corresponde a un modelo transformer del que la informacion disponible no detalla el numero de capas, dimensiones ni datos de entrenamiento (tokens, composicion del dataset o fases de RLHF/DPO). Se conoce que el modelo base es una version cuantizada en INT4 publicada por Meta-Models bajo Apache-2.0 y que existe un modelo asistente DFlash-2 usado para decodificar varios tokens candidatos en paralelo.

Las innovaciones destacadas son de inferencia y exportacion: verificadores estaticos en arbol (`forward_tree_64`) y `forward_32` ensanchados para SAM-in-Tree; decodificacion global dispersa TidalDecode-3L combinada con prefill disperso global XAttention implementado en Triton puro; kernels fusionados de post-attention norm, SwiGLU y convoluciones agrupadas INT8; y kernels nativos por compute capability para `sm_120`, `sm_89` y `sm_86`. El modo `L=0` se mantiene como valor por defecto porque el bucle latente zero-shot no mejoro la precision.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con control de esfuerzo mediante el parametro `reasoning_effort` (`medium`, `high`, `xhigh`).
- Razonamiento matematico: en el modelo base se reportan resultados en AIME 24+25 y MATH-500 nivel 5.
- Generacion y edicion de codigo competitivo (LiveCodeBench-Hard) y de agentes de codigo (SWE-bench Verified).
- Capacidades agenticas y de edicion de codigo dentro de herramientas, con perfiles de servidor expuestos en la API compatible con OpenAI.
- Contexto largo con recall exacto verificado en pruebas tipo needle-in-a-haystack entre 128K y 480K tokens.
- Decodificacion especulativa mediante el modelo asistente DFlash-2 y verificadores en arbol.
- Soporte de Perfil `reasoning_effort` y temperatura recomendada por tarea.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de codigo sobre repositorios grandes: con ventana de hasta 524.288 tokens y recall verificado a 480K, el modelo puede abarcar varios archivos y ficheros de configuracion en una misma sesion sin troceado heuristico.
- Asistentes de edicion de codigo en streaming: con `reasoning_effort=high` y `temp=0.0` se reportan 240,9 tok/s en RTX 5090 y 236,3 tok/s en RTX 4090, lo que permite ciclos edit-build-test interactivos.
- Analisis de repositorios o documentacion extensa en equipos con GPU de 12 GB: el perfil `balanced-128k` en RTX 5070 ocupa 9,8-10,4 GB, por lo que cabe en tarjetas consumer de gama media.
- Agente de resolucion de bugs (SWE-bench Verified): con `reasoning_effort=xhigh` se reporta 73,3% en 30 tareas y 88,0% sobre parches entregados, util para pipelines de triage automatizado.
- Razonamiento matematico en produccion: con `reasoning_effort=medium` y `temp=0.0` se reporta 95,0% en AIME y 95,8% en MATH-500 nivel 5, con ~2x menos coste que `high`.
- Servidor local compatible con OpenAI: el instalador configura `http://127.0.0.1:8000/v1`, lo que permite sustituir llamadas a APIs propietarias en entornos con requisitos de privacidad.
- Recuperacion sobre corpus longos (hasta 480K tokens): las pruebas de needle recall al 100% (36/36 en RTX 5090, 18/18 en RTX 4090 y 3090) respaldan casos de QA sobre libros de codigo o expedientes extensos.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, sobre el modelo base con este empaquetado ExecuTorch:

| GPU | Carpeta | Agente de codigo 32K | Contexto largo (128K/240K/480K) | VRAM pico | Calidad / recall |
|---|---|---|---|---|---|
| RTX 5090 (32 GB) | `sm120/` | 240,9 tok/s (305,3 edit; pico 999 con `SAM=1`) | 252-309 / 195-258 / 182-193 tok/s | 20,1-21,6 GB | 36/36 needle · LCB-Hard20 high: 90,0% · AIME Maj@3: 96,7% |
| RTX 5080 (16 GB) | `sm120/` | 99,6 tok/s (+49,5%; edit 119,7) | 97-125 / 75-94 / 58-62 tok/s | 15,0 GB | SWE-bench Verified 30: 73,3% (22/30; 88,0% submitted) |
| RTX 5070 (12 GB) | `sm120/` | 31,55 tok/s (`bal128k`); 46,31 (`headless-64k`) | 37,7-54,0 tok/s por niveles 128K/240K | 9,8-10,4 GB | 12/12 needle en 128K y 240K; 0 OOM |
| RTX 4090 (24 GB) | `sm89/` | 236,3 tok/s (+37,3%; edit 218,9) | 210-332 / 169-260 / 180-275 tok/s | 17,9-19,7 GB | 18/18 needle en 128K, 240K y 480K |
| RTX 3090 (24 GB) | `sm86/` | 112,2 tok/s (short 182,0; reason 220,6) | 155-179 / 106-164 / 108-132 tok/s | 17,7-19,5 GB | 18/18 needle en 128K, 240K y 480K |

Precision reportada en tareas de razonamiento (modelo base): AIME 24+25 un 95,0% con `medium` y un 96,7% en Maj@3; MATH-500 nivel 5 un 95,8%; LiveCodeBench-Hard un 90,0% con `high` y 85,0% con `medium`; SWE-bench Verified 30 un 73,3% con `xhigh`.

## Requisitos de hardware

- GPU compatibles segun carpeta: RTX 5090/5080/5070 con `sm120/`, RTX 4090/4070/4070 Ti con `sm89/`, RTX 3090/3060 con `sm86/`. En sm86 se citan 3060 de 12 GB sin mediciones propias.
- VRAM pico reportada: 20,1-21,6 GB en RTX 5090, 17,9-19,7 GB en RTX 4090, 17,7-19,5 GB en RTX 3090, 15,0 GB en RTX 5080 y 9,8-10,4 GB en RTX 5070.
- Si cabe en GPU consumer: si, en las tarjetas listadas; el tamano del paquete por carpeta es de ~16,1-16,3 GB.
- Formatos de KV cache: NVFP4 en `sm120/`; `q4_gs32_zpf16` en `sm89/` y `sm86/`.
- Opciones de despliegue: runtime ExecuTorch CUDA preconipilado (binarios `workers/c16`, GLIBC 2.34) con lanzadores por perfil de VRAM (`serve_local_24gb.sh`, `serve_local_5080.sh`, `serve_local_12gb.sh`) y servidor compatible con OpenAI en `127.0.0.1:8000/v1`. No se documentan rutas para vLLM, llama.cpp, Ollama ni TGI.
- Integridad: verificacion mediante `SHA256SUMS` en la raiz del repositorio.
- Descarga selectiva por subcarpeta con `huggingface-cli` (`--include "sm89/*" "SHA256SUMS"`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B ExecuTorch CUDA (`rjevans`) | ~30B | 524.288 | 240,9 tok/s en RTX 5090; SWE-bench V 73,3% en RTX 5080 | Apache-2.0 | Hugging Face + release `v1.0-frontier` |
| Muse-Glimmer-1.5-30B-INT4 (Meta-Models) | ~30B INT4 | no disponible en la informacion | no disponible | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-INT4-assistant (Meta-Models) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos de 30B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de rendimiento y calidad proceden del autor del repositorio y del modelo base; no se han verificado de forma independiente en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica un historial de uso publico inexistente.
- El paquete solo funciona en GPU NVIDIA con compute capability 8.6, 8.9 o 12.0; no hay rutas para ROCm, CPU ni Apple Silicon.
- Los binarios de runtime requieren `GLIBC 2.34` y se distribuyen como release separada en GitHub, fuera de Hugging Face.
- La cuantizacion INT4 y la KV cache NVFP4 o `q4_gs32_zpf16` introducen perdida de precision respecto a pesos en mayor precision; no se reporta comparativa frente al modelo sin cuantizar.
- El bucle latente zero-shot (`L>0`) no mejoro la precision: se recomienda mantener el valor por defecto y ajustar `reasoning_effort` segun tarea.
- No se han publicado datos de idiomas soportados ni de sesgos conocidos; la evaluacion de calidad se centra en codigo y matematicas en ingles-tecnico.
- Riesgo de alucinacion no cuantificado: no hay estudios publicados sobre tasas de alucinacion.
- Licencia Apache-2.0, pero el repositorio incluye `USAGE_POLICY.md` heredado del upstream; conviene revisarlo antes de uso comercial.
- Al ser un derivado cuantizado y empaquetado, no se documenta el proceso de exportacion ni las recetas de calibracion en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rjevans/Muse-Glimmer-1.5-30B-ExecuTorch-CUDA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Runtime y lanzadores (GitHub): https://github.com/rje/muse-opt
- Release `v1.0-frontier`: https://github.com/rje/muse-opt/releases/tag/v1.0-frontier
