# wlz0v0/Qwen4-35B-A3B-CacheFriendly-Router

## Resumen

Qwen4-35B-A3B-CacheFriendly-Router es un parche ligero de pesos de router (80 MiB, el 0,06 % de los parámetros totales del modelo base) desarrollado por el usuario wlz0v0 para el modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35 000 millones de parámetros totales y 3 000 millones de parámetros activos. El parche sustituye únicamente las matrices `ffn_gate_inp.weight` de las 40 capas del modelo para favorecer la reutilización de expertos en caché, con el objetivo de reducir el tráfico PCIe y mejorar el rendimiento en decodificación cuando el modelo se ejecuta con offloading de expertos en una GPU de consumo.

La contribución principal es la compatibilidad con `llama.cpp` sin modificar el motor: los pesos se aplican mediante un script en Python que parchea el GGUF en sitio en aproximadamente un segundo, y el cambio es reversible bit a bit. El autor reporta reducciones de las transferencias H2D por PCIe del 13 % al 36 % y mejoras de velocidad de decodificación del 14 % al 23 % en cargas de código, matemáticas, razonamiento extenso (con modo de razonamiento activado) y contexto largo de 16K, con una perplejidad de WikiText-2 ligeramente inferior (7,7111 frente a 7,7359) y un KLD medio de 0,152 respecto al router original.

Es relevante ahora porque permite ejecutar un modelo MoE de 35B con calidad cercana al original en GPUs de 8 a 16 GB de VRAM mediante caché de expertos (`-cmoe`) y decodificación especulativa MTP, algo que sin el parche provoca una presión de caché y de ancho de banda PCIe considerable. El proyecto está licenciado bajo Apache 2.0 y no requiere PyTorch ni safetensors para su aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (parche estático de pesos de router para las 40 capas del modelo base Qwen4-35B-A3B) |
| Parametros totales | 35 000 millones (modelo base); el parche contiene 80 MiB de pesos de router, el 0,06 % del total |
| Parametros activos | 3 000 millones (modelo base) |
| Longitud de contexto | No especificada para el modelo base; el autor valida cargas con `-c 8192` y `-c 16384` |
| Tipos de cuantizacion | Compatible con GGUF cuantizados del modelo base (UD-Q4_K_XL, Q4_K_M, Q5_K_M, Q6_K, Q8_0); los pesos del router permanecen en F32/F16/BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (parche de router en F32) más GGUF del modelo base parcheado en sitio |

## Arquitectura y entrenamiento

El parche no modifica la arquitectura del modelo base: Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos. Lo que hace este repositorio es sustituir exclusivamente los pesos de las capas de compuerta de enrutamiento (`blk.0..39.ffn_gate_inp.weight`), es decir, las matrices que deciden qué expertos se activan en cada token, por versiones destiladas y orientadas a caché. El enrutamiento en inferencia es completamente estándar (`alpha = 0`), sin EMA en tiempo de ejecución ni memoria adicional.

El autor describe el método como un router estático "cache-friendly" que favorece que los tokens de una misma secuencia reutilicen los mismos expertos, de modo que la caché de expertos en memoria (`-cmoe` / `--moe-cache-mib`) acierta más y se reducen las lecturas desde NVMe y las transferencias H2D por PCIe. Se menciona decodificación especulativa mediante la capa MTP incluida en el GGUF (`--spec-type draft-mtp --spec-draft-n-max 3`), pero como característica del motor `llama.cpp`, no del parche. No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni el uso de RLHF o DPO para destilar el router.

## Capacidades

- Generación de texto con el modelo base Qwen4-35B-A3B, manteniendo el enrutamiento MoE estándar.
- Razonamiento extenso mediante el modo de razonamiento del modelo base (`--reasoning on`), validado en el conjunto de benchmarks del autor.
- Generación de código y matemáticas: el autor reporta mejoras de decodificación del 14 % al 23 % en cargas de programación, matemáticas y cadenas de razonamiento largas.
- Contexto largo: validado con ventanas de 8192 y 16384 tokens en `llama.cpp`.
- Mejora de rendimiento en inferencia con caché de expertos (`-cmoe`), reduciendo transferencias PCIe H2D entre un 13 % y un 36 %.
- Compatibilidad con decodificación especulativa MTP de `llama.cpp` (`--spec-type draft-mtp --spec-draft-n-max 3`).
- Aplicación reversible en un segundo y sin dependencias de PyTorch, solo Python >= 3.9 y numpy.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni agentes, que dependen en todo caso del modelo base.

## Casos de uso

- Ejecución local de un MoE de 35B en GPU de consumo: en una GPU de 16 GB (AMD RX 9070 XT, según el autor) con `--moe-cache-mib 7680` el modelo puede servirse con offloading de expertos y la caché permanece estable; el parche reduce el tráfico PCIe y mejora la decodificación.
- Servidores de inferencia con `llama-server`: el parche se aplica una vez sobre el GGUF y el servidor expone una API compatible con OpenAI sin cambios en el motor, lo que permite reutilizar pipelines existentes de `llama.cpp`.
- Programación asistida con contexto largo: en cargas de generación de código con `-c 8192` o `-c 16384`, la mejora de decodificación del 14 % al 23 % se traduce en menor latencia por token en sesiones interactivas.
- Razonamiento matemático con modo CoT: el autor valida el parche con `--reasoning on`, por lo que es adecuado para tareas de razonamiento de varios pasos donde la longitud de generación es alta y la caché de expertos se reutiliza entre tokens.
- Despliegue en GPUs de 8 a 12 GB: con `--moe-cache-mib 4096` y sin MTP, el autor reporta un +9,6 % de decodificación y un -15,8 % de PCIe H2D, adecuado para estaciones de trabajo modestas que necesiten ejecutar el modelo base.
- Experimentación en investigación sobre enrutamiento MoE: el parche permite comparar routers alternativos con métricas estándar de `llama.cpp` (perplejidad, KLD, acuerdo Top-1) manteniendo el resto del modelo intacto.
- Evaluación de cuantizaciones GGUF: el script de inspección valida compatibilidad y SHA-256 antes de aplicar el parche, útil en pipelines de validación de cuantizaciones Q4_K_M, Q5_K_M, Q6_K u Q8_0.

