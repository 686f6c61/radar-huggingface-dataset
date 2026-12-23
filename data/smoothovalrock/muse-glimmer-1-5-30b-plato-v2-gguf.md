# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Plato-v2-GGUF es una cuantizacion y ajuste fino publicado por el usuario smoothovalrock sobre el modelo base meta-models/Muse-Glimmer-1.5-30B (y su variante INT4), orientado a inferencia local eficiente en llama.cpp con soporte multimodal (image-text-to-text). Se distribuye como GGUF en dos variantes principales, Fast y Balanced, ambas de 14,6 GiB en formato INT4-Q4_K, con un enfoque explicito en reducir el consumo de tokens de razonamiento y mejorar el despacho paralelo de herramientas.

El modelo se presenta como un ajuste que combina entrenamiento nativo sobre la retícula INT4 del modelo base con tecnicas de destilacion de dos profesores (Amazon Ergo 1.1T y DeepSeek-V4.1-Flash-1214 via CKA), Dr. GRPO y anclaje coseno sobre las capas de un drafter especulativo DFlash-2. Segun la model card, esto produce un 40% menos de tokens de razonamiento, 1,55x de velocidad en tiempo de respuesta y un 66,7% de aceptacion de borradores especulativos, con un objetivo declarado de caber en 12, 16 o 24 GB de VRAM.

La relevancia actual reside en que propone un flujo de trabajo de codigo agente y tool calling de 30B parametros ejecutable en GPU de consumo, con cuantizacion sin deriva (0,0 KL de exportacion segun el autor) y compatibilidad con llama.cpp y endpoints. La licencia es MITNC-1.0 (MIT con restriccion adicional) para los deltas y trabajos derivados, mientras que los pesos base siguen bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con proyector de vision ViT-G/14; no se detalla si es denso o MoE |
| Parametros totales | 30B (segun el nombre del modelo; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 16K-32K KV cache mencionada en la model card para el perfil de 24 GB |
| Tipos de cuantizacion | INT4-Q4_K (Fast y Balanced, 14,6 GiB), IQ3_M (perfil 16 GB), EvoPress-12GB (perfil 12 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | MITNC-1.0 (MIT + No Claude) para deltas y trabajos derivados; pesos base Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card describe un modelo multimodal de 30B parametros construido sobre Muse-Glimmer-1.5-30B-INT4 de Meta, con un proyector de vision ViT-G/14 para entrada de imagenes y texto. El ajuste Plato v2 se entrena de forma nativa sobre la retícula INT4 (gs=256) del modelo base, usando un Straight-Through Estimator (ste_gs256=True) en embeddings, normas y cabeza de salida, lo que segun el autor elimina la deriva de cuantizacion al exportar (0,0 de diferencia a nivel de bits entre la politica PyTorch y el GGUF, con 98.295.808 bloques block_q4_K uniformes).

El entrenamiento combina destilacion de dos profesores (Amazon Ergo 1.1T y DeepSeek-V4.1-Flash-1214) mediante anclaje coseno CKA, con etapas de SFT y Dr. GRPO. Se aplica ademas un anclaje coseno explicito sobre cinco capas del drafter especulativo DFlash-2 (L1, L13, L25, L37, L49) con un 98,33% de bloqueo coseno, lo que habilita decodificacion especulativa con un 66,7% de aceptacion de borradores. La variante Balanced usa WiSE-FT con lambda=0,25 como ancla conservadora, mientras que Fast usa lambda=1,0.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think, con reduccion declarada del 40% en tokens de razonamiento).
- Generacion de codigo y resolucion de problemas algorítmicos (se mencionan benchmarks de Dijkstra y caminos mas cortos restringidos).
- Capacidades multimodales de vision: pipeline image-text-to-text con proyector ViT-G/14.
- Soporte de tool calling y function calling, con enfasis en despacho paralelo de herramientas (mejora declarada de 2,28x en tasa de aprobacion de ATEM).
- Soporte de agentes y razonamiento multi-paso (agentic, multi-step reasoning).
- Decodificacion especulativa con drafter DFlash-2 (hasta 440,9 tok/s en una RX 7900 XTX de 24 GB segun el autor).
- Capacidades multilingues limitadas al ingles (idioma declarado: en).

## Casos de uso

- Asistente de codigo en IDE o CLI: el modelo puede integrarse en flujos de autocompletado y refactorizacion con contexto de 16K-32K tokens y tool calling, reduciendo el tiempo de respuesta gracias al menor consumo de tokens de razonamiento.
- Agentes de resolucion de incidencias en repositorios (SWE): segun la model card, el modelo base supera el 56,25% en deepswe-mini (9/16 repositorios Docker resueltos), lo que lo hace adecuado para tareas de parcheo de codigo en entornos reales.
- Despacho paralelo de herramientas en pipelines de automatizacion: el soporte de tool calling con tasa de aprobacion del 66,7% en DFlash-2 permite orquestar varias llamadas a funciones en paralelo dentro de un agente.
- Analisis de imagenes y documentos tecnicos: el pipeline image-text-to-text con ViT-G/14 permite describir capturas, diagramas o interfaces y combinarlas con texto en una misma conversacion.
- Inferencia local en estaciones de trabajo con GPU de consumo: las variantes de 12 GB (EvoPress), 16 GB (IQ3_M) y 24 GB (INT4-Q4_K) permiten desplegar un modelo de 30B en hardware domestico con llama.cpp.
- Evaluacion de algoritmos y edge cases: la variante Balanced declara 10/10 en una suite de algoritmos dificiles, util para validacion de soluciones y generacion de casos de prueba.
- Prototipado de asistentes multimodales sin dependencia de la nube: al ejecutarse en llama.cpp con ROCm o CUDA, permite experimentar con vision y agentes en local.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa declarada |
|---|---|---|
| deepswe-mini (16 repos Docker) | 56,25% (9/16 resueltos, 622/771 tests F2P, 79.948/79.948 P2P) | Claude Opus 4.8 (max) 55,0%; Muse Spark 1.2 816B (xhigh) 54,69%; GPT-5.6-Luna (xhigh) 54,69%; Qwen3.8-Max 2.4T (xhigh) 45,31% |
| Tokens de razonamiento (algoritmos competitivos) | 7.593 tokens (Plato-v2-Fast) frente a 12.635 (base) | Reduccion del 39,9%, 1,55x mas rapido en tiempo de respuesta |
| Aceptacion de borradores DFlash-2 | 66,7% | 29,2% en Plato v1 (mejora de 2,28x en tasa de aprobacion de tool calling) |
| Suite de algoritmos dificiles (Balanced) | 10/10 (100%) | 1,06x mas rapido que el modelo base |
| Throughput en RX 7900 XTX (24 GB) | Hasta 440,9 tok/s con DFlash-2 | +20,3% en velocidad de codigo/tool con decodificacion voraz frente a v3 |
| Deriva de cuantizacion al exportar | 0,0 KL (0,0 de diferencia a nivel de bits) | Segun el autor |

Los datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,6 GiB para los GGUF Fast y Balanced (INT4-Q4_K); perfil de 16 GB con IQ3_M; perfil de 12 GB con EvoPress-12GB; unos 21,0 GiB con tronco de 30B, drafter DFlash-2, proyector ViT-G/14 y KV cache de 16K-32K cargados simultaneamente; unos 16,2 GiB en modo solo texto sin vision ni drafter.
- GPU recomendadas: RX 7900 XTX de 24 GB (citada con ROCm, hasta 440,9 tok/s con DFlash-2); cualquier GPU con 24 GB o mas para el perfil completo; GPUs de 16 GB y 12 GB para las variantes cuantizadas especificas.
- Cabe en GPU de consumo: si, en tarjetas de 12, 16 y 24 GB segun la variante elegida; la model card menciona tambien ejecucion en Mac y CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), compatible con endpoints (tag endpoints_compatible), ROCm y CUDA.
- Latencia y throughput estimados: 440,9 tok/s en RX 7900 XTX con DFlash-2; 1,55x de mejora en tiempo de respuesta frente al modelo base segun el autor; no se publican cifras de latencia para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Plato-v2 (este) | 30B | 16K-32K | deepswe-mini 56,25%; 10/10 en algoritmos dificiles (Balanced) | MITNC-1.0 (deltas), Apache-2.0 (base) | GGUF en Hugging Face |
| Claude Opus 4.8 (max) | no disponible | no disponible | deepswe-mini 55,0% | propietaria | API |
| Muse Spark 1.2 816B (xhigh) | 816B | no disponible | deepswe-mini 54,69% | no disponible | no disponible |
| GPT-5.6-Luna (xhigh) | no disponible | no disponible | deepswe-mini 54,69% | propietaria | API |
| Qwen3.8-Max 2.4T (xhigh) | 2,4T | no disponible | deepswe-mini 45,31% | no disponible | no disponible |

