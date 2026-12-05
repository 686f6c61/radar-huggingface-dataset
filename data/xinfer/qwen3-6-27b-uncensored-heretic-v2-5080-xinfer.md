# Xinfer/Qwen3.6-27B-uncensored-heretic-v2-5080-Xinfer

## Resumen

Qwen3.6-27B-uncensored-heretic-v2-5080-Xinfer es un artefacto pre-cuantizado y empaquetado en formato nativo `.xinfer` v1 del modelo `llmfan46/Qwen3.6-27B-uncensored-heretic-v2`, una variante "abliterated" (sin censura) de la familia Qwen3.6 de 27.000 millones de parametros. Lo publica el usuario Xinfer, autor del runtime homonimo, y su proposito no es ofrecer un modelo nuevo sino un empaquetado optimizado para ejecutar un modelo denso de 27B multimodal dentro de una unica GPU de consumo de 16 GB, concretamente la NVIDIA RTX 5080 (arquitectura Blackwell, `sm_120`).

La pieza diferencial es la receta de cuantizacion mixta Q3/Q4/Q5/Q8 (`qwen3_6_27b_5080`) que reduce el peso total a 13,61 GB (12,67 GiB) incluyendo tanto los pesos de texto como los de vision. El artefacto se distribuye en cuatro shards de menos de 4 GB y esta pensado para ejecutarse con el runtime Xinfer en Windows 11 x64, con soporte de CUDA Graphs, cache KV en NVFP4 y hasta aproximadamente 127.000 tokens de contexto KV dentro de la VRAM disponible.

