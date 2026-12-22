# Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M

## Resumen

Qwen4-35B-A3B-Unbound-2.0-BCQ-M es una cuantizacion en formato BCQ-M (tier medio, ~2,84 bits por peso en los expertos enrutados) del modelo nokeepai/Qwen4-35B-A3B-Unbound v2.0, un fine-tune sin censura de Qwen4-35B-A3B. Lo publica el usuario Trecto y esta pensado para ejecutarse exclusivamente en PreonStar (p36), el runtime propio del autor, sobre GPUs AMD BC-250 con 16 GB de VRAM.

El modelo base es un transformer de mezcla de expertos (MoE) con 20.480.458.752 parametros totales en los pesos del Hub y aproximadamente 3B activos en cada pasada (de ahi el sufijo A3B). El pack cuantizado ocupa 48,1 GB en el repositorio y mantiene un consumo residente de 12,43 GiB en GPU, lo que permite ejecutar un modelo de 35B nominales en hardware de gama baja con contexto de hasta ~214K tokens segun la configuracion de KV cache.

Es relevante porque demuestra que es viable servir modelos MoE grandes con cuantizacion agresiva y un runtime especializado en Vulkan sobre hardware de consumo, con velocidades de decodificacion de ~100 t/s (hasta ~158 t/s con decodificacion especulativa MTP) y una fidelidad de ~94% top-1 frente al profesor BF16. La contrapartida es que el formato no es GGUF y solo funciona con PreonStar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con torre de vision opcional y modulo MTP para decodificacion especulativa |
| Parametros totales | 20.480.458.752 (pesos del Hub); nominalmente 35B en el modelo base, 20,48B tras cuantizacion BCQ-M |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | Hasta ~160K con SealKV K4V2, ~214K con K2V2 y ~131K con KV Q4/Q4 (MTP off) en BC-250 de 16 GB |
| Tipos de cuantizacion | BCQ-M nativo (~2,84 bpw en expertos enrutados, escalas u8, ladder pv2/pv25/pv3/nf4b, lm_head bucketed q8r/nf4b); PLE en q4 (10,13 GiB) u opcional q8_0 (20,27 GiB); vision en q6r o q8r |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar (multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | BCQ-M nativo (safetensors por shards en `experts/`, `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`), PLE en `.bin` y `.gguf`; vision en safetensors. No es GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con aproximadamente 35B parametros totales y ~3B activos por token, entrenado originalmente por Qwen y posteriormente afinado por nokeepai como variante "Unbound" sin capa de seguridad. La version 2.0 fue reconstruida desde Qwen/Qwen4-35B-A3B stock, con 23 de 33 shards modificados respecto a la 1.4, incluido un `lm_head` reentrenado; `embed_tokens`, `mtp.safetensors`, la torre de vision y las tablas PLE permanecen sin cambios.

La cuantizacion BCQ-M se genero con bcq-quant `--preset bcq-m` (build `v4b-bcqm-u8-hb995ml995`, commit base `1995ec91`, tag v2.0) a 2,836164 bpw, con escalas u8, lambda 0.60, alfa 0.70 y GPTQ con `--bs 2`. El `lm_head` usa 72.700 entradas calientes en q8r y 175.620 frias en nf4b, en formato bucketed. El pack incluye un modulo MTP (multi-token prediction) para decodificacion especulativa con configuracion `--mtp-draft 5 --mtp-margin 1.0`, y una torre de vision opcional en safetensors (q6r de 338 MiB o q8r de 444 MiB). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento en contexto largo (hasta ~214K tokens con K2V2).
- Generacion de codigo y matematicas, heredadas del Qwen4-35B-A3B base.
- Soporte multimodal de vision opcional mediante torre de vision BCQ-native (q6r/q8r).
- Soporte multilingue en en, zh, pt, es, ja, ko, ru y ar.
- Decodificacion especulativa con MTP, que casi duplica el throughput de decodificacion.
- Modelo sin censura: sigue instrucciones que el Qwen4 stock rechaza, sin capa de seguridad adicional.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia local en GPU AMD BC-250: el pack esta optimizado para 16 GB de VRAM con 12,43 GiB residentes, permitiendo servir un modelo de 35B nominales en hardware de bajo coste mediante PreonStar con backend Vulkan.
- Asistentes de contexto largo: con KV cache SealKV K2V2 se alcanzan ~214K tokens, adecuado para analisis de documentos extensos, resumenes de repositorios o conversaciones multi-turno largas.
- Procesamiento de imagenes y documentos escaneados: la torre de vision opcional (q6r, 338 MiB) permite tareas de VQA y extraccion de informacion de imagenes con coste adicional minimo de memoria.
- Generacion de codigo en local: el modelo hereda capacidades de codigo del Qwen4 base y se puede integrar en flujos de desarrollo offline sin depender de APIs externas.
- Investigacion sobre cuantizacion extrema: el pack sirve como referencia reproducible de BCQ-M a 2,84 bpw con metricas KL y top-1 frente al profesor BF16, util para estudiar el impacto de la cuantizacion en MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con PreonStar, los datos no salen del equipo, apto para sectores regulados.
- Experimentacion con decodificacion especulativa: el modulo MTP incluido permite medir ganancias de throughput (de ~99 t/s a ~158 t/s) en hardware modesto.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente al profesor BF16 de Unbound 2.0 (`eval6`, tokens de turno de asistente, top-4096):

| Metrica | Valor |
|---|---|
| KL en turno de asistente | 0,0405 (top-1 94,15%, top-5 99,88%) |
| KL en 6 dominios (torch) | 0,2445 (top-1 88,71%, top-5 98,11%) |
| `p36-perplexity` on-device (KV Q8/Q4, PLE Q8_0) | KL 0,2557, top-1 88,62%, PPL 10,29 +/- 0,12 |
| Comprobacion GPTQ | KLD 0,1094, top-1 89,5% |
| Board `pass@1` | qa 1,0 / gen 1,0, 0 bucles |

Rendimiento en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `b329f43`, PLE Q8_0, 2026-12-21):

