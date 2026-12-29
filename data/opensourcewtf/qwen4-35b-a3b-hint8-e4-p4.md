# OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4

## Resumen

Qwen4-35B-A3B-HINT8-E4-P4 es una cuantizacion de terceros del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario OpensourceWTF el 29 de diciembre de 2026. No es un modelo entrenado, sino un pack de pesos cuantizados en formato "HINT" orientado a Apple Silicon con Metal 4 (NAX) y al stack Quicksilver (`qpk` / `qsrv` / `qwen4`). La cuantizacion aplica un grosor de 8 bits al tronco (attention, GDN, shared experts y `lm_head`) y 4 bits a los expertos enrutados, con la tabla n-gram PLE externa de 4 bits.

La propuesta tecnica destaca por usar `int8` como sustrato de computo universal: en lugar de descomprimir a `fp16`/`bf16`, decodifica pesos sub-8-bit directamente a `int8` tras una rotacion Hadamard de 256 puntos por bloque. Esto aprovecha las tensor cores `int8 × int8` de Metal 4 y reduce a la mitad los bytes de staging en el bucle K frente a pesos de 16 bits. Es relevante porque permite ejecutar un MoE de 35B con calidad cercana a 4-bit clasico (KLD 33-37% menor que `oQ4e`) en hardware de consumo Apple.

