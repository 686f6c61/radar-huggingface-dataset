# shibadogcap/Usuzumi-Inkling-2-Mini-A2.5B

## Resumen

Usuzumi-Inkling-2-Mini-A2.5B (薄墨 v2) es un ajuste fino multimodal japones-ingles de tipo agente local, desarrollado por el usuario shibadogcap, que parte de `thinkingmachines/Inkling-2-Mini` (un modelo MoE de 26.000 millones de parametros totales con expertos congelados en 3 bits). El autor lo distribuye en formato GGUF cuantizado para llama.cpp, con el objetivo declarado de ejecutarse en portatiles de 8-16 GB de RAM y en GPUs de consumo individuales, ofreciendo una variante "sin censura" orientada a agentes locales.

Tecnicamente se apoya en una arquitectura MoE con bucle ("looped-MoE") y una tecnica propia denominada CED-MoE (Multi-Gear Non-Renormalized CED-MoE), que permite saltos de computo con 0 FLOPs y 0 bytes de SSD en los expertos descartados, ademas de un esquema de atencion de contexto largo (QSA) con sidecars opcionales para prefill de 32K-64K. El autor reporta cifras como MATH-500 87,0%, GSM8K 92,0% y MMMLU-JA 74,5% en la configuracion DenseQ8_0 con CED θ=0,22.

Es relevante ahora porque propone un agente multimodal local (texto e imagen) en menos de 10 GiB de disco, con licencia Apache 2.0, soporte de tool calling y un fork propio de llama.cpp que desbloquea los "engranajes" de rendimiento. La cifra de parametros totales declarada en safetensors (121.125.888) no concuerda con los 26B del modelo base, por lo que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped-MoE), CED-MoE multi-gear, atencion QSA para contexto largo |
| Parametros totales | 26B segun model card (modelo base); 121.125.888 declarados en safetensors (dato inconsistente) |
| Parametros activos | No disponible (top-K configurable: K=8 nativo, K=4, K=3, K=2) |
| Longitud de contexto | 16K por defecto en quickstart; 32K-64K con sidecar QSA v3 + LLKV |
| Tipos de cuantizacion | GGUF: DenseQ8_0 (9,54 GiB), DenseQ5_K (8,92 GiB), DenseQ4_K (8,85 GiB); base Q2_K_XL disponible para reconstruccion delta |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 59,8 GB con multiples variantes |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Inkling-2-Mini base: un transformer MoE con bucles de repeticion de capas y expertos congelados cuantizados a 3 bits. Sobre esa base, el autor aplica un destilado de logits Top-64 desde `Inkling-2-Mini-Prime-LoRA` v1.1 a plena precision, combinando varias configuraciones de K (K=3, CED dinamico con θ=0,22, K=4 y 3-3-3 → K=2). La innovacion central es el CED-MoE multi-gear no renormalizado, descrito en el paper arXiv:2611.34983, que permite saltar expertos con coste cero de computo y de lectura de SSD.

El ajuste incluye una ablacion "Heretic" de rango 1 (`usuzumi_v2_heretic_r1_s085.gguf`, con 0/12 rechazos reportados) para eliminar comportamientos de rechazo, manteniendo la plantilla de sistema nativa del modelo base con `reasoning_effort=0,2` por defecto. Ademas incorpora sidecars opcionales LLKV (24/48L y 36/48L) con QSA v3 que ejecutan los fragmentos intermedios de prefill de contexto largo en 1-2 pasadas, manteniendo el ultimo fragmento y todos los pasos de decodificacion exactos a 48 capas. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento en japones e ingles.
- Razonamiento matematico (MATH-500, GSM8K reportados) y resolucion de problemas multi-paso.
- Capacidades multimodales imagen-texto (pipeline `image-text-to-text`), previa descarga del proyector `mmproj-Inkling-2-Mini-Q8_0.gguf`.
- Tool calling / function calling (reportado Tools 100% en la configuracion CED022).
- Uso como agente local con razonamiento multi-paso, con control de "doom loop" (`doom_loop 0,83%`, `hit_max_len 6,67%`).
- Modo de razonamiento configurable mediante `reasoning_effort` (por defecto 0,2).
- Contexto largo de 32K-64K con sidecars QSA v3 y LLKV.
- Variante "uncensored" (sin rechazos en la ablacion reportada).
- Ejecucion en CPU (x86 AVX2), GPU NVIDIA, Vulkan (AMD/Intel) y Metal (Apple Silicon).

## Casos de uso

