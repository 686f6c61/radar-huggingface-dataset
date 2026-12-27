# Renesas/SmolLM3-3B-GGUF

## Resumen

SmolLM3-3B-GGUF es la adaptación para NPU del modelo SmolLM3-3B de HuggingFaceTB, publicada por Renesas para ejecutarse en la NPU NPX6 del SoC Renesas R-Car X5H mediante el SDK NPX_Toolkit, un fork de llama.cpp con backend de NPU. No es un modelo nuevo: los pesos derivan del SmolLM3-3B original (3.075.098.624 parámetros) en formato GGUF, y el repositorio aloja una cuantización W8A8 (Q8_0 con escala por fila) generada a partir del GGUF FP16 de `ggml-org`.

El interés del repositorio es la medición en hardware: Renesas publica throughput real en una instancia NPX6 (12 núcleos a 1066 MHz, batch 1), con 8,99 tok/s en decodificación y 505 tok/s de prefill en FP16, y 13,1 tok/s de decodificación con W8A8. Esto permite evaluar si un LLM de 3B es viable en el SoC sin GPU discreta, con el penalización de precisión cuantificada mediante divergencia KL frente a CPU en F32.

La licencia es Apache 2.0, heredada del modelo base, y los pesos se distribuyen como GGUF para llama.cpp y el NPX_Toolkit. Es relevante para desarrolladores de sistemas embebidos y automoción que necesitan inferencia local en Renesas R-Car Gen5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base SmolLM3-3B es un transformer; la model card no detalla la arquitectura) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecución usan `-c 4096` y se miden casos con 2048 tokens en caché |
| Tipos de cuantizacion | FP16 (GGUF de `ggml-org`) y W8A8 Q8_0 con escala por fila (`--q8-0-row-scale`, `ffn_down` en FP16); cuantización dinámica al cargar con `NPX_W8A8=1` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`SmolLM3-f16.gguf`, `w8a8/SmolLM3-Q8_0-rowscale.gguf`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento: la model card se limita a describir el empaquetado para NPU y las mediciones. Los pesos provienen de [HuggingFaceTB/SmolLM3-3B](https://huggingface.co/HuggingFaceTB/SmolLM3-3B), de 3.075.098.624 parámetros según los metadatos del Hub; los detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada y deben consultarse en la model card del modelo base.

La particularidad técnica está en el despliegue: el binario W8A8 se construye con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, es decir, pesos en enteros de 8 bits con una escala por fila y la proyección `ffn_down` mantenida en FP16 para limitar la pérdida de precisión. La decodificación usa la instancia NPX6 de la NPU (12 núcleos a 1066 MHz, batch 1) con flags `-at f16 -fa on -t 4 --no-mmap` y `NPX_MEMORY_MB=18432`. La fidelidad se valida con `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 x 256 tokens, y se reporta además el porcentaje de tokens con el mismo top-1.

## Capacidades

- Generación de texto conversacional: la etiqueta del pipeline es text-generation y el tag `conversational` está presente en los metadatos del Hub.
- Ejecución en llama.cpp con las herramientas estándar del ecosistema: `llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench` y `llama-quantize`.
- Inferencia en la NPU NPX6 del Renesas R-Car X5H mediante NPX_Toolkit 1.0-rc5 (xOS v4.32, R-Car X5x Gen5).
- Soporte de contexto de hasta 4096 tokens según los comandos de ejemplo (`-c 4096`).
- Capacidades adicionales de SmolLM3-3B (razonamiento, código, matemáticas, tool calling, multilingüismo) no están documentadas en la model card de este repositorio: no disponible.
- No se menciona modo de razonamiento explícito ni etiquetas think en la documentación proporcionada.

## Casos de uso

- Asistente integrado en cabina o HMI: el modelo corre en la NPU del R-Car X5H sin GPU discreta, con 8,99–13,1 tok/s de decodificación, suficiente para respuestas conversacionales en un vehículo con interfaz de voz.
- Generación de resúmenes de documentos locales en el SoC: el prefill de 505 tok/s (FP16) sobre prompts de 512 tokens permite procesar textos cortos y generar un resumen en el propio dispositivo sin salida a la nube.
- Clasificación y extracción de campos de texto: el modelo puede servir respuestas estructuradas a consultas sobre logs o informes del vehículo, procesando cada consulta en menos de un segundo gracias al prefill de 456–505 tok/s.
- Chat de operador con API compatible con OpenAI: `llama-server` del NPX_Toolkit expone el modelo en la red local del vehículo o de la plataforma empotrada, de modo que herramientas existentes que hablan OpenAI no requieren cambios de cliente.
- Benchmark comparativo entre modelos en el Renesas AI Dashboard: sirve como referencia de rendimiento del SoC frente a otros modelos empaquetados por Renesas, con la métrica de divergencia KL como control de calidad.
- Despliegue en prototipos de automatización del hogar con hub local: un 3B con ventana de 4096 tokens permite asistencia conversacional en un dispositivo con NPU de baja potencia, con licencia Apache 2.0 sin restricción comercial.

## Benchmarks y rendimiento

Rendimiento medido por Renesas en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con `llama-bench` (pp512 y tg64):

| SDK | Precision | Decode (tok/s) | Prefill 512 tokens (tok/s) | Prefill con 2048 en cache (tok/s) | Decode con 2048 en cache (tok/s) | KL vs CPU F32 | Mismo top token |
|---|---|---:|---:|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 8,99 | 505 | 372 | 6,80 | 0,00024 | 99,3% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 13,1 | 456 | 348 | 8,90 | 0,018 | 92,4% |

La fidelidad se evalúa con `llama-perplexity --kl-divergence` frente a la ejecución en CPU en F32 sobre 6 x 256 tokens. Además, la comparación directa del archivo W8A8 del repositorio frente a la cuantización dinámica `NPX_W8A8=1` indica una perplejidad igual o inferior en un 2% o menos.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Plataforma de destino: Renesas R-Car X5H con NPU NPX6 (12 núcleos a 1066 MHz), xOS v4.32, con el driver de NPU cargado.
- Memoria: los comandos de referencia reservan `NPX_MEMORY_MB=18432`, es decir, 18 GiB de espacio de memoria para el modelo.
- Tamaño del repositorio: 4,0 GB (incluye el GGUF W8A8; el FP16 se descarga de `ggml-org/SmolLM3-3B-GGUF`).
- GPU recomendadas: no aplica; el desarrollo y la validación publicados son para NPU. No se publican cifras para A100, H100 ni RTX 4090.
- Despliegue: NPX_Toolkit 1.0-rc5 (`start-llama-cli.sh`, `start-llama-bench.sh`, `llama-server`). No se documentan instrucciones para vLLM, Ollama ni TGI.
- Throughput y latencia: 8,99 tok/s (FP16) y 13,1 tok/s (W8A8) en decodificación con batch 1; prefill de 505 y 456 tok/s respectivamente sobre 512 tokens. Con 2048 tokens en caché, la decodificación baja a 6,80 y 8,90 tok/s.
- Uso de flags: cuantización de activaciones y pesos con `NPX_W8A8=1`, `-at f16`, `-fa on`, `-t 4`, `-c 4096` y `--no-mmap`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / destino | Decode | Contexto | Licencia |
|---|---|---:|---:|---:|---|
| Renesas/SmolLM3-3B-GGUF (W8A8) | 3,075B | GGUF para NPX6 del R-Car X5H | 13,1 tok/s (2k en cache: 8,90) | 4096 en ejemplos | Apache 2.0 |
| Renesas/SmolLM3-3B-GGUF (FP16) | 3,075B | GGUF para NPX6 del R-Car X5H | 8,99 tok/s (2k en cache: 6,80) | 4096 en ejemplos | Apache 2.0 |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3,075B | safetensors, ejecución en GPU/CPU estándar | no disponible en esta ficha | no disponible | Apache 2.0 |
| ggml-org/SmolLM3-3B-GGUF | 3,075B | GGUF para llama.cpp en CPU/GPU | no disponible en esta ficha | no disponible | Apache 2.0 |

La comparativa con terceros modelos de 3B (Qwen2.5-3B, Llama 3.2 3B, Gemma 3 4B) no está disponible en la información proporcionada: no hay mediciones con el NPX6 ni benchmarks de calidad.

## Limitaciones y advertencias

- Dependencia de hardware: el paquete está pensado para la NPU NPX6 del R-Car X5H con xOS v4.32 y el driver de NPU cargado; no es un GGUF genérico validado en otras plataformas.
- SDK bajo acceso restringido: `npx-llm-b001-1.0-rc5.tgz` se descarga desde el portal seguro de Renesas con login myRenesas, lo que condiciona la reproducibilidad.
- Versión preliminar del SDK: el identificador es `1.0-rc5`, una release candidate sujeta a cambios.
- Pérdida de precisión con W8A8: la divergencia KL sube de 0,00024 a 0,018 y el porcentaje de coincidencia del top-1 baja del 99,3% al 92,4%; el ahorro de velocidad implica un cambio en las distribuciones de salida.
- Riesgo de alucinación: inherente a un modelo de 3B; la model card no documenta mitigaciones ni evaluaciones de factualidad.
- Sesgos e idiomas: no se publica información sobre sesgos ni sobre idiomas soportados; no conviene asumir cobertura multilingüe sin verificarla en el modelo base.
- Rendimiento limitado: entre 6,80 y 13,1 tok/s en decodificación con batch 1, lo que descarta usos interactivos de alta concurrencia o generaciones largas en tiempo real.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligación de conservar el aviso de licencia y las patentes quedan cubiertas; no hay cláusula de uso responsable adicional en la documentación proporcionada.
- Datos no verificados: no hay resultados de benchmarks de calidad ni comparativas con modelos de 3B alternativos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/SmolLM3-3B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- GGUF FP16 de referencia: https://huggingface.co/ggml-org/SmolLM3-3B-GGUF/blob/4965cb60b150737b68a0408c36aeefb65078f894/SmolLM3-f16.gguf
- NPX_Toolkit Space: https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Documentación de introducción: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro de SDK (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
