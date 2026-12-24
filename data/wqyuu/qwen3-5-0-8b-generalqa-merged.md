# WqYuu/Qwen3.5-0.8B-GeneralQA-Merged

## Resumen

Qwen3.5-0.8B-GeneralQA-Merged es un modelo de lenguaje de 752 millones de parametros (0,8B) obtenido mediante la fusion de pesos (merge) del modelo base Qwen/Qwen3.5-0.8B y del modelo afinado satyalyadav/nextlab-qwen3.5-0.8b. Lo publica el usuario WqYuu en Hugging Face con licencia Apache 2.0, orientado a generacion de texto en el ambito de pregunta-respuesta general y comprension lectora.

El modelo se presenta en formato safetensors con pesos en BF16 y emplea la arquitectura `Qwen3_5ForCausalLM` dentro de la libreria Transformers. Su interes practico radica en que combina las capacidades del modelo base de Qwen3.5 con el ajuste de dominio del modelo derivado, manteniendo un tamano muy reducido (el repo ocupa 1,5 GB) que permite desplegarlo en hardware modesto.

La model card esta redactada en chino y no aporta informacion detallada sobre datos de entrenamiento, benchmarks ni idiomas soportados. Es un modelo recien creado (24 de diciembre de 2026) con 0 descargas y 0 likes en el momento de redactar esta ficha, por lo que no existe aun validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (familia Qwen3.5, transformer causal de texto) |
| Parametros totales | 752.393.024 (0,75B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Libreria | transformers |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion de pesos entre Qwen/Qwen3.5-0.8B (modelo base) y satyalyadav/nextlab-qwen3.5-0.8b (modelo de dominio). Segun la model card, el autor aplica un metodo de fusion propio (sin detallar) para combinar las capacidades del base con el ajuste orientado a pregunta-respuesta general y comprension lectora.

No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO. La unica referencia tecnica concreta es que la carga se ha validado con PyTorch 2.12.0 y Transformers 5.20.2, y que la plantilla de conversacion admite el parametro `enable_thinking=False` para desactivar el modo de razonamiento (etiquetas think) propio de la familia Qwen3.5.

## Capacidades

- Generacion de texto causal en modo chat mediante la plantilla de conversacion del tokenizer.
- Pregunta-respuesta general y comprension lectora, segun el proposito declarado del modelo.
- Modo de razonamiento configurable: la etiqueta think de la plantilla de conversacion puede desactivarse con `enable_thinking=False`.
- Soporte de `device_map="auto"` y `dtype=torch.bfloat16` en Transformers para inferencia en GPU o CPU.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues especificas.

## Casos de uso

- Pregunta-respuesta general en aplicaciones de bajo coste: el modelo, con 0,75B de parametros y pesos BF16 de unos 1,5 GB, puede ejecutarse en una unica GPU consumer o incluso en CPU y responder consultas de conocimiento general con baja latencia.
- Comprension lectora sobre documentos cortos: el ajuste de dominio hacia QA sugiere su uso para extraer respuestas de pasajes de texto en tareas de tipo extractivo o generativo.
- Chat conversacional ligero en dispositivos limitados: al cargarse via Transformers con `device_map="auto"`, es adecuado para prototipos en portatiles o entornos edge sin GPU dedicada.
- Sistema de FAQ y atencion al cliente basica: el modo de chat de la plantilla Qwen3.5 permite mantener conversaciones multi-turno (la longitud de contexto no esta documentada) en escenarios de preguntas frecuentes.
- Generacion asistida en pipelines de investigacion: al ser un modelo pequeno y abierto con licencia Apache 2.0, sirve como punto de partida para experimentos de cuantizacion o de merge y para comparar tecnicas de fusion de pesos.
- Clasificacion y etiquetado via prompt: se puede usar en tareas de procesamiento de lenguaje natural con instrucciones para resumir, clasificar o reescribir textos en lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos del Hub incluyen medidas de MMLU, HumanEval, GSM8K ni de otros conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,5 GB solo para los pesos (752.393.024 parametros x 2 bytes), mas la memoria del contexto y del runtime.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,8-1 GB; en 4 bits (GGUF Q4), alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4070, A10, L4); en A100 o H100 cabe con holgura, aunque no se aprovecharia su capacidad.
- Cabe en GPU consumer: si, en practicamente todas las GPU actuales de 4 GB o mas; tambien es viable en CPU por su tamano reducido.
- Opciones de despliegue: Transformers con `Qwen3_5ForCausalLM` (metodo documentado). No se confirma soporte oficial de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, aunque el formato safetensors es compatible con pipelines basados en Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WqYuu/Qwen3.5-0.8B-GeneralQA-Merged | 0,75B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Merge de Qwen3.5-0.8B y nextlab-qwen3.5-0.8b |
| Qwen/Qwen3.5-0.8B | 0,8B (nominal) | no disponible | Apache 2.0 | Hugging Face | Modelo base padre |
| satyalyadav/nextlab-qwen3.5-0.8b | 0,8B (nominal) | no disponible | no disponible | Hugging Face | Modelo de dominio padre |

No se dispone de datos de rendimiento de ninguno de los modelos comparados en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo sin benchmarks ni validacion comunitaria (0 descargas, 0 likes en el momento de redactar): el rendimiento real de la fusion no esta verificado.
- La model card no documenta datos de entrenamiento, sesgos conocidos ni riesgo de alucinacion; al ser un modelo de 0,8B, cabe esperar mayor propension a errores facticos que en modelos mayores, aunque no hay mediciones disponibles.
- No se especifican idiomas soportados; la model card esta en chino, pero no se confirma si el modelo funciona bien en castellano.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con conversaciones o documentos largos.
- Licencia Apache 2.0 heredada de los padres: no se detallan restricciones adicionales en el repositorio, pero conviene revisar los archivos LICENSE y NOTICE mencionados en la model card.
- El metodo de merge es propio y no se describe, lo que complica su reproducibilidad y auditoria tecnica.
- Requiere versiones recientes de Transformers (5.20.2) y PyTorch (2.12.0) segun la model card; versiones antiguas pueden no soportar `Qwen3_5ForCausalLM`.

## Enlaces

- Hugging Face: https://huggingface.co/WqYuu/Qwen3.5-0.8B-GeneralQA-Merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de dominio: https://huggingface.co/satyalyadav/nextlab-qwen3.5-0.8b