## Benchmarks y rendimiento

Los resultados fueron medidos por el autor en un equipo de consumo (AMD RX 9070 XT de 16 GiB, Ryzen 5 7500F, 32 GiB de RAM, NVMe, Windows 10) con `llama.cpp` oficial sin modificar (build 13664, commit 962e7fd9a) y el modelo Qwen4-35B-A3B-UD-Q4_K_XL de 36,24 GB.

| Metrica | GGUF original | GGUF parcheado |
|---|---|---|
| Perplejidad WikiText-2 (128 chunks, 65 536 tokens) | 7,7359 ± 0,1173 | 7,7111 ± 0,1152 (-0,32 %) |
| Perplejidad WikiText-2 (subconjunto KLD de 16 chunks) | 8,0327 ± 0,3401 | 7,9443 ± 0,3316 (-1,10 %) |
| KLD medio frente al original | 0 | 0,1517 ± 0,0059 |
| Acuerdo en token Top-1 | 100 % | 84,51 % ± 0,57 % |
| ARC-Challenge completo (1 172 preguntas, sin CoT, max_tokens=16) | — | -1,96 pp |
| MMLU (1 140 preguntas, sin CoT, max_tokens=16) | — | -2,28 pp bruto / -1,24 pp parseado |
| Reducción de transferencias PCIe H2D | — | 13 % a 36 % |
| Mejora de velocidad de decodificación | — | +14 % a +23 % |
| Caché de expertos de 4 GiB sin MTP | — | +9,6 % decodificación, -15,8 % PCIe H2D |

La tabla detallada de benchmarks multi-token, código, long-CoT y contexto de 16K con estadísticos de McNemar no aparece completa en la información proporcionada.

## Requisitos de hardware

- El parche pesa 80 MiB; el modelo base cuantizado UD-Q4_K_XL ocupa 36,24 GB en dos shards GGUF.
- VRAM recomendada para el modelo base con offloading: 16 GB con `--moe-cache-mib 7680` (el autor reporta unos 5,0 GiB de VRAM libre en RX 9070 XT incluso con `-c 16384`).
- GPUs de 8 a 12 GB: funcionan con `--moe-cache-mib 4096`, pero el autor recomienda no usar `draft-mtp n_max=3` porque el batch de verificación de 4 tokens puede saturar una caché pequeña.
- Si el modelo completo de 35B cabe en VRAM sin `-cmoe` (por ejemplo, GPUs de 40 GB o más), el parche no aporta ventajas.
- Opciones de despliegue: `llama.cpp` (versiones oficiales desde build 13664, con backends ROCm y Vulkan), `llama-server` y la herramienta `llama-perplexity`. No se mencionan vLLM, Ollama ni TGI.
- En Windows con almacenamiento NVMe y RAM inferior al tamaño del modelo se recomienda activar `LLAMA_MOE_CACHE_DIRECT_IO=1`.
- Latencia y throughput absolutos no están publicados en la información disponible; solo se reportan mejoras relativas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base, router original) | 35B / 3B | No especificada en la información disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-CacheFriendly-Router (este parche) | 35B / 3B más 80 MiB de router destilado | Validado hasta 16K en `llama.cpp` | Apache 2.0 | Hugging Face y GGUF parcheado en sitio |

No se dispone en la información proporcionada de otros modelos comparables de distinto autor; por tanto, la comparativa se limita al modelo base y a sus variantes GGUF sin parchear (UD-Q4_K_XL, Q4_K_M, Q5_K_M, Q6_K, Q8_0).

## Limitaciones y advertencias

- El router destilado introduce un desplazamiento medible de la distribución (KLD medio 0,152), comparable a un paso moderado de cuantización; el acuerdo en token Top-1 baja del 100 % al 84,51 %.
- En benchmarks de opción múltiple de una sola letra sin cadena de razonamiento (`max_tokens=16`) hay pérdidas: -1,96 pp en ARC-Challenge completo y -2,28 pp en bruto / -1,24 pp en MMLU parseado. El autor también observa un formato algo más verboso.
- Las mejoras de rendimiento proceden de mediciones del autor en un único equipo de prueba; no hay resultados independientes publicados en la información disponible.
- No se documentan los idiomas soportados ni los sesgos del modelo base o del router destilado.
- El riesgo de alucinación no está evaluado de forma específica; se hereda el del modelo base.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El parche solo es aplicable a GGUF donde los pesos de las compuertas de router permanezcan sin cuantizar (F32, F16 o BF16); no modifica formatos safetensors ni motores distintos de `llama.cpp`.
- El orden recomendado es inspeccionar el GGUF, hacer copia de seguridad automática de los 80 MiB originales y aplicar el parche; la restauración solo es bit a bit si se conserva el fichero de respaldo.

## Enlaces

- [Hugging Face: wlz0v0/Qwen4-35B-A3B-CacheFriendly-Router](https://huggingface.co/wlz0v0/Qwen4-35B-A3B-CacheFriendly-Router)
- Modelo base: [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- Repositorio de `llama.cpp` (commit de referencia 962e7fd9a, build 13664): no se proporciona URL en la información disponible.
