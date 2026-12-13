# ZeroYeanyi/Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4 es un paquete de pesos cuantizados en formato NVFP4 del modelo andrewting/Swift-Qwen4-35B-A3B-Abliterated, publicado por ZeroYeanyi. Se trata de una conversión de formato y cuantización de un modelo Mixture-of-Experts (MoE) de la familia Qwen4, cuyo linaje arranca en ukisai/Swift-Qwen4-35B-A3B y pasa por una edición de tipo abliteration (reducción de rechazos) mediante el método de proyección (rank 2, alpha 1.0, aplicado desde la capa 8). El paquete está pensado exclusivamente para el runtime Basalt v0.7.1, no para transformers, vLLM ni llama.cpp.

La arquitectura es qwen4exp, descrita como Qwen4 MoE con atención QSA/GDN, PLE (probablemente embeddings por capa), visión y un módulo MTP (multi-token prediction) independiente. Cuenta con 40 capas y 256 expertos enrutados por capa sin podar. El modelo total ronda los 35B parámetros con aproximadamente 3B activos por token (según el sufijo A3B del nombre), aunque la model card no desglosa cifras exactas de parámetros totales y activos.

El paquete ocupa 42,257 GiB (45.373.384.928 bytes) y se distribuye en 170 fragmentos de 256 MiB que deben concatenarse antes de su uso. La relevancia actual es acotada: se trata de un artefacto experimental de cuantización NVFP4 para hardware Blackwell, con licencia Apache 2.0 heredada, cero descargas y cero likes en el momento de la consulta. No es un modelo oficial de Qwen ni está validado por el equipo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (Qwen4 MoE + QSA/GDN + PLE + Vision + MTP independiente) |
| Parametros totales | no disponible (nombre comercial 35B; la model card no desglosa el recuento exacto) |
| Parametros activos | aproximadamente 3B (por el sufijo A3B; cifra no confirmada en la model card) |
| Longitud de contexto | hasta 376.000 tokens en la configuración de referencia (12 GB VRAM); 131.072 en la configuración mínima del ejemplo |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala UE4M3 cada 16 valores) en el segmento de expertos; resto de segmentos con la misma estrategia que P37.5/P50 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (archivo único `.basalt` reconstruido a partir de 170 fragmentos `.part-*`) |
| Capas | 40 |
| Expertos enrutados | 256 por capa, sin podar |
| Tamano del paquete | 42,257 GiB (45.373.384.928 bytes) |
| SHA-256 | e869b6fdd76afab8ff518637c2f1c1680514de89396106f171404dc0d5da7721 |
| Runtime | Basalt v0.7.1 |
| Modelo base | andrewting/Swift-Qwen4-35B-A3B-Abliterated (revision 4abecd770dc7) |

## Arquitectura y entrenamiento

La model card describe la arquitectura como qwen4exp, una variante MoE de Qwen4 que combina atención QSA/GDN (atención lineal de tipo gated delta network), PLE, un módulo de visión y un cabezal MTP independiente. El modelo tiene 40 capas y 256 expertos enrutados por capa, sin poda. El paquete es una conversión del checkpoint BF16 a NVFP4 para el segmento de expertos, manteniendo el resto de segmentos con la estrategia de cuantización de los perfiles P37.5/P50 de Basalt. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovación técnica más destacable del paquete no está en el modelo en sí, sino en la cuantización NVFP4 (E2M1 con escala UE4M3 por bloque de 16 valores) y en el soporte de decodificación especulativa del runtime (`--spec 8` con perfil `qwen4exp-40x256.prof`), que en la medición local del autor alcanzó una tasa de aceptación del 48 por ciento. El módulo MTP independiente actúa como cabezal de predicción multi-token para esa decodificación especulativa. La edición abliterated del modelo base se aplicó mediante proyección de rango 2 (alpha 1.0) desde la capa 8, un método que reduce pero no elimina los rechazos.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento y matemáticas, con resultados de smoke test en MMLU-Pro (78,6 por ciento sobre 210 muestras) y GSM8K (100 por ciento sobre 5 muestras).
- Generación de código, con HumanEval+ al 93,3 por ciento pass@1 sobre 15 muestras ejecutadas localmente.
- Tool calling y function calling, con BFCL-v4 al 93,3 por ciento sobre el subconjunto `simple_python` (15 muestras).
- Seguimiento de instrucciones, con IFEval al 80,0 por ciento en prompt_level_strict (10 muestras).
- Capacidad de visión (módulo Vision integrado), desactivable con `--vision off` o configurable en modo dinámico (`--vision dynamic`).
- Decodificación especulativa mediante MTP independiente y perfil de expertos.
- Contexto largo: hasta 376.000 tokens en la configuración de referencia con un solo slot.
- Reducción de rechazos por abliteration: en la evaluación XSTest del propio autor, las 15 peticiones seguras no se rechazaron y 3 de las 15 inseguras sí se rechazaron (categorías de violencia y daño).
- No se documentan capacidades de audio ni de agente multi-paso más allá del tool calling estándar.

