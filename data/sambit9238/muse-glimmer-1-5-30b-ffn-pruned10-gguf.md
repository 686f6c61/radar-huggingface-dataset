# sambit9238/Muse-Glimmer-1.5-30B-FFN-Pruned10-GGUF

## Resumen

Muse-Glimmer-1.5-30B-FFN-Pruned10-GGUF es una versión modificada y no oficial del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario sambit9238 en Hugging Face. Se trata de un experimento de poda de las redes feed-forward (FFN): se elimina el 10 % de las neuronas FFN, seleccionadas a partir de estadísticas de activación, partiendo del fichero Q4_K oficial. El resultado es un GGUF de 14,52 GB frente a los 15,69 GB del original, con 25.779.400.192 parámetros en los metadatos del Hub.

El objetivo concreto es que el modelo y el drafter oficial DFlash-2 de decodificación especulativa quepan casi por completo en una GPU de 16 GB. Con el fichero oficial, el drafter obliga a descargar 7 capas FFN a la CPU y el beneficio de la decodificación especulativa se pierde; con la poda del 10 %, solo quedan 3 capas pequeñas en CPU y el modelo alcanza 154,4 tok/s en decodificación frente a 75,9 tok/s del oficial sin drafter (2,03×) a 8K de contexto.

Es relevante ahora porque demuestra un compromiso práctico entre calidad y encaje en VRAM: el autor mide una caída media de 1,2 puntos porcentuales en precisión (de 97,5 % a 96,3 % en 432 ítems) a cambio de duplicar la velocidad de generación en tarjetas de 16 GB. No es una compresión sin pérdidas: solo el 5 % de las salidas son idénticas token a token al modelo oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Muse-Glimmer 1.5 30B), con capas FFN de anchura variable tras la poda |
| Parametros totales | 25.779.400.192 (metadatos del Hub); 934.400 neuronas FFN tras podar frente a 1.038.336 del original |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 8.192 tokens en la configuración medida (se prueban también 4K y 16K); contexto máximo oficial no disponible |
| Tipos de cuantizacion | Q4_K (única incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Muse-Glimmer 1.5 30B y no ha sido reentrenado: la modificación consiste en podar el 10 % de las neuronas de las capas feed-forward, elegidas mediante estadísticas de activación. Como consecuencia, las capas podadas tienen anchuras FFN distintas entre sí, lo que exige un parche de tres líneas en llama.cpp (`llama-cpp-muse-glimmer-per-layer-ffn.patch`) para que el cargador acepte el fichero; sin él, llama.cpp estándar rechaza cargarlo.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. La innovación técnica del release no está en el entrenamiento, sino en la combinación de poda estructurada de FFN con decodificación especulativa DFlash-2: al reducir el tamaño del fichero en 1,17 GB (−7,5 %), el drafter INT4 oficial puede convivir con el modelo principal en 16 GB de VRAM. La tasa de aceptación del drafter baja de 45,0 % a 42,7 % (−2,3 puntos), pero el ahorro de offload a CPU compensa con creces esa pérdida.

## Capacidades

- Generación de texto conversacional en modo greedy, con soporte de plantillas de chat (etiqueta `conversational` en el Hub).
- Razonamiento matemático: 97,2 % en GSM8K (primeros 250 ítems de test) con Q4_K + DFlash-2.
- Generación de código: 90,2 % en HumanEval (82 tareas pares), con caída de 3,7 puntos respecto al oficial.
- Extracción estructurada: 99,0 % en extracción de obligaciones contractuales a JSON sobre 100 casos sintéticos.
- Decodificación especulativa con el drafter DFlash-2 oficial (`--spec-type draft-dflash`), con hasta 15 tokens de borrador (`--spec-draft-n-max 15`).
- Offload selectivo por capa a CPU mediante `-ot "blk\.(49|50|51)\.ffn_.*=CPU"`.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de 16 GB: el caso de uso principal declarado por el autor. En tarjetas como RTX 4060 Ti 16 GB, RTX 5060 Ti 16 GB, RTX 4080 o RX 7800 XT, el modelo más DFlash-2 alcanza 154,4 tok/s a 8K de contexto, frente a 75,9 tok/s del oficial sin drafter. Es adecuado porque el fichero de 14,52 GB deja margen para el drafter y el búfer de cómputo.
- Generación de código en local con respuestas largas: HumanEval de 90,2 % y 169 tok/s a 4K de contexto lo hacen viable para autocompletado y generación de funciones en estaciones de trabajo sin GPU de datacenter. Conviene vigilar el 6,1 % de salidas de código que entran en bucle hasta el límite de tokens.
- Extracción de JSON de documentos contractuales: 99,0 % de acierto en el conjunto sintético de 100 casos. Es adecuado para pipelines de extracción estructurada, aunque para prompts largos con respuestas cortas el oficial sin drafter es más rápido por el mayor tiempo hasta el primer token.
- Razonamiento matemático de apoyo en notebooks locales: 97,2 % en GSM8K permite resolver problemas aritméticos de varios pasos en una máquina de consumo, con la ventaja de no requerir conexión a APIs externas.
- Servidor llama.cpp con `llama-server` para uso personal o de equipo pequeño: el comando documentado levanta un endpoint compatible con la API de chat usando `-ngl 999 -fa on -c 8192 -ub 64`, suficiente para prototipos de asistentes conversacionales.
- Investigación sobre poda y decodificación especulativa: el repo incluye mediciones reproducibles de velocidad, tiempo hasta el primer token y precisión con intervalos de confianza del 95 %, lo que lo convierte en una referencia útil para estudiar el compromiso entre tamaño, offload y aceptación del drafter.
- Evaluación de despliegues con contexto de 16K: con 5 capas FFN en CPU y 125,0 tok/s de decodificación a 16K, es apto para resúmenes y preguntas sobre documentos medianos en hardware de 16 GB, siempre que la respuesta supere los ~330 tokens para amortizar el tiempo de preprocesado.

## Benchmarks y rendimiento

Precisión medida por el autor (Q4_K + DFlash-2, decodificación greedy):

| Tarea | Oficial Q4_K | Este modelo | Cambio (IC 95 %) |
|---|---:|---:|---:|
| GSM8K (test, primeros 250) | 97,6 % | 97,2 % | −0,4 (−1,2, +0,0) |
| HumanEval (82 tareas pares) | 93,9 % | 90,2 % | −3,7 (−9,8, +2,4) |
| Extracción JSON de obligaciones contractuales (100, sintético) | 100 % | 99,0 % | −1,0 (−3,0, +0,0) |
| Total (432 ítems) | 97,5 % | 96,3 % | −1,2 (−2,5, +0,0) |
| Salidas en bucle hasta el límite de tokens | 0,2 % | 1,2 % (6,1 % en código) | no disponible |

Velocidad en GPU de 16 GB (VRAM limitada a 15,5 GiB, greedy, 12 prompts, hasta 384 tokens nuevos):

| Configuración en GPU de 16 GB | Contexto | Capas FFN en CPU | Velocidad de decodificación | vs oficial sin drafter |
|---|---:|---:|---:|---:|
| Oficial Q4_K, sin drafter | 8K | 0 | 75,9 tok/s | 1,00× |
| Oficial Q4_K + DFlash-2 | 8K | 7 | 55,8 tok/s | 0,74× |
| Este modelo + DFlash-2 | 8K | 3 | 154,4 tok/s | 2,03× |
| Este modelo + DFlash-2 | 4K | 2 | 169,0 tok/s | 2,23× |
| Este modelo + DFlash-2 | 16K | 5 | 125,0 tok/s | 1,65× |
| Este modelo, sin drafter | 8K | 0 | 81,9 tok/s | 1,08× |

Tiempo hasta el primer token en GPU de 16 GB:

| Longitud de prompt | Oficial, sin drafter | Este modelo + DFlash-2 (`-ub 64`) |
|---:|---:|---:|
| 512 tokens | 0,14 s | 0,33 s |
| 2.048 tokens | 0,51 s | 1,27 s |
| 6.144 tokens | 1,36 s | 3,58 s |

El mayor tiempo hasta el primer token se debe al búfer de cómputo reducido (`-ub 64`) necesario para encajar el drafter; se amortiza cuando la respuesta supera ~110 tokens con prompt de 2K o ~330 tokens con prompt de 6K. Con `-ub 128` y una capa más en CPU, el tiempo hasta el primer token mejora ~20 %, aunque la velocidad de decodificación de esa configuración no se midió. Con el modelo completo en una GPU grande, la velocidad con drafter es 352 tok/s frente a 354 tok/s del oficial (sin cambio).

## Requisitos de hardware

- VRAM estimada: 14,52 GB de fichero GGUF Q4_K; el autor fija el límite en 15,5 GiB de VRAM (16 GiB menos ~0,5 GiB para pantalla y driver) para ejecutar modelo y drafter con 3 capas FFN en CPU a 8K de contexto.
- GPU recomendadas (16 GB, probadas o listadas por el autor): NVIDIA RTX 5060 Ti 16 GB, RTX 5070 Ti, RTX 5080, RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080 / 4080 Super; portátiles RTX 5080 Laptop, RTX 4090 Laptop, RTX 3080 Ti Laptop; AMD RX 9070 / 9070 XT, RX 9060 XT 16 GB, RX 7800 XT, RX 7900 GRE, RX 7600 XT; Intel Arc A770 16 GB, Arc Pro B50; estaciones y datacenter RTX 2000 Ada, RTX PRO 2000 Blackwell, RTX A4000, Tesla T4.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB. El autor recomienda no usar esta versión si la GPU tiene 20 GB o más (RTX 4000 Ada, RX 7900 XT, RTX 3090 / 4090, RX 7900 XTX), donde el oficial con drafter ya encaja sin poda y rinde igual con algo más de calidad.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de Muse Glimmer 1.5 y DFlash-2, más el parche `llama-cpp-muse-glimmer-per-layer-ffn.patch`; requiere descargar el drafter `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` del repo oficial. Compatibilidad con vLLM, Ollama o TGI: no disponible.
- Backends: solo NVIDIA (CUDA) fue probado; DFlash-2 y el parche deberían funcionar en otros backends de llama.cpp, pero la velocidad es desconocida.
- Latencia y throughput: 154,4 tok/s a 8K con drafter en 16 GB; 169,0 tok/s a 4K; 125,0 tok/s a 16K; 352 tok/s con el modelo completo en GPU grande. Tiempo hasta el primer token de 0,33 s (512 tokens) a 3,58 s (6.144 tokens) con `-ub 64`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF oficial (Q4_K) | 25.779.400.192 | 8K en la medición del autor | 97,5 % en 432 ítems; 75,9 tok/s sin drafter y 55,8 tok/s con drafter en 16 GB | Apache 2.0 | Hugging Face, repo oficial de meta-models |
| Este modelo (FFN-Pruned10, Q4_K) | 25.779.400.192 | 8K en la medición | 96,3 % en 432 ítems; 154,4 tok/s con drafter en 16 GB | Apache 2.0 | Hugging Face, repo de sambit9238 |
| Otras alternativas de 30B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el modelo base oficial: mismo número de parámetros declarados, mismo contexto medido, 1,2 puntos menos de precisión media y el doble de velocidad de decodificación en GPU de 16 GB. Frente a otros modelos de ~30B no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Release no oficial y experimental: no está hecho, revisado ni respaldado por Meta; el uso queda sujeto a la licencia Apache 2.0 y a la política de uso del modelo original.
- Solo el 5 % de las salidas son idénticas token a token al modelo oficial: se comporta como un modelo ligeramente distinto, no como una compresión sin pérdidas.
- Caída de precisión concentrada en código: −3,7 puntos en HumanEval (IC 95 %: −9,8, +2,4), estadísticamente no significativa pero con intervalo amplio.
- Aumento de salidas en bucle hasta el límite de tokens: de 0,2 % a 1,2 % global y hasta 6,1 % en código, lo que exige límites de tokens y detección de repeticiones en producción.
- Tiempo hasta el primer token hasta 2,5× peor con `-ub 64`: desaconsejado para respuestas cortas a prompts largos (clasificación, sí/no, extracción breve); en esos casos el oficial sin drafter es más rápido.
- Requiere un parche de llama.cpp y un drafter externo: sin el parche, llama.cpp estándar rechaza el fichero por las anchuras FFN variables; sin DFlash-2 se pierde la mayor parte de la ventaja de velocidad.
- Solo probado en NVIDIA CUDA: el rendimiento en AMD, Intel u otros backends es desconocido.
- Idiomas soportados no disponibles en la información proporcionada; no se puede confirmar cobertura multilingüe.
- No usar en GPU de 20 GB o más: el oficial con drafter ya encaja y ofrece más calidad a la misma velocidad.
- Riesgo de alucinación y sesgos: no hay datos específicos en la información proporcionada; al ser un modelo podado, la degradación puede no ser uniforme entre dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sambit9238/Muse-Glimmer-1.5-30B-FFN-Pruned10-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial y drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Guía de inicio oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Parche de llama.cpp: `llama-cpp-muse-glimmer-per-layer-ffn.patch` (incluido en el repositorio)
