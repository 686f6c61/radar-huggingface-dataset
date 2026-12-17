# tharun1607/mabix-nexus-sql-qwen3-4b-lora

## Resumen

`mabix-nexus-sql-qwen3-4b-lora` es un adaptador LoRA (PEFT) desarrollado por el usuario `tharun1607` para el modelo base `Qwen/Qwen3-4B-Base` de Alibaba Cloud Qwen Team. No es un modelo autónomo: el repositorio distribuye únicamente los pesos delta del adaptador (132.187.888 bytes, 504 tensores en F32) junto con los ficheros de tokenizer y plantilla ChatML. Para utilizarlo es imprescindible descargar primero el modelo base y acoplarlo mediante `peft.PeftModel`.

El adaptador está especializado en tutoría de SQL para PostgreSQL y analítica de datos, orientado a un caso de uso educativo dentro de la plataforma Mabix Nexus AI (Adaptive Career Intelligence Platform). Se entrenó sobre un dataset sintético de 1.000 pares prompt-completion generados y aumentados mediante un pipeline automatizado (Adaption AutoScientist), con configuración LoRA de rango 16 sobre las siete proyecciones lineales del transformer.

Su relevancia es limitada pero concreta: demuestra un flujo reproducible de adaptación de bajo coste (33 millones de parámetros entrenables, 25 pasos de optimización) sobre un modelo de 4.000 millones de parámetros, con verificación de integridad de tensores y auditoría de calidad del dataset. La evaluación comparativa base frente a adaptado está pendiente de ejecución por falta de GPU adecuada en el entorno del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) con adaptador LoRA acoplado |
| Parametros totales | No disponible (modelo base Qwen3-4B; adaptador con 33.030.144 parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (adaptador en F32; el modelo base admite las cuantizaciones estándar de Qwen3, no detalladas aquí) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT LoRA (tensores delta en F32, 504 tensores); requiere safetensors del modelo base |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3-4B-Base` es un transformer decoder-only con 36 capas ocultas, `hidden_size=2560`, `intermediate_size=9728`, 32 cabezas de atención Q, 8 cabezas KV, `head_dim=128` y vocabulario de 151.936 tokens en `bfloat16`. Sobre él se aplica un adaptador LoRA con rango `r=16`, `lora_alpha=32`, `lora_dropout=0.0`, sin DoRA ni rsLoRA, dirigido a las siete proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

El entrenamiento se realizó con el pipeline Adaption AutoScientist en dos etapas: una fase de invención que generó 500 filas semilla de tutoría PostgreSQL (evaluación A, 9/9) y una fase de aumento que las expandió a 1.000 filas (500 originales y 500 similares, dominio `code`). La auditoría local reporta 0 filas malformadas, 0 duplicados, 0 errores de sintaxis `sqlparse` sobre 3.105 sentencias SQL y 0 colisiones con los conjuntos de evaluación reservados (`max_token_jaccard=0.3191`). La configuración de entrenamiento fue de 1,0 época, 25 pasos, `train_batch_size=2`, LR coseno de 5e-5, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `train_on_inputs=false`. La pérdida de entrenamiento descendió de 1,1763 (paso 1) a 0,9639 (paso 25) y la de evaluación de 1,1025 (paso 5) a 0,9951 (paso 25), sin lotes con NaN.

## Capacidades

- Generación de texto conversacional en inglés orientada a tutoría de SQL.
- Redacción de consultas PostgreSQL de solo lectura con explicación concisa asociada.
- Explicación de conceptos de analítica de datos y de semántica SQL (por ejemplo, diferencias entre `WHERE` y `ON` en `LEFT JOIN`).
- Soporte de plantilla ChatML con roles `system`, `user` y `assistant`.
- Compatibilidad con el parámetro `enable_thinking=False` de la plantilla de chat del modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento extendido en la información disponible.
- Capacidad multilingüe no documentada; el repositorio declara únicamente inglés.

## Casos de uso

- Tutoría interactiva de SQL para estudiantes: el adaptador responde preguntas conceptuales sobre PostgreSQL (por ejemplo, semántica de joins o filtros) con una explicación breve, aprovechando el ajuste específico sobre 1.000 pares de tutoría.
- Asistente de analítica dentro de una plataforma de carrera profesional: integrado como componente de Mabix Nexus AI, genera consultas de solo lectura y explicaciones para usuarios que aprenden análisis de datos.
- Generación asistida de consultas de solo lectura: útil en entornos educativos o de prototipado donde se requiere una consulta PostgreSQL correcta sintácticamente y comentada, sin riesgo de escritura.
- Revisión de conceptos SQL en documentación interna: el modelo puede producir explicaciones concisas de patrones frecuentes (`LEFT JOIN`, agregaciones, filtros) para bases de conocimiento técnicas.
- Formación interna de equipos junior: como apoyo en sesiones de onboarding donde se plantean dudas puntuales de sintaxis y semántica de PostgreSQL.
- Evaluación comparativa de técnicas LoRA: el repositorio sirve como referencia reproducible (configuración, hiperparámetros, auditoría de dataset) para investigadores que estudian adaptación de bajo rango sobre modelos Qwen3.
- Prototipado de asistentes conversacionales especializados: la plantilla ChatML y el script de carga con `PeftModel` permiten integrar el adaptador en pipelines de generación con `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de evaluación reportado es la métrica interna de la plataforma Adaption: `best_win_rate = 0.6944` (69,44 % de tasa de victoria en juicio por pares frente a un objetivo de 0,7). El propio autor advierte que se trata de una puntuación de preferencia de un juez por pares, no de una precisión de ejecución determinista. La comparación en tiempo de ejecución entre modelo base y adaptado está marcada como `NOT STARTED / PENDING COMPUTE`.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base `Qwen/Qwen3-4B-Base` ocupa aproximadamente 8,0 GB de pesos; en `bfloat16` requiere entre 8,8 y 9,7 GB de VRAM según el autor. El adaptador LoRA añade 132 MB adicionales.
- GPU recomendadas: el autor indica una GPU de al menos 16 GB (`T4`, `L4`, `A10G`) para reproducir la evaluación completa de 20 preguntas base frente a adaptado.
- Compatibilidad con GPU de consumo: no cabe en una RTX 3050 A de 4 GB (limitación explícita del autor). No se documenta compatibilidad con otras GPU de consumo; sería necesario cuantizar el modelo base para intentarlo.
- Opciones de despliegue: carga mediante `transformers` (>=4.51.0), `peft` (>=0.15.1), `accelerate` y `safetensors`. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mabix-nexus-sql-qwen3-4b-lora` | Adaptador LoRA sobre Qwen3-4B (33 M entrenables) | No disponible | Tutoría SQL PostgreSQL | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen3-4B-Base` | ~4.000 M | No disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.5-9B` (referenciado en la model card) | ~9.000 M | No disponible | Modelo base generalista | No disponible | Hugging Face |

La model card menciona un intento fallido de adaptación sobre `Qwen/Qwen3.5-9B` (run `9c1ce191-...`) que abortó en 0 iteraciones por un mapeo incorrecto de `"prompt"` a `original_prompt` nulo. No se dispone de más comparativas con otros adaptadores SQL.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y cargar `Qwen/Qwen3-4B-Base` antes de aplicar el adaptador mediante `peft.PeftModel`. El repositorio solo contiene los pesos delta.
- Entrenado exclusivamente en inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- El dataset de entrenamiento es sintético (1.000 filas generadas y aumentadas automáticamente); no se documenta validación con datos reales de producción.
- La evaluación comparativa base frente a adaptado está pendiente de ejecución; no existen métricas de precisión de ejecución SQL deterministas.
- La métrica `best_win_rate = 0.6944` es una preferencia de juez por pares y no debe interpretarse como exactitud de ejecución.
- Riesgo de alucinación en consultas SQL no cubiertas por el dataset de tutoría; el autor recomienda uso de solo lectura.
- El modelo base Qwen3-4B tiene sesgos generales no evaluados en este adaptador.
- La licencia Apache-2.0 permite uso comercial, pero el adaptador hereda las limitaciones del modelo base y no se ha validado en producción.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso comunitario.
- El tamaño del repo es 0,0 GB según Hugging Face, coherente con un adaptador pequeño; verificar la integridad de los tensores (504/504) antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tharun1607/mabix-nexus-sql-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Proyecto Mabix Nexus AI: https://github.com/tharunagarwal1607-ctrl/Mabix-Nexus-AI
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de Transformers: https://huggingface.co/docs/transformers