Los datos comparativos proceden de la model card del autor; no se dispone de informacion verificada sobre los modelos alternativos en la fuente proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en ingles, el comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se reportan evaluaciones de factualidad ni de tasas de alucinacion; los benchmarks publicados se centran en codigo y algoritmos.
- Limitaciones de contexto o idioma: contexto de 16K-32K tokens y soporte unicamente en ingles; no se mencionan capacidades multilingues.
- Restricciones de licencia: la licencia MITNC-1.0 (MIT + No Claude) aplica a los deltas, cuantizacion, RL y evaluaciones; los pesos base siguen bajo Apache-2.0. La clausula "No Claude" puede restringir usos concretos que deben revisarse antes de un despliegue comercial.
- Caveats para produccion: el recuento de parametros no esta verificado; las cifras de rendimiento, aceptacion especulativa y deriva de cuantizacion son declaraciones del autor sin auditoria independiente; el modelo es un ajuste comunitario sobre un modelo base de terceros, por lo que la estabilidad y el soporte dependen del mantenedor.
- La model card menciona una variante hermana sin censura (Plato-v2-Heretic-Uncensored-GGUF), lo que implica que el modelo principal puede tener filtros de seguridad distintos y conviene evaluarlos antes de exponerlo a usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante sin censura: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Coleccion Plato Glimmer 1.5: https://huggingface.co/collections/smoothovalrock/plato-muse-glimmer-15-native-int4-and-heretic-ggufs-6b2750599166be37cabc2400
- Repositorio GitHub (platos-key y kernel W4A8 gfx1100): https://github.com/Clifford-Swartz/platos-key
- Dataset deepswe-mini: https://huggingface.co/datasets/LocalLLaMA/deepswe-mini
