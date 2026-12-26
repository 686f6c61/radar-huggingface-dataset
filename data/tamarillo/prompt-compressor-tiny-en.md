# Tamarillo/prompt-compressor-tiny-en

## Resumen

Tamarillo/prompt-compressor-tiny-en es un modelo encoder de 32,0 M de parámetros especializado en compresión extractiva de prompts, desarrollado por Tamarillo sobre la base del encoder ModernBERT jhu-clsp/ettin-encoder-32m. Su tarea es token-classification: puntúa cada token de un contexto (pasajes RAG, salidas de herramientas de agentes, documentación) como "conservar" o "descartar", de modo que un paso posterior selecciona aproximadamente un 50 % de las palabras manteniendo intactos identificadores fijados, códigos de error y cifras.

El problema que resuelve es el coste de contexto en pipelines de recuperación aumentada y de agentes: reduce a la mitad el número de tokens de entrada (rate=0,50) con una latencia declarada de 31,0 ms en CPU para 256 tokens y un resultado de 100,0 % de supervivencia de hechos en el conjunto Agent Fact-Survival. Al ser un encoder pequeño y con licencia Apache-2.0, puede ejecutarse en CPU, en ONNX Runtime e incluso en el navegador mediante Transformers.js/WASM (61,4 MB en FP16 ONNX), lo que lo hace relevante para observabilidad de agentes y filtrado de contexto con coste casi nulo.

La versión publicada corresponde a v3 y se distribuye con pesos safetensors y exportaciones ONNX (FP32 y FP16). Solo declara soporte de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (token-classification) derivado de jhu-clsp/ettin-encoder-32m |
| Parametros totales | 32.031.746 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como especificación oficial; el ejemplo de la model card trunca a max_length=3584 y se evalúa Long-RAG-2K con entradas de 1.200-2.200 tokens |
| Tipos de cuantizacion | Exportaciones ONNX FP32 (122,4 MB) y FP16 (61,4 MB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32,0 M de parámetros, afinado desde jhu-clsp/ettin-encoder-32m para una cabeza de clasificación de tokens binaria (etiquetas conservar/descartar). La inferencia se realiza en modo eager según la model card y produce probabilidades por token que se agregan por palabra para seleccionar un porcentaje fijo de las palabras del texto original (`rate`). No se declara el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al ser un modelo de clasificación de tokens, la model card no describe preferencias ni ajuste por refuerzo.

Los datos de entrenamiento citados en la model card son el corpus propio Tamarillo/prompt-compression-corpus-2026, junto con microsoft/orca-math-word-problems-200k, qiaojin/PubMedQA, abisee/cnn_dailymail, OpenAssistant/oasst2 y CohereLabs/aya_dataset. La evaluación se plantea como compresión extractiva en siete suites, incluyendo HotpotQA, SQuAD-v2, Long-RAG-2K, GSM8K envuelto y un conjunto propio de Agent Fact-Survival. La model card destaca dos innovaciones prácticas: una interfaz `compress_prompt()` compatible con el esquema de salida de LLMLingua y sin truncado a 512 tokens, y la posibilidad de ejecución en navegador con ONNX/Transformers.js.

## Capacidades

- Compresión extractiva de contexto RAG y de registros de herramientas de agentes, seleccionando palabras mediante puntuaciones por token.
- Preservación de entidades críticas: identificadores fijados, códigos de error y números, reforzada por las opciones `force_reserve_digit`, según los ejemplos de la model card.
- Clasificación de tokens (pipeline token-classification) reutilizable para otros filtros de texto.
- Ejecución en cuatro entornos: PyTorch/Transformers, ONNX Runtime, SDK `tamarillo-guardrails[onnx]` y Transformers.js/WASM en navegador.
- Interfaz `compress_prompt()` con retorno compatible con LLMLingua (`ratio`, `saving`, `compressed_prompt`).
- Control explícito de la tasa de retención (`rate`, p. ej. 0,50 o 0,65) y de la latencia frente a la calidad.
- Capacidad multilingüe: no disponible; la model card declara únicamente inglés.
- Soporte de tool calling o de agentes como generador: no aplica, es un modelo de compresión, no de generación.

## Casos de uso

- Compresión de contextos RAG en producción: antes de enviar los pasajes recuperados al modelo generador, el compresor reduce a la mitad el número de tokens manteniendo la respuesta del lector (F1 de 0,5945 en Long-RAG-2K al rate 0,65), lo que reduce coste de entrada y latencia.
- Observabilidad de agentes: los registros de llamadas a herramientas (JSON, trazas, códigos de error) se comprimen a 0,50 sin perder hechos (supervivencia 1,0000 en n=150), útil para archivar trazas de agente dentro de límites de contexto.
- Filtrado previo en pipelines de evaluación: al ejecutarse en 31,0 ms en CPU para 256 tokens, permite comprimir cada petición sin competir por GPU con el modelo principal.
- Inferencia en el navegador: con el checkpoint ONNX FP16 de 61,4 MB integrado mediante Transformers.js, se puede comprimir contexto en el cliente en aplicaciones web o asistentes locales sin servidor de inferencia.
- Reducción de contexto en asistentes de documentación técnica: aplicable a manuales y páginas extensas donde identificadores (nombres de recursos, rutas, versiones) deben sobrevivir a la compresión.
- Preparación de datos para modelos pequeños o locales: recortar corpus de entrenamiento o de evaluación (noticias, QA biomédico, conversaciones) para ajustarse a ventanas de contexto limitadas manteniendo la información respondible.
- Control de coste en APIs de terceros: al comprimir antes de enviar al proveedor, se reduce el número de tokens facturables sin cambiar el modelo generador.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por un tercero: `verified: false` en el model-index):

