# Xylolabs/Ling-3.2-air-MLX-4bit

## Resumen

Ling-3.2-air-MLX-4bit es una conversión cuantizada en 4 bits del modelo inclusionAI/Ling-3.2-air, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. Se trata de un modelo de solo texto derivado del modelo multimodal nativo Ling-3.2-air, empaquetado en formato MLX y `safetensors` con una cuantización de 4 bits que ocupa un total de 74,518 GB en disco.

El modelo base, Ling-3.2-air, es un MoE híbrido de arquitectura lineal con 124.000 millones de parámetros totales y 5,5 mil millones activos, diseñado especialmente para automatización de flujos de trabajo, razonamiento sobre documentos profesionales, análisis cuantitativo y tareas legales. Su relevancia principal radica en combinar una arquitectura de mezcla de expertos de gran escala con una ventana de contexto amplia y un coste computacional reducido por token, y esta versión cuantizada facilita su ejecución local en equipos Mac con memoria unificada.

La ficha cubre la variante MLX 4-bit de Xylolabs; los detalles arquitectónicos corresponden al modelo base y la información de benchmarks de cuantización procede de la model card del autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, proporción 5:1) |
| Parametros totales | 124B (modelo base) |
| Parametros activos | 5,5B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (existen variantes de 3, 6 y 8 bits del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (4-bit cuantizado); incluye sidecar MTP `model-mtp.safetensors` (1,78 GB) |

Otros datos técnicos del modelo base: 2 capas densas, 512 expertos enrutados, 1 experto compartido y 8 expertos activados, 32 cabezas de atención, tamaño oculto de 2560, tamaño intermedio de experto de 768, tamaño intermedio denso de 6144 y vocabulario de 157184 tokens. El repositorio ocupa 74,5 GB y la librería indicada es `mlx`.

## Arquitectura y entrenamiento

Ling-3.2-air es un modelo de mezcla de expertos híbrido con atención lineal: de sus 42 capas de transformador, 35 son capas KDA (atención lineal) y 7 son capas Gated MLA, en proporción 5:1, con 2 capas densas adicionales. El enrutado activa 8 de los 512 expertos enrutados además de 1 experto compartido, lo que da 5,5B de parámetros activos sobre un total de 124B y reduce el coste de inferencia por token respecto a un modelo denso equivalente. El modelo base se describe como multimodal nativo (comparte arquitectura con Ling-3.0-flash-VL), pero esta conversión contiene únicamente los pesos de texto.

La model card de la versión MLX no detalla el número de tokens de entrenamiento ni la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible. Sí se menciona que el código de modelo empaquetado aplica los clamps SwiGLU definidos en `config.json`, y que existe decodificación especulativa mediante MTP (NEXTN) en la imagen de SGLang, con sidecar MTP para oMLX en este repositorio.

El autor publica métricas de fidelidad de la cuantización medida en NVIDIA H200 (backend MLX CUDA, `mlx 0.32.5`, `mlx-lm 0.32.3.dev27+g7b35ab571`) frente a BF16 en WikiText-2, chat y texto de retención: la versión 4-bit obtiene KL media de 0,041219 y top-1 medio de aproximadamente 93%; la 3-bit baja a KL 0,102960 y top-1 88,94%; la 6-bit y la 8-bit logran KL de 0,016242 y 0,013633 respectivamente. El tamaño de 74,518 GB se corresponde con esos pesos cuantizados.

## Capacidades

- Generación de texto y conversación multi-turno en formato instructivo/conversacional.
- Razonamiento sobre documentos profesionales, con mejoras declaradas en automatización de flujos de trabajo y tareas sobre PDF.
- Automatización de tareas en terminal: la model card reporta un 27% de tasa de éxito en Terminal-Bench 4.0 (frente al 0% del predecesor).
- Análisis cuantitativo de datos y trabajo legal: 87,7% de criterios superados en Harvey LAB-AA v1.1 (8,3% all-pass antes de la comprobación de alucinación de material y 0,8% después).
- Razonamiento de largo alcance: índice Artificial Analysis Intelligence Index v5.0.1 de 23.
- Decodificación especulativa MTP (NEXTN) para acelerar la generación cuando el runtime la soporta (paquete SGLang con soporte day-0; sidecar MTP para oMLX).
- Capacidades multimodales: no disponibles en esta conversión, que es solo de texto, aunque la arquitectura base es multimodal nativa.
- Soporte de tool calling y agentes: no se documenta de forma explícita en la información disponible.

## Casos de uso

- Automatización de flujos de trabajo administrativos: el modelo se ha evaluado específicamente en AutomationBench-AA, donde pasa del 15,7% al 61% respecto al predecesor, por lo que es adecuado para orquestar tareas de oficina en cadena (lectura de documentos, extracción de campos, generación de respuestas).
- Procesamiento de documentos PDF profesionales: con una tasa GDP.pdf all-pass del 16% (el doble que el predecesor) y un Elo de 1340 en AA-Briefcase v1.1, puede usarse como extractor y resumidor de expedientes, informes o contratos en pipelines de indexación.
- Asistencia legal: su rendimiento en Harvey LAB-AA (87,7% de criterios) lo hace apto para tareas de borrador, clasificación y extracción de cláusulas, siempre con revisión humana, ya que la comprobación de alucinación de material reduce el all-pass a 0,8%.
- Análisis cuantitativo de datos: para generar informes estadísticos o interpretar tablas y resultados numéricos en entornos de Mac Studio con memoria unificada amplia, aprovechando el formato MLX.
- Agentes de terminal y scripting: con el 27% de éxito en Terminal-Bench 4.0, puede emplearse en asistentes de línea de comandos y automatización de shell con supervisión humana y reintentos.
- Prototipado local en Apple Silicon: la variante 4-bit (74,5 GB) y la 3-bit (59,4 GB) permiten ejecutar un MoE de 124B en un Mac Studio de memoria grande sin depender de la nube, útil para investigación y pruebas de prompts.
- Decodificación especulativa con MTP: en runtimes que lo soportan (oMLX con el sidecar MTP o SGLang con NEXTN) se puede usar en aplicaciones interactivas de baja latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor de la conversión MLX (fidelidad frente a BF16, medidos en NVIDIA H200):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 74,518 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 |
| Xylolabs MLX 3-bit | 59,418 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 |
| Xylolabs MLX 6-bit | 104,717 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 |
| Xylolabs MLX 8-bit | 134,287 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 |

Resultados del modelo base Ling-3.2-air frente a su predecesor (según la model card):

| Evaluacion | Ling-3.0-flash-VL / predecesor | Ling-3.2-air |
|---|---:|---:|
| AutomationBench-AA | 15,7% | 61% |
| GDP.pdf all-pass | 8,4% | 16% |
| AA-Briefcase v1.1 (Elo) | 987 | 1340 |
| Terminal-Bench 4.0 (pass rate) | 0% | 27% |
| Harvey LAB-AA v1.1 (criterios) | no disponible | 87,7% |
| Artificial Analysis Intelligence Index v5.0.1 | no disponible | 23 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada para inferencia: 74,5 GB para la variante 4-bit en disco, más overhead de contexto y KV cache; en la práctica requiere un equipo con al menos 96 GB de memoria unificada en Apple Silicon para contexto moderado. La variante 3-bit (59,4 GB) puede encajar en equipos de 64–96 GB.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (Mac with M-series, principalmente Mac Studio con 96–192 GB). El autor midió la fidelidad en NVIDIA H200 mediante el backend MLX CUDA, pero para despliegue productivo NVIDIA se recomienda el modelo base en SGLang (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`).
- Consumer GPU: no cabe en GPUs de consumo típicas (RTX 4090 con 24 GB) en ninguna de las cuantizaciones publicadas; requiere hardware de estación de trabajo o servidor.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior (comando `mlx_lm.generate --model Xylolabs/Ling-3.2-air-MLX-4bit --trust-remote-code`), oMLX con el sidecar MTP, y SGLang con soporte MTP/NEXTN para el modelo base.
- Latencia y throughput: no se reportan en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-4bit (este) | 124B totales / 5,5B activos | no disponible | MIT | MLX safetensors 4-bit | Solo texto, para `mlx-lm`; 74,5 GB |
| Ling-3.2-air-MLX-3bit | 124B / 5,5B | no disponible | MIT | MLX 3-bit | 59,4 GB; KL medio 0,102960 |
| Ling-3.2-air-MLX-6bit | 124B / 5,5B | no disponible | MIT | MLX 6-bit | 104,7 GB; KL medio 0,016242 |
| inclusionAI/Ling-3.2-air (base) | 124B / 5,5B | no disponible | MIT (según repo) | safetensors BF16/FP | Multimodal nativo, para SGLang/vLLM |

No se dispone en la información proporcionada de modelos comparables externos (mismo tamaño o misma tarea) con datos verificables; la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Solo texto: esta conversión no incluye las capacidades multimodales nativas del modelo base.
- Riesgo de alucinación significativo en tareas legales: la model card reporta 87,7% de criterios superados en Harvey LAB-AA v1.1, pero el all-pass cae de 8,3% a 0,8% tras la comprobación de alucinación de material; no debe usarse en producción legal sin verificación humana y de fuentes.
- Idiomas soportados no documentados en esta ficha; la model card no especifica cobertura multilingüe.
- La cuantización 4-bit introduce divergencia frente a BF16 (KL medio 0,041219, top-1 medio ~93%); para aplicaciones sensibles a la precisión es preferible la 6-bit u 8-bit, con mayor requisito de memoria.
- Requiere `mlx-lm` 0.32.2 o superior y `--trust-remote-code`: el código de modelo empaquetado aplica clamps SwiGLU, por lo que hay que auditar el código antes de ejecutarlo en entornos no confiables, pese a la licencia MIT.
- Despliegue limitado a Apple Silicon con memoria unificada grande; en Linux/NVIDIA debe usarse el modelo base con SGLang.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos extremadamente largos.
- La etiqueta de recuento de parámetros de Hugging Face no está verificada; los 124B/5,5B proceden de la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Modelo relacionado multimodal: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Variante 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/ling-3.2-air-mlx-4bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- `oMLX`: https://github.com/jundot/omlx
- ModelScope (modelo base): https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos de la conversión: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit/blob/main/BENCHMARKS.md
