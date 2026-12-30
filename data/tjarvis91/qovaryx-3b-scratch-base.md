# tjarvis91/qovaryx-3b-scratch-base

## Resumen

`qovaryx-3b-scratch-base` es un checkpoint de investigación publicado por el usuario tjarvis91 (JE Horizon LLC) en Hugging Face. Se trata de un sustrato de inicialización aleatoria (*scratch-base*) de un decoder-only personalizado denominado `QovaryxForCausalLM` / `FinanceDecoder`, pensado como punto de partida para entrenamiento de modelos de lenguaje "from scratch" y no como modelo listo para inferencia. Según la propia model card, los pesos no han sido entrenados: requiere entrenamiento antes de poder desempeñar cualquier tarea útil.

La configuración declarada en `config.json` asciende a aproximadamente 3.000 millones de parámetros (width 2944, 32 capas, 16 cabezas de atención, FFN 7680, vocabulario de 32.000 tokens, contexto configurado de 4.096 tokens) y se distribuye junto con un tokenizador BPE. El tamaño de 6,1 GB del repositorio es coherente con pesos en precisión completa/alta en formato PyTorch (`.pt`), no con safetensors.

Su relevancia es limitada y estrictamente metodológica: sirve como referencia histórica de la familia Qovaryx Scratch-Base (existen versiones v1, v2 basada en `LlamaForCausalLM` con safetensors y v3 "Elastic"), pero no permite obtener capacidades de generación, razonamiento o código. La model card advierte explícitamente de que no se reclama ningún resultado de rendimiento y de que la etiqueta "3B" es un identificador de familia, no un benchmark.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `QovaryxForCausalLM` / `FinanceDecoder` (decoder-only, transformer) |
| Parametros totales | ~3B (derivados de la configuración: width 2944, 32 capas, FFN 7680, vocab 32.000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima configurada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.pt`), `config.json` y `tokenizer.json`; sin safetensors ni GGUF |

Otros datos de la configuración publicados: width 2944, 32 capas de decoder, 16 cabezas de atención, anchura de feed-forward 7680, tamaño de vocabulario 32.000, semilla de inicialización aleatoria 17.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención estándar y FFN, con una configuración específica (`FinanceDecoder`) y un tokenizador BPE de 32.000 tokens. El repositorio no incluye dependencias de código: la model card indica que la ruta de carga histórica requiere las clases `FinanceDecoder` y `DecoderConfig` de `bleeding_edge.model.decoder`, que no se suministran, y que esta versión no contiene los archivos de wrapper de Transformers presentes en los tres repositorios scratch-base más pequeños de la familia. Es decir, ni siquiera la carga está resuelta "out of the box".

En cuanto a entrenamiento, no ha habido ninguno: los pesos son aleatorios (`random-initialization`, semilla 17), con `n = 0` evaluaciones de tarea. No hay datos de tokens de entrenamiento, composición del dataset, RLHF, DPO ni ninguna fase de ajuste. Tampoco existe una innovación técnica destacable documentada; la model card menciona que ciertos mecanismos de arquitectura opcionales requerirían código, configuración y entrenamiento compatibles, y que su mera presencia no implica rendimiento aprendido.

## Capacidades

- No dispone de capacidades efectivas: los pesos son aleatorios y no se ha realizado entrenamiento, por lo que no genera texto coherente, no razona, no escribe código ni resuelve matemáticas.
- No hay soporte verificado de tool calling ni de function calling.
- No hay soporte verificado de agentes ni de razonamiento multi-paso.
- Multilingüismo: no disponible (el campo `language` declara únicamente `en`).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Lo único utilizable es el artefacto como punto de partida para inicializar experimentos propios de preentrenamiento, junto con el tokenizador BPE.

## Casos de uso

- Arranque de experimentos de preentrenamiento desde cero: sirve como configuración de referencia para reproducir estudios de escalado con un decoder de ~3B, reutilizando `config.json` y `tokenizer.json` como plantilla.
- Investigación en inicializaciones aleatorias: permite comparar inicializaciones (por ejemplo, variar la semilla sobre la semilla 17 declarada) y medir estabilidad de entrenamiento temprana en currículos de datos.
- Análisis de la compatibilidad de código: útil para validar la carga de `FinanceDecoder`/`DecoderConfig` y detectar dependencias faltantes antes de escalar a un entrenamiento real; la model card avisa de que el binario compilado de Q-Office-Suite no aporta el paquete de código Python.
- Referencia histórica de la familia Qovaryx Scratch-Base: para documentar la evolución de la familia (v1 custom, v2 con `LlamaForCausalLM` y safetensors, v3 Elastic con 9 modos) y decidir si conviene migrar a v2 o v3 antes de entrenar.
- Estudio de costes de infraestructura: el tamaño en disco (6,1 GB) y la configuración (4.096 de contexto) permiten estimar presupuesto de VRAM y throughput para un entrenamiento de ~3B antes de invertir horas de cómputo.
- Comparación de tokenizadores BPE: se puede evaluar el vocabulario de 32.000 tokens frente a otros tokenizadores de modelos de tamaño comparable para medir eficiencia de compresión de texto en inglés.

## Benchmarks y rendimiento

El campo `model-index` publica una entrada sin resultados (`"results": []`), y la model card declara explícitamente `n = 0` evaluaciones y que no se reclama ningún resultado de rendimiento de tarea. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa, un ~3B en fp32 ronda ~12 GB de pesos; en fp16/bf16 ~6 GB; en cuantización de 4 bits ~1,5-2 GB. Estas cifras son estimaciones genéricas basadas en el tamaño de parámetros, no datos del autor.
- GPU recomendadas: no disponible. Por tamaño, un ~3B en fp16/bf16 se ajusta en una RTX 4090 (24 GB) y en GPUs de centro de datos (A100, H100) con margen amplio; no se ha verificado compatibilidad.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 8-24 GB en bf16 (estimación orientativa), sujeta a necesidad de contexto 4.096 y de overhead; no hay confirmación por parte del autor.
- Opciones de despliegue: no disponible. La model card no lista vLLM, llama.cpp, Ollama ni TGI; de hecho advierte de que la carga requiere código Python externo (`bleeding_edge.model.decoder`) no incluido y de que la ruta de carga no está resuelta en esta versión. Además, el campo `inference: false` de la metadata desactiva la inferencia directa en el hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| qovaryx-3b-scratch-base (v1) | ~3B (config) | 4.096 | sin consumo (pesos aleatorios) | Apache-2.0 | Pesos aleatorios en `.pt`, código no incluido |
| qovaryx-3b-scratch-base-v2 | ~3B | no disponible | sin consumo (pesos aleatorios) | Apache-2.0 | Wrapper estándar `LlamaForCausalLM`, safetensors |
| qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental | ~3B | no disponible | no disponible ("Experimental") | Apache-2.0 | 9 modos, experimental |
| qovaryx-1b-scratch-base | ~1B | no disponible | sin consumo (pesos aleatorios) | Apache-2.0 | Hermano de escala menor en la misma familia |

No se han proporcionado comparativas frente a modelos entrenados de terceros con tamaños similares, por lo que no se disponen métricas comparables.

## Limitaciones y advertencias

- Los pesos son aleatorios: cualquier texto generado no tiene sentido; no apto para uso en producción, demos ni despliegue real.
- No existe evaluación de tarea (`n = 0`); la documentación no aporta intervalos de confianza ni benchmarks.
- Requiere código no incluido (`FinanceDecoder` y `DecoderConfig` de `bleeding_edge.model.decoder`); el binario compilado de Q-Office-Suite no aporta ese paquete Python.
- A diferencia de los scratch-base más pequeños, este repositorio no incluye wrapper de Transformers, lo que complica la carga estándar con la librería.
- La model card afirma explícitamente que no hay relación con el producto Qovaryx 3.1.22.0 de Microsoft Store (rebalanceador ETF determinista), y que etiquetas como "classification" o nombres con "finance" no implican señal de trading.
- Licencia Apache-2.0: permite uso comercial de los artefactos y código siempre que se respete la atribución y los términos; aun así, la model card recomienda revisar por separado el código suministrado y cualquier dato de terceros o dependencia usados en el entrenamiento.
- Los resultados de especialistas *Q-** entrenados por la familia no se pueden atribuir a este checkpoint; la model card advierte de que la existencia de un scratch-base no demuestra que un especialista concreto se entrenase a partir de estos pesos.
- Sesgos y alucinaciones: no aplica, al no haber entrenamiento; el modelo no ha aprendido representación lingüística alguna.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- Revisión archivada: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base/tree/a30616978d5cc9ea0aa834b51357873f0d23516e
- Siguiente versión (v2): https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2
- Variante experimental v3: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental
- Colección de investigación en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Papers de JE Horizon: https://jehorizon.com/research/
- Resúmenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas públicas de investigación: https://github.com/thron-j/qovaryx-ai-research
- Producto Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Barra de preparación para trading: https://jehorizon.com/research/trading-readiness-bar/
- Registro de autoridad de canales: https://jehorizon.com/status/
- Información corporativa: https://jehorizon.com/llms.txt
- Discord de la comunidad (enlace referenciado en la model card como `je-horizon-discord`; URL no disponible en la información proporcionada)
