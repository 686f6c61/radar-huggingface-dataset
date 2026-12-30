# ScAGI/dory-ouro-fast-inference

## Resumen

ScAGI/dory-ouro-fast-inference es un runtime de inferencia precompilado para Windows que ejecuta localmente los modelos de la familia Ouro de ByteDance (Ouro-1.4B-Thinking, Ouro-2.6B-Thinking) y el modelo propietario Dory 2.0 4B sobre GPU consumer de 6 GB con arquitectura Turing (sm_75, RTX 2060 en adelante). El paquete combina kernels CUDA en DLL, kernels SM 7.5 compilados en PTX/CUBIN mediante el compilador Rattle y el framework Dory Chat, orientado a despliegues de un solo equipo sin servicios en la nube.

El punto diferencial es el rendimiento de decodificación en hardware antiguo: con cuantización W4G64 y CUDA Graphs en la versión v9, Ouro 1.4B alcanza 57,3 tok/s con K=4 bucles y 97,8 tok/s con K=2 en una RTX 2060 de 6 GB, lo que habilita el uso local de transformers recurrentes (looped transformers) en tarjetas que normalmente quedan fuera de los requisitos de modelos de 2-3B en FP16. El paquete no incluye los pesos; es una capa de ejecución que consume los repositorios oficiales de ByteDance.

