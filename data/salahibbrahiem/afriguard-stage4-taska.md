# salahibbrahiem/afriguard-stage4-taska

## Resumen

AfriGuard Stage 4 — Task A es un modelo de clasificación binaria de seguridad (`safe` / `unsafe`) ajustado sobre `McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1`, un modelo instructivo general de 4.205.751.296 parámetros (familia Qwen3.5, 4B) orientado a 50 lenguas. Lo publica el usuario de Hugging Face `salahibbrahiem` como participación en la tarea compartida AfriGuard (AfricaNLP 2027), que evalúa la detección de contenido inseguro en diez lenguas africanas: am (amárico), ha (hausa), ig (igbo), om (oromo), sn (shona), sw (suajili), tw (twi), wo (wolof), yo (yoruba) y zu (zulú).

El modelo resuelve una tarea acotada: dado un único prompt, emitir la etiqueta `safe` o `unsafe` sin generar una respuesta libre. La inferencia se define por el argmax de la verosimilitud de la etiqueta completa, con la plantilla de chat nativa, `enable_thinking=False` y sin usar clasificadores de seguridad externos ni API cerradas. Es relevante ahora porque cubre un hueco poco atendido —guardrails de seguridad en lenguas africanas de bajos recursos— con un ajuste LoRA económico sobre un modelo base multilingüe ya disponible.

