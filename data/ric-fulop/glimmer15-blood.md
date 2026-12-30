# ric-fulop/Glimmer15-Blood

## Resumen

Glimmer15-Blood es un paquete GGUF cuantizado del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario ric-fulop, acompanado de un motor de inferencia nativo para Apple Silicon (Blood + Metal 4) de 1,6 MB. El modelo base, desarrollado por meta-models, es un transformer de aproximadamente 27.850 millones de parametros con capacidades de vision (ViT-G/14) y una ventana de contexto de hasta 256K tokens, orientado a tareas de imagen-texto-a-texto y conversacion.

La relevancia de esta publicacion radica en su enfoque de despliegue en hardware Apple: el binario `blood_cpp` elimina las dependencias de Python, PyTorch y ExecuTorch, y aplica decodificacion especulativa (DFlash-2 con arboles DDTree de 16 nodos, Zero-Entropy y gramatica como drafter), cuantizacion SAW-INT4 con rotacion FWHT para la KV cache paginada y aceleracion mediante Metal 4 Neural Accelerators en chips M5 y posteriores. Segun los datos del autor, esto permite ejecutar el modelo en Macs de 16 GB con un consumo en regimen estacionario de 10,24 GiB y alcanzar 50,6 tokens/s en decodificacion pura.

El repositorio de Hugging Face acumula 7.155 descargas y 16 GB de peso, con licencia Apache 2.0 heredada del modelo base. La ficha documenta tanto las especificaciones del modelo como las del motor de inferencia asociado, ya que la publicacion los presenta como un conjunto integrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + vision ViT-G/14, 50 capas); detalles internos del LLM no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub); modelo base denominado "30B" |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens (KV cache paginada Global INT4) |
| Tipos de cuantizacion | GGUF: UD-Q2_K_XL, UD-IQ2_XXS (edicion 16 GB), imatrix; KV cache en INT4 (SAW-INT4 con rotacion FWHT) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 16,0 GB) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de 27,85 mil millones de parametros que combina un modelo de lenguaje con un codificador de vision ViT-G/14 de 50 capas, con pipeline `image-text-to-text`. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles.

La innovacion de esta publicacion es el motor de inferencia Blood, escrito en un lenguaje propio (Blood) con kernels Metal y FFI de Objective-C (17.395 lineas en total). Incluye decodificacion especulativa DFlash-2 con arboles DDTree de 16 nodos y verificacion Zero-Entropy (modos `ze` y `mze`), grafting de n-gramas del prompt e historial con anchura adaptativa por EMA, borrador gramatical `GaaD` para llamadas a herramientas con JSON RFC 8259 estricto, `D-Cut` para especulacion por lotes multi-cliente, KV cache paginada de 256K con cuantizacion INT4 de grupo local y rotacion FWHT de 32 dimensiones, y aceleracion Metal 4 Neural Accelerators (`mpp::tensor_ops::matmul2d`) activada automaticamente en `MTLGPUFamilyApple10` (M5 y posteriores) con retroceso a Metal 3.2 en M1-M4. El motor soporta batching continuo de 8 clientes, cache de prefijos en disco con LRU de 8 ranuras y un agente RLM nativo.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Comprension de imagenes: entrada image-text-to-text con vision ViT-G/14 de 50 capas y VisionCache con hash SHA-256 (0,000 ms en turnos repetidos).
- Razonamiento y edicion de codigo: verificado con 130/130 coincidencias exactas en tareas de edicion de codigo con especulacion GaaD.
- Llamadas a herramientas (tool calling): borrador gramatical con etiquetas `atem:function_calls` y JSON RFC 8259 estricto, con salto de `lm_head` en el drafter.
- Decodificacion especulativa sin perdida: 128/128 coincidencias bit-exactas con DFlash-2 frente a `r1`.
- Agente RLM nativo integrado en el motor Blood.
- Soporte multimodal con cache de vision persistente a disco/sin VRAM persistente en decodificacion.
- Multilingue: no disponible; solo se declara ingles.

## Casos de uso

- Asistente conversacional local en Mac: con 256K tokens de contexto y KV cache paginada INT4 (114,5 MiB en reposo), el modelo gestiona sesiones largas en una Mac de 16 GB sin intercambio de memoria.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados usando el codificador ViT-G/14.
- Edicion de codigo asistida: la especulacion GaaD y los 130/130 exactos en ediciones de codigo lo hacen adecuado para complementos de IDE que requieren coincidencia exacta con el modelo no especulado.
- Automatizacion con llamadas a herramientas: el drafter gramatical produce JSON valido en el 100% de los casos documentados, integrable en pipelines que invocan funciones externas.
- Servidor multiusuario en hardware Apple: el batching continuo de 8 clientes con `D-Cut` reduce pasos de GPU entre 1,38x y 1,75x, apropiado para equipos pequenos que despliegan inferencia en una sola maquina.
- Desarrollo de agentes: el agente RLM nativo y el soporte de razonamiento multi-paso permiten construir flujos autonomos que encadenan herramientas y observaciones.
- Prototipado sin dependencias Python: el binario de 1,6 MB con arranque en 0,34 s facilita entornos aislados o con restricciones de instalacion de paquetes.

## Benchmarks y rendimiento

