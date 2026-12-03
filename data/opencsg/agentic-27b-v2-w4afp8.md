# opencsg/Agentic-27B-V2-W4AFP8

## Resumen

OpenCSG Agentic-27B-V2-W4AFP8 es una versión cuantizada del modelo Agentic-27B-V2 de OpenCSG, orientada específicamente a cargas de trabajo agénticas: uso de herramientas, function calling y razonamiento multi-paso. La cuantización combina pesos INT4 con activaciones FP8 (W4AFP8), lo que reduce el peso de los ficheros a 19,5 GB frente a los 62 GB del modelo en BF16, manteniendo una tasa de coincidencia top-1 del 95,8 % respecto al original. Está pensada para ejecutarse en GPUs NVIDIA de arquitectura Hopper (H100, H200, H20) mediante vLLM.

El modelo base cuenta con 27.781.427.952 parámetros (aproximadamente 27,8 mil millones) y pipeline image-text-to-text, lo que indica capacidades multimodales de entrada. La model card lo etiqueta con la familia qwen3.8 y declara soporte de razonamiento con parser qwen3, tool calling con parser qwen3_xml y decodificación especulativa mediante MTP (multi-token prediction) con 3 tokens especulativos. El contexto máximo configurable en vLLM llega a 262.144 tokens.