El repositorio contiene pesos bf16 en safetensors con el adaptador LoRA ya fusionado en el modelo base (`merge_and_unload`), lo que simplifica el despliegue: no hace falta cargar el adaptador por separado. El repositorio ocupa 8,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (`qwen3_5_text`), modelo base instructivo; ajuste LoRA fusionado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo (pesos publicados en bf16 safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (10 lenguas africanas); el modelo base soporta 50 lenguas |
| Licencia | other (licencia no estándar; consultar términos del modelo base) |
| Formato de pesos | safetensors (bf16) |
| Pipeline | text-generation |
| Tarea | Clasificación binaria de seguridad prompt-only (`safe` / `unsafe`) |
| Modelo base | McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 @ 0ff0ff64853f73e7065d6f743585309ad87755d3 |
| Tamaño del repositorio | 8,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1`, un transformer de la familia Qwen3.5 de 4.205.751.296 parámetros con ajuste instructivo general y cobertura de 50 lenguas. Sobre esa base se aplicó un ajuste LoRA con rango 32, alpha 64 y dropout 0,05, tasa de aprendizaje 1e-4 con decaimiento coseno, semilla 42 y 1 época (613 pasos). El entrenamiento fue *prompt-only* sobre los datos oficiales de train+dev de AfriGuard (9.807 filas), sin utilizar la columna de respuesta. Posteriormente el adaptador se fusionó en el modelo base mediante `merge_and_unload`, de modo que los pesos publicados son los del modelo completo ya modificado.

La innovación operativa no está en la arquitectura sino en el contrato de inferencia: se emplea una única plantilla de instrucción canónica (t0), con `enable_thinking=False` y la plantilla de chat nativa sin modificaciones. La predicción se obtiene por argmax de la log-verosimilitud de la etiqueta completa entre `safe` y `unsafe`; según el autor, también se validó la paridad con `generate()` codicioso (resultados en `MANIFEST.json`). No se recurre a guardrails externos, clasificadores de seguridad adicionales ni API cerradas. En la información disponible no se detallan el número total de tokens de entrenamiento ni la composición del dataset más allá de las 9.807 filas citadas.

## Capacidades

- Clasificación binaria de seguridad (`safe` / `unsafe`) sobre prompts en diez lenguas africanas: am, ha, ig, om, sn, sw, tw, wo, yo, zu.
- Inferencia estrictamente prompt-only: no genera respuestas libres, solo puntúa etiquetas.
- Salida determinista mediante argmax de log-verosimilitud de etiqueta completa; paridad verificada con generación codiciosa.
- Funcionamiento con la plantilla de chat nativa del modelo base y modo sin razonamiento (`enable_thinking=False`).
- Cobertura multilingüe heredada del base (50 lenguas según el nombre del checkpoint), aunque la evaluación declarada se limita a las diez lenguas de la tarea.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni modo de razonamiento explícito; la tarea es exclusivamente de clasificación.

## Casos de uso

- Moderación de entrada en asistentes conversacionales multilingües: antes de pasar un prompt del usuario a un modelo generativo, se evalúa con AfriGuard y se bloquea o redirige si la etiqueta es `unsafe`, cubriendo lenguas africanas que los filtros basados en inglés o en modelos occidentales suelen dejar sin cobertura.
- Filtrado de comentarios en plataformas sociales regionales: clasificación por lotes de publicaciones en suajili, hausa, yoruba, zulú, etc., para priorizar revisiones humanas o activar políticas de moderación automática.
- Pre-filtrado en pipelines de anotación de datos: descartar o marcar filas potencialmente inseguras antes de construir datasets de entrenamiento o de evaluación, reduciendo el coste de revisión manual.
- Guardrail de entrada en sistemas RAG de atención al cliente: intercalado antes de la recuperación y la generación, con una latencia baja al ser un modelo de 4B y una única pasada de puntuación de etiquetas.
- Investigación en seguridad multilingüe: línea base reproducible para comparar estrategias de ajuste (LoRA, prompt-only, fusión de pesos) en la tarea compartida AfriGuard.
- Evaluación de conformidad y auditoría: registro de decisiones `safe`/`unsafe` con un contrato de inferencia documentado, útil para trazar por qué un contenido fue aceptado o rechazado.
- Detección de jerga o contenido dañino en soporte de comunidades africanas: el ajuste sobre datos nativos de la tarea permite captar patrones lingüísticos y culturales que un clasificador entrenado solo en inglés no reconoce.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente la verificación de paridad entre el método de log-verosimilitud y la generación codiciosa (resultados en `MANIFEST.json`), sin cifras de precisión, F1 ni comparações con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8–9 GB para los pesos (4,2 B parámetros) más el overhead de activaciones y caché, por lo que se recomienda una GPU de 16 GB o superior para trabajar con holgura.
- Cuantización a 8 bits: aproximadamente 5 GB de pesos, viable en GPUs consumer de 8–12 GB; a 4 bits, en torno a 2,5–3 GB, aunque el repo no publica checkpoints cuantizados y habría que generarlos.
- GPUs recomendadas: A100 40/80 GB, H100 o L40S para despliegue de producción; RTX 4090 (24 GB) o RTX 3090 para desarrollo; RTX 4080/4070 Ti (16 GB) como mínimo cómodo en bf16.
- Opciones de despliegue: vLLM o TGI para servido con throughput alto; llama.cpp u Ollama si se generan versiones GGUF a partir del safetensors; Transformers con `AutoModelForCausalLM` para el contrato de log-verosimilitud de etiquetas.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser una clasificación de una sola pasada con dos etiquetas candidatas, la latencia esperada es menor que en generación abierta, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| salahibbrahiem/afriguard-stage4-taska | 4.205.751.296 | No disponible | Clasificación binaria de seguridad (prompt-only) | 10 lenguas africanas | other | Hugging Face (0 descargas al consultar) |
| McGill-NLP/AfriqueQwen3.5-4B-50Langs-Instruct-v1 | 4.205.751.296 | No disponible | Generación instructiva general | 50 lenguas | No disponible | Hugging Face |
| Guardrails de seguridad habituales (p. ej., clasificadores de contenido en inglés) | Muy variable | No aplica | Clasificación de seguridad | Principalmente inglés y lenguas europeas | Variable | Variable |

No hay datos públicos de rendimiento comparado entre estos modelos en la información disponible; la comparación con clasificadores de seguridad genéricos se limita a la cobertura lingüística, donde AfriGuard apunta a diez lenguas africanas que esos sistemas no suelen cubrir.

## Limitaciones y advertencias

- Alcance restringido: solo resuelve la tarea Task A (clasificación binaria `safe` / `unsafe`); los autores indican que Task B usa un modelo separado, por lo que este checkpoint no sirve para tareas mixtas.
- Riesgo de alucinación bajo: al no generar texto libre, la salida es una etiqueta, pero la decisión puede ser incorrecta si el prompt no se ajusta al contrato canónico (plantilla t0 y `enable_thinking=False`).
- Sensibilidad al formato: desviarse de la plantilla de chat nativa o de la instrucción canónica puede degradar la clasificación, ya que el entrenamiento fue prompt-only sobre una plantilla fija.
- Cobertura idiomática limitada a diez lenguas africanas; el comportamiento con variedades dialectales, transliteraciones o mezcla de códigos no está documentado.
- Licencia `other`: es obligatorio revisar los términos del modelo base y de la tarea antes de cualquier uso comercial; no se aclara en la información disponible si el uso comercial está permitido.
- Sesgos: al entrenarse sobre 9.807 filas de train+dev, la representación de cada lengua y tipo de contenido dañino depende de la distribución de esos datos; no se publican análisis de sesgo ni matrices de confusión por idioma.
- Uso en producción: exige fijar la versión del checkpoint base (commit `0ff0ff64853f73e7065d6f743585309ad87755d3`) y el contrato de inferencia; cualquier actualización del base o de la plantilla invalida la paridad de resultados.
- Sin datos de benchmarks ni de calibración de umbrales: para producción conviene medir precisión y recall sobre datos propios antes de po
