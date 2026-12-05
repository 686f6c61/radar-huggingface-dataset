# unigilby/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-oQ4e-HIP

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-oQ4e-HIP es una cuantizacion de 4 bits del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, publicada por el usuario unigilby. No es un modelo nuevo: es un checkpoint derivado, redistribuido en formato MLX con un diseno de cuantizacion mixta (distintas anchuras de bit por clase de matriz) y un layout preparado para que el motor nativo HIP de TensorFold pueda leerlo en GPUs AMD. El objetivo es hacer viable el despliegue del modelo de 31.577.940.288 parametros en hardware de memoria unificada, concretamente en un iGPU Strix Halo.

El modelo base es un transformer hibrido de NVIDIA con arquitectura `nemotron_h`: combina capas Mamba con capas de atencion y un esquema MoE (mezcla de expertos) de 23 capas. La cuantizacion oQ4e mantiene los expertos enrutados a 4 bits, los expertos compartidos a 8 bits, y las proyecciones Mamba y de atencion entre 5 y 8 bits, con grupo 64 y modo affine en todas las matrices. El resultado ocupa 17,99 GiB en disco y 18,11 GiB en memoria de pesos al arrancar.

La relevancia de esta ficha es doble: documenta una receta de cuantizacion mixta guiada por sensibilidades de imatrix y, sobre todo, un caso de despliegue en GPUs AMD mediante el motor HIP de TensorFold. Conviene advertir que el motor principal de TensorFold no lee estos checkpoints sin tres pull requests abiertos y aun no fusionados, por lo que su uso en produccion exige compilar una rama concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `nemotron_h` (Mamba + atencion + MoE) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion de servido medida) |
| Tipos de cuantizacion | oQ4e: affine, grupo 64, anchura mixta por matriz (4/5/6/8 bits); cabecera MTP en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (MLX), mas `mtp-4bit.safetensors` separado |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `nemotron_h`, un diseno hibrido que intercala capas Mamba (state space model) con capas de atencion clasica y capas MoE. Segun los recuentos de tensores del checkpoint, hay 23 capas MoE, 23 bloques Mamba con `in_proj` y `out_proj`, y 6 capas de atencion con `q_proj`, `k_proj`, `v_proj` y `o_proj`. Los expertos enrutados se empaquetan en 46 tensores apilados (fc1 y fc2 por cada una de las 23 capas). El router (`mixer.gate.weight`) se conserva en bf16, igual que `A_log`, `D`, la convolucion, `dt_bias` y las normalizaciones. El modelo incorpora ademas una cabecera de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa.

Esta publicacion no entrena el modelo: solo lo cuantiza. La receta aplica cuantizacion affine con grupo 64 en todas las matrices, con anchuras asignadas por clase: expertos enrutados a 4 bits (46 tensores), expertos compartidos a 8 bits (46 tensores), Mamba `in_proj` a 6 bits (20 tensores) y 8 bits (3), Mamba `out_proj` a 6 bits (18) y 8 bits (5), y proyecciones de atencion entre 5 y 8 bits. El embedding va a 8 bits y `lm_head` a 6 bits. El plan presupuesta 4,70 bits por byte de peso con 118 refuerzos de anchura, ajustados despues con sensibilidades de imatrix; el informe de calibracion se incluye como `oq_imatrix_report.json`. La cabecera MTP se separa en un fichero de 4 bits (751.638.984 bytes) para permitir decodificacion especulativa con el motor HIP.

## Capacidades

- Generacion de texto conversacional y completado de codigo, segun la pipeline `text-generation` del modelo base.
- Razonamiento con modo thinking activado por defecto en la plantilla de chat (los benchmarks se midieron con thinking on).
- Decodificacion especulativa mediante la cabecera MTP: rondas de verificacion que aceptan varios tokens por paso.
- Soporte de conversaciones multi-turno con contexto largo (hasta 131.072 tokens en la configuracion medida).
- Capacidades MoE: 23 capas con expertos enrutados mas expertos compartidos, lo que permite activar solo una fraccion de parametros por token.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas aparece vacio.

## Casos de uso

- Servicio de chat en hardware AMD de memoria unificada: con 25,14 GiB de VRAM en uso tras cargar y 131.072 tokens de contexto, el checkpoint permite atender conversaciones largas en un iGPU Strix Halo sin GPU discreta.
- Asistencia de codigo en local: el modelo alcanza 66,2 tok/s en decodificacion plana sobre codigo y 95,4 tok/s con borradores MTP a temperatura 1, lo que lo hace util para autocompletado interactivo o generacion de parches en un entorno de desarrollo.
- Procesamiento de documentos largos: con prefill medido de 2.148 tok/s a 28.333 tokens de prompt, es viable resumir o extraer informacion de contratos, informes o bases de codigo extensas.
- Despliegue con concurrencia moderada: el benchmark concurrente da 97,5 / 123,7 / 157,9 tok/s agregados con 1 / 2 / 4 flujos, adecuado para un equipo pequeno o un servicio interno con varias sesiones simultaneas.
- Evaluacion de cuantizaciones: al publicarse cuatro variantes (oQ4e, oQ5e, oQ6e, oQ8e) de la misma receta, sirve para medir el compromiso entre anchura, velocidad y calidad en un mismo hardware.
- Investigacion sobre decodificacion especulativa: la cabecera MTP separada y las metricas de tokens por ronda (2,42 en codigo, 2,12 en chat) permiten estudiar la aceptacion de borradores en modelos hibridos Mamba-MoE.
- Pruebas de portabilidad a AMD: como caso de referencia del motor HIP de TensorFold, permite validar la lectura de anchuras mixtas por matriz en GPUs AMD antes de adoptar la pila en produccion.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI MAX+ 395, Radeon 8060S `gfx1151`, 128 GB de memoria unificada LPDDR5X-8000, modo `performance`, TensorFold native HIP, `--context 131072 --parallel 4`, una peticion a la vez en las filas de decodificacion, thinking on, 256 tokens generados, mediana de 3 ejecuciones.