Los datos proporcionados son mediciones del motor frente al stack oficial `muse-inference` en un Apple M5 Max con 128 GB de memoria unificada, no benchmarks academicos estandar:

| Metrica | Stock muse-inference | Glimmer15-Blood |
|---|---:|---:|
| Arranque en frio del servidor | 21,1 s | 0,34 s (0,94 s con cache fria) |
| Memoria en regimen estacionario | 19,94 GB RSS | 14,13 GiB (10,24 GiB edicion 16 GB) |
| KV en reposo con tope de 256K | asignacion estatica | 114,5 MiB |
| Decodificacion pura en streaming | 30,9 tok/s | 50,6 tok/s |
| Decodificacion extremo a extremo | 27,7-29,4 tok/s | 48,1 tok/s |
| Decodificacion voraz especulativa (128 tokens) | 25,43 tok/s (r1) | 46,39 tok/s (128/128 exacto) |
| Prefill de 1K en M5 (Metal 4) | 67,6 tok/s (18,67 s) | 169,4 tok/s (7,45 s) |
| Codificacion de vision ViT-G/14 | 2813 ms | 2215 ms |
| Llamada a herramienta (JSON ipython) | 6,11 s | 6,15 s |

Mejoras adicionales reportadas: 2,24x-2,74x en GEMM del drafter DFlash-2, 34x-60x en `dflash_topk16`, ~3,1x en atencion Flash-SplitK, 3,59x-3,71x en GEMM de prefill M=512 (10,92-12,86 TFLOP/s), y +10,1% en aceptacion de llamadas a herramientas (6,36 a 7,00 tok/ciclo). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo exclusivo: Apple Silicon (macOS arm64), serie M1-M6. El binario es nativo para macOS arm64; no hay soporte para GPUs NVIDIA ni Linux.
- VRAM/memoria unificada: 10,24 GiB en regimen estacionario con la edicion 16 GB (UD-IQ2_XXS y `--prefill-chunk 128`), quedando mas de 400 MiB por debajo del limite de 10,67 GiB del working-set de Metal; 14,13 GiB con el servidor completo en Macs de 24, 32, 64 o 128 GB (UD-Q2_K_XL).
- Macs compatibles: cabe en Macs de 16 GB con la edicion dedicada; recomendable 24 GB o mas para el servidor completo con batching de 8 clientes y vision.
- Aceleracion: Metal 4 Neural Accelerators se activa en M5 y posteriores (familia `MTLGPUFamilyApple10`); en M1-M4 se usa Metal 3.2 con retroceso automatico.
- Despliegue: motor propio `bin/blood_cpp`; el repo incluye GGUF compatible con el ecosistema llama.cpp (base `unsloth/Muse-Glimmer-1.5-30B-GGUF`), aunque las optimizaciones descritas pertenecen al motor Blood.
- Latencia y throughput: TTFT de 1,07 s en el test de streaming; 50,6 tok/s de decodificacion pura; arranque del servidor de 0,34 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Motor/hardware |
|---|---|---|---|---|---|
| Glimmer15-Blood (esta publicacion) | 27,85B | 256K | Si (ViT-G/14) | Apache 2.0 | Blood/Metal 4, Apple Silicon |
| Muse-Glimmer-1.5-30B (base, meta-models) | ~30B (nominal) | no disponible | Si | Apache 2.0 | muse-inference (Python/PyTorch/ExecuTorch) |
| Muse-Glimmer-1.5-30B-GGUF (unsloth) | 27,85B | no disponible | Si | Apache 2.0 | llama.cpp y derivados |

La comparativa con modelos de terceros de la misma categoria (25-35B multimodales) no se puede elaborar con los datos disponibles, ya que la informacion proporcionada no incluye resultados de benchmarks ni fichas de modelos alternativos.

## Limitaciones y advertencias

- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Sesgos y alucinacion: no hay informacion sobre evaluaciones de sesgo o tasas de alucinacion del modelo base.
- Hardware: el motor Blood solo funciona en Apple Silicon con macOS arm64; las cifras de rendimiento son exclusivas de esa plataforma (M5 Max en las mediciones).
- Licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de las licencias del modelo base y del repositorio `MIT-CBA-Glimmer15-Blood` referenciado.
- Cuantizacion agresiva: las ediciones UD-Q2_K_XL y UD-IQ2_XXS de ~2 bits pueden degradar la calidad respecto al modelo en punto flotante; las verificaciones de paridad exacta documentadas se limitan a 128-130 tokens en tareas concretas.
- Repositorio de terceros: la publicacion es de un autor individual (ric-fulop) sobre un modelo de meta-models; la madurez y continuidad del mantenimiento del motor Blood no estan garantizadas.
- Datos de entrenamiento y benchmarks academicos del modelo base no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ric-fulop/Glimmer15-Blood
- Paquete GGUF y model card alternativos: https://huggingface.co/ric-fulop/MIT-CBA-Glimmer15-Blood
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF base (unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Papers citados en las etiquetas: arXiv:2607.19438, arXiv:2604.12989, arXiv:2612.38337, arXiv:2610.05774, arXiv:2607.14647, arXiv:2611.28349, arXiv:2604.19157 (arXiv:2607.22634, arXiv:2612.25280 y arXiv:2607.22634-2612.25280 adicionales mencionados en la model card)
