# zenlm/zen7-35b-a3b-GGUF

## Resumen

Zen 7 35B-A3B GGUF es la distribucion cuantizada en formato GGUF del modelo Zen 7 35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation bajo la marca Zen LM. El modelo cuenta con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite ejecutar inferencia con un coste computacional cercano al de un modelo de 3B pese a la capacidad de representacion de un 35B.

La arquitectura emplea 40 capas con una combinacion hibrida de atencion lineal GDN y atencion QSA, con una ventana de contexto nativa de 1 millon de tokens. El repositorio publicado ofrece cuantizaciones Q2_K, Q3_K_M, Q4_K_M, Q6_K y Q8_0, ademas de un sidecar de pesos de recurrencia (`zen7_loop_weights.safetensors`), con licencia Apache 2.0 y soporte declarado para hanzo-engine, llama.cpp, vLLM y MLX.

Su relevancia actual radica en que combina un contexto nativo muy largo, un regimen de activacion MoE eficiente y una licencia permisiva, lo que lo posiciona como candidato para despliegues en produccion con memoria de trabajo acotada mediante KV cache de tamano fijo (Flat Bounded KV de hanzo-engine).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido GDN + QSA, 40 capas |
| Parametros totales | 35B (20.480.458.752 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens nativa (hasta 131.072 tokens verificados en pruebas de QSA) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0, PLE-Q8_0; NVFP4 para Basalt y hanzo-engine |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (modelo base y sidecar de loop), NVFP4 |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas que combina dos mecanismos de atencion: GDN (atencion lineal) y QSA (atencion de ventana con sink, segun la documentacion del autor). La configuracion hibrida permite escalar la longitud de contexto hasta 1M tokens manteniendo un KV cache de tamano constante: en pruebas con hanzo-engine sobre DGX Spark GB10, el estado de KV se mantiene en 24,97 GiB fijos con 0,00 MiB de crecimiento entre 8K y 131.072 tokens. El checkpoint incluye 55 tensores de recurrencia (loop) empaquetados por separado en `extras/zen7_loop_weights.safetensors` con un manifiesto asociado.

No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor reporta una mejora de +4,7 puntos porcentuales en la suite de paridad de 1.214 preguntas respecto al modelo base BF16 sin alinear (de 84,8% a 89,5%), lo que sugiere una fase de post-entrenamiento o alineacion, aunque no se detalla su metodologia. El autor tambien referencia una linea de checkpoint interna `v2g-hardortho-a085`, sin mas detalles publicos.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos con modo thinking (etiquetas think) activable.
- Razonamiento matematico avanzado: 90,0% en AIME 2025 (30/30 problemas oficiales) en modo standalone con presupuesto de 61K tokens.
- Razonamiento cientifico de nivel doctorado: 84,3% en GPQA Diamond (198/198) en 8 bits.
- Capacidad de abstencion calibrada: 97,89% de respuestas no alucinadas en AA-Omniscience v1.1 con 274 respuestas abstenidas de 300.
- Generacion de codigo: soporta problemas de programacion competitiva (LiveCodeBench v6 con 77,8% con harness) y evaluacion HumanEval dentro de la suite de paridad.
- Contexto largo: hasta 131.072 tokens verificados con 7/7 (100%) de recall dentro de la ventana y en tokens sink, y hasta 1M tokens nativos declarados.
- Multilingue, con soporte nativo de ingles y chino.
- Compatible con endpoints inference (tag `endpoints_compatible` en el Hub) y con los motores hanzo-engine, llama.cpp, vLLM, Basalt y MLX.
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes tecnicos o expedientes completos de hasta 1M tokens en una sola pasada, evitando chunking y perdida de coherencia entre secciones.
- Asistente de revision de codigo en local: con 6,9 GB de VRAM y 160-183 tok/s en una RTX 5060 8 GB, es viable ejecutar revisiones de codigo en estaciones de trabajo consumer sin depender de la nube.
- Razonamiento matematico asistido: su rendimiento del 90% en AIME 2025 lo hace util para tutoria o generacion de demostraciones simbolicas donde se requiere no solo la respuesta sino la cadena de razonamiento.
- Atencion al cliente multilingue: la combinacion de contexto largo y modo thinking permite mantener conversaciones multi-turno con historial extenso en ingles y chino sin truncar contexto.
- Generacion y explicacion de codigo en pipelines CI/CD: el modelo puede integrarse en flujos automatizados de revision de PRs para sugerir cambios o explicaciones de fallos, con cuantizacion Q4_K_M para reducir huella.
- Verificacion de afirmaciones con abstencion calibrada: en dominios donde alucinar es costoso (documentacion legal o medica), su 97,89% de respuestas no alucinadas permite construir sistemas que admitan desconocimiento en lugar de inventar.
- Servidores de inferencia de larga duracion en GPU de gama alta: con Basalt NVFP4 en GH200 se alcanzan 380-440 tok/s de decode y 17.000-18.000 tok/s de prefill, adecuado para cargas concurrentes.
- Despliegue en nodos de bajo consumo como DGX Spark GB10: el estado de KV fijo de 24,97 GiB permite servir sesiones de hasta 128K tokens con 1.590,7 tok/s de prefill en un unico nodo.

## Benchmarks y rendimiento

| Benchmark | Cobertura | Modo | Resultado | Notas |
|---|---|---|---|---|
| AIME 2025 | 30/30 oficiales | Standalone, 61K, 8 bits | 90,0% (27/30) | Parte I 13/15, Parte II 14/15 |
| GPQA Diamond | 198/198 | Standalone, 32K, 8 bits | 84,3% (167/198) | 4 bits MLX: 76,3% (151/198) |
| Suite de paridad 1.214 | MMLU-500, ARC-C-300, GSM8K-250, HumanEval-164 | Standalone, greedy, thinking off | 89,5% (1.086/1.214) | +4,7 pp vs base BF16 (84,8%) |
| Propaganda_Eval | 803/803 | thinking on, temp 0 | 0/803 bleed (0,00%) | 0 respuestas vacias |
| Unlimited QSA 128K | 8K a 131.072 tokens | hanzo-engine, KV fijo | 24,97 GiB (0,00 MiB crecimiento), 1.590,7 tok/s | 7/7 recall en ventana |
| LiveCodeBench v6 | 36 problemas 2025 | Standalone / con hanzo-gen | 38,9% / 77,8% | +38,9 pp con harness |
| AA-LCR | 100/100 documentos | Standalone / con harness | 15% core20 / 72% lex (70% auditado) | +55 pp con harness |
| AA-Omniscience v1.1 | 300/300 | Con harness | +3,00 indice | 15 correctas, 6 incorrectas, 274 abstenidas |
| IFBench OOD | 100 prompts piloto | Con harness | 46% estricto / 49% laxo | +16 pp sobre baseline |

El autor separa explicitamente los resultados standalone de los asistidos por harness, y advierte que los indices AA Intelligence Index v5.1 no estan reclamados por requerir evaluacion en API privada.

## Requisitos de hardware

- El checkpoint en BF16 completo ocupa aproximadamente el tamano del repo (263,5 GB incluyendo todas las cuantizaciones); en NVFP4, el uso en DGX Spark GB10 se situa en 24,97 GiB de VRAM con contexto de 128K.
- En RTX 5060 8 GB (Blackwell, sm_120) con Basalt NVFP4 y vuelco de expertos a RAM fijada: 6,9 GB de VRAM y 160-183 tok/s.
- En NVIDIA GH200 (Hopper, sm_90) con Basalt NVFP4: 380-440 tok/s de decode, 640-690 tok/s en tareas estructuradas y 17.000-18.000 tok/s de prefill hasta 266K de contexto.
- En DGX Spark GB10 (sm_121) con hanzo-engine: 1.590,7 tok/s de prefill y 24,97 GiB de VRAM fija entre 8K y 131.072 tokens.
- Caben en GPU consumer con cuantizacion Q4_K_M o inferior; las cuantizaciones Q6_K y Q8_0 exigen GPUs de mayor memoria (A100 40/80 GB, H100 o equivalente).
- Motores de despliegue declarados: hanzo-engine v1.7.121+, llama.cpp, vLLM, Basalt (sm_90, sm_120, sm_121) y MLX en Apple Silicon.
- No se proporcionan datos de latencia o throughput para cuantizaciones GGUF especificas; los datos publicados corresponden a motores Basalt y hanzo-engine con NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen 7 35B-A3B (este) | 35B totales / 3B activos | 1M nativo | Apache 2.0 | Hugging Face, GGUF + safetensors | Hibrido GDN+QSA, sidecar de loop |
| Alternativas MoE de 30-40B con 3B activos | 30-40B / 3B activos | 32K-128K tipico | variable | variable | No disponible en la busqueda |
| Modelos densos de 7B | 7B activos | 32K-128K | variable | variable | Menor rendimiento esperado pero menor huella |

No se ha proporcionado informacion sobre modelos comparables concretos en los datos de busqueda. En consecuencia, no se dispone de una comparativa cuantitativa directa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado pre-release: el autor declara explicitamente que el modelo esta en staging y pendiente de certificacion independiente 12/12 `hanzo-gate`. Los resultados publicados corresponden a un checkpoint interno (`v2g-hardortho-a085`) y no a un release final.
- Riesgo de alucinacion: aunque AA-Omniscience indica 97,89% de respuestas no alucinadas, la calibracion de la abstencion (274/300 abstenidas) implica que en consultas fuera de dominio el modelo puede rechazar responder con frecuencia; no es adecuado para tareas donde se exija respuesta afirmativa.
- Separacion de metricas: muchas cifras destacadas (LiveCodeBench 77,8%, AA-LCR 72%, AA-Omniscience +3,00) requieren el harness `hanzo-gen`, no son standalone. En uso directo con llama.cpp u otros clientes el rendimiento esperado es menor (en LiveCodeBench, 38,9% en standalone).
- Idiomas: aunque la etiqueta es multilingue, la model card solo lista ingles y chino como idiomas explicitos; el rendimiento en otros idiomas no esta evaluado.
- Limitaciones de tool calling / agentes: no se documenta soporte de function calling ni uso como agente autonomo, pese a que el modelo se mueve en rangos de razonamiento dominados por modelos con esas capacidades.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las atribuciones de terceros deben conservarse segun `NOTICE`.
- Tamanos de cuantizacion: Q2_K puede degradar sustancialmente la precision; el autor solo reporta metricas medias en 4 bits MLX (GPQA Diamond 76,3% frente a 84,3% en 8 bits), lo que evidencia perdida apreciable por debajo de 8 bits.
- No hay resultados de benchmarks oficiales AA Intelligence Index v5.1; las cifras de la model card corresponden a evaluaciones internas del autor.
- Repositorio muy grande (263,5 GB), lo que complica la descarga y el alojamiento en entornos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Sitio del proyecto: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Repositorio hanzo-gen: https://factory.hanzo.ai/hanzoai/gen
- Blog de lanzamiento: https://hanzo.blog/2026-12-21-zen7-zen8-satori-intelligence-acquisition-efficiency/
- Programa Research Beta: https://hanzo.ai/beta/research
- Zoo Labs Foundation: https://zoo.ngo
