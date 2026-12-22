# tlwu/NemoChonk-Nano-95B-7A7B-Preview-DFlash2

## Resumen

NemoChonk-Nano-95B-7A7B-Preview-DFlash2 es un modelo borrador (drafter) de decodificacion especulativa DFlash 2 para el modelo objetivo NemoChonk-Nano-95B-A7B-Preview, desarrollado por el usuario tlwu sobre el modelo base de Mistral AI. No es un modelo generativo autonomo: propone hasta 15 tokens candidatos por paso que el modelo objetivo verifica, acelerando la inferencia sin alterar la distribucion de salida del modelo grande.

El borrador tiene 560M parametros (checkpoint BF16 de 1,12 GB) y se entrena desde cero sobre las propias salidas del modelo objetivo en tres fases: datos generales (unos 1B de tokens vistos), contexto largo (1K-28K tokens) y prompts de codigo y contextos agénticos largos. Su innovacion principal es un selector de candidatos de rango 256 que puntua una retícula de 15 x 32 x 32 candidatos sucesivos, junto con convoluciones dinamicas por capa y una cache KV acotada por ventana deslizante de 2.048 tokens (5.120 bytes por token en BF16, unos 11 MiB por peticion independientemente de la longitud del contexto).

Es relevante porque la decodificacion especulativa es una de las tecnicas mas efectivas para reducir la latencia de modelos MoE grandes en produccion, y este borrador logra un factor de aceptacion (AL) agrupado de 3,094 con T=1,0 y 3,481 en modo greedy frente a 2,430 y 2,585 del cabezal MTP propio del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 5 capas decoder estilo Qwen3 (RMSNorm en q/k, RoPE theta 10.000), atencion con 16 cabezas de consulta y 2 KV, dimension de cabeza 128, ventana deslizante de 2.048 en todas las capas; MLP con SiLU-gating e intermedio 6.144; convoluciones dinamicas por capa (kernel 2, grupo 16) y selector de candidatos de rango 256 con top-K 32 |
| Parametros totales | 560M (checkpoint BF16 de 1,12 GB) |
| Parametros activos | No aplica (no es MoE; el modelo base objetivo si es MoE A7B) |
| Longitud de contexto | Ventana deslizante de 2.048 tokens por capa; el bloque de borrador es de 16 filas (1 ancla + 15 posiciones enmascaradas, causal dentro del bloque). Contexto efectivo del modelo objetivo: no disponible |
| Tipos de cuantizacion | No disponible (solo se documenta BF16) |
| Idiomas soportados | No disponibles (heredados del modelo objetivo) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con nombre propio) |
| Formato de pesos | safetensors (BF16); compatible con ONNX Runtime GenAI segun la model card |

## Arquitectura y entrenamiento

El borrador comparte la dimension oculta del objetivo (3.072) y reutiliza su tokenizador, embeddings y cabezal LM, que no se almacenan en este repositorio. Recibe caracteristicas del modelo objetivo: las salidas normalizadas de los mixers de las capas 5, 21, 39 y 57 mas la lectura final (72), concatenadas en un vector de 15.360 dimensiones y proyectadas mediante `fc`. Con `tap_mode: readout`, cada entrada de `target_layer_ids` nombra la entrada normalizada del mixer de esa capa; pasar salidas de capa en lugar de entradas produce caracteristicas incorrectas. El bloque de 16 filas contiene el token ancla (ultimo token confirmado) y 15 posiciones enmascaradas con token de mascara 999, con atencion causal dentro del bloque.

El entrenamiento es completamente on-policy: NemoChonk genero todas las respuestas (25% greedy, 75% muestreadas con T=1 y min-p 0,005). Fase 1: 118.167 secuencias, 480,5M tokens (388,5M generados) de mezcla de chat, codigo, matematicas, razonamiento y agéntica, 2 epocas (unos 1B de tokens vistos), 8.440 pasos, LR pico 6e-4, 7,9 h en 7x H200. Fase 2: 13.892 rollouts (41,4M tokens generados) sobre prompts de 1K a 28K tokens (continuacion de libros, ordenacion de secciones, completado de codigo de repositorio, seleccion de mejor respuesta, instrucciones sobre documentos largos) mas replay de 16K secuencias de la fase 1, 1.600 pasos, LR 3e-4, 1,75 h. Fase 3: 109.184 secuencias, 1 epoca, 3.899 pasos, LR 3e-4, 3,75 h, con 62.460 rollouts de codigo (263,5M tokens generados; fuentes como Nemotron-SFT-Competitive-Programming-v2, Exercism, Text-to-SQL, CodeFeedback-Filtered-Instruction, Magicoder-OSS-Instruct-75K, CodeX-7M-Non-Thinking), 18.469 rollouts de contextos agénticos largos (30,3M tokens generados sobre 188,5M tokens de contexto; trayectorias de AgentTrove: SWE-smith, r2egym, andamiaje de repositorios, proyectos freelance, StackExchange, nl2bash, Qasper) y 21.261 rollouts de replay. La descontaminacion usa 13-gramas de palabras contra SPEED-Bench v1.1 y LiveCodeBench v6. La funcion objetivo es KL forward desde la distribucion T=1 del objetivo al borrador sobre el vocabulario completo, con pesos posicionales exp(-(j-1)/7), mas una KL restringida a candidatos para el selector; 512 anclas por secuencia; AdamW con warmup-stable-decay (warmup 2%, decaimiento al 5% del pico).