La relevancia actual radica en que los modelos Ouro aplican múltiples bucles sobre un cuerpo transformer compacto (48 o 96 capas virtuales con K=2, 96 o 192 con K=4), y este runtime reduce el coste de esa recursión de cómputo mediante fusión de operaciones (RMSNorm + ResidualAdd + NextRMSNorm), atención Split-K INT8/FP16 FlashDecoding y prefill en Tensor Cores FP16 transmitido por stream desde GPU con un búfer reutilizable de hasta 44 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia CUDA para transformers recurrentes (looped transformer / universal transformer); kernels sm_75, PTX/CUBIN Rattle, AVX2/F16C |
| Parametros totales | No aplica al runtime; modelos soportados: 1,4B (Ouro-1.4B-Thinking), 2,6B (Ouro-2.6B-Thinking), 4B (Dory 2.0) |
| Parametros activos | No es MoE; el coste de computo escala con el numero de bucles K (K=2 o K=4 sobre el cuerpo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4G64 y W5G64 (GEMV con sumas precomputadas `s_xsum`), INT8/FP16 para atencion (FlashDecoding Split-K), FP16 sin cuantizar en prefill por Tensor Cores |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | No incluye pesos: el runtime carga directorios de pesos oficiales de Ouro-1.4B-Thinking y Ouro-2.6B-Thinking. Artefactos propios: DLL (`ouro_cuda_v9.dll`, `ouro_cuda_v8.dll`), PTX y CUBIN (`ouro_rattle_sm75.ptx`, `ouro_rattle_sm75.cubin`), ejecutables Windows (`DoryRattle.exe`, `DoryHotloadRattle.exe`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado nuevo, sino un motor de ejecucion. A nivel tecnico, el runtime de la version v9 (identificador interno `version 7509`) implementa kernels CUDA para sm_75 con las siguientes piezas: GEMV cuantizado en W4G64 y W5G64 con uso cero de memoria compartida, cache L1, instruccion `lop3.b32` y sumas `s_xsum` precomputadas; una operacion fusionada que combina RMSNorm, suma residual y el siguiente RMSNorm ("fused Sandwich") en un solo paso para reducir lecturas de memoria; atencion FlashDecoding con Split-K en INT8 y FP16; `lm_head` en W5 ejecutado en GPU; y captura de CUDA Graphs para eliminar la sobrecarga de lanzamiento de kernels en el bucle autoregresivo. La DLL incluye ruta AVX2/F16C para el trabajo que cae en CPU.

Sobre los modelos que ejecuta, la informacion disponible no detalla datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) ni innovaciones de entrenamiento; solo se conoce que son transformers recurrentes con K bucles y que la variante Thinking expone un modo de razonamiento con etiquetas think. Los kernels propios en Rattle (`.rt`) compilados a sm_75 cubren `rmsnorm`, `rmsnorm_add`, `swiglu`, `w4g64_gemv` y `fp16_gemv`, con verificacion de igualdad numerica frente a PyTorch (`max_diff=0.000000` en SwiGLU y RMSNorm; `0.000488` en FP16 GEMV).

## Capacidades

- Generacion de texto autoregresiva con el modelo cargado (Ouro-1.4B-Thinking, Ouro-2.6B-Thinking o Dory 2.0 4B), ejecutada completаmente en local sobre Windows.
- Modo de razonamiento en los modelos Ouro variante Thinking (etiquetas think), con el numero de bucles K configurable (K=2 o K=4), lo que intercambia calidad de razonamiento por velocidad.
- Inferencia cuantizada W4G64/W5G64 con exactitud bit a bit entre ejecuciones (diferencia `0.000000` frente a la referencia v9).
- Verificacion de invariantes de memoria: `DoryRattle.exe` planifica el uso de VRAM y `DoryHotloadRattle.exe` comprueba invariantes de carga en caliente a mitad de conversacion.
- Prefill acelerado en FP16 mediante Tensor Cores con transmision por stream desde GPU en un bufer reutilizable de hasta 44 MiB (util en modelos de 2,6B sin cuantizar).
- Servidor local HTTP en loopback (`http://127.0.0.1:18473`) mediante `node dory-chat/server.cjs`.
- Capacidades de tool calling, function calling, agentes, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Chat local privado en equipos con RTX 2060 o Turing similar: el runtime permite elevar un modelo de 1,4B a 57 tok/s con K=4 y 97,8 tok/s con K=2 en 6 GB de VRAM, suficiente para conversacion interactiva sin telemetria ni salida a Internet.
- Razonamiento por etapas en un portatil con GPU de 6 GB: los modelos Ouro Thinking exponen modo de razonamiento, y la eleccion entre K=2 y K=4 permite ajustar latencia frente a profundidad de razonamiento segun el tipo de tarea.
- Prototipado de pipelines de agentes en local: el servidor loopback Node expone el modelo por HTTP, de modo que un orquestador de agentes puede consumirlo con llamadas locales sin coste de API.
- Benchmarking de hardware antiguo: el paquete incluye `ouro_cuda_v8.dll` como linea base para comparar ejecucion eager, CUDA Graph v8 y v9 con verificacion de igualdad numerica bit a bit.
- Validacion de kernels de fusion para Turing: los binarios Rattle (`ouro_rattle_sm75.ptx/cubin`) y los ejecutables de verificacion sirven para reproduccion de resultados de SwiGLU, RMSNorm y GEMV FP16 frente a PyTorch.
- Despliegue en entornos Windows con GPU dedicada en sitios sin salida a Internet: el paquete no contiene secretos, claves ni datos personales, y toda la pila (DLL, kernel, servidor) vive en disco local.
- Evaluacion de modelos en margenes de VRAM muy ajustados: el prefill en FP16 por stream limita a 44 MiB el bufer reutilizado, lo que permite prellenar contextos de 512 tokens sin agotar memoria.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido en RTX 2060 (sm_75, 6 GB), segundo la model card:

| Modelo y bucles | Eager v8 | CUDA Graph v8 | CUDA Graph v9 (bit-exact 0,000000) |
|---|---:|---:|---:|
| Ouro 1.4B W4G64, K=4 (96 capas virtuales) | 22,8 tok/s | 53,0-57,0 tok/s | 57,3 tok/s (17,45 ms/tok) |
| Ouro 1.4B W4G64, K=2 (48 capas virtuales) | 62,5 tok/s | 93,1-95,4 tok/s | 97,8 tok/s (10,23 ms/tok) |
| Ouro 2.6B W4G64, K=4 (192 capas virtuales) | 21,4 tok/s | 29,2-30,5 tok/s | aprox. 30,5 tok/s (aprox. 32,8 ms/tok) |
| Ouro 2.6B W4G64, K=2 (96 capas virtuales) | 31,3 tok/s | 48,9-54,6 tok/s | 55,0 tok/s (18,19 ms/tok) |

Otros datos reportados:

| Prueba | Resultado |
|---|---|
| Prefill Ouro 2.6B FP16 (GPU+CPU), `q_len=512`, `11264x2048` | Mejora de 1.454-2.184 ms a 29,3-46,8 ms (31x-74,5x) con bufer reutilizable <=44 MiB |
| Kernel SwiGLU Rattle vs PyTorch | 2,13x-2,84x, `max_diff=0.000000` |
| Kernel RMSNorm Rattle vs PyTorch | hasta 2,32x, `max_diff=0.000000` |
| Kernel FP16 GEMV Rattle | 78,6 GB/s, a menos del 1,5 % de cuBLAS, `max_diff=0.000488` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card indica ejecucion local en GPU consumer de 6 GB con cuantizacion W4G64; la VRAM exacta por modelo y numero de bucles no se detalla.
- GPU soportadas: arquitectura Turing, familia sm_75; la model card cita explicitamente la RTX 2060 como referencia verificada y el entorno "RTX 2060+".
- GPU no soportadas: no se confirma soporte para sm_80/sm_86/sm_89/sm_90 en la informacion proporcionada, ya que los binarios estan compilados para sm_75.
- Plataforma: Windows; se emplean rutas AVX2/F16C en CPU y un entorno Python con PyTorch CUDA (configurable mediante `DORY_OURO_PYTHON`).
- Despliegue: DLL nativa (`ouro_cuda_v9.dll`) cargada en `dory-chat/native/`, mas servidor local Node (`node dory-chat/server.cjs`) en `127.0.0.1:18473`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en RTX 2060 se miden 10,23 ms/tok (Ouro 1.4B, K=2), 17,45 ms/tok (Ouro 1.4B, K=4), 18,19 ms/tok (Ouro 2.6B, K=2) y aprox. 32,8 ms/tok (Ouro 2.6B, K=4).

## Comparativa con modelos similares

| Criterio | dory-ouro-fast-inference (runtime) | Ouro-1.4B-Thinking (ByteDance, modelo oficial) | vLLM / llama.cpp como runtime alternativo |
|---|---|---|---|
| Tipo | Runtime de inferencia + framework de chat | Modelo base con pesos | Runtimes genericos |
| Parametros | N/A; soporta 1,4B, 2,6B y 4B | 1,4B | Depende del modelo |
| Contexto | No disponible | No disponible en la informacion | Depende del modelo |
| Rendimiento en RTX 2060 | 57,3 tok/s (K=4) y 97,8 tok/s (K=2) con CUDA Graph v9 | No disponible | No disponible en la informacion para transformers recurrentes en sm_75 |
| Licencia | Apache-2.0 | Apache-2.0 (segun la model card del paquete) | Apache-2.0 / MIT segun proyecto |
| Disponibilidad | Binarios Windows sm_75 en Hugging Face, codigo fuente en GitHub | Repositorios oficiales de ByteDance (referenciados) | Multiplataforma, comunidad amplia |

No se dispone de datos que permitan comparar rendimiento con otros runtimes sobre estos modelos concretos; la unica comparacion cuantitativa disponible es interna (eager v8 frente a CUDA Graph v8 y v9).

## Limitaciones y advertencias

- Cobertura de hardware restringida: los binarios CUBIN estan compilados para sm_75 (Turing) sobre Windows; no se documenta funcionamiento en Ampere, Ada ni Hopper, ni en Linux o macOS.
- Contexto y calidad: no se documenta la longitud de contexto soportada ni resultados de calidad (benchmarks de razonamiento, codigo o matematicas); la eleccion de K=2 frente a K=4 cambia el comportamiento del modelo y su coste.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta verificado.
- Dependencias externas: no incluye pesos; requiere descargar los repositorios oficiales de ByteDance y apuntar `DORY_OURO_14B_DIR`, `DORY_OURO_26B_DIR` y `DORY_OURO_PYTHON` correctamente, y dispone de un entorno PyTorch CUDA funcional.
- Dory 2.0 4B: la model card lo menciona como modelo soportado, pero no se detalla su origen, licencia ni disponibilidad de pesos.
- Integridad de binarios: el autor recomienda verificar `SHA256SUMS.txt`; los binarios son ejecutables y DLL nativas de Windows, por lo que conviene comprobarlos antes de cargarlos.
- Privacidad y secretos: la model card afirma que el paquete no contiene claves ni credenciales; no hay auditoria independiente en la informacion disponible.
- Uso comercial: la licencia Apache-2.0 del paquete cubre el runtime, pero los pesos de los modelos originales tienen sus propias condiciones; consultar las licencias de los repositorios de ByteDance y de Dory 2.0 4B.
- Adopcion temprana: el repositorio registra 0 descargas y 0 likes en el momento de la consulta y el pipeline no esta declarado, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/dory-ouro-fast-inference
- Repositorio GitHub: https://github.com/LatentHorizonAI/dory-ouro-fast-inference
- Sumas de verificacion de binarios: https://huggingface.co/ScAGI/dory-ouro-fast-inference/blob/main/SHA256SUMS.txt
- Modelos oficiales referenciados: Ouro-1.4B-Thinking y Ouro-2.6B-Thinking de ByteDance (direcciones no proporcionadas en la informacion disponible)
- Paper, blog y demo: no disponibles en la informacion proporcionada