La relevancia de esta ficha radica en que los modelos agénticos leen datos privados de herramientas (ficheros locales, correo, bases de datos, repositorios de código) y a menudo deben desplegarse on-premise. La cuantización determina si el modelo cabe en GPUs de 16-32 GB o en infraestructura de数据中心 con A100, H20, L40S o Ascend 910B. OpenCSG publica 14 repositorios y 21 builds para cubrir NVIDIA, Ascend, Apple Silicon y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3.8; detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (27,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens en vLLM (32K y 128K documentados en estimaciones de VRAM) |
| Tipos de cuantizacion | W4AFP8 (INT4 pesos + FP8 activaciones); la familia incluye FP8, INT8, NVFP4, W4A16, GGUF (Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) y EXL3 (3.0 bpw, 2.5 bpw) |
| Idiomas soportados | zh, en (la model card declara solo chino e inglés; los tags incluyen ar) |
| Licencia | opencsg-model-and-dataset-license (license: other); uso comercial requiere autorización vía correo |
| Formato de pesos | safetensors con compressed-tensors; familia con GGUF y EXL3 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Agentic-27B-V2 en la documentación proporcionada. Los tags indican la familia qwen3.8 y el pipeline image-text-to-text, lo que sugiere un transformer multimodal con torre de visión y proyección a espacio de texto, pero no se especifican capas, dimensiones ocultas, número de cabezas ni tipo de atención. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta variante es la cuantización W4AFP8: pesos INT4 con activaciones FP8, compatible con GPUs Hopper mediante compressed-tensors y vLLM. La model card reporta una coincidencia top-1 del 95,8 % frente a BF16. Además, el modelo soporta decodificación especulativa MTP con 3 tokens especulativos (`--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`), lo que acelera la generación en vLLM. El modelo base está entrenado para uso agéntico, con razonamiento multi-paso y tool calling como capacidades centrales.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas agénticas.
- Tool calling y function calling con parser `qwen3_xml` en vLLM y flag `--enable-auto-tool-choice`.
- Razonamiento con modo thinking, gestionado por `--reasoning-parser qwen3`.
- Entrada multimodal image-text-to-text (pipeline declarado), aunque la model card no detalla el alcance de la visión.
- Capacidades multilingües limitadas a chino e inglés según la model card; el tag `ar` sugiere árabe, sin confirmación en el README.
- Decodificación especulativa MTP para reducir latencia en inferencia.
- Integración con ecosistema llama.cpp, Ollama, LM Studio, vLLM y vLLM-Ascend para los distintos formatos de la familia.

## Casos de uso

- Agentes autónomos de automatización de tareas: el modelo está entrenado para encadenar decenas de llamadas a herramientas por tarea (la model card cita ~40 llamadas y ~400.000 tokens leídos por problema en AutomationBench), por lo que encaja en orquestadores de agentes que necesitan mantener coherencia a lo largo de muchos pasos.
- Asistencia en ingeniería de software: con SWE-bench Pro como referencia y una media de ~35.000 tokens generados por problema, puede integrarse en pipelines que resuelven issues, parchean código y ejecutan tests dentro de un bucle agéntico.
- Despliegue on-premise con datos sensibles: al caber en GPUs de 16-32 GB en sus variantes GGUF y EXL3, permite ejecutar un agente que lee ficheros locales, correo o bases de datos internas sin que los datos salgan de la infraestructura.
- Automatización de back-office con function calling: llamada a APIs internas (CRM, ERP, ticketing) mediante tool calling estructurado, con el parser qwen3_xml garantizando el formato de las llamadas.
- Servicio OpenAI-compatible para equipos de desarrollo: el script `select_quant.py` levanta un endpoint compatible con la API de OpenAI en el puerto 8000, lo que facilita sustituir proveedores cloud por inferencia local.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, formularios escaneados o diagramas dentro de flujos agénticos, aunque el alcance visual no está documentado en detalle.
- Evaluación e investigación de cuantización: la familia de 21 builds con tasas de coincidencia top-1 declaradas (90,3 % a 99,3 %) sirve como banco de pruebas para estudiar la degradación agéntica bajo cuantización.

## Benchmarks y rendimiento

La model card no publica resultados numéricos de MMLU, HumanEval o GSM8K. Sí reporta métricas de fidelidad de cuantización y referencias cualitativas a benchmarks agénticos:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 vs BF16 (W4AFP8) | 95,8 % |
| Coincidencia top-1 vs BF16 (FP8, familia) | 97,5 % |
| Coincidencia top-1 vs BF16 (Q8_0, familia) | 99,3 % |
| Rendimiento en AutomationBench / SWE-bench Pro (W4A16) | aproximadamente igual a BF16 (sin cifras) |
| Llamadas a herramienta por problema (AutomationBench) | ~40 |
| Tokens leídos por problema (AutomationBench) | ~400.000 |
| Tokens generados por problema (SWE-bench Pro) | ~35.000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para esta variante W4AFP8: 25 GB con contexto de 32K y 32 GB con contexto de 128K.
- GPU objetivo: NVIDIA Hopper (H100, H200, H20); requiere compute capability 9.0 para FP8.
- Motor de inferencia: vLLM con `--trust-remote-code`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice` y `--tool-call-parser qwen3_xml`.
- No cabe en GPUs consumer de 24 GB en esta variante; para RTX 4090 la model card recomienda EXL3-3.0bpw (15,6 GB) o GGUF Q4_K_M (19,1 GB).
- Variantes para consumer: GGUF desde IQ2_M (10,8 GB de pesos, 13,1 GB estimados) hasta Q5_K_M (19,8 GB de pesos, 21,5 GB estimados); EXL3 2.5-3.0 bpw para ExLlamaV3/TabbyAPI.
- Apple Silicon: builds para M1-M5 vía llama.cpp/Ollama/LM Studio.
- Ascend: vLLM-Ascend para Atlas A2/A3 (910B, 910C).
- Contexto máximo: 262.144 tokens en vLLM si la VRAM lo permite; 65.536 tokens con `llama-server -c 65536`.
- Throughput y latencia concretos: no disponibles; la decodificación especulativa MTP con 3 tokens está pensada para reducir latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo base ni de sus competidores en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agentic-27B-V2-W4AFP8 (este) | 27,8 B | hasta 262.144 | opencsg-model-and-dataset-license (comercial sujeta a autorización) | Hugging Face, ModelScope, OpenCSG |
| Agentic-27B-V2 (BF16, base) | 27,8 B | hasta 262.144 | opencsg-model-and-dataset-license | Hugging Face, ModelScope, OpenCSG |
| Variantes GGUF/EXL3 de la misma familia | 27,8 B | según build | opencsg-model-and-dataset-license | Hugging Face, ModelScope, OpenCSG |

Alternativas de otros fabricantes con tamaño y tarea comparables: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia `opencsg-model-and-dataset-license`: el uso comercial requiere solicitud expresa por correo (lorraineg@opencsg.com); no es una licencia permisiva tipo Apache 2.0 o MIT.
- Idiomas declarados solo zh y en; el rendimiento en castellano no está garantizado ni documentado.
- La cuantización W4AFP8 introduce una pérdida de fidelidad del 4,2 % en top-1 frente a BF16; en tareas agénticas de muchas llamadas el error se acumula (la propia model card ilustra que con 99,5 % por paso, 100 pasos encadenados dan 60,6 % de éxito).
- Riesgo de alucinación en tool calling: una llamada mal formada o un parámetro incorrecto invalida el resto de la cadena agéntica.
- Sesgos: no se documentan sesgos conocidos ni procesos de mitigación en la model card.
- Requiere GPU Hopper para aprovechar FP8; en Ampere o consumer hay que recurrir a otras variantes de la familia.
- El pipeline image-text-to-text está declarado, pero la model card no detalla resolución, número de imágenes por prompt ni calidad de la torre de visión.
- No se han publicado evaluaciones independientes de seguridad, sesgo o robustez para esta variante cuantizada.
- El tag `ar` (árabe) aparece en los metadatos pero no está respaldado por la model card, que solo declara zh y en.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2-W4AFP8
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos OpenCSG en Hugging Face: https://huggingface.co/opencsg
- Colección de la familia en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Colección en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Colección en OpenCSG: https://opencsg.com/collections/599
- Licencia (texto completo): https://huggingface.co/opencsg/Agentic-27B-V2-W4AFP8/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Contacto para licencia comercial: lorraineg@opencsg.com
- Paper referenciado en los tags (arXiv:2609.04098): https://arxiv.org/abs/2609.04098
- Web de OpenCSG: https://opencsg.com/
- Organización en GitHub: https://github.com/OpenCSGs
