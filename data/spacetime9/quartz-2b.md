# spacetime9/QUARTZ-2B

## Resumen

QUARTZ-2B es un modelo de lenguaje multimodal conversacional de aproximadamente 2,72 mil millones de parametros totales, desarrollado por el usuario spacetime9 y publicado bajo licencia Apache-2.0. Se construye sobre el backbone Qwen3.5-2B sustituyendo todas las capas de atencion cuadratica por un mecanismo de mezcla lineal en tiempo, lo que da lugar a la arquitectura que el autor denomina QUARTZ (post-transformer, sin atencion cuadratica).

El objetivo del modelo es demostrar que es posible prescindir por completo de la atencion cuadratica clasica (0 de 24 capas) manteniendo calidad competitiva frente al modelo base, mientras se reduce el coste computacional del contexto largo a escala O(T) y la memoria de decodificacion a O(1). Segun la model card, supera al Qwen3.5-2B original en cuatro de las cinco tareas oficiales de EleutherAI lm-eval, con una media macro del 55,21 % frente al 54,37 % del modelo base.

Su relevancia actual radica en el interes por arquitecturas hibridas y de atencion lineal (DeltaNet, SSM y variantes) para contextos largos, y en que el modelo incluye un script de evaluacion reproducible en el propio repositorio. La model card reconoce que la recuperacion verbatim de informacion a largo alcance (Needle-in-a-Haystack) esta limitada a la ventana local de precision de 128 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Post-transformer QUARTZ sobre backbone Qwen3.5-2B; 24 capas, 0 de atencion cuadratica (18 capas GatedDeltaNet lineales + 6 capas QUARTZ) |
| Parametros totales | 2.721.840.004 (según metadatos del Hub) |
| Parametros activos | no disponible (no indication of a mixture-of-experts architecture) |
| Longitud de contexto | no disponible como valor nominal; evaluado hasta 16.384 tokens con degradacion de PPL y busqueda verbatim limitada a la ventana local de 128 tokens |
| Tipos de cuantizacion | no especificados en la informacion disponible; los pesos se publican en float16 (`model.safetensors`, ~4,0 GB) y el repositorio ocupa 5,5 GB |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo reemplaza todas las capas de autoatencion cuadratica del backbone Qwen3.5-2B (24 capas en total) por mecanismos de mezcla lineal en tiempo O(T). De las 24 capas, 18 son capas lineales DeltaNet (`Qwen3_5GatedDeltaNet`) con estado recurrente O(1), y 6 son capas QUARTZ situadas en las posiciones L3, L7, L11, L15, L19 y L23. El mezclador global de memoria, denominado `ChunkParallelPaletteV3`, utiliza K = 8 jars de memoria con signo, normalizacion de masa de escritura, decaimiento controlado por contenido y lectura con tanh con signo, con complejidad O(T·K).

Entre las innovaciones tecnicas destacadas figuran: 1) agrupacion de pixeles mediante cuaterniones de Hamilton, que agrupa 4 tokens como una cuaternion unitaria (r, i, j, k) con rotores que preservan la norma, reduciendo a 4x el escaneo global; 2) una ventana causal deslizante de precision local (W_LOC = 128) con buffer circular fijo mas un token-0 de atencion como sumidero; y 3) enrutamiento entre capas mediante "Foldened ZigZag Braids", autopistas residuales con compuerta ReZero que conectan L3→L11, L7→L15, L11→L19 y L15→L23.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO; estos datos son no disponibles. La torre de vision multimodal del backbone se conserva segun la model card. Tampoco se especifica si el modelo fue entrenado o adaptado a partir de los pesos de Qwen3.5-2B.

## Capacidades