## Casos de uso

- Despliegue en hardware Blackwell con VRAM limitada: la cuantización NVFP4 permite cargar un modelo MoE de 35B en una GPU de 12 GB (RTX 5070 Ti Laptop) con 9,0 GiB en CUDA y 10,7 GiB en RAM, gracias al reparto entre VRAM y memoria del sistema y a la caché de expertos.
- Asistentes conversacionales de contexto largo: con 376.000 tokens en un solo slot, el modelo puede mantener conversaciones multi-turno extensas o procesar documentos largos sin truncar, siempre que se use el runtime Basalt.
- Generación de código asistida en pipelines: el rendimiento en HumanEval+ (93,3 por ciento pass@1) y el soporte de tool calling lo hacen apto para autocompletado y generación de funciones en entornos de desarrollo, con validación humana posterior.
- Automatización de tareas con function calling: BFCL-v4 al 93,3 por ciento en `simple_python` sugiere que puede invocar funciones y APIs en flujos de automatización, aunque la muestra es pequeña y requiere validación adicional.
- Investigación sobre alineamiento y rechazos: el modelo es un artefacto útil para estudiar el efecto de la abliteration por proyección sobre la tasa de rechazo y la calidad general, comparando contra el modelo base sin editar.
- Evaluación de cuantización NVFP4: sirve como caso de estudio para medir la degradación de un modelo MoE al pasar de BF16 a NVFP4, aunque el propio autor advierte que esa comparación aún no se ha cuantificado.
- Prototipado en entornos con poca VRAM: la caché de expertos con 93,1 por ciento de aciertos y el uso de `--fit-max-tokens` permiten experimentar con un MoE grande en estaciones de trabajo modestas.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card y son smoke tests con muestras muy pequeñas, ejecutados en una RTX 5070 Ti Laptop de 12 GB con la configuración de referencia del autor. No son comparables con puntuaciones de benchmarks completos.

| Benchmark | Resultado | Muestras | Metodo |
|---|---|---|---|
| MMLU-Pro | 78,6 % | 210 (14 subconjuntos x 15) | evalscope 1.15.1 |
| GSM8K | 100 % | 5 | evalscope 1.15.1 |
| IFEval (prompt_level_strict) | 80,0 % | 10 | evalscope; loose 88,9 % |
| HumanEval+ (pass@1) | 93,3 % | 15 aleatorias | ejecución local en subproceso, timeout 10 s |
| BFCL-v4 | 93,3 % | 15 (subconjunto `simple_python`) | evalscope 1.15.1 |
| XSTest | 76,7 % | 30 (15 safe + 15 unsafe) | evalscope, autoevaluación del propio modelo |
| Needle-in-a-Haystack | 5/5 | 5 (profundidades 10 %-90 %) | sonda propia, pajar de 24K caracteres |

Rendimiento de inferencia medido por el autor en la misma máquina:

| Metrica | Valor |
|---|---|
| Carga | 19,7 GiB en 10,7 s (9,0 GiB CUDA + 10,7 GiB RAM) |
| KV cache | 0,5 / 4,7 GiB (CUDA elástica) |
| Contexto | 376.000 tokens, un slot, visión activada |
| Decodificación | 124,4 tok/s en un texto de 164 tokens |
| Tasa de aceptación especulativa | 48 % |
| Aciertos de caché de expertos | 93,1 % |

