# XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B

## Resumen

MiMo-V2.6-Distill-Qwen-9B es un modelo de 9.409.813.744 parámetros desarrollado por el equipo Xiaomi MiMo (Xiaomi) mediante ajuste supervisado (SFT) sobre Qwen3.5-9B. El modelo está orientado a tareas agénticas: programación, uso de herramientas, tareas generales de agente, codificación visual y ciberseguridad. Se publica como punto de partida para investigación abierta en aprendizaje por refuerzo agéntico, según indica la propia model card.

El modelo parte de la arquitectura de Qwen3.5-9B (familia transformer densa, pipeline image-text-to-text) y ha sido especializado con una mezcla de datos generada por MiMo que totaliza 77.400 millones de tokens, de los cuales 27.200 millones son tokens con pérdida. La distribución del corpus está dominada por código (29,9 % del total), seguido de tareas generales (28,5 %), visión (27,4 %) y ciberseguridad (14,2 %).

Su relevancia actual radica en que ofrece, con licencia MIT, un checkpoint SFT de 9B con capacidad multimodal y un modo de razonamiento explícito (`enable_thinking`), pensado para servir de base en pipelines de RL agéntico y despliegues de agentes en producción. Con más de 41.000 descargas y 708 likes en Hugging Face, es una de las referencias abiertas de la familia MiMo V2.6.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`); multimodal image-text-to-text |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada (repo en safetensors; el ecosistema Qwen3.5 permite cuantizaciones GGUF/AWQ vía terceros, no confirmado por el autor) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |
| Modelo base | Qwen/Qwen3.5-9B (finetune) |
| Tamaño del repositorio | 18,8 GB |
| Plantilla de chat | Incluida (MiMo v2.6 chat template) |
| Parser de razonamiento | `mimo` (SGLang) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de Qwen3.5-9B, un transformer denso de la familia Qwen3.5 con capacidad de entrada imagen-texto. Xiaomi MiMo no modifica la arquitectura base: parte del checkpoint preentrenado y lo especializa con datos generados por la propia familia MiMo V2.6. El pipeline declarado es `image-text-to-text`, lo que confirma soporte de entrada visual además de texto.

El entrenamiento SFT empleó una mezcla ponderada de 77.400 millones de tokens totales, con 27.200 millones de tokens con pérdida. El desglose por dominio es: código 23.200 M (29,9 % del total, 7.300 M con pérdida), ciberseguridad 11.000 M (14,2 %, 4.800 M con pérdida), tareas generales 22.000 M (28,5 %, 5.700 M con pérdida) y visión 21.200 M (27,4 %, 9.400 M con pérdida). No se documentan en la información disponible fases de RLHF o DPO para este checkpoint; la model card lo presenta explícitamente como un punto de partida SFT para investigación posterior en RL. El modelo soporta un modo de razonamiento explícito activable mediante `chat_template_kwargs.enable_thinking`, con parser dedicado en SGLang.

## Capacidades

- Generación de texto y razonamiento con modo thinking explícito (contenido separado en `reasoning_content`).
- Programación y resolución de issues en repositorios reales (evaluado en SWE Verified y SWE Pro).
- Uso de herramientas y function calling (evaluado en Toolathlon-Verified).
- Tareas agénticas multi-paso en terminal y automatización (Terminal Bench 2.1, AutomationBench, JobBench).
- Codificación visual: entrada de imágenes combinada con tareas de código (pipeline image-text-to-text, evaluación MiMo Visual Coding).
- Ciberseguridad: tareas de análisis y razonamiento en dominio cyber (evaluación MiMo Cyber).
- Tareas de oficina y QA documental (OfficeQA).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Integración con API compatible con OpenAI mediante SGLang (`/v1`).

## Casos de uso

- Agentes de resolución de issues en repositorios: el modelo está entrenado para SWE Verified y SWE Pro, por lo que puede integrarse en pipelines que reciben un issue, navegan el código y proponen un parche, con un 61,1 en SWE Verified (avg@3) frente a 60,0 del base.
- Automatización de terminal y operaciones: con 37,1 en Terminal Bench 2.1 (avg@1), es adecuado para agentes que ejecutan comandos, interpretan salidas y encadenan pasos en entornos shell.
- Orquestación de herramientas en flujos de negocio: su 35,2 en Toolathlon-Verified permite construir asistentes que llaman APIs externas, consultan bases de datos y combinan resultados en una respuesta final.
- Asistentes de oficina y análisis documental: con 19,5 en OfficeQA, puede emplearse para extraer y razonar sobre documentos estructurados en tareas de back-office.
- Codificación asistida sobre capturas o diagramas: al ser image-text-to-text, admite entradas visuales para generar o corregir código a partir de mockups, errores en pantalla o diagramas de arquitectura.
- Analítica de seguridad defensiva: con 31,3 en MiMo Cyber (mini), sirve para triaje de alertas, explicación de hallazgos y generación de reglas, siempre con supervisión humana según las restricciones de uso.
- Base para investigación en RL agéntico: al publicarse como checkpoint SFT con licencia MIT, es un punto de partida para experimentos de refuerzo sobre tareas de agente y código.

## Benchmarks y rendimiento

Resultados publicados en la model card (checkpoint SFT, según el informe técnico de MiMo-V2.6):

| Dominio | Benchmark | Métrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Código | SWE Verified | avg@3 | 60,0 | 61,1 |
| Código | SWE Pro | avg@3 | 32,0 | 44,6 |
| Código | MiMo Code (mini)† | avg@3 | 19,5 | 51,6 |
| Cyber | MiMo Cyber (mini)† | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini)† | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini)† | avg@1 | 61,7 | 64,0 |

† Conjuntos de evaluación internos.

No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18,8 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica se recomienda 24 GB o más.
- GPU profesionales recomendadas: A100 (40/80 GB), H100 (80 GB), L40S (48 GB) para despliegues con contexto largo y concurrencia.
- GPU de consumo: viable en RTX 4090 (24 GB) en BF16 con contexto moderado; en RTX 3090 (24 GB) requiere control de longitud de contexto y batch. Para 16 GB o menos es necesaria cuantización (no publicada por el autor).
- Opciones de despliegue: SGLang es la vía documentada por el autor (build reciente con soporte Qwen3.5, `--reasoning-parser mimo`). El repo es compatible con `transformers`. No se documentan en la información disponible recetas oficiales para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B | 9,41 B (denso) | No disponible | Agéntico multimodal + código + cyber (SFT) | MIT | Hugging Face |
| Qwen3.5-9B (base) | ~9 B (denso) | No disponible | Modelo generalista multimodal | No disponible en la información | Hugging Face |
| MiMo-V2.6-Pro-RL | No disponible | No disponible | RL agéntico (modelo de referencia de la familia) | No disponible en la información | Hugging Face |

La comparación cuantitativa directa solo es posible frente a Qwen3.5-9B, del que se dispone de resultados en la tabla de benchmarks. Para MiMo-V2.6-Pro-RL no se han proporcionado especificaciones ni métricas en la información disponible.

## Limitaciones y advertencias

- Es un checkpoint SFT, no un modelo final entrenado con RL: su rendimiento puede mejorar sustancialmente con post-entrenamiento por refuerzo, y el autor lo presenta como base de investigación.
- Riesgo de alucinación inherente a modelos de 9B en tareas de razonamiento largo y generación de código; los resultados de benchmarks son medias agregadas y no garantizan corrección en casos individuales.
- No se documentan idiomas soportados ni evaluación multilingüe; el rendimiento fuera del inglés no está verificado.
- No se documenta la longitud de contexto soportada; planificar despliegues con contexto conservador hasta verificación empírica.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de uso: aunque la licencia es MIT, la model card incluye una lista de usos prohibidos (fines ilícitos, infracción de derechos, daño a personas, uso militar, actividades cibermaliciosas, tratamiento de datos personales sin base legal, scraping no autorizado y ejecución autónoma de acciones de alto riesgo sin supervisión humana). El propio aviso indica que no modifica la licencia, pero debe tenerse en cuenta en políticas de despliegue.
- Para producción en ciberseguridad se recomienda supervisión humana obligatoria, dado el dominio sensible del entrenamiento.
- El despliegue documentado depende de SGLang con soporte Qwen3.5; otras pilas de inferencia no están validadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de referencia de la familia (citado en la model card): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Documentación de SGLang: https://docs.sglang.io/get_started/install.html
- Sitio de Xiaomi MiMo: https://mimo.xiaomi.com/
- Contacto legal y de uso: mimo-legal@xiaomi.com