- Generacion de texto y conversacion multirrol, con pipeline declarado `image-text-to-text`.
- Razonamiento de opcion multiple y tareas de sentido comun, evaluado en ARC-Easy, ARC-Challenge, WinoGrande, PIQA y TruthfulQA-MC1.
- Aritmetica y razonamiento matematico basico: evaluado en GSM8K (36,0 % de acierto en las 25 primeras muestras del split de test).
- Capacidad multimodal de vision: el modelo conserva la torre de vision del backbone y el pipeline acepta imagen mas texto.
- Eficiencia en contexto largo: escalado lineal O(T) en prefill y memoria recurrente constante O(1) en decodificacion, evaluado hasta 16.384 tokens.
- Soporte de tool calling / function calling no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multipaso no disponibles en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles.
- No se declara modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Procesamiento de documentos largos con eficiencia computacional: el modelo mantiene perplejidad de 13,43 a 16.384 tokens con escalado lineal O(T), lo que lo hace adecuado para resumir o clasificar textos largos en entornos con una Tesla T4 o similares, donde 24 capas completas se procesan en 7,40 s.
- Servicios de chat multimodal de bajo coste: al combinar el pipeline image-text-to-text con memoria de decodificacion O(1), puede servir turnos conversacionales con imagenes en hardware consumer, sin necesidad de kernels CUDA personalizados (implementacion en PyTorch eager).
- Evaluacion y simulacion en entornos educativos o de opcion multiple: sus resultados en ARC-Easy (68,39 %) y ARC-Challenge (42,58 %) le permiten actuar como respuesta a preguntas de cultura general y ciencias basicas en herramientas de estudio o tutoria.
- Investigacion experimental en arquitecturas lineales: el repositorio incluye `eval_quartz_2b.py` para reproducir los resultados de lm-eval, por lo que sirve como referencia o punto de partida para comparar mecanismos de atencion lineal frente a atencion cuadratica.
- Clasificacion y verificacion de afirmaciones: su rendimiento en TruthfulQA-MC1 (28,89 %) permite usarlo como filtro inicial o clasificador de afirmaciones en tareas de moderacion de bajo nivel, siempre con revisión humana.
- Prototipado en pipelines de CI/CD con hardware limitado: su implementacion en PyTorch eager sin kernels personalizados permite integrarlo en entornos de pruebas automatizadas con GPU modestas, por ejemplo para validar generaciones en un 2,72B sin depender de vLLM.

## Benchmarks y rendimiento

Resultados de EleutherAI lm-eval-harness (zero-shot, fp16, Tesla T4, splits oficiales completos, 7.470 preguntas):

| Benchmark | Preguntas | Metrica | Stock Qwen/Qwen3.5-2B | QUARTZ-2B | Delta |
|---|---:|---|---:|---:|---:|
| ARC-Easy | 2.376 | acc_norm | 66,41 % ± 0,97 % | 68,39 % ± 0,95 % | +1,98 % |
| ARC-Challenge | 1.172 | acc_norm | 41,55 % ± 1,44 % | 42,58 % ± 1,44 % | +1,03 % |
| TruthfulQA-MC1 | 817 | acc | 27,78 % ± 1,57 % | 28,89 % ± 1,59 % | +1,11 % |
| WinoGrande | 1.267 | acc | 63,22 % ± 1,36 % | 63,54 % ± 1,35 % | +0,32 % |
| PIQA | 1.838 | acc_norm | 72,91 % ± 1,04 % | 72,63 % ± 1,04 % | -0,28 % |
| Media macro 5 benchmarks | 7.470 | — | 54,37 % | 55,21 % | +0,83 % |

Escalado en contexto largo y velocidad de prefill en 24 capas (Tesla T4, fp16, PyTorch eager, documentos FineWeb-Edu retenidos):

| Longitud de contexto (T) | PPL Qwen3.5-2B | PPL QUARTZ-2B | Latencia Qwen3.5-2B | Latencia QUARTZ-2B | Aceleracion |
|---:|---:|---:|---:|---:|---:|
| 2.048 | 20,39 | 21,45 | 740,7 ms | 688,5 ms | 1,08x |
| 4.096 | 13,53 | 14,29 | 1.444,3 ms | 1.441,5 ms | 1,00x |
| 8.192 | 11,90 | 12,91 | 3.412,9 ms | 3.295,7 ms | 1,04x |
| 16.384 | 12,31 | 13,43 | 9.195,8 ms | 7.400,4 ms | 1,24x |

