# unigilby/Qwen4-35B-A3B-SiOQ-7.3bpw-gfx115x

## Resumen

Qwen4-35B-A3B-SiOQ-7.3bpw-gfx115x es una cuantizacion mixta de precisión del modelo Qwen4-35B-A3B, publicada por el usuario unigilby. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo mixture-of-experts (MoE) con 35.900 millones de parámetros totales, de los cuales 3.000 millones están activos por token (de ahí el sufijo A3B). Esta version concreta no modifica los pesos originales: los reempaqueta en el formato propietario SIOQ0001 (Silicon-Optimized Quantization) para maximizar la eficiencia de ancho de banda de memoria en APUs AMD Strix Halo con memoria unificada.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo MoE multimodal de 35B parámetros en hardware de consumo integrado (APU con 128 GiB de memoria unificada), alcanzando 81 tok/s en decodificacion greedy con decodificacion especulativa MTP y una huella de VRAM activa de solo 23,23 GiB. El checkpoint incluye el drafter MTP cuantizado internamente, eliminando la necesidad de descargar un modelo especulativo separado.

El formato SIOQ es específico del runtime TensorFold (implementado en Zig sobre ROCm/HIP) y no es compatible con llama.cpp, vLLM ni Ollama. Esto limita su portabilidad pero permite un arranque en frío de 8,2 segundos mediante carga zero-copy con mmap. La licencia del modelo base y de esta cuantizacion es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GDN (Gated DeltaNet) y atencion completa; incluye MTP (multi-token prediction) |
| Parametros totales | 35,9 mil millones (incluye tabla PLE) |
| Parametros activos | 3 mil millones por token (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 40.960 tokens en la configuracion verificada de servido; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: Q8_g64 affine (lm_head, hyper-connections, self_attn, shared_expert, MTP), Q6_g64 affine (mixers GDN), Q4_g64 affine con MSE-clipping (expertos MoE enrutados); 7,3 bpw efectivos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SIOQ0001 v0.8.0 (2 shards page-aligned de 4 KiB); 0 archivos .safetensors; 30,66 GiB de pesos .sioq |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con capas de atencion hibridas: mezcla atencion lineal GDN (Gated DeltaNet) con atencion completa, e incorpora cabezas MTP (multi-token prediction) para decodificacion especulativa. Esta cuantizacion conserva la topologia exacta del modelo original y solo altera la representacion numerica de los pesos. La receta de precision es selectiva por tipo de capa: las partes sensibles (lm_head, atencion, expertos compartidos, MTP) se mantienen en Q8_g64, los mixers GDN en Q6_g64 y los expertos enrutados en Q4_g64 con clipping basado en error cuadratico medio.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es el formato SIOQ0001: un contenedor de pesos zero-copy con mmap, cabeceras CRC32C embebidas, kernels GEMV Wave32 coalescidos de 4 lanes por grupo para Q8/Q6/Q4, FlashAttention BF16 con WMMA de 4 cabezas, cache KV QSA en Q8 automatica y vocabulario de draft adaptativo para el drafter MTP integrado.

## Capacidades

- Generacion de texto conversacional y modo chat, con soporte de modo thinking (desactivable mediante flag).
- Razonamiento matematico: 96/100 en el subconjunto gsm8k de la suite de calidad del autor.
- Conocimiento general: 68/100 en el subconjunto mmlu de la suite de calidad.
- Seguimiento de instrucciones: 20/20 en el subconjunto instructions.
- Contexto largo: 8/8 en long_context, con prueba needle superada a 8,9K tokens.
- Vision multimodal: el pipeline es image-text-to-text y se incluyen los ficheros de preprocesado de imagen y video, aunque el comando de servido verificado arranca en modo solo texto (requiere flag `--vision` para habilitar entradas de imagen).
- Decodificacion especulativa con MTP integrado, con paridad exacta de 0 bytes frente a decodificacion sin drafts.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el modelo esta optimizado para gfx1151 con 128 GiB de memoria unificada, permitiendo ejecutar un MoE de 35B en hardware integrado con 23,23 GiB de VRAM activa y 8,2 s de carga en frío. Adecuado para laboratorios y desarrolladores que quieran probar modelos grandes sin GPU dedicada.
- Servicio de chat conversacional de baja latencia: con 64,58 tok/s en decodificacion a T=1,0 y contexto de 40.960 tokens, puede atender conversaciones multi-turno con historial largo en un servidor local.
- Generacion de codigo asistida: alcanza 69,64 tok/s en decodificacion de codigo y 81,00 tok/s en modo greedy con MTP, lo que lo hace viable para autocompletado y generacion de fragmentos en entornos de desarrollo integrados.
- Procesamiento de documentos largos: la ventana de 40.960 tokens y la superacion de la prueba needle a 8,9K tokens permiten resumir y extraer informacion de contratos, informes o articulos extensos.
- Razonamiento matematico y resolucion de problemas: con 96/100 en gsm8k, es util para tutoria automatizada o verificacion de calculos en pipelines educativos.
- Experimentacion con cuantizacion mixta: la publicacion incluye metricas de divergencia KL (0,0000145) y acuerdo top-1 (97,66%) frente a BF16 sin cuantizar, lo que la convierte en referencia para estudiar el impacto de recetas Q8/Q6/Q4 por tipo de capa.
- Vision por computador en local (con flag `--vision`): los ficheros de preprocesado de imagen y video estan incluidos, permitiendo tareas image-text-to-text una vez habilitada la bandera.

## Benchmarks y rendimiento

| Metrica | Resultado verificado | Protocolo |
|---|---|---|
| Decodificacion T=1,0 c=1 (codigo / chat) | 69,64 / 64,58 tok/s | 3 semillas (101, 202, 303), top_p=0,95, top_k=20, thinking off |
| Decodificacion greedy T=0 con MTP (codigo / chat) | 81,00 (pico 82,93) / 65,47 tok/s | Draft vocab auto; paridad exacta vs sin drafts |
| Decodificacion greedy T=0 sin drafts (codigo / chat) | 50,13 / 50,20 tok/s | Referencia sin especulacion |
| Prefill en frío pp2K / pp8K | 1.729 / 1.530 tok/s | pp8K con needle a 8,9K PASS |
| Carga en frío / VRAM activa | 8,2 s / 23,23 GiB | Carga zero-copy SIOQ0001 |
| Suite de calidad 228 items | 192/228 (84,2%) | T=0, thinking off, 261,0 s |
| — gsm8k / mmlu / instructions / long_context | 96/100 / 68/100 / 20/20 / 8/8 | Subconjuntos de la suite |
| Divergencia KL (lm_head, Q8_g64 vs BF16) | 0,0000145 | FP64, V=248.320, 256 muestras |
| Acuerdo top-1 | 97,66% (250/256) | max_kl=0,0000175, SQNR 45,16 dB |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K completo) en la informacion disponible; los datos anteriores proceden de la suite interna del autor.