- Agente local en portatil: el modelo cabe en 8,85-9,54 GiB y puede ejecutarse con llama.cpp en equipos de 8-16 GB de RAM, gestionando tareas de agente multi-paso con tool calling sin depender de la nube.
- Asistencia en japones con contexto largo: con los sidecars QSA v3 y LLKV alcanza 32K-64K tokens, adecuado para resumir documentos largos o mantener conversaciones extensas en japones (NIAH 32K reportado como PASS al 100%).
- Procesamiento de imagenes y texto: gracias al proyector mmproj puede describir capturas, extraer informacion de imagenes o responder preguntas sobre documentos escaneados en un flujo local.
- Razonamiento matematico y resolucion de problemas: con DenseQ8_0 y CED θ=0,22 reporta MATH-500 87,0% y GSM8K 92,0%, util para tutoria o verificacion de calculos.
- Desarrollo asistido en local: el autor incluye comparativas SWE-bench y logs de diffs; el modelo puede integrarse en flujos de generacion de codigo y parcheo con tool calling.
- Despliegue en hardware modesto: la variante DenseQ4_K esta pensada para CPU-only con `-ngl 0`, permitiendo inferencia en maquinas sin GPU dedicada.
- Experimentacion en investigacion: al ser Apache 2.0 y con sidecars y fork publicos, sirve para estudiar tecnicas de skip dinamico en MoE y atencion de contexto largo.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | DenseQ8_0 (CED022) | DenseQ5_K | Referencia |
|---|---|---|---|
| MATH-500 | 87,0% | 81,0% | Prime K=8: 85,0%; v1 K=4: +6,0 pt por debajo |
| GSM8K | 92,0% | No disponible | No disponible |
| MMMLU-JA | 74,5% | No disponible | No disponible |
| Tools | 100% | No disponible | No disponible |
| Antidoom hit_max | 6,67% | No disponible | No disponible |
| Decode (TITAN RTX) | 71,4 t/s (CED022) / 65,5 t/s (K=3) | 79,3 t/s (K=3) | Prime K=8: 47,2 t/s |
| Prefill 32K (2 GiB SSD) | 175,6 t/s con LLKV24 | No disponible | 89,5 t/s sin LLKV |

## Requisitos de hardware

- VRAM/RAM: entre 8,85 GiB (DenseQ4_K) y 9,54 GiB (DenseQ8_0) para los pesos; el autor indica compatibilidad con portatiles de 8-16 GB de RAM.
- GPU recomendadas: TITAN RTX como referencia de medicion; cualquier GPU NVIDIA con suficiente VRAM para `-ngl 99`. No se detallan requisitos para A100/H100.
- GPU de consumo: cabe en GPUs con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090); en 8 GB requeriria descarga parcial de capas a CPU o streaming desde SSD.
- CPU-only: viable con DenseQ4_K y `-ngl 0` en x86 con AVX2.
- Despliegue: llama.cpp (estandar o fork `usuzumi-inkling`), `llama-server` con `--jinja` y `--flash-attn on`; backends CUDA, Vulkan y Metal. No se mencionan vLLM, TGI ni Ollama.
- Almacenamiento: opcion de streaming de expertos desde SSD con cache de 2 GiB; reconstruccion delta local desde 231 MiB si ya se dispone de `Inkling-2-Mini-GSQ-RCO-Q2_K_XL.gguf`.
- Throughput reportado: 71,4-79,3 t/s de decodificacion en TITAN RTX; prefill 32K de 175,6 t/s con LLKV24 bajo streaming SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Usuzumi-Inkling-2-Mini-A2.5B | 26B totales (MoE, top-K configurable) | 16K base; 32K-64K con sidecars | Apache 2.0 | GGUF | Multimodal, ja/en, uncensored, agente local |
| thinkingmachines/Inkling-2-Mini (base) | 26B totales | No disponible | No disponible | safetensors/GGUF | Modelo original sin ajuste ni ablacion |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26B totales | No disponible | No disponible | GGUF | Cuantizacion GSQ-RCO del base, usada como punto de partida |
| nokeepai/Inkling-2-Mini-Prime-GGUF | 26B totales | No disponible | No disponible | GGUF | Variante Prime K=8 usada como referencia de rendimiento y proyector mmproj |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Inconsistencia de parametros: la model card declara 26B totales, pero el dato de safetensors indica 121.125.888; conviene verificar el modelo base antes de usarlo en produccion.
- Idiomas limitados a japones e ingles; el rendimiento en castellano no esta documentado.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente.
- La variante "uncensored" elimina rechazos, lo que implica riesgo de generar contenido inapropiado o danino sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se reportan evaluaciones de factualidad.
- El rendimiento completo (CED, LLKV, QSA) requiere un fork especifico de llama.cpp (`usuzumi-inkling`); con llama.cpp estandar solo se ejecuta el K=8 nativo.
- El contexto largo (32K-64K) depende de sidecars opcionales y de streaming desde SSD, con posible degradacion de latencia.
- El proyector de vision (`mmproj`) no esta incluido en el repo y debe descargarse de otro repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre los datos de entrenamiento del modelo base.
- El repositorio ocupa 59,8 GB, lo que exige planificacion de almacenamiento aunque solo se descargue una variante.

## Enlaces

- Hugging Face: https://huggingface.co/shibadogcap/Usuzumi-Inkling-2-Mini-A2.5B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base GGUF: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- LoRA de destilado: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-LoRA
- Proyector de vision: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Fork de llama.cpp: https://github.com/shibadogcap/llama.cpp/tree/usuzumi-inkling
- Snapshot v1: https://huggingface.co/shibadogcap/Usuzumi-Inkling-2-Mini-A2.5B/tree/v1
- Papers citados: arXiv:2611.34983, arXiv:2604.18556, arXiv:2605.00649
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
