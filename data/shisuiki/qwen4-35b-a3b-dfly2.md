# shisuiki/Qwen4-35B-A3B-DFly2

## Resumen

Qwen4-35B-A3B-DFly2 es un modelo borrador (*drafter*) de decodificación especulativa para el modelo objetivo Qwen/Qwen4-35B-A3B, publicado por el usuario shisuiki. No es un modelo generativo autónomo: su función es proponer tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la inferencia sin alterar la distribución de salida. Implementa la variante DFly2-KV con caché KV de borrador de 0 bytes por token, lo que elimina el coste de memoria asociado a los borradores convencionales.

El modelo tiene 318,87 millones de parámetros en BF16 (637,7 MB) y se compone de 4 capas decodificadoras de bloques paralelos con un ancho de bloque de 8 (1 token ancla más 7 tokens especulativos, γ = 7). Se acopla directamente a las capas de atención completa QSA del modelo objetivo (índices 27, 31, 35 y 39), leyendo únicamente las entradas (K, V) seleccionadas por el indexador QSA de cada capa, con un presupuesto de 2.048 entradas.

Su relevancia radica en que combina aceptación especulativa alta (hasta 4,55 tokens por paso en modo greedy sobre GSM8K) con un coste de caché KV nulo en el borrador, y mantiene paridad exacta entre entrenamiento y servicio hasta 1M de contexto. Está pensado para el stack honeycomb (packages/q4sfuse sobre 1Cat-vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador de 4 capas con bloques paralelos, fusión MTP (Q4MTPFusion) y corrección atencional secuencial con compuerta por bloque (Q4AttentiveCorrection) |
| Parametros totales | 318.866.448 (BF16) |
| Parametros activos | no disponible (el borrador no es MoE; el objetivo Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | hasta 1M en el objetivo, con coste de atención O(1) en el borrador gracias al alineamiento QSA |
| Tipos de cuantizacion | BF16 (pesos publicados); q4_dfly2_kv en las etiquetas del repo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 637,7 MB) |

## Arquitectura y entrenamiento

El borrador consta de 4 capas decodificadoras con block_size = 8 y γ = 7, más un módulo Q4MTPFusion (compuerta residual inicializada a cero, arrancada en caliente desde las proyecciones MTP del objetivo) y un Q4HiddenStatesCorrection secuencial con Q4AttentiveCorrection con compuerta por bloque. La innovación principal es el acoplamiento KV: el borrador hace atención cruzada directamente sobre las claves y valores post-RoPE congelados del objetivo en las capas QSA 27, 31, 35 y 39, restringido a las entradas seleccionadas por el indexador de cada capa (indexer_budget = 2048, indexer_compress_ratio = 4). Esto da una caché KV de borrador de 0 B/token, frente a los 5.120 B/token de un DFlash2 de 5 capas en BF16. La configuración del objetivo en esas capas es de 16 cabezas de consulta y 2 cabezas KV, head_dim = 256, partial_rotary_factor = 0,25 y rope_theta = 1e7.

El entrenamiento se hizo por destilación LK + D-PACE contra el Qwen4-35B-A3B congelado en BF16, sobre 1,83B tokens empaquetados del corpus público shisuiki/Qwen4-35B-A3B-Rollouts (312.219 trayectorias, 1.250B tokens sin relleno, de los cuales 553,1M son tokens de rollout generados por el objetivo sin cuantizar). El corpus cubre prosa natural, matemáticas con thinking activado, código Python y algorítmico, chat multiturno, trayectorias de agente SWE, documentos de contexto largo y completados de código crudos. El borrador comparte los embed_tokens y el lm_head congelados del objetivo, que no se duplican en el checkpoint.

## Capacidades

- Decodificación especulativa sin pérdida: propone hasta 7 tokens por paso que el objetivo verifica con rechazo por muestreo estándar (temperature = 1,0, top_p = 0,95, top_k = 20) o greedy.
- Aceleración de matemáticas y razonamiento: aceptación de 4,199 tokens/paso en GSM8K y 4,402 en MATH-500 con T = 1,0.
- Aceleración de código: 3,913 en HumanEval y 3,947 en MBPP con T = 1,0.
- Contexto largo: mantiene aceptación de 2,782 en el tramo de 12K a 26K con T = 1,0, superior al MTP nativo del objetivo (2,399).
- Completados estructurados: aceptación de 5,186 en texto estructurado de 2K a 19,4K tokens, con 6,108 en el tramo de 19,4K.
- Integración con el stack honeycomb (packages/q4sfuse sobre 1Cat-vLLM); incluye módulos de referencia en PyTorch y Triton (reference_model.py, reference_q4_kernels.py).
- No soporta tool calling, agentes ni visión por sí mismo: esas capacidades residen en el modelo objetivo.

## Casos de uso

- Servicio de inferencia de Qwen4-35B-A3B con latencia reducida: desplegar el borrador junto al objetivo para recortar el coste por token generado en producción, con un aumento de aceptación de hasta 4,55 tokens/paso en modo greedy.
- Razonamiento matemático por lotes: pipelines que resuelven problemas GSM8K o MATH-500 se benefician de la alta tasa de aceptación en los primeros slots (84,2 % y 85,2 % en greedy), lo que reduce el número de pasos de verificación.
- Generación de código en CI/CD: con 4,300 tokens/paso en HumanEval en greedy, encaja en tareas de autocompletado y generación de tests donde el coste de verificación domina la latencia.
- Chat de contexto largo: atención al cliente o asistentes documentales con ventanas de 12K a 26K tokens, donde el borrador mantiene 2,986 tokens/paso en greedy frente a los 2,467 del MTP nativo.
- Completados estructurados y extracción de datos: sobre documentos de hasta 19,4K tokens, la aceptación de 5,445 en greedy acelera la generación de JSON, tablas y formatos reglados.
- Investigación en decodificación especulativa: el checkpoint y los kernels de referencia permiten reproducir y extender la técnica DFly2-KV con caché KV cero, útil para estudiar el compromiso entre ancho de bloque y aceptación.
- Despliegue con memoria ajustada: al no consumir caché KV propia (0 B/token), el borrador añade solo 637,7 MB de pesos al servicio del objetivo, lo que facilita convivir con el modelo grande en la misma GPU.

## Benchmarks y rendimiento

Aceptación especulativa medida contra el profesor Qwen4-35B-A3B en BF16, γ = 7, AL máximo 8,0, thinking activado, max_new_tokens = 1024:

| Dataset | Llamadas | AL, T = 1,0 | AL, greedy | Aceptación greedy por slot (s1..s7) |
|---|---:|---:|---:|---|
| GSM8K | 32 | 4,199 | 4,553 | [84,2, 68,9, 57,9, 48,1, 38,4, 32,2, 26,6] |
| MATH-500 | 32 | 4,402 | 4,476 | [85,2, 69,8, 57,2, 45,8, 37,1, 29,7, 23,7] |
| AIME 2026 | 30 | 3,409 | 3,585 | [77,6, 57,7, 42,7, 31,0, 22,2, 16,2, 11,9] |
| HumanEval | 32 | 3,913 | 4,300 | [81,0, 64,4, 52,2, 42,5, 35,6, 29,4, 25,2] |
| MBPP | 32 | 3,947 | 4,080 | [79,8, 61,8, 49,0, 39,1, 32,2, 25,8, 20,9] |
| MT-Bench (2 turnos) | 32 | 2,286 | 2,364 | [56,7, 32,3, 19,2, 12,2, 7,8, 5,1, 3,4] |
| Agregado (6 conjuntos) | 190 | 3,404 | 3,546 | — |

Aceptación en retención por tipo de texto y longitud de contexto (256 tokens generados):

| Tipo de texto / tramo | AL, T = 1,0 | AL, greedy | MTP nativo MoE 1L (γ=3, T=1,0 / greedy) |
|---|---:|---:|---:|
| Chat de contexto largo (1K–26K) | 2,788 | 2,986 | 2,442 / 2,470 |
| ↳ corto 1–4K / medio 4–12K / largo 12–26K | 3,063 / 2,563 / 2,782 | 3,366 / 2,598 / 3,054 | largo 12–26K: 2,399 / 2,467 |
| Prosa natural cruda (512–8K) | 2,064 | 2,606 | — |
| ↳ 512 / 2K / 4K / 8K | 1,759 / 2,297 / 2,113 / 2,311 | 1,896 / 3,283 / 2,675 / 3,558 | — |
| Completados estructurados (2K–19,4K) | 5,186 | 5,445 | 2,499 / 2,889 |
| ↳ 2K / 8K / 19,4K | 3,835 / 6,497 / 6,108 | 5,397 / 4,904 / 6,182 | 19,4K: 2,473 / 2,873 |

No se han publicado resultados de benchmarks de calidad del modelo objetivo en la información disponible; las cifras anteriores miden aceptación especulativa, no precisión de tareas.

## Requisitos de hardware

- VRAM para el borrador: 637,7 MB de pesos en BF16 más la caché KV del objetivo; el borrador no añade caché KV propia (0 B/token).
- VRAM total: la del Qwen4-35B-A3B objetivo (no especificada en la información disponible) más aproximadamente 0,64 GB para el borrador.
- GPU recomendadas: no disponible; el stack de referencia es honeycomb sobre 1Cat-vLLM, sin lista de GPUs validada publicada.
- GPU de consumo: el borrador cabe en cualquier GPU consumer por tamaño, pero el objetivo MoE de 35B-A3B condiciona el requisito real; no disponible la configuración mínima validada.
- Despliegue: honeycomb (packages/q4sfuse) sobre 1Cat-vLLM; se incluyen módulos de referencia en PyTorch y Triton. No se mencionan vLLM estándar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en valor absoluto; la ganancia depende de la aceptación medida (3,404 tokens/paso de media con T = 1,0 y 3,546 en greedy sobre los 6 conjuntos agregados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aceptación (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFly2 (este) | 318,87M (borrador) | hasta 1M (objetivo) | 3,404 AL media (T=1,0) | Apache-2.0 | Hugging Face, 85 descargas |
| DFlash2 de 5 capas (referencia de la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |
| MTP nativo MoE 1L del objetivo (γ=3) | no disponible | no disponible | 2,442–2,499 en contexto largo y estructurado | Apache-2.0 (hereda del objetivo) | incluido en Qwen4-35B-A3B |

La comparación cuantitativa disponible se limita al MTP nativo del objetivo y a la referencia de caché KV de DFlash2 (5.120 B/token frente a 0 B/token de DFly2-KV). No hay datos publicados de otros borradores comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce tokens candidatos; requiere el Qwen4-35B-A3B completo para verificar y muestrear.
- Dependencia fuerte del objetivo: comparte embed_tokens y lm_head congelados y se acopla a las capas QSA 27, 31, 35 y 39; no funciona con otras variantes o cuantizaciones del objetivo sin validación.
- Aceptación desigual: cae a 2,064 en prosa natural cruda (T = 1,0) y a 2,286 en MT-Bench, por lo que la ganancia es menor en chat conversacional y texto libre.
- Dependencia del stack: está construido para honeycomb (packages/q4sfuse sobre 1Cat-vLLM); no hay soporte documentado en vLLM estándar, llama.cpp, Ollama o TGI.
- Idiomas soportados no declarados: la model card no especifica cobertura lingüística; la aceptación en idiomas distintos del inglés no está medida.
- Sin datos de sesgo ni de alucinación propios: al no generar texto de forma autónoma, esos riesgos recaen en el modelo objetivo.
- Licencia Apache-2.0 en el borrador, pero se exige cumplir también la licencia del objetivo y los términos del dataset de rollouts.
- Ecosistema muy incipiente: 85 descargas y 2 likes en el momento de la consulta, con un único checkpoint y sin informes de terceros.
- Las cifras de aceptación provienen de evaluaciones con 30–32 llamadas por conjunto, por lo que la varianza estadística es apreciable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shisuiki/Qwen4-35B-A3B-DFly2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de rollouts: https://huggingface.co/datasets/shisuiki/Qwen4-35B-A3B-Rollouts
- Repositorio honeycomb: https://github.com/shisuiki/honeycomb
