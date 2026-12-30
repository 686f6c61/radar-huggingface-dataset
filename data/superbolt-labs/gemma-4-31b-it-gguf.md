# superbolt-labs/gemma-4-31B-it-GGUF

## Resumen

SuperBolt Dynamic GGUF es un paquete de cuantizaciones GGUF del modelo google/gemma-4-31B-it, publicado por superbolt-labs el 27 de diciembre de 2026. El modelo base es un transformer denso de 30.697.345.596 parametros (unos 31B) con Per-Layer Embeddings (PLE) y 60 capas, disenado para conversacion y generacion de texto con capacidades nativas de vision-lenguaje (multimodal). El repo reempaqueta el modelo en formato llama.cpp para ejecucion local y en servidores autoalojados.

El valor diferencial de esta publicacion no es el modelo, sino el proceso de cuantizacion: superbolt-labs aplica una cuantizacion guiada por sensibilidad ("SuperBolt Dynamic") calibrada con una importance matrix de 5 dominios disjunta, y verifica cada nivel con divergencia KL en FP64 exacta frente a la referencia BF16. Se incluyen 10 niveles de cuantizacion de lenguaje (de Q8_0 hasta IQ1_M) mas el proyector multimodal en BF16 (1,2 GiB), con metricas de KLD y Top-1% publicadas por nivel.

Es relevante ahora porque permite desplegar un modelo multimodal de 31B parametros con contexto nativo de hasta 256K tokens en hardware de gama alta de consumo o en una sola GPU de datacenter, eligiendo el nivel de cuantizacion segun la perdida de fidelidad tolerada. La licencia heredada es Apache 2.0 y el repo suma 2.111 descargas en sus primeros dos dias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con Per-Layer Embeddings (PLE); 60 capas (10 de atencion completa global y 50 con sliding window de 1024); multimodal vision-lenguaje nativo |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 256K tokens nativos por peticion |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS, IQ1_M (niveles SuperBolt Dynamic); proyector multimodal en BF16 |
| Idiomas soportados | no disponible en la informacion del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 33,9 GB |
| Tamano por nivel (lenguaje) | de 30,39 GiB (Q8_0) a 11,61 GiB (IQ1_M) |
| Proyector multimodal | gemma-4-31B-it-mmproj-BF16.gguf (1,2 GiB) |
| KV cache | 42,50 KiB/token en Q8_0 (80,00 KiB/token BF16, 22,50 KiB/token Q4_0) |

## Arquitectura y entrenamiento

El modelo base, google/gemma-4-31B-it, es un transformer denso de 60 capas con Per-Layer Embeddings (PLE), una tecnica que incorpora embeddings adicionales por capa para mejorar la representacion sin aumentar la matriz de atencion. La atencion es hibrida: 10 capas de atencion completa global y 50 capas con ventana deslizante capada en 1024 tokens, lo que mantiene el coste del KV cache lineal salvo en las capas globales y permite un contexto nativo de 256K tokens por peticion. Soporta Vision-Lenguaje nativo mediante un proyector multimodal (mmproj) separado.

La variante "it" corresponde al modelo ajustado para instrucciones y conversacion. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de preentrenamiento, composicion del dataset, tecnicas de alienacion (RLHF/DPO) ni metodo de entrenamiento de la parte vision.

Sobre el proceso de cuantizacion de superbolt-labs: se emplea una importance matrix calibrada con datos de 5 dominios disjuntos y una asignacion de bits guiada por sensibilidad ("SuperBolt Dynamic"). Cada nivel se verifica con divergencia KL en FP64 exacta contra la referencia BF16, con resultados separados por dominio (Matematica, Codigo, Tool-Use). Los niveles sub-3-bit (IQ2_XXS, IQ1_M) se incluyen por completitud pero el autor los marca explicitamente como fuera del umbral de fidelidad de 2 bits.

## Capacidades

- Generacion de texto conversacional multirrol (pipeline text-generation, tag conversational).
- Razonamiento, matematicas y generacion de codigo (metricas KLD por dominio publicadas: Matematica, Codigo, Tool-Use).
- Capacidad multimodal vision-lenguaje mediante el proyector gemma-4-31B-it-mmproj-BF16.gguf.
- Tool calling / function calling (el autor mide KLD especifico de tool-use en cada nivel).
- Contexto largo de hasta 256K tokens por peticion, util para agentes multi-paso y documentos extensos.
- Despliegue local con llama.cpp / llama-server, compatible con endpoints (tag endpoints_compatible) y con plantilla de chat via --jinja.

