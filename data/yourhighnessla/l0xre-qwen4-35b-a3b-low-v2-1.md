# YourHighnessLA/L0xRE-Qwen4-35B-A3B-Low-v2.1

## Resumen

L0xRE-Qwen4-35B-A3B-Low-v2.1 es una cuantizacion GGUF de tercera parte del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario YourHighnessLA dentro de su ecosistema de runtime L0xRE. No es un modelo entrenado desde cero: es un empaquetado de pesos cuantizados en formato Mixture-of-Experts con bitrates por experto y shards separados para cuerpo GPU y tabla n-gram PLE en CPU.

El repositorio agrupa dos generaciones de artefactos: la version recomendada **V4-Low** (para L0xRE-NEXT v0.3.1 o superior) y la **Low-v2.1** heredada (compatible con v0.2.x y v0.3.0, y usada por los perfiles de offload parcial a CPU `qwen4-8gb` y `qwen4-reduced-12gb`). La rama V4-Low ocupa 8,9888 GiB en GPU (cuerpo y cabeza) y requiere que todas las capas MoE residan en GPU, lo que le permite caber en tarjetas de 12 GB como la RTX 3060.

Su relevancia practica es que reduce el peso de un modelo de 35B totales con 3B activos a un cuerpo GPU por debajo de 9 GiB manteniendo una perplejidad WikiText-2 de 7,4469 frente a 7,4095 en BF16, e incluye decodificacion especulativa (DFlash2) y proyector de vision BF16 bajo demanda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B); cuantizacion 1D ragged per-expert mixed-bitrate en V4-Low |
| Parametros totales | 35B (etiqueta del modelo base; recuento no verificado por el autor) |
| Parametros activos | 3B (etiqueta A3B del modelo base) |
| Longitud de contexto | Hasta 1M segun la etiqueta `1m-context` del autor; verificaciones publicadas a 32K |
| Tipos de cuantizacion | V4-Low: `K1.5..K4.0` por experto (1/8 bpw `PAIR1-W18`/`W16`), media 2,018 gate/up y 1,965 down; `0-K3` dense/shared; `Q5_K` GPTQ head; `BF16` `token_embd` en CPU; `Q8_0` tabla PLE Engram. Legacy: `Q5_1` tabla PLE. Draft: `Q6_K`. Vision: `BF16`. |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (varios shards) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos segun la nomenclatura del ID. El empaquetado de YourHighnessLA no documenta el entrenamiento original (tokens, dataset, RLHF/DPO): esa informacion corresponde a la model card de Qwen y no aparece en la informacion disponible. Lo que si documenta es la tecnica de cuantizacion.

