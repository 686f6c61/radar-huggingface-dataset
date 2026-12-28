# OpenAgents/zealot-large-q8-v1

## Resumen

Zealot-Large-Q8-V1 es un encoder bidireccional de decisión "System One" de 350 millones de parámetros publicado por OpenAgents bajo licencia Apache-2.0. Forma parte de la familia Zealot-Large-350M v5 y se distribuye como un artefacto cuantizado propietario en formato FeQ8 (`ZQ8L0001`, 305.810.604 bytes), calibrado frente a un checkpoint de referencia en BF16. El modelo está entrenado desde cero sobre Google Cloud Ironwood TPU7x con una arquitectura MatFormer, atención bidireccional QSA híbrida local/global y anchuras elásticas de FFN.

El problema que resuelve es el de la clasificación rápida de decisiones y pares de candidatos en pipelines de agentes: no es un modelo generativo, sino un encoder que, dado un estado, produce una distribución sobre acciones (`actionAcc = 0.98664` sobre estados reservados) y una puntuación de preferencia entre candidatos (`candPairAcc = 0.92001`). Su relevancia reside en la divulgación de recibos de cuantización verificables: KL media de 1.5e-05 frente al modelo BF16, hashes SHA-256 y raíces Merkle BEP-52, algo poco habitual en modelos de este tamaño.

Su contexto práctico queda acotado a ventanas bidireccionales de hasta 2048 tokens, con atención local de 512 tokens y anchuras FFN seleccionables (2816 o 1408). La documentación no especifica el número exacto de tokens de preentrenamiento ni la composición del dataset, más allá del tokenizador compartido `zealot-bpe-32k`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional tipo encoder con atención QSA híbrida (local `W=512` y global `2048`) y FFN elástica MatFormer |
| Parametros totales | 350M |
| Parametros activos | No es un MoE; FFN elástica con anchuras seleccionables `F=2816` y `F=1408` |
| Longitud de contexto | 2048 tokens (atención global); 512 tokens en atención local; pruebas de inferencia entre 128 y 8192 tokens |
| Tipos de cuantizacion | FeQ8 (`ZQ8L0001`), referencia BF16 en formato `.npz` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Artefacto propietario `.zq8` (305.810.604 bytes) y referencia `.npz` en BF16 (609.355.976 bytes) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional de 24 capas, dimensión `D=1024`, 16 cabezas de atención y 4 cabezas KV (`H=16`, `HKV=4`). Alterna atención local de ventana 512 con atención global bidireccional QSA de 2048 tokens en proporción 3:1. La FFN es elástica según la formulación MatFormer, con anchuras de 2816 (configuración completa) y 1408 (configuración reducida), lo que permite servir dos variantes del mismo checkpoint. Emplea el tokenizador compartido `zealot-bpe-32k`.

El preentrenamiento se realizó desde cero sobre Google Cloud Ironwood TPU7x. No se documenta el número de tokens vistos, la composición del corpus, ni si hubo etapas de RLHF o DPO; tampoco se especifica la metodología de cuantización FeQ8 más allá de los recibos de error. Como innovación destacable, el autor publica métricas de fidelidad de la cuantización sobre 49.920 estados reservados con umbral de puerta 0.001: `meanKL = 1.5e-05` y `maxHeadKL = 6.4e-05` en `F=2816` (5.9e-05 en `F=1408`), sin valores NaN/Inf, con `actionAcc = 0.98664` y `candPairAcc = 0.92001` en ambas anchuras. La referencia BF16 presenta `L0.w_q rel_l2 = 0.008951`.

## Capacidades

- Encoding bidireccional de estados para clasificación de acciones (distribución de decisión sobre acciones candidatas).
- Puntuación de pares de candidatos (`candPairAcc = 0.92001`) para selección o ranking.
- Ejecución en dos configuraciones de FFN (`F=2816` y `F=1408`) a partir del mismo artefacto.
- Inferencia en Apple M5 Max con Metal 4 vía `psionic-zealot-gate-serve`, con paridad frente a CPU NEON (`cosine = 0.998979`).
- Distribución verificable mediante raíces Merkle BEP-52 (`bep52PiecesRoot` en `bep52-manifest.json`) y `SHA256SUMS`.
- No es un modelo generativo: no se documenta generación de texto, tool calling, agentes multi-paso, matemáticas, código, visión, audio ni razonamiento multilingüe.
- No se documenta etiqueta think ni modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de decisiones en agentes: dado un estado codificado, el encoder devuelve una distribución sobre acciones candidatas con `actionAcc = 0.98664` sobre estados reservados, adecuado como "System One" rápido delante de un modelo generativo más lento.
- Selección entre dos acciones candidatas: la métrica `candPairAcc = 0.92001` permite usarlo como componente de ranking en pipelines de planificación donde ya se han propuesto alternativas.
- Servicio en hardware de Apple con latencia de milisegundos: 5.127 ms de p50 en GPU a 512 tokens (`F=2816`) y 3.905 ms en `F=1408`, útil para bucles de control donde la latencia importa más que la expresividad.
- Despliegue con restricciones de memoria: el artefacto FeQ8 de ~306 MB se puede cargar en entornos con poca VRAM/host RAM, con error KL verificable frente a la referencia BF16.
- Auditoría reproducible de cuantización: los hashes SHA-256, la raíz Merkle BEP-52 y las métricas KL permiten integrar el artefacto en pipelines de verificación de integridad de modelos antes de servir.
- Variante elástica en producción: seleccionar `F=1408` cuando el presupuesto compute es estrecho y `F=2816` cuando se quiere el modo completo, manteniendo los mismos pesos y la misma calidad observada sobre los estados reservados (ambos con `meanKL = 1.5e-05`).
- Integración en entornos de inferencia no estándar: el formato `.zq8` y el runtime `psionic-zealot-gate-serve` están pensados para despliegues propios, no para stacks convencionales de Hugging Face.
- Evaluación comparativa de cuantización FeQ8: sirve como referencia de metodología de fidelidad de cuantización para otros equipos que publiquen cuantizaciones.