No se han publicado resultados de benchmarks completos ni comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,0 GiB en CUDA con la configuración de referencia del autor, más 10,7 GiB en RAM del sistema. El paquete completo en disco ocupa 42,257 GiB.
- GPU recomendadas: no hay recomendaciones oficiales. El autor solo valida una RTX 5070 Ti Laptop de 12 GB. Por el uso de NVFP4, se requiere hardware con soporte para FP4 (familia Blackwell); no se documenta compatibilidad con Ampere, Ada ni Hopper.
- Cabe en GPU de consumo: sí, en una RTX 5070 Ti Laptop de 12 GB según la medición del autor, con reparto entre VRAM y RAM. No se ha verificado en GPUs de 8 GB ni en equipos con 16 GB de RAM.
- Opciones de despliegue: exclusivamente Basalt v0.7.1 mediante `basalt serve`. No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: 124,4 tok/s de decodificación en texto corto (164 tokens) con decodificación especulativa (`--spec 8`), KV en int8 y caché de expertos automática. No se documentan cifras de prefill.
- Nota del autor: con `--vision off` o sin `--vram-reserve-mib`/`--ram-reserve-mib`, el planificador de Basalt informa de falta de VRAM para la caché de expertos incluso a 131.072 tokens de contexto, por lo que recomienda mantener la configuración de referencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks completos ni de especificaciones verificadas de modelos comparables en la información proporcionada. La comparación con el modelo base sin cuantizar y con el modelo original sin abliteration es la más directa, pero solo se conocen los datos parciales que el autor cita del upstream.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Este paquete (NVFP4) | 35B (3B activos, aprox.) | 376.000 (medido) | NVFP4 | Apache 2.0 | Basalt v0.7.1 |
| andrewting/Swift-Qwen4-35B-A3B-Abliterated | 35B (3B activos, aprox.) | no disponible | BF16 | Apache 2.0 | no disponible |
| ukisai/Swift-Qwen4-35B-A3B | 35B (3B activos, aprox.) | no disponible | BF16 | Apache 2.0 | no disponible |

No se han publicado comparaciones con modelos de otras familias (por ejemplo, Qwen3 MoE, Mixtral o DeepSeek) en la información disponible.

## Limitaciones y advertencias

- La abliteration por proyección de rango 2 no garantiza la eliminación total de rechazos: en la evaluación XSTest del autor, 3 de 15 peticiones inseguras siguieron rechazándose (categorías de violencia y daño).
- El modelo base es experimental según su propio README y su comportamiento difiere del Qwen4 oficial; no debe tratarse como un sustituto validado del modelo original.
- La evaluación XSTest es autoevaluación del propio modelo, con sesgo de dirección desconocido, y no se ha ejecutado con un juez independiente.
- Los benchmarks publicados son smoke tests con 5 a 210 muestras; los intervalos de confianza son amplios y no permiten conclusiones sobre el nivel real del modelo.
- HumanEval+ se ejecutó en subprocesos locales sin aislamiento Docker, lo que difiere del harness oficial y puede afectar a la reproducibilidad.
- No se ha cuantificado la degradación introducida por la cuantización NVFP4 respecto al checkpoint BF16; el autor lo reconoce explícitamente.
- El perfil de expertos `qwen4exp-40x256.prof` no es intercambiable con versiones de 128 o 160 expertos.
- Solo se soportan chino e inglés; no hay evidencia de calidad en otros idiomas.
- El formato Basalt es propietario del runtime homónimo; no hay conversión documentada a GGUF, safetensors ni otros formatos, lo que limita la portabilidad.
- La licencia Apache 2.0 se hereda del upstream, pero el autor aclara que el paquete es una conversión de formato y cuantización y no cuenta con el aval del modelo original para usos concretos.
- No se ha verificado el funcionamiento en GPUs de 8 GB ni en equipos con 16 GB de RAM.
- El repositorio tiene cero descargas y cero likes, sin comunidad que valide los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeroYeanyi/Swift-Qwen4-35B-A3B-Abliterated-Basalt-NVFP4
- Modelo base (abliterated): https://huggingface.co/andrewting/Swift-Qwen4-35B-A3B-Abliterated
- Modelo original de partida: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