Es relevante ahora porque demuestra una via practica para desplegar modelos densos de 27B con capacidades multimodales en hardware de gama alta de consumo, algo que historicamente requeria cuantizaciones mas agresivas (Q2/Q3) o descarga parcial a CPU. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision), base Qwen3.6; empaquetado nativo `.xinfer` v1 |
| Parametros totales | 27.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 65.536 tokens recomendados (`--max-context 65536`); cache KV NVFP4 de hasta ~127K tokens segun model card |
| Tipos de cuantizacion | Receta mixta Q3/Q4/Q5/Q8 (`qwen3_6_27b_5080`), splits emparejados para kernels CUDA K128; cache KV en NVFP4; estado lineal en bf16 |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xinfer` v1 (4 shards, 13.607.145.472 bytes totales) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen3.6 de 27B, un transformer denso con torre de vision integrada (pipeline `image-text-to-text`). La variante "uncensored-heretic-v2" procede de un proceso de abliteration sobre el modelo original, orientado a eliminar los rechazos de contenido; la model card del artefacto Xinfer no documenta el dataset ni el procedimiento exacto de ese proceso, por lo que los detalles de entrenamiento (numero de tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este artefacto es el empaquetado y la cuantizacion: la receta mixta asigna precision distinta por capa (Q3/Q4/Q5/Q8) para minimizar la perdida de calidad dentro de un presupuesto de 16 GB, con splits emparejados disenados para los kernels CUDA K128 del runtime Xinfer. El runtime emplea CUDA Graphs, soporte de `--embedding-host` (embeddings fijados en RAM del host, ~797 MiB), cache KV en NVFP4, reutilizacion de prefijo (`--prefix-reuse`) y un margen de memoria configurable (`--memory-headroom 256MiB`). El runtime Xinfer se construye sobre el proyecto `Neroued/ninfer`.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento multimodal de imagen y texto (componente `vision` incluido; requiere `--vision` en el runtime).
- Generacion de codigo y matematicas (heredadas del modelo base Qwen3.6, aunque sin benchmarks publicados en esta ficha).
- Respuestas sin censura ni rechazos por contenido (variante abliterated), orientada a casos donde el filtrado del modelo original resulta limitante.
- Servidor compatible con la API de OpenAI mediante `xinfer-serve.exe` (host y puerto configurables).
- Soporte de contexto largo con cache KV NVFP4 (hasta ~127K tokens en la RTX 5080).
- Reutilizacion de prefijo para acelerar conversaciones con system prompt largo.
- Tool calling / function calling: no documentado en la informacion disponible.

## Casos de uso

- Inferencia local en estacion de trabajo con RTX 5080: ejecutar un modelo denso de 27B multimodal completo dentro de 16 GB de VRAM, sin descarga a CPU, usando la receta mixta y el runtime Xinfer.
- Asistente multimodal de escritorio: analisis de capturas de pantalla, diagramas o documentos escaneados junto con instrucciones de texto, aprovechando el componente de vision y el contexto de 65K tokens.
- Prototipado de agentes conversacionales sin filtros: iteracion rapida sobre prompts y flujos donde los rechazos del modelo alineado interrumpen el desarrollo, con la advertencia de que el contenido generado no esta moderado.
- Servicio local compatible con OpenAI: desplegar `xinfer-serve.exe` en `127.0.0.1:8080` y conectar clientes que usen el esquema de la API de OpenAI para pruebas de integracion.
- Procesamiento de documentos largos: resumen y extraccion sobre entradas de decenas de miles de tokens gracias a la cache KV NVFP4 y a `--prefix-reuse` para reutilizar el contexto comun entre peticiones.
- Investigacion sobre cuantizacion: comparar la calidad de la receta mixta Q3/Q4/Q5/Q8 frente al modelo base en bf16 para estudiar el impacto de la cuantizacion por capa.
- Evaluacion de runtime: medir latencia y throughput de Xinfer con CUDA Graphs frente a otras alternativas (llama.cpp, vLLM) en hardware Blackwell de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara el tamano del artefacto (13,61 GB / 12,67 GiB), el numero de shards y los parametros de ejecucion recomendados; no incluye metricas de calidad (MMLU, HumanEval, GSM8K) ni de latencia o throughput.

## Requisitos de hardware

- VRAM: 16 GB en la GPU (RTX 5080, Blackwell `sm_120`); el artefacto ocupa 13,61 GB, dejando margen para cache KV NVFP4 y overhead del runtime.
- RAM del sistema: 16 GB o mas; ~797 MiB de embeddings fijados en host si se activa `--embedding-host`.
- Almacenamiento: ~13,7 GB libres para los cuatro shards.
- GPU recomendadas: NVIDIA RTX 5080 (objetivo declarado). Otras GPUs Blackwell con 16 GB o mas podrian funcionar, pero no estan validadas en la model card. GPUs con menos de 16 GB no estan soportadas por esta receta.
- Cabe en GPU de consumo: si, en RTX 5080 de 16 GB.
- Sistema operativo y runtime: Windows 11 x64 con Xinfer (`xinfer.exe`, `xinfer-serve.exe` o `xinfer-swap.exe`).
- Opciones de despliegue: runtime Xinfer (CLI o servidor compatible con OpenAI). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.xinfer` es propietario del runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base ni de alternativas comparables, y la comparacion por tamano y contexto resulta incompleta sin metricas de calidad. Como referencia estructural, este artefacto se distingue de otras distribuciones del mismo modelo base por su formato propietario `.xinfer`, su receta de cuantizacion mixta y su objetivo de encajar en 16 GB.

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.6-27B-uncensored-heretic-v2-5080-Xinfer | 27B (denso) | 65.536 recomendado (~127K KV) | `.xinfer` v1 | Apache-2.0 | RTX 5080 16 GB |
| llmfan46/Qwen3.6-27B-uncensored-heretic-v2 (base) | 27B (denso) | no disponible | safetensors (presumible) | Apache-2.0 | Multi-GPU / VRAM completa |
| Alternativas de 27B en Q4 GGUF | ~27B | variable | GGUF | variable | 16-24 GB VRAM |

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: no aplica filtros de seguridad ni rechazos; el contenido generado puede ser ofensivo, ilegal o danino. No apto para produccion orientada al publico sin moderacion externa.
- La abliteration puede degradar capacidades del modelo base (razonamiento, instrucciones, coherencia) respecto al Qwen3.6 original; no hay benchmarks que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin datos de evaluacion especificos para esta variante.
- La cuantizacion mixta Q3/Q4/Q5/Q8 introduce perdida de precision adicional frente al modelo en bf16, especialmente en capas cuantizadas a Q3.
- Formato y runtime propietarios (`.xinfer`, Xinfer): no hay interoperabilidad con vLLM, llama.cpp, Ollama o TGI; el artefacto solo se ejecuta con el runtime del autor.
- Dependencia de hardware especifico: la receta esta calibrada para RTX 5080 (Blackwell `sm_120`, 16 GB) y Windows 11 x64; no se declara soporte para Linux ni para otras GPUs.
- Idiomas soportados no declarados en la model card; el comportamiento multilingue no esta verificado.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que implica ausencia de validacion por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones que regulan contenido generado por IA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xinfer/Qwen3.6-27B-uncensored-heretic-v2-5080-Xinfer
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-27B-uncensored-heretic-v2
- Runtime Xinfer: https://github.com/Judge-M/Xinfer
- Proyecto ninfer (base del runtime): https://github.com/Neroued/ninfer