## Casos de uso

- Asistente de codigo autoalojado: cargar el nivel Q6_K_XL o Q5_K_XL en una estacion de trabajo con una o dos GPU y servir completions sobre el codigo del equipo sin enviar datos a terceros; el KLD de codigo (0,0552 y 0,0507 respectivamente) es bajo y la ventana de 256K permite incluir repositorios medianos en el contexto.
- Atencion al cliente multimodal: recibir capturas o imagenes de producto junto a texto y responder con el proyector BF16 incluido, manteniendo conversaciones largas gracias al contexto de 256K y al KV cache reducido en capas sliding-window.
- Agente con herramientas (tool calling): integrar llama-server con --jinja en un flujo de agente que llame a APIs; el autor reporta KLD de tool-use (0,0417 en Q8_0) como metrica de fidelidad para este dominio.
- Procesamiento de documentos extensos con vision: digitalizar y razonar sobre PDFs escaneados, facturas o informes combinando el proyector multimodal con el contexto maximo.
- Despliegue en hardware de consumo: usar Q4_K_XL (20,97 GiB) o IQ4_XS (19,51 GiB) en un equipo con 24-32 GB de VRAM o memoria unificada para un asistente local de 31B con vision.
- Generacion aumentada por recuperacion (RAG) en servidor propio: servir Q5_K_XL (23,13 GiB) en una A100 40GB o H100 con KV cache Q8_0, aprovechando que a 48G de VRAM quedan 22,9G para KV (536K tokens agregados en concurrencia).
- Evaluacion de sensibilidad a cuantizacion: investigadores pueden comparar los niveles publicados usando los recibos KLD de 5 dominios como referencia reproducible.

## Benchmarks y rendimiento

