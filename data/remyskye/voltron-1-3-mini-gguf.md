# RemySkye/voltron-1.3-mini-GGUF

## Resumen

Voltron-1.3-mini es un modelo de lenguaje de pequeno tamano (1.990.945.600 parametros totales, 1,73B activos) derivado de LFM3-1.7B de LiquidAI y afinado por Akahsizrr. Esta ficha cubre concretamente la version GGUF publicada por RemySkye, que ofrece seis niveles de cuantizacion optimizados con imatrix para maximizar la fidelidad respecto al modelo base en BF16. El modelo esta orientado a generacion de codigo, razonamiento y matematicas, y soporta una ventana de contexto de hasta 256k tokens.

La relevancia de esta publicacion reside en la calidad de las cuantizaciones: la variante Q4_K_M ocupa 1.606,4 MiB y mantiene un 93,29% de pass@1 en HumanEval, identico al del modelo BF16 en esa metrica, con una divergencia KL media de solo 0,023853 frente al original. Esto lo hace desplegable en GPUs de consumo con una perdida de calidad muy contenida.

Al estar construido sobre la arquitectura LFM3 (Lfm3ForCausalLM) de LiquidAI, hereda un diseno hibrido con atencion completa y deslizante, y se distribuye bajo la LFM Open License v1.0. Es una opcion practica para entornos con VRAM limitada que necesiten razonamiento y codigo con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (LFM3, LiquidAI), transformer hibrido con atencion completa y deslizante |
| Parametros totales | 1.990.945.600 |
| Parametros activos | 1,73B |
| Longitud de contexto | Hasta 256k tokens (262.144) |
| Tipos de cuantizacion | BF16, Q8_XL, Q8_0, Q6_K_M, Q5_K_M, Q4_K_M (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm-open-license-v1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3 de LiquidAI, implementada como `Lfm3ForCausalLM`. Segun los datos de KV cache de la model card, el modelo consta de 11 capas de atencion: 6 con atencion completa y 5 con atencion deslizante, lo que explica que el coste de cache KV crezca solo con las capas de atencion completa (por ejemplo, 816 MiB a 128k tokens con cuantizacion q8_0, frente a 3,98 MiB fijos de las capas deslizantes). Esta combinacion permite sostener contextos muy largos con un consumo de memoria contenido.

El afinado lo realizo Akahsizrr sobre LFM3-1.7B, con foco declarado en codigo, razonamiento y matematicas. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO, por lo que esos datos no estan disponibles. La version de RemySkye es una cuantizacion GGUF con imatrix, sin tablas N-gram (a diferencia de Voltron 1.2 Mini), y funciona de forma nativa en versiones recientes de llama.cpp. El modelo incorpora un modo de razonamiento (thinking) activado por defecto, controlable mediante parametros de plantilla de chat.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activable y desactivable.
- Generacion de codigo: 95,12% de pass@1 en HumanEval en BF16.
- Razonamiento matematico: 94,40% en MATH-500 y 57,50% en AIME 2026.
- Instrucciones y seguimiento de formato: 92,75% de strict pass@1 en IFEval.
- Contexto largo de hasta 256k tokens para documentos extensos o repositorios de codigo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de codigo en local: con Q4_K_M (1.106,4 MiB de VRAM) puede ejecutarse en una GPU de consumo y ofrecer completado y explicacion de codigo con un pass@1 del 93,29% en HumanEval, adecuado para entornos de desarrollo sin conexion.
- Razonamiento matematico asistido: sus resultados en MATH-500 (94,40%) y AIME 2026 (57,50%) lo hacen util para resolver problemas paso a paso con el modo thinking activado.
- Analisis de repositorios o documentos largos: la ventana de 256k tokens permite procesar ficheros extensos o bases de codigo completas en una sola pasada, con un coste de KV cache de 1.635,98 MiB a maxima longitud usando q8_0.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como servicio llama.cpp para revisiones automatizadas o generacion de tests, aunque la model card advierte que es un modelo pequeno y no debe esperarse codificacion perfecta.
- Prototipado en estaciones de trabajo modestas: la variante Q5_K_M (1.347,2 MiB de VRAM) equilibra tamano y calidad y cabe en GPUs de 8 GB, permitiendo experimentar con razonamiento y codigo sin infraestructura dedicada.
- Seguimiento estricto de instrucciones y formato: con 92,75% en IFEval strict, es apto para tareas de extraccion estructurada o generacion con formato controlado.
- Despliegue embebido o edge: el modelo BF16 completo ocupa 3.806 MiB y las variantes de 4 bits rondan 1,6 GB, lo que facilita su inclusion en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados en BF16, tomados del repositorio principal (Akahsizrr/voltron-1.3-mini):

| Benchmark | LFM3-1.7B (base) | Voltron-1.2 Mini | Voltron-1.3 Mini |
|---|---|---|---|
| LiveCodeBench test6 pass@1 | 20,11% | 36,46% | 38,97% |
| LiveCodeBench test6 pass@5 | 25,71% | 44,00% | 48,00% |
| HumanEval pass@1 | 64,02% | 93,29% | 95,12% |
| MATH-500 | no disponible | 89,80% | 94,40% |
| AIME 2026 accuracy (16K) | 40,80% | 56,67% | 57,50% |
| AIME 2026 pass@any (4 muestras) | 50,00% | 76,67% | 80,00% |
| GPQA Diamond (198 preguntas) | 42,93% | 56,06% | 62,12% |
| IFEval strict pass@1 (541 prompts) | 72,46% | 88,39% | 92,75% |
| IFEval loose pass@1 (541 prompts) | 77,82% | 89,87% | 94,68% |

Calidad de las cuantizaciones (frente a BF16):

| Fichero | Tamano total | VRAM (token_embd en CPU) | KLD media | Same top p | HumanEval pass@1 |
|---|---|---|---|---|---|
| BF16 | 3.806,0 MiB | 3.306,0 MiB | 0,000000 | 100,00% | 95,73% (157/164) |
| Q8_XL | 2.456,7 MiB | 1.956,7 MiB | 0,001152 | 97,97% | 93,29% (153/164) |
| Q8_0 | 2.260,7 MiB | 1.760,7 MiB | 0,002186 | 97,65% | 95,12% (156/164) |
| Q6_K_M | 2.089,5 MiB | 1.589,5 MiB | 0,003091 | 96,96% | 95,12% (156/164) |
| Q5_K_M | 1.847,2 MiB | 1.347,2 MiB | 0,007367 | 95,41% | 93,90% (154/164) |
| Q4_K_M | 1.606,4 MiB | 1.106,4 MiB | 0,023853 | 92,39% | 93,29% (153/164) |

Comparativa del Q4_K_M frente al Q4_K_L de Bartowski:

| Metrica | voltron-1.3-mini-Q4_K_M | bartowski Q4_K_L |
|---|---|---|
| Tamano total | 1.606,4 MiB | 1.309,1 MiB |
| VRAM (CUDA0) | 1.106,4 MiB | 1.160,6 MiB |
| KLD media (vs BF16) | 0,023853 | 0,036843 |
| Same top p (vs BF16) | 92,39% | 91,14% |
| HumanEval pass@1 | 93,29% (153/164) | 93,29% (153/164) |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.106,4 MiB (Q4_K_M) y 3.306,0 MiB (BF16), asumiendo `token_embd.weight` en CPU via mmap. El peso `token_embd.weight` se mantiene en BF16 (500 MiB) y se descarga con mmap.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 o 2 GB para Q4_K_M; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, las variantes de 4 a 6 bits caben en GPUs de 4-8 GB.
- Opciones de despliegue: llama.cpp (llama-server), con flags recomendados `-ngl 99 -fa on -ctk q8_0 -ctv q8_0 --temp 0.6 --top-p 0.95`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Cache KV con q8_0: 207,98 MiB a 32k, 411,98 MiB a 64k, 819,98 MiB a 128k y 1.635,98 MiB a 256k. La model card advierte que el KV cache de 4 bits degrada notablemente las capacidades del modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voltron-1.3 Mini | 1,73B activos | 256k | 95,12% | 94,40% | LFM Open License v1.0 | GGUF en HF |
| Voltron-1.2 Mini | no disponible | no disponible | 93,29% | 89,80% | no disponible | HF |
| LFM3-1.7B (base) | 1,7B | no disponible | 64,02% | no disponible | no disponible | HF (LiquidAI) |

La comparativa se limita a las variantes de la misma familia presentes en la informacion proporcionada; no se dispone de datos de otros modelos de tamano similar para una comparacion cruzada.

## Limitaciones y advertencias

- Modelo pequeno (1,73B activos): la propia model card advierte que no debe esperarse una codificacion perfecta ni resultados fiables en tareas complejas sin supervision.
- Riesgo de alucinacion inherente a modelos de este tamano; no se han publicado evaluaciones especificas de factualidad.
- El KV cache de 4 bits degrada notablemente las capacidades del modelo; se recomienda q8_0.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equivalente al ingles.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar.
- Sin datos publicados sobre sesgos, composicion del dataset de entrenamiento ni proceso de alineacion (RLHF/DPO).
- El modo thinking esta activado por defecto, lo que incrementa el consumo de tokens si no se desactiva explicitamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RemySkye/voltron-1.3-mini-GGUF
- Modelo base afinado: https://huggingface.co/Akahsizrr/voltron-1.3-mini
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Cuantizacion alternativa de Bartowski: https://huggingface.co/bartowski/Akahsizrr_voltron-1.3-mini-Q4_K_L
