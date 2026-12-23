# Sinensis/NemoChonk-Nano-95B-A7B-Preview-Derisked-MXFP4-W8A8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Derisked-MXFP4-W8A8 es una cuantización de solo texto del modelo Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, a su vez un fine-tune de mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario Sinensis en Hugging Face y su objetivo es reducir el peso del checkpoint de 58,94 GiB a 53,246 GiB para poder servirlo en dos tarjetas RTX 3090 (48 GiB de VRAM en total) manteniendo una calidad muy cercana al modelo original sin cuantizar.

El modelo es un transformer de tipo Mixture of Experts (MoE) con 95B de parámetros totales y 7B activos por token, con una ventana de contexto de 1.048.576 tokens. La receta de cuantización combina expertos enrutados en MXFP4 (copiados byte a byte del modelo fuente), 221 módulos lineales en W8A8 INT8 con SmoothQuant y redondeo GPTQ, y la eliminación de la torre de visión, por lo que el checkpoint resultante es únicamente de texto.

Su relevancia radica en que demuestra que un modelo MoE de 95B con contexto de más de un millón de tokens puede desplegarse en hardware consumer de gama alta (dos RTX 3090) con una degradación de calidad medida muy baja: divergencia KL media de 0,0024 frente al modelo sin cuantizar y un 97,9 % de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con bloques de atención GDP y DSA, más capa MTP |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), W8A8 INT8 con SmoothQuant y GPTQ (221 módulos lineales), BF16/FP32 para el resto |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (12 shards de hasta 4,5 GiB, 60.694 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 95B de parámetros totales y 7B activos. La arquitectura incluye 28 capas MoE en el tronco más una capa MTP (multi-token prediction) que predice el token siguiente al siguiente. La atención combina 32 bloques GDP y 8 bloques DSA, con indexadores DSA y parámetros de convolución y decaimiento. Los expertos enrutados están empaquetados en MXFP4 (59.392 tensores, 46,22 GiB) y se han copiado byte a byte del modelo fuente sin recuantizar.

La cuantización afecta a 221 módulos lineales: las proyecciones `wq`, `wk`, `wv`, `wo_gate` y `wo` de los 32 bloques GDP, las proyecciones `wq`, `wk`, `wv` de los 8 bloques DSA, las entradas de las feed-forward (4 `ffn.ffn.w1` densas y 28 `shared_experts.w1`) y 5 módulos de `mtp_layers.0`. Se aplican pliegues SmoothQuant con escalas potencia de dos (exactas en BF16) y redondeo GPTQ. Embebidos, LM head, routers, indexadores DSA, `wo` de DSA, todos los `w2` y las proyecciones down/up de expertos permanecen en BF16. La torre de visión se ha eliminado por completo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo solo texto (la torre de visión está eliminada).
- Razonamiento y matemáticas, heredados del modelo base Mistral MoE.
- Generación de código, con buen rendimiento medido en codeparrot-clean-valid (perplejidad 2,856 → 2,857 tras cuantizar).
- Ventana de contexto de 1.048.576 tokens, con caché KV de 8 bits de 1,30M tokens que cabe entera en VRAM en el setup de dos RTX 3090.
- Cabeza MTP (predicción del token siguiente al siguiente), aunque el setup de serving del repositorio no la utiliza.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el historial completo de la conversación en la caché KV sin truncar.
- Análisis de documentos extensos: con más de un millón de tokens de contexto, puede procesar libros completos, expedientes o bases de código enteras en una sola pasada; la model card reporta que respondió correctamente a un prompt de 911k tokens.
- Generación de código en producción: el checkpoint mantiene una perplejidad casi idéntica al original en código (2,856 → 2,857), por lo que es adecuado para autocompletado y generación de código en pipelines de CI/CD desplegados en hardware consumer.
- Despliegue en infraestructura propia con GPUs consumer: al caber en dos RTX 3090 (48 GiB), permite servir un MoE de 95B en entornos sin acceso a A100/H100, con unos 39 tokens/s de decodificación.
- Procesamiento de código y texto web a gran escala: los datos de evaluación en C4 y codeparrot muestran una degradación mínima (KL media 0,00202 en C4 y 0,00251 en código), lo que lo hace apto para tareas de generación y resumen por lotes.
- Investigación sobre cuantización de MoE: el checkpoint sirve como referencia reproducible para estudiar el impacto de MXFP4 + W8A8 INT8 en modelos MoE, con métricas detalladas de KL por fuente de datos y comparación con el motor vLLM real.
- Evaluación de modelos base para fine-tuning: al ser un checkpoint "derisked" y cuantizado, puede usarse como punto de partida para experimentos de ajuste fino en entornos con VRAM limitada.

## Benchmarks y rendimiento

Calidad de la cuantización medida sobre 24 secuencias de 512 tokens (12.264 posiciones predichas), 8 de wikitext-103 test, 8 de C4 validation y 8 de codeparrot-clean-valid, comparando contra el modelo fuente sin cuantizar en FP32:

| Metrica | Este checkpoint | Beling86 card (modelo base, sus propios datos) |
|---|---|---|
| KL media (± SEM) | 0,002355 ± 0,000082 | 0,003225 ± 0,000125 |
| KL mediana | 0,000836 | 0,000704 |
| KL P90 / P95 / P99 | 0,00512 / 0,00855 / 0,02309 | 0,00723 / 0,01226 / 0,03121 |
| Acuerdo top-1 | 97,88 % | 98,12 % |
| Perplejidad, referencia → cuantizado | 5,7461 → 5,7508 | 3,687 → 3,684 |

Desglose por fuente de datos:

| Fuente | KL media | KL mediana | Acuerdo top-1 | Perplejidad, referencia → cuantizado |
|---|---|---|---|---|
| Prosa (wikitext-103) | 0,00253 | 0,00100 | 97,60 % | 6,159 → 6,167 |
| Web (C4) | 0,00202 | 0,00107 | 97,55 % | 10,787 → 10,795 |
| Código (codeparrot) | 0,00251 | 0,00024 | 98,48 % | 2,856 → 2,857 |

Verificación en el motor real (vLLM sobre dos RTX 3090, solo top-20 log-probabilities por posición):

| | Perplejidad | Acuerdo top-1 con la ejecución BF16 |
|---|---|---|
| Fuente sin cuantizar, vLLM | 5,7474 | — |
| Fuente sin cuantizar, vLLM, segunda ejecución | 5,7498 | 98,59 % |
| Este checkpoint, vLLM | 5,7515 | 97,57 % |

La perplejidad del motor coincide con la referencia CPU en un margen del 0,03 %. El motor no es bit-reproducible entre ejecuciones en este setup, por lo que el 97,57 % incluye ese ruido.

Cabeza MTP: con tronco y capa MTP cuantizados, KL media 0,0114 y acuerdo top-1 del 95,78 % (perplejidad 21,25 → 21,21). Cuantizar solo la capa MTP cuesta 0,00044 de KL media; el resto se hereda del tronco.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 53,246 GiB en 12 shards; el setup de referencia ocupa 48 GiB de VRAM en total (dos RTX 3090), incluyendo una caché KV de 8 bits de 1,30M tokens.
- GPU recomendadas: dos RTX 3090 (48 GiB en total) es el setup validado en la model card.
- Cabe en GPU consumer: sí, en dos RTX 3090. No se indica compatibilidad con una sola GPU consumer.
- Opciones de despliegue: vLLM (librería declarada, `library_name: vllm`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: unos 39 tokens/s de decodificación en el setup de dos RTX 3090.
- Compatibilidad de arquitectura: los tags incluyen `sm80` y `ampere`, indicando soporte para GPUs Ampere.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sinensis/NemoChonk-Nano-95B-A7B-Preview-Derisked-MXFP4-W8A8 | 95B totales / 7B activos | 1.048.576 | MXFP4 + W8A8 INT8 | mistral-5-ecosystem-open-weight-license | Hugging Face, 33 descargas |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B totales / 7B activos | no disponible | BF16 (fuente) | no disponible | Hugging Face |
| Beling86/NemoChonk-Nano-95B-A7B-MXFP4-W8A8 | 95B totales / 7B activos | no disponible | MXFP4 + W8A8 INT8 | no disponible | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | BF16 | no disponible | Hugging Face |

La comparativa se limita a los modelos de la misma familia NemoChonk citados en la model card; no se dispone de datos de benchmarks estándar para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Solo texto: la torre de visión ha sido eliminada, por lo que no admite entradas de imagen.
- El checkpoint es una cuantización: aunque la degradación medida es baja (KL media 0,0024), existe una pérdida de calidad respecto al modelo sin cuantizar, mayor en la cola de la distribución (KL P99 de 0,02309).
- La cabeza MTP presenta una degradación mayor (KL media 0,0114), y el setup de serving del repositorio no la utiliza.
- El motor vLLM no es bit-reproducible entre ejecuciones en este setup, lo que introduce ruido en las métricas medidas en producción.
- Licencia `mistral-5-ecosystem-open-weight-license` (license: other): es necesario revisar el archivo LICENSE.md para conocer las restricciones de uso comercial antes de desplegar en producción.
- Idiomas soportados no disponibles en la información proporcionada; no se puede garantizar el rendimiento multilingüe.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- El modelo base es un "Preview" y un fine-tune "Derisked", por lo que su comportamiento en producción puede diferir del modelo Mistral original.
- El repositorio tiene solo 33 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Sinensis/NemoChonk-Nano-95B-A7B-Preview-Derisked-MXFP4-W8A8
- Modelo base: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Checkpoint de referencia de la receta: https://huggingface.co/Beling86/NemoChonk-Nano-95B-A7B-MXFP4-W8A8
- Modelo original Mistral: mistralai/NemoChonk-Nano-95B-A7B-Preview (referenciado en la model card, sin URL explícita)
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE.md en el repositorio del modelo