El autor no publica benchmarks de tarea (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad de cuantizacion frente a BF16: divergencia KL media en FP64 y porcentaje Top-1, con desglose por dominio.

| Nivel GGUF | Tamano | KLD medio | Top-1% | KLD Matematica | KLD Codigo | KLD Tool-Use |
|---|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 30,39 GiB | 0,0677 | 95,76% | 0,0054 | 0,0277 | 0,0417 |
| SB-Q6_K_XL | 27,64 GiB | 0,0903 | 94,53% | 0,0078 | 0,0552 | 0,0591 |
| SB-Q5_K_XL | 23,13 GiB | 0,1306 | 92,35% | 0,0246 | 0,0507 | 0,0599 |
| SB-Q4_K_XL | 20,97 GiB | 0,2229 | 89,60% | 0,0446 | 0,0956 | 0,1151 |
| SB-IQ4_XS | 19,51 GiB | 0,2782 | 88,24% | 0,0560 | 0,1229 | 0,1567 |
| SB-Q3_K_XL | 17,56 GiB | 0,4518 | 84,14% | 0,1079 | 0,2465 | 0,2388 |
| SB-IQ3_XXS | 16,01 GiB | 0,6598 | 79,12% | 0,1837 | 0,3536 | 0,3567 |
| SB-Q2_K_XL | 14,30 GiB | 1,0301 | 75,65% | 0,3260 | 0,5492 | 0,4904 |
| SB-IQ2_XXS | 12,32 GiB | 2,2035 | 58,88% | 0,9186 | 1,7822 | 1,5350 |
| SB-IQ1_M | 11,61 GiB | 4,1763 | 45,23% | 1,7791 | 4,9728 | 3,8169 |

No se han publicado resultados de benchmarks de capacidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos segun nivel: 11,61 GiB (IQ1_M) a 30,39 GiB (Q8_0); el proyector multimodal anade 1,2 GiB.
- KV cache en Q8_0: 42,50 KiB/token; con 48 GB de VRAM total y Q4_K_XL quedan 25,0 GB para KV (588K tokens agregados en concurrencia), y con Q8_0 quedan 15,6 GB (361K tokens).
- GPU de datacenter: A100 40GB (Q5_K_XL o Q4_K_XL con margen para KV), A100 80GB / H100 80GB (Q8_0 con KV holgado); el autor tabula disponibilidad de KV para perfiles de 48G y 64G de VRAM.
- GPU de consumo: Q4_K_XL (20,97 GiB) cabe en RTX 4090 (24 GB) o en equipos de memoria unificada de 24-32 GB, aunque el margen para KV es ajustado; Q3_K_XL (17,56 GiB) e IQ4_XS (19,51 GiB) ofrecen mas margen.
- Despliegue: llama.cpp / llama-server (receta oficial en el repo), con flags recomendados -ngl 99 -fa 1 -ctk q8_0 -ctv q8_0 --jinja; tambien compatible con endpoints (tag endpoints_compatible) y con Ollama por ser GGUF.
- No se proporcionan cifras de latencia ni throughput (tokens/s) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| superbolt-labs/gemma-4-31B-it-GGUF (este) | ~31B denso | 256K | KLD 0,0677-4,1763 segun nivel; sin benchmarks de tarea | Apache 2.0 | Hugging Face, GGUF llama.cpp |
| google/gemma-4-31B-it (base) | ~31B denso | 256K nativo | referencia BF16 | Apache 2.0 (segun este repo) | Hugging Face |
| Otras cuantizaciones GGUF de gemma-4-31B-it | ~31B | 256K | no disponible | Apache 2.0 | no disponible en esta busqueda |
| Modelos densos de ~30B en GGUF (familia generica) | ~30B | no disponible | no disponible | variable | no disponible |

La comparacion detallada con cuantizaciones alternativas del mismo modelo base no esta disponible en la informacion proporcionada; los unicos datos fiables son los del modelo base google/gemma-4-31B-it y los recibos KLD publicados por este repo.

## Limitaciones y advertencias

- Los niveles IQ2_XXS e IQ1_M quedan fuera del umbral de fidelidad de 2 bits, con KLD medio de 2,2035 y 4,1763 y Top-1 inferior al 60%; el propio autor los marca como incompletos. No son aptos para produccion.
- A partir de Q3_K_XL el KLD de Codigo y Tool-Use se multiplica (0,2465 y 0,2388), degradando tareas sensibles a codigo y llamadas a herramientas.
- La informacion sobre idiomas soportados no esta disponible en el Hub; el tag multilingual no aparece. Conviene validar el comportamiento en espanol antes de usar en produccion.
- Riesgo de alucinacion habitual en modelos generativos: el autor no publica benchmarks de factualidad.
- La licencia Apache 2.0 declarada en el repo es la reportada por el cuantizador; no se ha verificado en la informacion disponible la licencia original del modelo base google/gemma-4-31B-it. Confirmar los terminos de Gemma antes de uso comercial.
- El repo es de un cuantizador de terceros, no del desarrollador original del modelo; la reproducibilidad de los recibos KLD depende de los ficheros gguf_5domain_kld.json y SHA256SUMS.txt incluidos, no de una revision independiente.
- La longitud de contexto efectiva depende del KV cache disponible: 256K es el maximo nativo por peticion, pero la concurrencia real esta limitada por la VRAM libre (por ejemplo, 361K tokens agregados con Q8_0 en 48 GB).
- Con 0 likes y solo dos dias de publicacion, la comunidad aun no ha validado la calidad del empaquetado.
- El modelo es denso (no MoE): el coste de inferencia y VRAM es proporcional al tamano completo, sin el ahorro de modelos sparse.

## Enlaces

- Repo GGUF: https://huggingface.co/superbolt-labs/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Coleccion SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/gemma-4-31b-it-6b2d564f8a4670da58a72683
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Proyector multimodal: https://huggingface.co/superbolt-labs/gemma-4-31B-it-GGUF/resolve/main/gemma-4-31B-it-mmproj-BF16.gguf
- Recibos KLD: https://huggingface.co/superbolt-labs/gemma-4-31B-it-GGUF/resolve/main/gguf_5domain_kld.json
- Checksums: https://huggingface.co/superbolt-labs/gemma-4-31B-it-GGUF/resolve/main/SHA256SUMS.txt
