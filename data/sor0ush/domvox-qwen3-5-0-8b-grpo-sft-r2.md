# Sor0ush/domvox-qwen3.5-0.8b-grpo-sft-r2

## Resumen
domvox Qwen3.5-0.8B GRPO es un ajuste fino supervisado (SFT) seguido de GRPO del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario Sor0ush. Su objetivo es la narracion de contenido estructurado en formato de lectura en voz alta ("Read-Aloud"): convierte tablas HTML y expresiones matematicas KaTeX/MathML en prosa hablada natural, manteniendo coherencia numerica y claridad.

El modelo se distribuye en dos formatos: un ONNX cuantizado en q4 (unos 667 MB) ejecutable en navegador con Transformers.js v4 sobre WebGPU o WASM CPU, y el `model.safetensors` completo en BF16 (unos 1,75 GB) compatible con `transformers` y `vllm`. Con 873.438.784 parametros, es un modelo pequeno disenado para ejecucion local y en cliente.

Es relevante porque demuestra una pipeline reciente de RL (GRPO con LoRA) aplicada a una tarea especializada de accesibilidad y lectura asistida, con evaluacion propia (benchmark T-19) y una lectura del rendimiento notablemente superior al modelo base (del 18 % al ~73 % de tasa de acierto en claridad hablada), todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (etiqueta `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (completo) y ONNX q4 (unspecified de otros) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y ONNX (`onnx`, q4, grafo dividido) |
| Pipeline | text-generation (`image-text-to-text` como tag adicional) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamano del repositorio | 6,9 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B y se somete a un proceso de ajuste en dos etapas: primero SFT y despues GRPO (Group Relative Policy Optimization) implementado con la libreria TRL. La configuracion de GRPO registrada en la model card es: `init=sft`, `train=lora(r=32, a=64)`, `lr=2.0e-5`, `beta=0.015`, `temp=0.9`, `G=8`, `steps=205/220 (ep=1.86)`, con recompensa `bold`. La rama `main` promovida corresponde a `epoch-1`; se conservan las ramas incrementales `epoch-1` y `stopped-s205`. La semilla aleatoria es 56723787.

La recompensa optimizada combina una metrica de claridad hablada (juzgada por un modelo calibrado `DeepSeek-V4.1-Flash`) con un verificador deterministico de paridad numerica (`numeric_parity`), de modo que la generacion debe ser a la vez comprensible al oido y numericamente fiel al contenido original. El benchmark de evaluacion es `Sor0ush/domvox-grpo-benchmark`, con un conjunto held-out de 185 casos.

## Capacidades
- Generacion de texto orientada a narracion hablada de contenido estructurado.
- Conversion de tablas HTML a prosa hablada respetando los datos numericos.
- Conversion de expresiones matematicas KaTeX/MathML a prosa o formulacion hablada.
- Verificacion de paridad numerica: el entrenamiento penaliza/recompensa la exactitud de cifras.
- Ejecucion en navegador (WebGPU y WASM CPU) mediante Transformers.js v4, sin requerir `shader-f16`.
- Compatibilidad con `transformers` y `vllm` en servidor.
- Uso conversacional y de generacion de texto en general (pipeline `text-generation`).
- No hay informacion sobre tool calling, modo de pensamiento o capacidades multimodales mas alla de la etiqueta `image-text-to-text` (no detallada en la card).

## Casos de uso
- Lectura en voz alta de paginas web: el modelo procesa tablas HTML extraidas y produce prosa natural que un TTS lee correctamente, evitando la vocalizacion literal de celdas y separadores.
- Accesibilidad para personas con discapacidad visual: integrado en un lector de pantalla o extension, convierte tablas complejas y formulas en descripciones habladas comprensibles en tiempo real, ejecutandose en el propio navegador con ONNX q4.
- Narracion de articulos cientificos o educativos: transforma formulas KaTeX/MathML en explicaciones habladas sin perder las cifras correctas, dado el enfasis en `numeric_parity`.
- Conversion de informes financieros o de datos: un asistente puede leer en voz alta resumenes de tablas manteniendo exactitud numerica (aprox. 96 % de paridad en el benchmark) para audios o podcasts generados automaticamente.
- Asistente de voz local/offline: el modelo puede ejecutarse en cliente (WebGPU/WASM) para no depender de la nube, util en entornos con privacidad sensible o sin conectividad.
- Integracion en pipelines de lectura accesible para administraciones o portales web: servir descripciones habladas de tablas publicas y formulas en paginas de transparencia o datos abiertos.
- Modulo de generacion de prosa para TTS en produccion: servir, en combinacion con un motor TTS, la transcripcion hablada de contenido dinamico manteniendo fidelidad numerica.

## Benchmarks y rendimiento
Los resultados de la model card provienen del benchmark T-19 (n = 185) evaluado con un juez calibrado `DeepSeek-V4.1-Flash`:

| Modelo | `spoken_clarity` | `numeric_parity` | Ambos aprobados | `starter_holdout` |
|---|---:|---:|---:|---:|
| `base_qwen3.5_0.8b` | 18,38 % | 47,03 % | 16,22 % | 12,5 % |
| `finetuned_onnx` (baseline SFT) | 68,65 % | 89,73 % | 65,95 % | 37,5 % |
| **`grpo-sft-r2-ep1`** | **73,51 %** | **95,68 %** | **71,89 %** | **43,8 %** |
| `grpo-sft-r2-stopped-s205` | 71,35 % | 96,22 % | 70,81 % | 40,6 % |
| `teacher_frontier` (`GLM-5.4`) | 92,43 % | 99,46 % | 91,89 % | 81,2 % |

Notas: la parada en `stopped-s195` (etapa previa) se produjo por un limite de 115 minutos de tiempo de pared mientras el entrenamiento seguia mejorando (0,8814 -> 0,9091 -> 0,9268, kl=0,0273), no por degradacion.

## Requisitos de hardware
- VRAM estimada: BF16 completo (~1,75 GB de pesos) requiere aproximadamente 3,5-4,5 GB con overhead de inferencia (KV cache depende de la longitud de contexto, no disponible). ONNX q4 (~667 MB) puede ejecutarse en unos 1-2 GB.
- GPU recomendadas: cualquier GPU consumer con >=4 GB VRAM para BF16; las variantes q4/ONNX pueden correr en iGPU o incluso CPU.
- Cabe en GPU consumer: si, en tarjetas con 4-8 GB (GTX 1650, RTX 3050, RTX 4060, etc.), y tambien en portatiles con WebGPU.
- Despliegue: en servidor con `transformers` y `vllm`; en cliente con `@huggingface/transformers` (Transformers.js v4) usando `dtype: "q4"` y `device: "webgpu"` o `device: "wasm"`.
- Latencia y throughput: no disponibles (dependen del hardware y de la longitud de salida).

## Comparativa con modelos similares
No se dispone de datos publicados de modelos comparables en la informacion proporcionada. Los competidores mas logicos serian:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Evaluacion en T-19 |
|---|---|---|---|---|---|
| domvox Qwen3.5-0.8B GRPO | 873 M | no disponible | Apache 2.0 | HF, ONNX | 73,51 % clarity / 95,68 % parity |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B aprox. | no disponible | Apache 2.0 (segun base) | HF | 18,38 % / 47,03 % |
| Teacher frontier `GLM-5.4` | no disponible | no disponible | no disponible | no disponible | 92,43 % / 99,46 % |

## Limitaciones y advertencias
- Sesgos: los del modelo base Qwen/Qwen3.5-0.8B; no se documentan medidas de mitigacion especificas.
- Riesgo de alucinacion: en tareas de narracion de datos numericos, aunque `numeric_parity` es alta (96 % aprox.), existe una tasa de fallo del 4 %, relevante para cifras criticas; se recomienda verificacion posterior.
- Evaluacion basada en un juez automatico (`DeepSeek-V4.1-Flash`); las metricas estan calibradas al criterio del juez y podrian no correlacionarse perfectamente con evaluacion humana.
- Idioma: la info del Hub indica que los idiomas no estan disponibles; la model card esta en ingles y los prompts del entrenamiento no se describen; el soporte multilingue no esta garantizado.
- Contexto: longitud no documentada; para tablas o articulos largos hay que comprobar empiricamente el limite.
- Repositorio de 6,9 GB: incluye multiples formatos y ramas (epoch-1, stopped-s205), por lo que descargar el modelo completo puede requerir gestion de espacio.
- Licencia Apache 2.0 permite uso comercial; se debe mantener la atribucion correspondiente a Qwen.
- Reproducibilidad: la entrenamiento usa semilla aleatoria criptografica (no fija estandar), por lo que reproducir exactamente los resultados no es trivial.

## Enlaces
- Hugging Face: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-grpo-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de benchmark: https://huggingface.co/datasets/Sor0ush/domvox-grpo-benchmark