El peso del pack ocupa 22.17 GiB en disco (23.81 GB), mas 11.33 GiB adicionales de la tabla PLE compartida `NGRAM-HINT4`, para un total de 33.50 GiB. No hay metricas de rendimiento end-to-end publicadas aun (marcadas como "Pending"), y el modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (MoE) Qwen4 con raiz de atencion atencion/GDN y expertos enrutados |
| Parametros totales | No disponible (el ID indica 35B, dato no verificado) |
| Parametros activos | No disponible (el ID indica A3B, dato no verificado) |
| Longitud de contexto | No disponible de forma explicita; las evaluaciones usaron 8,192 tokens por ventana |
| Tipos de cuantizacion | HINT: tronco HINT8 (`I8-H256-B256F`, 8.125 bpw), expertos enrutados HINT4 (`L4G16M8-H256-B256F-V2`, 4.625 bpw), PLE HINT4 (`76 B/row`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (23 ficheros `.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos cuyas capas combinan atencion y GDN (una variante de atencion lineal/recurrente) con shared experts y expertos enrutados. Esta ficha corresponde a una cuantizacion post-entrenamiento, no a un modelo entrenado desde cero: no se aportan datos sobre el numero de tokens de preentrenamiento ni sobre el proceso de RLHF/DPO del modelo base, por lo que esos datos deben consultarse en la ficha de `Qwen/Qwen4-35B-A3B`.

La innovacion del pack reside en el esquema HINT. Cada bloque de 256 pesos recibe una rotacion Hadamard que reparte los canales atipicos y permite usar una sola escala `f32` por bloque con recorte minimo. Los niveles `int8` se sintetizan con aritmetica de bits IEEE-754 `half` (`fma` + `rint`), evitando tablas LUT en shared memory y sus conflictos de banco. Para los expertos enrutados se aplica GPTQ junto con LDLQ y CD (coordinate descent), y la eje de expertos `E` se mantiene en la dimension 0 con slices alineados a pagina (16 KiB/4 KiB) para streaming directo desde SSD sin transposicion. La verificacion es determinista bit a bit (paridad 0 ULP entre `f64` y `f32`) contra los kernels HINT8 de referencia.

## Capacidades

- Generacion de texto y razonamiento de uso general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento de tipo thinking: la model card evalua con `max_tokens = 32,768` y modo de muestreo de tarjeta, lo que indica soporte de cadenas de razonamiento extensas.
- Capacidades de codigo y matemáticas, evidenciadas por los corpora de evaluacion `sel-code` y GPQA Diamond (168/198, 84.8%).
- Capacidades multilingues: no disponibles (los idiomas no estan listados).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad especial de inferencia: decodificacion especulativa con DFlash2 (referenciada en las evaluaciones), kernels `int8 × int8` nativos Metal 4 y streaming de expertos desde SSD.

## Casos de uso

- Inferencia local en Mac de gama alta: el pack permite cargar un MoE grande en un Apple M5 Ultra con streaming de expertos desde SSD y kernels Metal 4, reduciendo la huella de memoria frente a pesos bf16.
- Desarrollo y depuracion de cuantizaciones: la verificacion bit-exacta contra HINT8 permite auditar la calidad de cada anchura HINT sin ejecutar el modelo de referencia en cada prueba.
- Evaluacion de calidad y perdida de fidelidad: la tabla de KLD sobre `sel-rp`, `sel-code` y `wikitext-2` sirve como protocolo reproducible para comparar packs cuantizados en tareas de rol, codigo y texto general.
- Razonamiento de largo alcance: el soporte de contexto de 8,192 tokens por ventana evaluado y de hasta 32,768 tokens en GPQA lo hace util para cadenas de pensamiento largas en tareas de ciencia y matematicas.
- Experimentacion en entornos de investigacion con restricciones de memoria: al liberar memoria de staging con `int8`, se obtiene mas margen para lanzar ventanas prolongadas o mezclar expertos concurrentemente en Apple Silicon.
- Base para integraciones con Quicksilver: los pesos se distribuyen para el motor `qsrv`/`qwen4`, por lo que sirven para validar la ruta de despliegue completo en ese ecosistema.
- Portar patrones de cuantizacion a otros MoE: la combinacion de rotacion Hadamard 256, niveles Gaussianos sin LUT y GPTQ/LDLQ/CD es una plantilla reutilizable para cuantizar otros modelos dispersos.

## Benchmarks y rendimiento

KLD sobre tres corpus (36 ventanas × 8,192 contexto = 294,876 posiciones puntuadas, metodo `yaqa`, con tabla PLE HINT4):

| Pack | Trunk / enrutados (bpw) | `sel-rp` KLD (top-1) | `sel-code` KLD (top-1) | `wikitext-2` KLD (top-1) |
|---|---:|---:|---:|---:|
| `HINT8-E6-P4` | 8.125 / 6.625 | 0.019731 (94.21%) | 0.026003 (96.54%) | 0.025637 (93.57%) |
| `HINT8-E5-P4` | 8.125 / 5.625 | 0.021908 (94.00%) | 0.029013 (96.35%) | 0.027432 (93.41%) |
| **`HINT8-E4-P4` (este pack)** | **8.125 / 4.625** | **0.029105 (93.09%)** | **0.040650 (95.73%)** | **0.035070 (92.60%)** |
| `HINT4L` (SMEM LUT) | 8.125 / 4.375 | 0.033528 (92.70%) | 0.047800 (95.37%) | 0.040220 (92.15%) |
| `oQ4e` (referencia) | ~4.5 | 0.045916 (91.31%) | 0.063035 (94.66%) | 0.052450 (90.82%) |

GPQA Diamond (198 ejemplos, muestreo de tarjeta, `n_repeats = 1`, `max_tokens = 32,768`, DFlash2):

| Formato | 0-99 | 100-197 | Total | Corte a 32,768 |
|---|---:|---:|---:|---:|
| **`HINT8-E4-P4` (este pack)** | 87 | 81 | **168/198 (84.8%)** | 12 |
| `oQ4e` | 83 | 84 | 167/198 (84.3%) | 15 |
| `HINT4L` | 84 | 82 | 166/198 (83.8%) | 15 |

Nota del autor: con una sola repeticion de muestreo por brazo, los tres brazos coinciden dentro de 1 DE (aproximadamente 5 preguntas sobre 198 ejemplos). Los packs `HINT6-E4-P4`, `HINT5-E3-P4` y `HINT4-E2-P4` aparecen como pendientes. No hay medidas de rendimiento end-to-end (tok/s, TTFT, memoria pico) publicadas para `qsrv` en Apple M5 Ultra; todas figuran como pendientes.

## Requisitos de hardware

- VRAM/memoria unificada: 22.17 GiB para el pack de pesos mas 11.33 GiB para la tabla PLE `NGRAM-HINT4` si se mantiene residente; con streaming de ejemplo desde SSD solo se cargan slices bajo demanda. La informacion disponible no da cifras medidas de memoria pico.
- GPU recomendadas: Apple Silicon con Metal 4 y soporte NAX, en particular Apple M5 Ultra (hardware de referencia del autor).
- GPU de consumo NVIDIA: no disponible; el pack esta disenado y verificado para kernels Metal y el stack Quicksilver, no para CUDA.
- Opciones de despliegue: Quicksilver (`qpk`, `qsrv`, `qwen4`) con kernels HINT; vLLM, llama.cpp, Ollama y TGI no estan mencionados como soportados.
- Latencia y throughput: no disponibles; la tabla end-to-end esta marcada como pendiente. El pack incorpora soporte para decodificacion especulativa DFlash2, pero no hay tasas de acierto publicadas.

## Comparativa con modelos similares

| Modelo | Enrutados (bpw) | KLD `sel-code` | GPQA Diamond | Licencia | Estado |
|---|---:|---:|---:|---|---|
| `HINT8-E4-P4` (este pack) | 4.625 | 0.040650 | 168/198 (84.8%) | Apache 2.0 | Publicado |
| `HINT8-E5-P4` | 5.625 | 0.029013 | No disponible | Apache 2.0 | Publicado |
| `HINT4L` (SMEM LUT) | 4.375 | 0.047800 | 166/198 (83.8%) | Apache 2.0 | Publicado |
| `oQ4e` (referencia) | ~4.5 | 0.063035 | 167/198 (84.3%) | No disponible | Referencia |

No hay comparacion con modelos de otros fabricantes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento end-to-end sin medir: no existen datos publicados de tok/s, TTFT ni memoria pico; no se puede garantizar velocidad de produccion.
- Restriccion de hardware: los kernels HINT8 y HINT4 estan disenados para Metal 4 (NAX) y Quicksilver; su uso fuera de ese ecosistema no esta soportado.
- Espacio en disco: el pack requiere 22.17 GiB mas 11.33 GiB de tabla PLE, 33.50 GiB totales; con SSD de menor capacidad el streaming de expertos queda comprometido.
- Faltan datos de especificacion: no estan publicados el numero de parametros totales y activos verificados, el contexto maximo, los idiomas soportados ni las capacidades de tool calling y agentes.
- Riesgo de alucinacion: heredado del modelo base; la cuantizacion introduce perdida adicional cuantificable en KLD (~0.029-0.041 segun corpus) que puede degradar tareas sensibles a la precision.
- Evaluacion estadistica limitada: GPQA se midio con una sola repeticion por brazo, por lo que las diferencias entre packs no son concluyentes.
- Sesgos: no disponibles; la ficha del modelo base es la referencia para evaluar sesgos del Qwen4-35B-A3B original.
- Uso comercial: permitido bajo Apache 2.0, con las obligaciones habituales de atribucion y aviso de licencia; conviene confirmar las condiciones del modelo base Qwen4-35B-A3B antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4
- Tabla PLE compartida `NGRAM-HINT4`: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
