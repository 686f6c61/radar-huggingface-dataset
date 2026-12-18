# shadowpa0327/NemoChonk-Nano-95B-A7B-W3-GPTQ

## Resumen

NemoChonk-Nano-95B-A7B-W3-GPTQ es un contenedor de pesos cuantizados a 3 bits (formato W3 de sharar) para el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, tambien conocido como Mistral 5 Nano Preview. Lo publica el usuario shadowpa0327 en Hugging Face. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 95,2B parametros totales y 6,7B parametros activos por token.

Este repositorio no es un checkpoint ejecutable de forma autonoma: contiene unicamente los tensores W3 de 249 matrices (93,18B parametros, el 97,9% de los parametros de texto del modelo base), mientras que el resto de tensores (expertos compartidos, FFN densas, router, indexador de atencion dispersa, embeddings, encoder de vision) provienen del checkpoint base en la revision `9cd610c`. Para ejecutarlo hace falta un motor de inferencia con kernel W3 nativo.

Su relevancia radica en la reduccion de huella de memoria: el checkpoint completo pasa de unos 58,9 GiB (63,3 GB) a unos 44,3 GiB (47,5 GB) estimados, con una degradacion medida de aproximadamente 1,5 puntos porcentuales en GPQA Diamond y 0,7 puntos en LiveCodeBench v6 respecto a la version stock, segun simulacion exacta de pesos en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion sparse-MQA y mezclador GDP (40 bloques decodificadores, 28 capas MoE) |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3 (3 bits, codebooks E4M3 de 8 niveles, escala E4M3 por cada 32 pesos, multiplicador FP32 por fila); formato almacenado a 4,25 + 32/K bits por peso por empaquetado de nibbles |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (41 archivos, 747 tensores, 49,8 GB / 46,4 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 bloques decodificadores. Los expertos enrutados (28 capas MoE x 512 expertos, matrices w1 [4096, 768] y w2 [768, 4096]) operan en un espacio latente de 768 dimensiones con activacion ReLU al cuadrado con recorte, y suman 90,19B parametros. Las proyecciones del mezclador GDP (wq, wk, wv, wo_gate, wo) ocupan 32 capas y 1,96B parametros; la atencion sparse-MQA aparece en 8 capas con 0,21B parametros. El LM head tiene 0,81B parametros con vocabulario de 262.144 tokens.

La cuantizacion W3 sigue la receta de sharar para Nemotron y cubre los expertos enrutados (codebook por experto), las proyecciones GDP, las proyecciones de atencion sparse-MQA y el LM head: 249 tensores y 93,18B parametros. Los expertos compartidos (0,70B) y las FFN densas de las subcapas 1, 3, 69 y 71 (0,30B) permanecen en MXFP8 sin modificar. Las proyecciones latentes conservan los pesos BF16 del base pero se sirven en MXFP8 en la configuracion evaluada. El proceso de calibracion uso 1.064 muestras del dataset shadowpa0327/NemoChonk-Nano-QAD-SelfOutputs. La model card no detalla el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de alto esfuerzo (la evaluacion de GPQA Diamond se realiza en modo "high effort").
- Generacion y resolucion de codigo, evaluada con LiveCodeBench v6.
- Razonamiento matematico competitivo, evaluado con HMMT (febrero 2025, febrero 2026 y noviembre 2025).
- Capacidades multimodales: el modelo base incluye un encoder de vision (no cuantizado en este repositorio).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido ("high effort") documentado en la evaluacion de GPQA Diamond.
- Cabeza MTP (multi-token prediction) presente en el modelo base, no cuantizada.

## Casos de uso

- Inferencia de razonamiento cientifico en GPQA Diamond: el checkpoint mantiene 88,9 puntos frente a 90,2 del stock, por lo que es adecuado para pipelines de evaluacion o generacion de respuestas tecnicas donde se prioriza ahorrar unos 15 GB de memoria a cambio de 1,5 puntos.
- Generacion de codigo en produccion: LiveCodeBench v6 cae solo 0,7 puntos (84,4 frente a 84,8), lo que permite usar el modelo en asistentes de codigo con requisitos de memoria mas estrictos que el checkpoint original.
- Resolucion de problemas matematicos competitivos: los resultados HMMT (99,6 / 93,9 / 98,8) se mantienen muy cerca del stock (99,8 / 94,7 / 99,6), util para tutoria o generacion de problemas con verificacion posterior.
- Despliegue en servidores con VRAM limitada: al pasar de 58,9 GiB a 44,3 GiB estimados, el modelo cabe en configuraciones de GPU unica de 48 GB (por ejemplo, A6000 o L40S) que no admitirian el checkpoint stock.
- Investigacion sobre cuantizacion de MoE: el repositorio incluye manifest.json con codebooks por tensor, estadisticas de calibracion, report.json con errores por grupo y w3_format.py como lector de referencia en PyTorch, lo que lo convierte en material para estudiar tecnicas de cuantizacion QAD (quantization-aware distillation) sobre modelos MoE.
- Experimentacion con kernels W3: al ser un contenedor de pesos con especificacion de formato documentada, sirve como banco de pruebas para desarrollar o validar kernels de decodificacion a 3 bits en motores de inferencia.
- Evaluacion de fidelidad de cuantizacion: las metricas KL (0,0598 frente a 0,0004 de ruido) y la concordancia top-1 (90,81%) permiten usar el checkpoint como referencia para comparar nuevas tecnicas de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Stock release | Este checkpoint (W3 + latentes MXFP8) |
|---|---|---|
| KL(stock ‖ variante), 244.272 posiciones retenidas | 0,0004 (suelo de ruido) | 0,0598 |
| Concordancia top-1 con stock | 99,51% | 90,81% |
| GPQA Diamond (high effort) | 90,2 | 88,9 (-1,5 pp, IC 95% [-3,3, +0,4]) |
| LiveCodeBench v6 (175 problemas) | 84,8 | 84,4 (-0,7 pp, IC 95% [-3,0, +1,5]) |
| HMMT Feb 2025 / Feb 2026 / Nov 2025 | 99,8 / 94,7 / 99,6 | 99,6 / 93,9 / 98,8 |
| Bytes de pesos, checkpoint completo almacenado (estimacion) | 58,9 GiB (63,3 GB) | 44,3 GiB (47,5 GB) |

Los numeros proceden de una simulacion exacta de pesos en vLLM, no de un kernel W3 nativo, segun indica la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 44,3 GiB (47,5 GB) para el checkpoint completo en W3 segun la estimacion del autor; el repositorio ocupa 49,8 GB (46,4 GiB) en disco por el empaquetado de nibbles.
- GPU recomendadas: no especificadas en la model card; por tamano, encajan GPU de 48 GB o mas (A6000, L40S, A100 80GB, H100). No cabe en GPU de consumo de 24 GB sin cuantizacion adicional no documentada.
- Cabe en GPU de consumo: no disponible con los datos proporcionados.
- Opciones de despliegue: requiere un motor de inferencia con kernel W3; la evaluacion se hizo mediante simulacion exacta de pesos en vLLM. El autor incluye w3_format.py como lector de referencia en PyTorch puro para reconstruir el checkpoint completo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-W3-GPTQ (este) | 95,2B / 6,7B | no disponible | GPQA 88,9; LCB v6 84,4; HMMT 99,6/93,9/98,8 | mistral-5-ecosystem-open-weight-license | Hugging Face (contenedor de pesos, requiere base y kernel W3) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (stock) | 95,2B / 6,7B | no disponible | GPQA 90,2; LCB v6 84,8; HMMT 99,8/94,7/99,6 | mistral-5-ecosystem-open-weight-license | Hugging Face (checkpoint completo, revision 9cd610c) |
| Alternativas de terceros de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es frente al checkpoint stock del mismo modelo base, con las cifras de la seccion de benchmarks.

## Limitaciones y advertencias

- No es un checkpoint ejecutable: solo contiene los tensores W3; el resto debe cargarse del modelo base en la revision `9cd610c`, y se necesita un motor con kernel W3 nativo.
- Las metricas publicadas provienen de una simulacion exacta de pesos en vLLM, no de un kernel W3 nativo; el rendimiento real puede diferir.
- Degradacion medible frente al stock: KL de 0,0598 (frente a 0,0004 de ruido), concordancia top-1 del 90,81% y caidas de hasta 1,5 pp en GPQA Diamond.
- El archivo de calibracion original no se incluye; debe reconstruirse a partir de calib_set_ids.json.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; aplican las advertencias habituales de un modelo de razonamiento cuantizado.
- Idiomas soportados y longitud de contexto: no disponibles.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license impone condiciones que deben revisarse en LICENSE-Mistral5.md antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 18 de diciembre de 2026; se trata de una publicacion reciente y sin validacion comunitaria.
- El pipeline no esta declarado en la ficha de Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shadowpa0327/NemoChonk-Nano-95B-A7B-W3-GPTQ
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Dataset de calibracion: https://huggingface.co/datasets/shadowpa0327/NemoChonk-Nano-QAD-SelfOutputs
- Licencia: https://huggingface.co/shadowpa0327/NemoChonk-Nano-95B-A7B-W3-GPTQ/blob/main/LICENSE-Mistral5.md
- Paper referenciado en los tags (arxiv:2210.17323): https://arxiv.org/abs/2210.17323
