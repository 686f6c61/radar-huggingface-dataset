# opencsg/Agentic-27B-V2

## Resumen

OpenCSG Agentic-27B-V2 es un ajuste fino de tipo LoRA SFT sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por OpenCSG como tercera iteración pública de su familia Agentic. El modelo está orientado específicamente a tareas de agente: uso de herramientas, function calling, automatización de flujos de trabajo entre sistemas SaaS y reparación de código en repositorios reales. Con 27.781.427.952 parámetros (27B densos) y pesos en safetensors, se distribuye como un modelo multimodal image-text-to-text que hereda la torre visual del Qwen3.8 original.

La propuesta diferencial del modelo no es arquitectónica sino metodológica: el entrenamiento se construye a partir de fallos reales registrados en la plataforma de OpenCSG, que se reproducen en entornos verificables y solo se incorporan al dataset las trayectorias que superan un validador determinista. Según la model card, esto permite que el modelo alumno supere al profesor que generó los datos (DeepSeek-V4.1-Flash) en AutomationBench, con 25/60 frente a 20/60. Es relevante ahora porque demuestra que un ajuste fino selectivo sobre un modelo de 27B puede superar a modelos de mayor escala de la misma familia en tareas agénticas concretas.

El modelo se publica bajo la licencia OpenCSG Model and Dataset License, con soporte declarado solo para chino e inglés, y está pensado para despliegue en una única GPU de 80 GB en BF16. La información pública disponible es limitada: la model card está truncada y no detalla la composición completa del dataset, la longitud de contexto efectiva tras el ajuste ni la mayoría de resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso heredado de Qwen3.8-27B, con torre visual (pipeline image-text-to-text) y modulo MTP |
| Parametros totales | 27.781.427.952 (27B densos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan GGUF ni AWQ) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | OpenCSG Model and Dataset License (license: other) |
| Formato de pesos | Safetensors (libreria transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.8-27B: un transformer denso de 27B parámetros con capacidad multimodal de entrada (image-text-to-text), al que OpenCSG añade un módulo MTP (multi-token prediction) cuyos pesos se distribuyen junto al modelo. El ajuste se realiza mediante LoRA SFT, no mediante preentrenamiento ni RL, y el modelo conserva la torre visual y el tokenizador del base. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la descripción metodológica.

La innovación principal es el pipeline de generación de datos, denominado por el autor como «real usage data → environment reproduction → targeted data supplementation». Los fallos reales se reproducen en entornos ejecutables con validadores deterministas (comparación del estado final del sistema en tareas de negocio, tests ocultos en tareas de código) y solo las trayectorias que pasan la validación entran en el SFT. El dataset combina tres fuentes: trayectorias de remediación (fallos resueltos), trayectorias propias correctas del modelo de 27B y datos generales, con el presupuesto asignado prioritariamente a las regiones débiles y con menor cobertura. Las trayectorias profesor se generan con DeepSeek-V4.1-Flash-1017 desplegado de forma privada, sin APIs externas. La model card cita como base metodológica EvoSyn, AutoDataBench, Kimi K2, EnvFactory/EnvScaler y el informe técnico de DeepSeek-V4.1-Flash.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Entrada de imágenes junto a texto (pipeline image-text-to-text heredado del base).
- Uso de herramientas y function calling, con etiquetas específicas de invocación en el formato del base.
- Ejecución de flujos de trabajo agénticos multi-paso sobre sistemas SaaS (automatización de negocio).
- Reparación de código en repositorios reales, orientada a tareas tipo SWE-bench.
- Razonamiento de tipo thinking heredado del modelo base Qwen3.8.
- Capacidad de operar como agente autónomo con validación de estado final del entorno.
- No se documenta soporte de audio ni de salida multimodal.

## Casos de uso

- Automatización de flujos de trabajo entre sistemas SaaS: el modelo puede orquestar secuencias de llamadas a APIs de CRM, correo o gestión de tickets, validando el estado final de cada sistema; es el escenario principal de entrenamiento según AutomationBench.
- Agente de reparación de código en CI/CD: dado un fallo de test en un repositorio, el modelo puede localizar el archivo, proponer un parche y verificar contra tests ocultos, con una tasa declarada del 91,67% en SWE-bench Pro sobre el subconjunto evaluado.
- Asistente de atención al cliente con herramientas: puede consultar pedidos, modificar estados y escalar incidencias mediante function calling, manteniendo coherencia multi-turno en chino e inglés.
- Automatización de back-office: generación de informes a partir de datos estructurados y ejecución de tareas repetitivas con verificación de resultado, aprovechando el modo agente.
- Copiloto de desarrollo en IDE: sugerencias de parches y refactorizaciones con contexto de repositorio, integrable vía vLLM en un servidor interno.
- Procesamiento de documentos con imagen: al heredar la entrada multimodal, puede extraer información de capturas o formularios escaneados y encadenar acciones sobre el resultado.
- Despliegue privado en empresa: al caber en una GPU de 80 GB en BF16 y no depender de APIs externas en su pipeline de datos, encaja en entornos con requisitos de soberanía del dato.

## Benchmarks y rendimiento

| Benchmark | Qwen3.8-27B (base) | Agentic-27B-V2 | Profesor (DeepSeek-V4.1-Flash) | Qwen3.8-Max-0902 |
|---|---|---|---|---|
| AutomationBench | 18/60 (30,00%) | 25/60 (41,67%) | 20/60 | 20/60 |
| SWE-bench Pro | 51/60 (85,00%) | 55/60 (91,67%) | 56/60 | 45/60 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Las cifras anteriores corresponden a subconjuntos held-out de 60 tareas y no deben interpretarse como resultados sobre el conjunto completo de cada benchmark.

## Requisitos de hardware

- VRAM estimada: aproximadamente 55,6 GB para los pesos en BF16 (27,78B parámetros × 2 bytes), más overhead de KV cache y activaciones; en la práctica requiere una GPU de 80 GB para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en consumer GPU no cabe en BF16 (una RTX 4090 de 24 GB no es suficiente). Sería necesario cuantizar a 4 bits (aproximadamente 14-16 GB) para caber en GPUs de consumo, aunque el autor no publica pesos GGUF ni AWQ.
- Opciones de despliegue: transformers, vLLM (etiqueta oficial del modelo), y en principio cualquier runtime compatible con safetensors y arquitectura Qwen3.8; llama.cpp u Ollama requerirían conversión a GGUF no oficial.
- Latencia y throughput: no disponibles en la información proporcionada. El módulo MTP adjunto puede emplearse para decodificación especulativa y mejorar el throughput, pero no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AutomationBench | SWE-bench Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Agentic-27B-V2 | 27B densos | No disponible | 25/60 | 55/60 | OpenCSG Model and Dataset License | Hugging Face |
| Qwen3.8-27B (base) | 27B densos | No disponible | 18/60 | 51/60 | Licencia Qwen | Hugging Face |
| Qwen3.8-Max-0902 | No disponible (mayor escala) | No disponible | 20/60 | 45/60 | Licencia Qwen | API / Hugging Face |
| DeepSeek-V4.1-Flash-1017 (profesor) | No disponible | No disponible | 20/60 | 56/60 | No disponible | No disponible |

La comparación se limita a los datos publicados por el autor en la model card; no hay información independiente que permita verificar estos resultados ni comparar con modelos de otros proveedores en las mismas condiciones.

## Limitaciones y advertencias

- Los benchmarks publicados se evalúan sobre subconjuntos de 60 tareas, lo que implica un margen de error elevado; una diferencia de 1-4 tareas no es estadísticamente concluyente.
- Los resultados proceden del propio autor y no han sido replicados de forma independiente.
- Soporte lingüístico limitado a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea inferior al del base.
- La licencia OpenCSG Model and Dataset License es de tipo «other» y requiere revisión legal antes de uso comercial; el autor ofrece contacto para licencia comercial, lo que sugiere restricciones adicionales.
- No se documenta la longitud de contexto efectiva tras el ajuste LoRA; el contexto del base puede no haberse preservado íntegramente.
- Riesgo de alucinación en tool calling: aunque el entrenamiento filtra trayectorias por validador, en producción fuera de los entornos entrenados puede invocar herramientas inexistentes o con argumentos incorrectos.
- El ajuste está sesgado hacia los dominios de los fallos reales recogidos en la plataforma de OpenCSG; el rendimiento en dominios no representados puede degradarse.
- No se publican pesos cuantizados, lo que dificulta el despliegue en hardware de consumo.
- No hay información sobre sesgos demográficos, de género o culturales evaluados.
- El módulo MTP añade complejidad de despliegue y requiere soporte específico en el runtime.

## Enlaces

- Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos OpenCSG: https://huggingface.co/opencsg
- Licencia: https://huggingface.co/opencsg/Agentic-27B-V2/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Contacto para licencia comercial: lorraineg@opencsg.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper EvoSyn: https://arxiv.org/html/2610.12593
- Paper AutoDataBench: https://arxiv.org/html/2609.35025
- Paper Kimi K2: https://arxiv.org/html/2507.20534
- Informe técnico DeepSeek-V4.1-Flash: https://arxiv.org/pdf/2609.19969
