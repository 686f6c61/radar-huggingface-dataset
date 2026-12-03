# opencsg/Agentic-27B-V2-NVFP4

## Resumen

Agentic-27B-V2-NVFP4 es la variante cuantizada en NVFP4 (formato de 4 bits de NVIDIA para Blackwell) del modelo Agentic-27B-V2, desarrollado por OpenCSG, una comunidad y plataforma de modelos abiertos fundada en 2023. El modelo base está especializado en tareas de agente: uso de herramientas, function calling y razonamiento multi-paso, y se distribuye como un modelo multimodal de tipo image-text-to-text. Esta versión concreta reduce el peso a 20,6 GB y está pensada para servir el modelo en GPUs NVIDIA Blackwell (B200, B300, RTX 50, RTX PRO 6000) mediante vLLM.

El modelo cuenta con 27.781.427.984 parámetros totales (unos 27,8 mil millones) y soporta chino e inglés. La familia de cuantizaciones de la que forma parte esta variante es amplia: 14 repositorios y 21 builds que cubren desde GPUs de centro de datos Ampere, Hopper y Blackwell hasta Ascend 910B/910C, Apple Silicon y CPU vía llama.cpp. El objetivo declarado es que un modelo de agente con datos privados de herramientas pueda desplegarse localmente en hardware limitado sin degradar de forma apreciable la fiabilidad en tareas de varios pasos.