Comprobaciones adicionales:

| Evaluacion | Metrica | Qwen3.5-2B | QUARTZ-2B (W_LOC = 128) | Delta |
|---|---|---|---|---|
| GSM8K (test[:25], generativo) | numero final exacto | 36,0 % (9/25) | 36,0 % (9/25) | +0,0 % |
| HellaSwag (val[:200], byte-norm) | exactitud | 54,0 % (108/200) | 54,0 % (108/200) | +0,0 % |
| Prosa retenida | perplejidad | 4,71 | 4,91 | +0,20 |
| WikiText-2 test (4.096 tok) | perplejidad | 19,43 | 21,42 | +1,99 |

## Requisitos de hardware

- Pesos en float16: `model.safetensors` ocupa aproximadamente 4,0 GB; el repositorio completo ocupa 5,5 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; los benchmarks se ejecutaron en una Tesla T4 (16 GB) en fp16.
- GPU recomendadas: la model card reporta mediciones en Tesla T4; no se ofrecen datos para A100, H100, RTX 4090 ni otras GPU.
- Cabida en GPU consumer: 4 GB de pesos en fp16 implica que encaje en tarjetas con al menos 6-8 GB, pero no hay mediciones oficiales en hardware consumer.
- Opciones de despliegue: la model card menciona un loader independiente y el script `eval_quartz_2b.py` en PyTorch eager; no se documenta soporte para vLLM, llama.cpp, Ollama ni 0.4GB implementaciones similares.
- Latencia y throughput: a 16.384 tokens, 7.400,4 ms de prefill frente a 9.195,8 ms del modelo base en la misma T4 (1,24x); a 2.048 tokens, 688,5 ms (1,08x). No se reporta throughput de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Atencion | Contexto | Calidad (lm-eval 5 benchmarks, media macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QUARTZ-2B | 2,72 mil millones | 0/24 capas cuadraticas (DeltaNet + QUARTZ) | evaluado hasta 16.384 tokens | 55,21 % | Apache-2.0 | Hugging Face (`spacetime9/QUARTZ-2B`) |
| Qwen/Qwen3.5-2B | no especificado en la informacion | 6/24 capas cuadraticas | no disponible | 54,37 % | no disponible en la informacion | Qwen |
| Otros modelos de 2-3B con atencion lineal o hibrida | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Busqueda verbatim a largo alcance: la recuperacion exacta de cadenas (Needle-in-a-Haystack) se limita actualmente a la ventana local de precision (W_LOC = 128); el autor indica que la recuperacion a 4K-64K+ es objetivo de QUARTZ v2.
- Calidad de lenguaje: perplejidad ligeramente peor que el modelo base (13,43 frente a 12,31 a 16K; 21,42 frente a 19,43 en WikiText-2; 4,91 frente a 4,71 en prosa retenida).
- Razonamiento aritmetico limitado: 36,0 % en GSM8K sobre 25 muestras, con medicion de baja potencia estadistica.
- Idioma: solo ingles declarado.
- Alucinacion: no se documentan tasas de alucinacion especificas; el resultado de 28,89 % en TruthfulQA-MC1 indica que la fidelidad a hechos reales es moderada y no debe asumirse sin verificacion.
- Sesgos: no disponibles en la informacion proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero va acompanada de la advertencia de que el modelo hereda las limitaciones del backbone Qwen3.5-2B (incluida su posible licencia condicional) y de que no se documentan restricciones adicionales.
- Modelo reciente y de autor unico: 66 descargas y 0 likes; no hay evaluacion independiente de terceros.
- No se documenta soporte para tool calling, agentes ni cuantizzaciones posteriores; en produccion habria que verificar empiricamente esos flujos.

## Enlaces

- Hugging Face: https://huggingface.co/spacetime9/QUARTZ-2B
- Script de evaluacion: `eval_quartz_2b.py` (incluido en el repositorio de Hugging Face)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