| Metrica | Valor |
|---|---|
| Prefill | 893-991 t/s |
| Decode (MTP off) | 99,1 / 99,8 t/s |
| Decode (MTP d5/m1) | 157,1 / 158,0 t/s |
| Tiempo de carga | 18,5 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,43 GiB residentes en GPU con PLE en q4; 20,27 GiB adicionales en host mmap si se usa PLE q8_0.
- GPU recomendadas: AMD BC-250 con 16 GB (plataforma objetivo); no se documenta compatibilidad con NVIDIA A100, H100 o RTX 4090, ya que el runtime es PreonStar con backend Vulkan.
- Cabe en consumer GPU: si, en BC-250 de 16 GB; no hay datos para otras GPU de consumo.
- Opciones de despliegue: exclusivamente PreonStar (`p36-server`, `p36-bench`, `p36-perplexity`) con Vulkan; commit minimo `4882b3d` (bucketed head) y `9c7d94e` (PLE Q8_0 opcional). No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato BCQ-M nativo.
- Latencia y throughput: prefill 893-991 t/s, decode 99,1-99,8 t/s sin MTP y 157,1-158,0 t/s con MTP d5/m1 en BC-250; carga en 18,5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M | 20,48B (35B nominales, A3B) | ~131K-214K segun KV | BCQ-M (solo PreonStar) | Apache-2.0 | Hugging Face, 160 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B (A3B) | no disponible | BF16 safetensors | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (A3B) | no disponible | safetensors | Apache-2.0 | Hugging Face |
| Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M | ~20,48B cuantizado | no disponible | BCQ-M | Apache-2.0 | Hugging Face |

La version 2.0 se diferencia de la 1.4 en que el modelo base fue reconstruido desde Qwen4 stock (23/33 shards distintos, `lm_head` reentrenado). Frente al BF16 de nokeepai, el pack BCQ-M reduce el peso de 48,1 GB a un consumo de 12,43 GiB en GPU a cambio de una perdida de fidelidad medida (top-1 94,15% en turno de asistente).

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones daninas que el Qwen4 stock rechaza y no incorpora capa de seguridad; no debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion a 2,84 bpw anade una perdida medible (top-1 88,62% en `p36-perplexity`, KL 0,2557).
- Dependencia exclusiva de PreonStar: el formato BCQ-M no es GGUF y no funciona en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- Contexto efectivo variable: ~131K con KV Q4, ~160K con SealKV K4V2 y ~214K con K2V2; el contexto maximo depende de la configuracion de KV y del presupuesto de 16 GB.
- El PLE q8_0 requiere 20,27 GiB adicionales de memoria de host mapeada, lo que puede no estar disponible en todos los equipos.
- Licencia Apache-2.0 permite uso comercial, pero se deben respetar los terminos de atribucion del `NOTICE` de nokeepai.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades sin validacion propia.
- El modelo fue creado en diciembre de 2026 y tiene 160 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Qwen4-35B-A3B stock: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio PreonStar: https://github.com/Trecto34/PreonStar
- Repositorio bcq-quant: https://github.com/Trecto34/bcq-quant
- Issues de bcq-quant: https://github.com/Trecto34/bcq-quant/issues
- Coleccion BCQ-M: https://huggingface.co/collections/Trecto/preonstar-bcq-m-quants-6b29915a58ce9498f6423164
- Version anterior 1.4 BCQ-M: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.4-BCQ-M
- Version anterior 1.3 BCQ-M: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ-M
- Version anterior Unbound BCQ: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-1.3-BCQ
- Web de nokeep: https://nokeep.ai