## Capacidades

- Generacion de borradores especulativos: propone 15 tokens candidatos por paso (bloque de 16, causal dentro del bloque) para verificacion por el modelo objetivo.
- No genera texto de forma autonoma: depende del modelo objetivo para tokenizador, embeddings, cabezal LM y caracteristicas de borrador.
- Selector de candidatos: puntua una reticula de 15 x 32 x 32 candidatos sucesivos con rango 256 y top-K 32 por posicion.
- Cache KV acotada: 5.120 bytes por token en BF16, unos 11,2 MiB por peticion en el ring buffer de ONNX Runtime GenAI, independiente de la longitud del contexto.
- Capacidades de dominio heredadas del objetivo que el borrador fue entrenado para anticipar: codigo, matematicas, razonamiento, chat multi-turno y contextos agénticos largos.
- Soporte de tool calling y agentes: no como capacidad propia, sino como dominio de entrenamiento (trayectorias agénticas de AgentTrove).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia en produccion para el modelo objetivo NemoChonk-Nano-95B-A7B-Preview: el borrador se ejecuta junto al modelo objetivo en ONNX Runtime GenAI y reduce el numero de pasos de verificacion, con un AL agrupado de 3,094 (T=1,0) y 3,481 (greedy) sobre 2.430 llamadas de seis datasets estandar.
- Servicio de chat de baja latencia: en MT-Bench el borrador alcanza AL de 2,536 (T=1,0) y 2,855 (greedy) frente a 2,168 y 2,339 del MTP-3 del objetivo, lo que reduce el tiempo por turno en conversaciones multi-turno.
- Generacion de codigo asistida en IDE o CI/CD: entrenado especificamente con 62.460 rollouts de codigo competitivo, Exercism, Text-to-SQL y Magicoder, con AL de 3,081 (T=1,0) y 3,475 (greedy) en HumanEval y 2,948 / 3,304 en MBPP.
- Razonamiento matematico de alto volumen: AL de 4,085 (T=1,0) y 4,434 (greedy) en GSM8K y 3,116 / 3,479 en MATH-500, util en pipelines de evaluacion o generacion de soluciones a gran escala.
- Agentes con contexto largo (hasta 27K-28K tokens): entrenado en la fase 2 y 3 con continuacion de libros, completado de repositorios y trayectorias de SWE-smith, r2egym y Qasper; la cache KV acotada a 11,2 MiB por peticion permite concurrencia alta sin crecimiento de memoria con el contexto.
- Despliegue con concurrencia en GPU de gama alta: medido con concurrencia 4 en una H200; el bajo consumo de memoria del borrador (1,12 GB de pesos, 11 MiB de cache por peticion) lo hace adecuado para servir muchas peticiones simultaneas junto al objetivo.
- Investigacion sobre decodificacion especulativa: el repositorio documenta configuracion completa (`dflash_config` con `block_size`, `mask_token_id`, `target_layer_ids`, `tap_mode`, tamanos de convolucion y selector), util como referencia reproducible de un drafter DFlash 2.

## Benchmarks y rendimiento

Los datos publicados miden el factor de aceptacion (AL = tokens de salida / pasos de verificacion, sumado sobre todas las llamadas de un dataset) en el motor ONNX Runtime GenAI sobre una H200, con 15 tokens de borrador por paso, concurrencia 4, esfuerzo de razonamiento alto y generacion hasta EOS con limite de 8.192 tokens (16.384 para AIME). T=1,0 usa top-k 20 y top-p 0,95. Se compara con el cabezal MTP propio del modelo objetivo con 3 tokens de borrador (MTP-3).