La relevancia de esta ficha está en que cuantiza un modelo orientado a agentes, donde los errores se acumulan a lo largo de decenas de llamadas a herramientas. El autor reporta una coincidencia top-1 del 96,9 % frente a BF16 para NVFP4, lo que sitúa esta variante en un punto intermedio de fidelidad dentro de la familia de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, tag `qwen3_5`); detalles completos no disponibles |
| Parametros totales | 27.781.427.984 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens en vLLM; 32K/128K en estimaciones de VRAM |
| Tipos de cuantizacion | NVFP4 (GPTQ) en este repo; la familia incluye FP8, INT8, W4A16, W4AFP8, EXL3 (3.0/2.5 bpw) y GGUF (Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | opencsg-model-and-dataset-license (licencia propia, "other"); licencia comercial disponible previa solicitud |
| Formato de pesos | safetensors con compressed-tensors (8-bit declarado en tags; NVFP4 en el nombre del repo) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo pertenece a la familia Qwen (tags `qwen3_5` y `qwen3.8`) y que es un modelo multimodal image-text-to-text, con pipeline de agente. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. Tampoco se especifica si la arquitectura es densa o MoE; el recuento de parámetros (27,8 B) y la ausencia de mención a parámetros activos apuntan a un modelo denso, pero no puede confirmarse.

La innovación técnica destacable de esta variante es la cuantización NVFP4 vía GPTQ para hardware Blackwell, junto con el soporte de decodificación especulativa mediante MTP (multi-token prediction) con 3 tokens especulativos, configurable en vLLM. El autor reporta una coincidencia top-1 del 96,9 % con BF16 para NVFP4, frente al 97,5 % de FP8 y el 99,3 % de Q8_0, y sostiene que W4A16 se aproxima a BF16 en AutomationBench y SWE-bench Pro. El ecosistema incluye un script `select_quant.py` que selecciona automáticamente la variante según la VRAM o memoria unificada disponible.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de proyector multimodal en los builds GGUF (`mmproj`).
- Uso de herramientas y function calling, con parser de tool calls `qwen3_xml` en vLLM.
- Razonamiento multi-paso orientado a agentes, con parser de razonamiento `qwen3` (etiquetas think).
- Ejecución de tareas de automatización de flujos con decenas de llamadas a herramientas por tarea (referencia a AutomationBench).
- Resolución de tareas de ingeniería de software (referencia a SWE-bench Pro).
- Decodificación especulativa MTP para acelerar la inferencia en vLLM.
- Despliegue en múltiples backends: vLLM, llama.cpp, Ollama, LM Studio, ExLlamaV3/TabbyAPI y vLLM-Ascend.

## Casos de uso

- Agentes de automatización de flujos internos: el modelo puede encadenar decenas de llamadas a herramientas por tarea (el autor cita ~40 llamadas y ~400.000 tokens leídos por tarea en AutomationBench), lo que lo hace adecuado para orquestar APIs internas y sistemas corporativos.
- Asistencia en ingeniería de software: con soporte de tool calling y generación de código, puede integrarse en pipelines de CI/CD para proponer parches y ejecutar comandos, con la cautela de que el autor reporta ~35.000 tokens generados por tarea en SWE-bench Pro.
- Despliegue privado en hardware Blackwell: al ocupar 20,6 GB de pesos y estimarse 26 GB de VRAM a 32K de contexto, cabe en una RTX PRO 6000 o en GPUs B200/B300, permitiendo procesar datos de herramientas que no pueden salir de la máquina.
- Atención al cliente con acceso a sistemas: el contexto de hasta 262.144 tokens en vLLM permite mantener conversaciones multi-turno con historial largo y resultados de consultas a bases de datos o correo.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer información de capturas, formularios o documentos escaneados y actuar sobre ella mediante herramientas.
- Evaluación y prototipado de agentes en local: la familia de cuantizaciones (GGUF Q4_K_M, EXL3, etc.) permite probar el modelo en una RTX 4090 de 24 GB con 32K de contexto antes de escalar a producción.
- Servicio OpenAI-compatible autoalojado: el script de despliegue levanta un endpoint compatible con la API de OpenAI en el puerto 8000, útil para integrar el modelo en aplicaciones existentes sin cambiar el cliente.

## Benchmarks y rendimiento

| Metrica | NVFP4 (este repo) | FP8 | Q8_0 | BF16 |
|---|---|---|---|---|
| Coincidencia top-1 con BF16 | 96,9 % | 97,5 % | 99,3 % | referencia |
| Tareas reportadas | W4A16 ≈ BF16 en AutomationBench y SWE-bench Pro | no disponible | no disponible | no disponible |

No se han publicado resultados absolutos de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible; solo se ofrecen métricas de fidelidad relativa frente a BF16.

## Requisitos de hardware

- VRAM estimada: 26 GB a 32K de contexto y 33 GB a 128K de contexto para NVFP4 (según el autor).
- GPU recomendadas: NVIDIA Blackwell, es decir, B200, B300, RTX 50 y RTX PRO 6000; requiere vLLM con soporte NVFP4.
- No cabe en GPUs consumer de gama media; para una RTX 4090 de 24 GB el autor recomienda otras variantes (EXL3-3.0bpw con 15,6 GB estimados o GGUF Q4_K_M con 19,1 GB).
- Opciones de despliegue: vLLM (con `--reasoning-parser qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml` y decodificación especulativa MTP), llama.cpp/Ollama/LM Studio para GGUF, ExLlamaV3/TabbyAPI para EXL3 y vLLM-Ascend para Ascend 910B/910C.
- Latencia y throughput: no disponibles; el autor solo indica que la decodificación especulativa MTP con 3 tokens puede acelerar la inferencia, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agentic-27B-V2-NVFP4 (este) | 27,8 B | hasta 262.144 | NVFP4 (GPTQ) | opencsg-model-and-dataset-license | Hugging Face, ModelScope, OpenCSG |
| Agentic-27B-V2 (base) | 27,8 B | no disponible | BF16 | opencsg-model-and-dataset-license | Hugging Face, ModelScope, OpenCSG |
| Agentic-27B-V2-FP8 (misma familia) | 27,8 B | hasta 262.144 | FP8 | opencsg-model-and-dataset-license | Hugging Face, ModelScope, OpenCSG |
| Agentic-27B-V2-GGUF (misma familia) | 27,8 B | hasta 65.536 en ejemplo llama.cpp | GGUF Q2–Q5 | opencsg-model-and-dataset-license | Hugging Face, ModelScope, OpenCSG |

No se dispone de datos de benchmarks absolutos ni de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo se declaran los idiomas chino e inglés; el rendimiento en castellano no está documentado.
- La cuantización NVFP4 pierde aproximadamente un 3,1 % de coincidencia top-1 frente a BF16, lo que en tareas de agente con decenas de pasos puede amplificarse; el propio autor advierte que los errores se acumulan.
- Requiere hardware NVIDIA Blackwell; no es desplegable en GPUs Ampere, Hopper ni en Apple Silicon, para lo que existen otras variantes de la familia.
- La licencia es propia (opencsg-model-and-dataset-license), no una licencia estándar de código abierto; el uso comercial requiere solicitud de licencia comercial.
- Riesgo de alucinación no cuantificado en la información disponible; en tareas de agente, una llamada a herramienta mal formada puede invalidar el resto de la cadena.
- No se publican resultados de benchmarks absolutos ni detalles de sesgos, por lo que la evaluación en producción debe hacerse con pruebas propias.
- El modelo base es multimodal image-text-to-text, pero no se detalla la resolución de imagen soportada ni el rendimiento en visión.
- El número de descargas (73) y la ausencia de likes sugieren una adopción todavía muy limitada, con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2-NVFP4
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos OpenCSG: https://huggingface.co/opencsg
- Licencia: https://huggingface.co/opencsg/Agentic-27B-V2-NVFP4/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Contacto para licencia comercial: mailto:lorraineg@opencsg.com
- Colección en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Colección en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Colección en OpenCSG: https://opencsg.com/collections/599
- Plataforma OpenCSG: https://opencsg.com/
- GitHub de OpenCSG: https://github.com/OpenCSGs
- Referencia arXiv citada en los tags: arxiv:2609.04098 (contenido no verificado)