## Requisitos de hardware

- VRAM estimada: 23,23 GiB activos en GPU (24,94 GB) sobre memoria unificada; pesos totales 30,66 GiB en disco.
- GPU objetivo: AMD Strix Halo (gfx1151, RDNA 3.5, 128 GiB de memoria unificada). No se ha verificado en otras GPU.
- GPU dedicadas: no disponible; el formato SIOQ y los kernels HIP estan compilados especificamente para gfx1151.
- GPU de consumo: si, en APUs Strix Halo con 128 GiB; no cabe en RTX 4090 (24 GB) por el peso total del checkpoint ni en GPUs con menos de 32 GB.
- Despliegue: exclusivamente mediante TensorFold (rama sioq) compilado con Zig 0.17.0 y ROCm/HIP 7.1+; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,2 s de carga en frío; 81 tok/s pico en decodificacion greedy con MTP; 1.729 tok/s de prefill a 2K; 1.530 tok/s a 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SiOQ-7.3bpw (esta ficha) | 35,9B totales / 3B activos | 40.960 (verificado) | 81 tok/s decod. greedy; 84,2% suite calidad | Apache 2.0 | Hugging Face, formato SIOQ |
| Qwen4-35B-A3B (base, BF16) | 35,9B totales / 3B activos | No disponible | No disponible en esta informacion | Apache 2.0 | Hugging Face, safetensors |
| Qwen4-35B-A3B-Dflash2 (drafter) | No disponible | No disponible | No disponible | No disponible | Hugging Face (RadixArk) |

No se dispone de datos de benchmarks estandar del modelo base ni de alternativas de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa queda limitada a los datos del autor.

## Limitaciones y advertencias

- Portabilidad nula: el formato SIOQ0001 solo lo lee el runtime TensorFold; no funciona con ecosistemas estandar como llama.cpp, vLLM u Ollama.
- Dependencia de hardware: los kernels estan compilados para gfx1151 (Strix Halo RDNA 3.5); no se ha verificado su funcionamiento en otras GPU AMD ni en NVIDIA.
- Vision deshabilitada por defecto: el comando de servido verificado arranca en modo solo texto; las entradas de imagen requieren el flag `--vision`, no verificado en la documentacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la suite de calidad del autor muestra 68/100 en mmlu, lo que indica margen de mejora en conocimiento factual.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue mas alla del ingles.
- Contexto: la ventana verificada es de 40.960 tokens; contextos superiores no estan validados en esta cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre la fidelidad numerica en dominios no evaluados.
- Reproducibilidad: requiere Zig 0.17.0, ROCm/HIP 7.1+ y compilacion manual; los hashes SHA256SUMS permiten verificar la integridad de los 24 ficheros.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; publicacion reciente (diciembre de 2026) sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/unigilby/Qwen4-35B-A3B-SiOQ-7.3bpw-gfx115x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime TensorFold: https://github.com/gilby/TensorFold
- Drafter DFlash2 opcional: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