| Dataset | Llamadas | AL, T=1,0 | AL, greedy | MTP-3 AL, T=1,0 | MTP-3 AL, greedy |
|---|---:|---:|---:|---:|---:|
| GSM8K | 1.319 | 4,085 | 4,434 | 2,538 | 2,648 |
| MATH-500 | 500 | 3,116 | 3,479 | 2,554 | 2,703 |
| AIME 2026 | 30 | 2,480 | 3,020 | 2,362 | 2,539 |
| HumanEval | 164 | 3,081 | 3,475 | 2,398 | 2,615 |
| MBPP | 257 | 2,948 | 3,304 | 2,342 | 2,533 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,536 | 2,855 | 2,168 | 2,339 |
| Todos (agrupado) | 2.430 | 3,094 | 3,481 | 2,430 | 2,585 |

Notas de la model card: el turno 2 de MT-Bench reproduce la propia respuesta del turno 1 del modelo; 67 de los prompts comparten tres o mas 13-gramas de palabras con un prompt de entrenamiento, y eliminarlos cambia el AL agrupado como maximo 0,005 (3,092 / 3,486). El AL depende del arnes, los prompts y la configuracion de muestreo, por lo que no es comparable entre model cards con configuraciones distintas.

## Requisitos de hardware

- VRAM del borrador: 1,12 GB en BF16 para los pesos (560M parametros) mas unos 11,2 MiB de cache KV por peticion en cualquier longitud de contexto; en el ring buffer de ONNX Runtime GenAI.
- VRAM total: la del modelo objetivo NemoChonk-Nano-95B-A7B-Preview mas la del borrador; no se dispone de cifras del objetivo en la informacion proporcionada.
- GPU recomendadas: H200 (configuracion de medida, 7x H200 para entrenamiento); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: el borrador por si solo si (1,12 GB), pero es inutil sin el modelo objetivo, cuyo requisito de VRAM no esta disponible.
- Opciones de despliegue: ONNX Runtime GenAI Engine (documentado y medido); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput: no se publican cifras absolutas de latencia o throughput; solo el factor de aceptacion AL (3,094 / 3,481 agrupado) y el tiempo de entrenamiento (7,9 h + 1,75 h + 3,75 h en 7x H200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AL agrupado (T=1,0 / greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-7A7B-Preview-DFlash2 | 560M (borrador) | Ventana deslizante 2.048 | 3,094 / 3,481 | mistral-5-ecosystem-open-weight-license | Hugging Face (tlwu) |
| MTP-3 del modelo objetivo (cabezal MTP propio) | No disponible | No disponible | 2,430 / 2,585 | La del modelo objetivo | Incluido en el modelo objetivo |
| Otros borradores DFlash 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparador documentado en la informacion disponible es el cabezal MTP propio del modelo objetivo con 3 tokens de borrador, que obtiene un AL entre un 21% y un 26% inferior segun el dataset. No se dispone de datos de otros borradores especulativos (EAGLE, Medusa, borradores DFlash 2 de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- El borrador no genera texto por si solo: requiere el modelo objetivo NemoChonk-Nano-95B-A7B-Preview para tokenizador, embeddings, cabezal LM y caracteristicas de borrador; desplegarlo aislado no tiene sentido.
- Dependencia critica de `tap_mode: readout`: si el motor pasa salidas de capa en lugar de las entradas normalizadas de los mixers de las capas 5, 21, 39, 57 y 72, el borrador recibe caracteristicas incorrectas y el rendimiento se degrada.
- El AL depende del arnes, los prompts y la configuracion de muestreo; los numeros publicados no son comparables con los de otras model cards que usen configuraciones distintas.
- Riesgo de alucinacion: no aplica en el sentido habitual porque el borrador no produce texto final; la verificacion la realiza el modelo objetivo. No obstante, un borrador mal entrenado puede reducir la tasa de aceptacion y, con ello, el rendimiento.
- Sesgos conocidos: no disponibles; el borrador hereda en ultima instancia el comportamiento del modelo objetivo.
- Limitaciones de idioma: no disponibles (los idiomas del modelo objetivo no se detallan en la informacion proporcionada).
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license (licencia "other"); es necesario revisar los terminos del enlace de licencia del modelo base antes de cualquier uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia (2026-12-22): es un artefacto muy reciente y sin validacion de la comunidad.
- El recuento de parametros del repositorio (560M segun la model card) no esta verificado por la plataforma; no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros de la plataforma.
- La model card no documenta cuantizaciones (GGUF, AWQ, GPTQ) ni soporte en motores distintos de ONNX Runtime GenAI, lo que limita las opciones de despliegue.
- La calidad del borrador se midio con esfuerzo de razonamiento alto y limite de 8.192 tokens (16.384 en AIME); el comportamiento con otros limites o modos de razonamiento no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tlwu/NemoChonk-Nano-95B-7A7B-Preview-DFlash2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios de codigo o demos.