## Benchmarks y rendimiento

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas publicadas son de fidelidad de cuantización y latencia:

| Metrica | Valor |
|---|---|
| FE_CARD_KL (49.920 estados reservados, `F=2816`) | `meanKL = 1.5e-05`, `maxHeadKL = 6.4e-05` |
| FE_CARD_KL (49.920 estados reservados, `F=1408`) | `meanKL = 1.5e-05`, `maxHeadKL = 5.9e-05` |
| actionAcc | 0.98664 |
| candPairAcc | 0.92001 |
| NaN/Inf | 0 |
| `L0.w_q rel_l2` (FeQ8 vs BF16) | 0.008951 |
| Latencia Apple M5 Max Metal 4 @ 512 tok (`F=2816`) | 5.127 ms p50, 5.470 ms p99 |
| Latencia Apple M5 Max Metal 4 @ 512 tok (`F=1408`) | 3.905 ms p50, 4.195 ms p99 |
| Rango de tokens probado | 128..8192 tok, barrido `206..11.522` tok strided |
| Paridad CPU NEON | `cosine = 0.998979` |

## Requisitos de hardware

- VRAM/host RAM: ~306 MB para el artefacto FeQ8 y ~609 MB para la referencia BF16 en `.npz`.
- GPU recomendadas: no se especifican; el modelo está verificado en Apple M5 Max con Metal 4. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo por tamaño, pero no hay benchmarks publicados en GPU NVIDIA que confirmen el soporte.
- Opciones de despliegue: runtime propietario `psionic-zealot-gate-serve` (Metal 4 y CPU NEON). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI; el formato `.zq8` es incompatible de serie con GGUF y safetensors.
- Latencia: 5.127 ms p50 / 5.470 ms p99 a 512 tokens (`F=2816`) y 3.905 ms p50 / 4.195 ms p99 (`F=1408`) en Apple M5 Max Metal 4.
- Throughput: no disponible.
- Distribución: piezas BEP-52 con `bep52PiecesRoot` y `SHA256SUMS` para verificación de integridad.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (encoders bidireccionales de decisión con cuantización verificable). La tabla compara tamaño y contexto nominales con encoders de uso común, aunque las métricas publicadas no son homogéneas y no se pueden contrastar directamente.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zealot-Large-Q8-V1 | 350M | 2048 tokens | Apache-2.0 | Encoder de decisión bidireccional, cuantizado FeQ8, sin benchmarks estándar |
| BERT-base / Multilingual E-encoder (referencia) | ~110M–140M | 512 tokens | Apache-2.0 / MIT | Encoders generales; comparación solo por tamaño, sin métricas de decisión publicadas en esta ficha |
| DeBERTa-v3-base | ~86M–184M | 512 tokens | MIT | Encoder bidireccional generalista; no equivalente en tarea |
| ModernBERT-base | ~149M | 8192 tokens | Apache-2.0 | Encoder bidireccional de contexto largo; no equivalente en tarea |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas arbitrarias; solo codifica estados y puntúa acciones/candidatos.
- No se documenta el tamaño ni la composición del dataset de preentrenamiento, por lo que los sesgos subyacentes son desconocidos.
- Riesgo de alucinación: aunque un encoder de decisión no "alucina" texto, sí puede emitir distribuciones de acción equivocadas; la precisión observada (`actionAcc = 0.98664`, `candPairAcc = 0.92001`) procede de estados reservados del propio autor y no de un conjunto externo independiente.
- Idiomas no disponibles en la metadata: el tokenizador `zealot-bpe-32k` y el entrenamiento no indican cobertura lingüística.
- Restricción de licencia: Apache-2.0, uso comercial permitido; conviene conservar los avisos de copyright y las menciones de la licencia.
- Dependencia de un runtime propietario (`psionic-zealot-gate-serve`) y un formato propio (`.zq8`): no hay soporte documentado en stacks estándar, lo que complica la portabilidad.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, y la metadata de fecha de creación/actualización (2026-12-28) no viene acompañada de histórico de versiones.
- El tag `system-one` implica un uso previsto como componente rápido previo a un "System Two" más lento; usarlo como único componente de decisión en producción sin validación externa es arriesgado.
- Los benchmarks publidados miden fidelidad de cuantización, no calidad de decisión frente a un conjunto de datos externo; no equivalen a MMLU/HumanEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenAgents/zealot-large-q8-v1
- Paper, blog, repo o demo: no disponible en la información proporcionada.
- Manifiesto BEP-52 y `SHA256SUMS`: referenciados en la model card, sin URL directa disponible.