En V4-Low el cuerpo se cuantiza con un codec Track A 1D ragged per-expert mixed-bitrate: cada experto recibe un ancho de bits distinto entre `K1.5` y `K4.0`, con bloques `PAIR1-W18`/`W16` de 1/8 bit por peso, quedando una media de 2,018 bpw en gate/up y 1,965 bpw en down. Las capas densas/compartidas usan `0-K3`, la cabeza GPTQ se guarda en `Q5_K`, `token_embd` en BF16 se offloadea a CPU y la tabla de n-gramas Engram PLE se reparte como `Q8_0` en un segundo shard. Se acompana de un draft model `Q6_K` para decodificacion especulativa DFlash2 y de un proyector de vision BF16 que se puede cargar bajo demanda. El autor publica recibos de verificacion (`build_receipt_v4_low.json`, `verify_v4_low.json`, `SHA256SUMS_V4_LOW`) con hashes SHA-256 por fichero.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento con modo `high` y modo `off` evaluado en Club 3090.
- Generacion de codigo y JSON con velocidad especulativa diferenciada (DFlash2).
- Capacidades de vision mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` cargado bajo demanda.
- Contexto extenso: la etiqueta del autor declara 1M (`1m-context`), con perfiles `qwen4-1m` y verificacion a 32K.
- Soporte de tool calling y function calling: no documentado explicitamente (el tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detalla).
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.
- Modo thinking: la model card no menciona etiquetas think.
- Multilingue: no disponible.
- Reproducibilidad de artefactos: hashes SHA-256 y recibos de build para cada fichero.

## Casos de uso

- Despliegue local en GPU de 12 GB: la rama V4-Low mueve todo el cuerpo MoE a la GPU con `-ngl 99` sin `--n-cpu-moe`, por lo que un modelo de 35B totales/3B activos puede ejecutarse integro en una RTX 3060 con 10,61 GiB de VRAM vivos a 32K.
- Asistente de codigo en local: el draft model DFlash2 `Q6_K` alcanza 337,9 t/s en code y 313,4 t/s en JSON en una RTX 4090, lo que permite integraciones de autocompletado o generacion de codigo dentro de un IDE sin salida a la nube.
- Atencion al cliente multi-turno: el perfil `qwen4-1m` y la etiqueta de contexto de 1M permiten mantener historiales largos de conversacion en una sola ventana.
- Generacion de JSON estructurado: la velocidad especulativa de 313,4 t/s en JSON en RTX 4090 y el head `Q5_K` GPTQ lo hacen adecuado para extraccion de campos y respuesta en formato estricto.
- Transcripcion de prompts largos en tareas de analisis: el perfil `qwen4-1m` reporta 6.283 t/s de prefill de 10K tokens en RTX 5090, 6.716 en RTX 4090 y 1.975 en RTX 3060, util para procesar documentos extensos antes de la generacion.
- Escenarios con CPU offload: para maquinas de 8 GB de VRAM el perfil `qwen4-8gb` reduce el pico a 5.871 MiB (RTX 3060) manteniendo 88 t/s en ensayo y 118 t/s en codigo, y `qwen4-reduced-12gb` usa 10.227 MiB.
- Evaluaciones de investigacion reproducible: los recibos de build y los hashes SHA-256 permiten auditar que el resultado medido se obtuvo con los pesos exactos.
- Despliegue con vision puntual: cargando `mmproj-Qwen4-35B-A3B-BF16.gguf` solo cuando hace falta, se incorpora entrada de imagen sin penalizar el presupuesto permanente de VRAM.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WikiText-2 PPL (32x2048), V4-Low | 7,4469 (top1 56,33%, delta 0,0011 frente a PyTorch Stage-5 7,4480; BF16 ref. 7,4095) |
| Held-out Teacher KL, V4-Low | 0,13098 (38,51% mejor que V3-Low) |
| Club 3090 `n/150`, V4-Low, modo `high` | 127/150 pass@1, 135/150 pass@3 |
| Club 3090 `n/150`, V4-Low, modo `off` | 102/150 pass@1, 126/150 pass@3 |
| Anti-loop gate, V4-Low | 36/36 limpio (0 bucles) |
| WikiText-2 PPL, Legacy Low-v2.1 | 7,7104 |

Rendimiento en RTX 4090 (`sm_89`, L0xRE-NEXT v0.3.1, `CUBLAS=2 MOE_I8=1`), V4-Low:

| Prueba | Valor |
|---|---|
| `llama-bench` pp4 / pp8 / pp16 / pp32 | 595,4 / 964,2 / 1.292,0 / 1.908,8 t/s |
| `llama-bench` pp512 / pp2048 | 9.271,7 / 10.059,0 t/s |
| `llama-bench` tg128 | 172,6 t/s |
| DFlash2 `-np 1` (`n_max=3`) code / prose / json | 337,9 / 235,1 / 313,4 t/s |

Rendimiento de la rama heredada Low-v2.1 con L0xRE-NEXT v0.2.1:

| GPU | Perfil | Decode ensayo/codigo (t/s) | Mejora vs v0.2.0 prompt corto | vs v0.2.0 tras 20K tokens | Prompt 10K (t/s) | Pico MiB |
|---|---|---|---|---|---|---|
| RTX 5090 | `qwen4-1m` | 273 / 428 | +40% / +50% | +62% / +63% | 6.283 | 11.878 |
| RTX 4090 | `qwen4-1m` | 217 / 327 | +24% / +29% | +44% / +46% | 6.716 | 11.766 |
| RTX 3060 | `qwen4-1m` | 125 / 178 | +13% / +15% | +21% / +22% | 1.975 | 11.375 |
| RTX 3060 | `qwen4-reduced-12gb` | 114 / 161 | +12% / +15% | — | — | 10.227 |
| RTX 3060 | `qwen4-8gb` | 88 / 118 | +9% / +10% | — | — | 5.871 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada V4-Low: 8,9888 GiB para cuerpo y cabeza en GPU, con pico real de 10,61 GiB a 32K en RTX 5090. La tabla PLE `Q8_0` (21.760.487.616 bytes, unos 20,3 GiB) se gestiona fuera de la GPU.
- VRAM estimada perfil `qwen4-1m` de la rama heredada: pico entre 11.375 MiB (RTX 3060) y 11.878 MiB (RTX 5090).
- GPU recomendadas: RTX 5090 y RTX 4090 para los mejores numeros de decode; RTX 3090/3060 validada en benchmarks (Club 3090).
- Cabe en consumer GPU: si, V4-Low en RTX 3060 de 12 GB; la rama heredada tiene perfiles `qwen4-reduced-12gb` (10.227 MiB) y `qwen4-8gb` (5.871 MiB) para 12 GB y 8 GB respectivamente.
- Restriccion critica: V4-Low exige todas las capas MoE residentes en GPU (`-ngl 99` sin `--n-cpu-moe` ni `--moe-cache-mib`). Para offload parcial de expertos a CPU hay que usar la rama heredada Low-v2.1.
- Opciones de despliegue: runtime L0xRE-NEXT (v0.3.1+ para V4-Low; v0.2.x-v0.3.0 para Low-v2.1) sobre llama.cpp/llama-bench, con draft DFlash2 para decodificacion especulativa y proyector `mmproj` para vision. No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 172,6 t/s tg128 y hasta 10.059 t/s pp2048 en RTX 4090 (V4-Low); 428 t/s de decode en codigo en RTX 5090 (Low-v2.1).
- Tamano total del repositorio: 59,7 GB, incluyendo ambos conjuntos de shards, el draft, el proyector y los recibos de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L0xRE-Qwen4-35B-A3B V4-Low | 35B totales / 3B activos | 1M (etiqueta); verificado a 32K | WikiText-2 PPL 7,4469; Club 3090 127/150 pass@1 | Apache 2.0 | GGUF en Hugging Face, runtime L0xRE-NEXT |
| L0xRE-Qwen4-35B-A3B Low-v2.1 | 35B totales / 3B activos | 1M (perfil `qwen4-1m`) | WikiText-2 PPL 7,7104 | Apache 2.0 | GGUF en el mismo repositorio |
| Qwen/Qwen4-35B-A3B (BF16 base) | 35B totales / 3B activos | No disponible | PPL BF16 de referencia 7,4095 (medida por el autor) | Apache 2.0 | Hugging Face, pesos originales |
| L0xRE Qwen4-35B-A3B V3-Low | 35B totales / 3B activos | No disponible | KL 0,13098 +38,51% peor que V4-Low | Apache 2.0 | No disponible en este repositorio |

No se dispone de comparativas con cuantizaciones GGUF estandar (por ejemplo Q4_K_M) publicadas por el autor.

## Limitaciones y advertencias

- El recuento de parametros del ID no esta verificado por el autor; no se deben inferir tamano de pesos ni VRAM a partir de la etiqueta.
- No se declaran idiomas soportados; no hay evidencia de rendimiento multilingue mas alla del modelo base.
- V4-Low no admite offload parcial de expertos MoE a CPU; intentarlo con `--n-cpu-moe` o `--moe-cache-mib` rompe el esquema 1D ragged mixed-K.
- El repositorio mezcla dos ramas (V4-Low y Low-v2.1) con requisitos de runtime distintos: usar la rama equivocada con la version de L0xRE-NEXT produce resultados no validados.
- La tabla PLE `Q8_0` de V4-Low ocupa unos 20,3 GiB y se mapea desde host; en maquinas con poca RAM el arranque puede fallar aunque la GPU tenga sitio.
- No hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, sesgo o alucinacion.
- La licencia Apache 2.0 cubre el modelo, pero la cuantizacion es un trabajo derivado de terceros: conviene verificar la licencia y los terminos del modelo base Qwen4-35B-A3B antes de uso comercial.
- La model card no documenta soporte de tool calling, agentes ni modo thinking; no asumir estas capacidades sin prueba previa.
- Los benchmarks son mediciones del autor con configuraciones concretas (`CUBLAS=2 MOE_I8=1`, L0xRE-NEXT v0.3.1, commit `e7808d1`); no son reproducibles fuera de ese runtime sin recalibrar.
- El repositorio tiene 0 likes y 2.893 descargas en la fecha de consulta, por lo que la validacion comunitaria es limitada.
- Ficheros: los hashes SHA-256 publicados en la model card cubren los shards de V4-Low, el draft, el proyector y los recibos; no se listan hashes individuales para los shards de Low-v2.1 en el texto proporcionado, que remite a `SHA256SUMS`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen4-35B-A3B-Low-v2.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