| Metrica | oQ4e |
|---|---|
| Decodificacion plana, codigo, T=1 / T=0 (tok/s) | 66,2 / 67,3 |
| Decodificacion plana, chat, T=1 / T=0 (tok/s) | 66,1 / 67,2 |
| Con borradores MTP, codigo, T=1 / T=0 (tok/s) | 95,4 / 115,9 |
| Con borradores MTP, chat, T=1 / T=0 (tok/s) | 83,4 / 87,5 |
| Tokens por ronda, codigo / chat (T=1) | 2,42 / 2,12 |
| Tokens aceptados por ronda de verificacion (media global, 91 peticiones) | 2,40 |
| Decodificacion agregada, 1 / 2 / 4 flujos (tok/s) | 97,5 / 123,7 / 157,9 |
| Prefill en frio, prompt 2.048 tokens | 0,733 s (2.795 tok/s) |
| Prefill en frio, prompt 7.099 tokens | 2,680 s (2.649 tok/s) |
| Prefill en frio, prompt 28.333 tokens | 13,192 s (2.148 tok/s) |
| Carga del modelo desde disco caliente | 16 s |

Comparativa de anchura en decodificacion plana sobre codigo a T=1: oQ4e 66,2 tok/s, oQ5e 59,6, oQ6e 56,2, oQ8e 52,8. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,11 GiB de pesos en el formato de arranque `mlx-q4g64+q5g64+q6g64+q8g64`; 25,14 GiB en uso tras cargar en reposo con `--context 131072 --parallel 4`, incluidos buffers de runtime.
- Espacio en disco: 17,99 GiB (17,29 GiB de shards principales mas 0,70 GiB de cabecera MTP).
- GPU objetivo documentada: AMD Radeon 8060S (`gfx1151`) en un Ryzen AI MAX+ 395 con 128 GB de memoria unificada. El motor se compila con `zig build native-hip -Dhip-arch=gfx1151`.
- GPU consumer: el checkpoint esta pensado para memoria unificada de iGPU AMD; no se documenta su uso en GPUs NVIDIA consumer ni en CUDA.
- Opciones de despliegue: exclusivamente el motor nativo HIP de TensorFold, invocado como `tensorfold-native serve` con `TENSORFOLD_MEMORY_RESERVE_GIB=4`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisito critico de software: el motor principal de TensorFold rechaza estos checkpoints; hace falta una compilacion que incluya los pull requests ashhart/TensorFold #3163, #3242 y #3251, aun no fusionados ni publicados en release.
- Latencia y throughput: ver la tabla de benchmarks; la decodificacion esta limitada por ancho de banda de memoria y cae a medida que sube la anchura de bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-oQ4e-HIP (esta ficha) | 31.577.940.288 | 131.072 | MLX safetensors, motor HIP AMD | OpenMDW-1.1 | Publicado; requiere TensorFold con PRs abiertos |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-oQ5e-HIP | 31.577.940.288 | no disponible | MLX safetensors, motor HIP AMD | OpenMDW-1.1 | Publicado; 59,6 tok/s en codigo T=1 |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31.577.940.288 | no disponible | safetensors BF16 | OpenMDW-1.1 | Publicado por NVIDIA |
| oQ6e y oQ8e | 31.577.940.288 | no disponible | MLX safetensors, motor HIP AMD | OpenMDW-1.1 | No subidos |

No se dispone de datos de benchmarks de calidad ni de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo original: es una cuantizacion de 4 bits del modelo de NVIDIA. Cualquier perdida de calidad respecto al BF16 no esta cuantificada en la informacion disponible.
- El motor principal de TensorFold no puede cargar estos checkpoints; sin los tres pull requests abiertos, el motor se detiene en la admision o en la carga porque lee todas las matrices a una sola anchura.
- El soporte esta limitado a GPUs AMD con motor HIP; no hay ruta documentada para CUDA, vLLM, llama.cpp u Ollama.
- Los numeros de velocidad provienen de ejecuciones unicas en una sola maquina; los valores a T=1 varian entre ejecuciones porque la aceptacion de borradores depende del texto muestreado.
- La licencia OpenMDW-1.1 se hereda del modelo base; conviene revisar sus terminos antes de uso comercial, ya que el campo `license` aparece como `other`.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplicables por herencia del modelo base.
- Idiomas soportados: no disponibles; el campo aparece vacio en la model card.
- El checkpoint incluye ficheros de integridad (`SHA256SUMS`, `COMPLETE.json`) y un informe de calibracion, pero no se publican evaluaciones de calidad tras la cuantizacion.
- El autor no es el desarrollador del modelo base; la trazabilidad de la receta depende de la documentacion incluida en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unigilby/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-oQ4e-HIP
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante oQ5e: https://huggingface.co/unigilby/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-oQ5e-HIP
- Pull request TensorFold #3163: https://github.com/ashhart/TensorFold/pull/3163
- Pull request TensorFold #3242: https://github.com/ashhart/TensorFold/pull/3242
- Pull request TensorFold #3251: https://github.com/ashhart/TensorFold/pull/3251
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
