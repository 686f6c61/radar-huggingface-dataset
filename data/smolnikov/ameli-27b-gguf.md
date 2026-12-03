# smolnikov/Ameli-27B-GGUF

## Resumen

Ameli-27B es un modelo de lenguaje multimodal y orientado a agentes desarrollado por Kirill Smolnikov (CapyAgent), publicado bajo licencia Apache-2.0. Se distribuye principalmente en formato GGUF para su uso con llama.cpp y está diseñado con prioridad explícita por el ruso, aunque también soporta inglés. La versión publicada en este repositorio es la v0.6-flagship, cuantizada en Q4_K_M (17,72 GB) junto con un proyector de visión BF16 independiente (931 MB).

El modelo parte de una base de 27.320.697.856 parámetros y emplea una arquitectura transformer con atención estándar, sin datos públicos sobre su composición exacta. Incorpora un mecanismo Native MTP (multi-token prediction) embebido en 15 tensores, que permite decodificación especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`. El contexto declarado alcanza los 262.144 tokens, lo que lo sitúa en la gama alta para tareas de agente con historiales largos.

Su relevancia actual radica en la combinación de tres factores poco frecuentes en modelos de este tamaño: soporte multimodal (visión), entrenamiento específico para tool calling y recuperación ante errores en entornos de agente, y un enfoque prioritario en ruso que cubre un hueco en el ecosistema open source. El ajuste se realizó mediante LoRA SFT de 1.100 pasos, fusionado posteriormente en los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles); incluye Native MTP con `nextn_predict_layers=1` y proyector de visión BF16 |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (no es MoE según la informacion disponible) |
| Longitud de contexto | 262.144 tokens (declarado en GGUF); pruebas publicadas con `ctx=65536` |
| Tipos de cuantizacion | Q4_K_M (17,72 GB); proyector de visión en BF16 (931 MB) |
| Idiomas soportados | Ruso (prioritario), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` separado para visión |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna más allá de que se trata de un transformer de 27.320 millones de parámetros con un módulo Native MTP embebido (`mtp.layers.0`, 15 tensores, `nextn_predict_layers=1`). Este módulo habilita decodificación especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`, lo que permite generar varios tokens por paso de verificación y reducir latencia en inferencia. El modelo incorpora además un proyector de visión BF16 independiente (`mmproj-Ameli-27B-BF16.gguf`, 931 MB) que se carga junto al modelo principal para tareas multimodales.

El entrenamiento consistió en un LoRA SFT de 1.100 pasos, posteriormente fusionado en los pesos. Según la model card, el ajuste cubre cuatro ejes: razonamiento en ruso dentro de etiquetas think, selección e invocación de herramientas, recuperación tras errores y resistencia a inyección indirecta de prompts. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El `chat_template.jinja` se distribuye limpio y el formato de razonamiento se activa con `--reasoning-format deepseek` en llama-server.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con razonamiento explícito en etiquetas think.
- Razonamiento matemático: 92,57 % en GSM8K y 71,6 % en MATH-500 según los datos del autor.
- Generación de código: 81,1 % pass@1 en HumanEval y 75,4 % en MBPP.
- Tool calling y function calling: 78,18 % Macro AST y 80,56 % Micro AST en BFCL v3 Non-Live.
- Comportamiento agéntico multi-paso: selección de herramienta, ejecución en sandbox y recuperación ante errores (13/15 en error_recovery dentro del test Agent80).
- Resistencia a inyección indirecta de prompts (20/20 en no_tool_safety del test Agent80).
- Capacidades multimodales de visión mediante el proyector `mmproj` (5/5 en las pruebas de visión del autor).
- Decodificación especulativa nativa mediante Native MTP.
- Soporte multilingüe limitado a ruso e inglés.

## Casos de uso

- Atención al cliente en ruso: el modelo puede gestionar conversaciones multi-turno con historiales largos gracias a su ventana de 262.144 tokens y a su entrenamiento prioritario en ruso, lo que reduce la tasa de respuestas fuera de registro idiomático.
- Agentes de automatización con tool calling: integrable en pipelines donde el modelo debe seleccionar entre múltiples herramientas (APIs, bases de datos, ejecutores de código) y recuperarse de fallos, aprovechando el ajuste específico en error_recovery y sandbox_exec.
- Asistente de código en producción: con 81,1 % en HumanEval y soporte de function calling, puede integrarse en flujos de CI/CD para generación de tests, revisión de parches y autocompletado contextual.
- Procesamiento de documentos con OCR y razonamiento: el proyector de visión permite extraer información de capturas, diagramas o formularios y razonar sobre ella en ruso o inglés.
- Análisis matemático y financiero: los resultados en GSM8K (92,57 %) y MGSM-ru (88,00 %) lo hacen adecuado para resolución de problemas aritméticos y de enunciado en ruso, con verificación paso a paso en etiquetas think.
- Despliegue en hardware de gama media: al distribuirse en Q4_K_M (17,72 GB), puede ejecutarse en una sola GPU de 24 GB (RTX 4090, L4, A10G) con llama.cpp, lo que facilita prototipado y despliegues on-premise sin clúster.
- Moderación y filtrado con resistencia a inyección: el ajuste en no_tool_safety y la robustez frente a inyección indirecta permiten usarlo como capa de validación en pipelines de agentes expuestos a contenido externo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente), obtenidos con `Ameli-27B-Q4_K_M.gguf` en llama-server sobre NVIDIA L4, `slots=8`, `ctx=65536`, KV-cache `q8_0`, `temperature=0.0`, `max_tokens=4096`.

| Benchmark | Split / tamano | Metrica | Resultado |
|---|---|---|---|
| IFEval | 541 prompts | Prompt Strict / Inst Strict | 78,37 % / 78,66 % (Loose 79,85 % / 79,74 %) |
| HumanEval / HumanEval+ | 164 tareas | pass@1 Base / Plus | 81,1 % / 75,6 % |
| MBPP / MBPP+ | 378 tareas | pass@1 Base / Plus | 75,4 % / 64,0 % |
| GSM8K | 1.319 test | Accuracy | 92,57 % (1221/1319) |
| MATH-500 | 500 tareas | Accuracy | 71,6 % (358/500) |
| MGSM-ru | 250 tareas (ru) | Accuracy | 88,00 % (220/250) |
| BFCL v3 Non-Live | 1.240 casos | Macro / Micro AST | 78,18 % / 80,56 % |

Desglose adicional declarado por el autor:

| Prueba | Resultado |
|---|---|
| MATH-500 por niveles (L1-L5) | 97,67 % / 92,22 % / 81,90 % / 68,75 % / 44,03 % |
| BFCL simple | 93,00 % (372/400) |
| BFCL multiple | 93,00 % (186/200) |
| BFCL parallel | 51,50 % (103/200) |
| BFCL parallel_multiple | 75,50 % (151/200) |
| BFCL irrelevance | 77,92 % (187/240) |
| Agent80 (Q4_K_M) | 78/80 (97,5 %): tool_select 25/25, no_tool_safety 20/20, error_recovery 13/15, sandbox_exec 20/20 |
| Identidad | 20/20 (identity_leaks=0, cjk=0) |
| Vision + Native MTP | 5/5 en modo normal y con `--spec-type draft-mtp --spec-draft-n-max 3` |

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 18 GB para los pesos, más overhead de KV-cache. Con `ctx=65536` y KV-cache `q8_0` el consumo adicional ronda varios GB, por lo que se recomienda al menos 24 GB de VRAM para contextos largos.
- GPU recomendadas: NVIDIA L4 (usada por el autor en las pruebas), A10G, RTX 4090, A100 y H100 para despliegues con mayor concurrencia o contextos completos de 262.144 tokens.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M y contextos moderados; en GPUs de 16 GB no cabe sin cuantizaciones más agresivas (no publicadas en este repositorio).
- Opciones de despliegue: llama.cpp / llama-server (soporte nativo de `mmproj` y `--spec-type draft-mtp`), integrable en Ollama y en otros frontends compatibles con GGUF. No se menciona soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no se publican cifras de tokens por segundo. El autor reporta que el modo `--spec-type draft-mtp --spec-draft-n-max 3` funciona correctamente, lo que sugiere ganancias de latencia frente a decodificación autoregresiva estándar, pero sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación numérica no está disponible. A modo orientativo de categoría:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ameli-27B | 27,3 B | 262.144 | Apache-2.0 | Multimodal, ruso prioritario, tool calling |
| Alternativas de ~27-32 B open source | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado con prioridad en ruso, el comportamiento en otros idiomas distintos del inglés puede degradarse.
- Riesgo de alucinación: no se publican evaluaciones específicas de factualidad; los benchmarks presentados miden instrucciones, código, matemáticas y tool calling, no veracidad.
- Limitación de presupuesto de razonamiento: con `max_tokens=4096` el autor registra 143 truncamientos por longitud en MATH-500 (111 con contenido vacío) y 72 en IFEval; en cadenas de razonamiento largas conviene ampliar el límite de tokens.
- Idiomas: solo ruso e inglés declarados; no hay soporte verificado de castellano ni de otros idiomas.
- Tool calling en paralelo: el rendimiento cae a 51,50 % en la categoría `parallel` de BFCL v3, muy por debajo de `simple` y `multiple` (93,00 %); no es fiable para invocaciones paralelas complejas.
- Benchmarks no verificados: todos los resultados proceden del autor (`verified: false` en el model-index) y se obtuvieron con una única configuración de llama-server; no hay replicación independiente.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar los pesos antes de desplegar en producción.
- Formato: la distribución es únicamente GGUF Q4_K_M más el proyector de visión; no se publican pesos en safetensors ni cuantizaciones alternativas en este repositorio, lo que limita el ajuste fino y el despliegue en stacks que no sean llama.cpp.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/smolnikov/Ameli-27B-GGUF
- Colección de la familia Ameli: https://huggingface.co/smolnikov/ameli
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
- Benchmarks públicos en JSON: https://huggingface.co/smolnikov/Ameli-27B-GGUF/blob/main/benchmarks_public.json