| Metrica | Valor | Conjunto / condiciones |
|---|---|---|
| Media 3-Unmodified-Public-EN @ rate=0,50 | 0,6451 | HotpotQA + SQuAD-v2 + Long-RAG-2K sin modificar, inglés, n=350 |
| Media 3-Unmodified-Public-EN @ rate=0,65 | 0,6806 | Mismo conjunto, n=350 |
| Long-RAG-2K QA F1 @ rate=0,65 | 0,5945 | Pasajes de 1.200-2.200 tokens, n=80 |
| Agent Fact-Survival @ rate=0,50 | 1,0000 | Agent Fact-Survival, n=150 |
| Agent Fact-Survival @ rate=0,35 | 0,9960 | Agent Fact-Survival, n=150 |

Datos operativos declarados en la model card: latencia de 31,0 ms en CPU con 256 tokens (FP32 ONNX) y velocidad 3,8x-4,0x superior a llmlingua-2-mBERT. No se han publicado en la información disponible resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- Inferencia en CPU: el modelo funciona en CPU con ONNX Runtime; la model card declara 31,0 ms para 256 tokens con el checkpoint FP32 (122,4 MB).
- VRAM estimada: no disponible de forma explícita; con 32,0 M de parámetros, los pesos ocupan aproximadamente 122,4 MB en FP32 y 61,4 MB en FP16, por lo que el pico de memoria de inferencia es del orden de centenas de MB.
- GPU recomendadas: no disponibles; al ser un encoder pequeño, cualquier GPU consumer (por ejemplo, RTX 4090) puede ejecutarlo, aunque el caso de uso declarado es CPU y navegador.
- Cabe en GPU consumer: sí, con margen amplio, y también en CPU y en navegador (WASM).
- Opciones de despliegue: PyTorch con `transformers>=4.48.0` (`attn_implementation="eager"`), ONNX Runtime, el SDK `tamarillo-guardrails[onnx]`, Transformers.js/WASM y el Space de demostración en Hugging Face.
- Latencia y throughput: 31,0 ms en CPU para 256 tokens (FP32 ONNX, dato del autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/prompt-compressor-tiny-en | 32,0 M | No disponible; evalúa entradas de hasta ~3.584 tokens | Compresión extractiva por token-classification, inglés | Apache-2.0 | Hugging Face (safetensors + ONNX), SDK en PyPI |
| llmlingua-2-mBERT | No disponible en la información | No disponible | Compresión de prompts LLMLingua-2 basada en mBERT, multilingüe | No disponible en la información | Referenciado como línea base en la model card |
| jhu-clsp/ettin-encoder-32m | 32 M (según el nombre del modelo base) | No disponible | Encoder de propósito general | No disponible en la información | Modelo base en Hugging Face |

No se dispone de datos de benchmarks comparativos verificados frente a estas alternativas; la única comparación declarada es la velocidad 3,8x-4,0x superior a llmlingua-2-mBERT.

## Limitaciones y advertencias

- Solo inglés: la model card declara `language: en`; la compresión de textos en castellano u otros idiomas no está soportada ni evaluada.
- Riesgo de pérdida de información en respuestas: aunque la supervivencia de hechos del agente es de 0,9960 en rate=0,35, las medias de QA en conjuntos públicos bajan con tasas de compresión más agresivas (0,6451 a rate=0,50 frente a 0,6806 a rate=0,65).
- Métricas no verificadas: todos los resultados del model-index figuran con `verified: false`; corresponden a evaluación declarada por el autor, no a un harness externo.
- Limitación de contexto: la model card no publica ventana máxima oficial; el ejemplo la fija en 3.584 tokens y la evaluación llega a 2.200 tokens, pero entradas mayores no tienen garantía.
- Es un extractor, no un generador: no reescribe ni resume; elimina palabras, por lo que la calidad sintáctica del contexto comprimido puede degradarse.
- Dependencias de ejecución: el modelo requiere `transformers>=4.48.0` y modo eager en PyTorch; el uso en ONNX/WASM exige replicar el postprocesado (agregación de scores por palabra y selección por umbral) según los ejemplos.
- Licencia Apache-2.0: permite uso comercial con atribución; no se han detectado restricciones adicionales en la información disponible.
- Popularidad baja al cierre de esta ficha (153 descargas, 0 likes), por lo que la comunidad y el soporte de terceros son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-compressor-tiny-en
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/prompt-compressor-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Datasets citados: https://huggingface.co/datasets/Tamarillo/prompt-compression-corpus-2026, https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k, https://huggingface.co/datasets/qiaojin/PubMedQA, https://huggingface.co/datasets/abisee/cnn_dailymail, https://huggingface.co/datasets/OpenAssistant/oasst2, https://huggingface.co/datasets/CohereLabs/aya_dataset
