# RJaat/muse-glimmer-30b-web-extract-lora

## Resumen

El modelo `RJaat/muse-glimmer-30b-web-extract-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base denso `meta-models/Muse-Glimmer-30B`, un transformer de 30.000 millones de parámetros. Lo desarrolla el usuario RJaat como cuarta entrada de su equipo en la competición White Circle Halo, en la pista `ft-meta`, y su propósito es muy concreto: extracción estructurada de datos a partir de texto de páginas web, devolviendo JSON que cumpla un esquema proporcionado en el prompt.

El adaptador se ha post-entrenado con Halo 1.3.0 (rama de competición) mediante GRPO sobre el dataset `RJaat/web-extract-v1`, y su relevancia radica en que demuestra una mejora medible en tareas de extracción con esquema: frente al modelo base, sube el field-F1 de 0,786 a 0,803 y la validez de esquema de 0,942 a 0,991 en un conjunto de evaluación de 75 páginas de dominios no vistos, manteniendo la tasa de fabricación en 0,0016 y sin degradar las capacidades generales (0,675 en ambos casos sobre 40 ítems).

Un detalle técnico destacable de la model card es el papel del esfuerzo de razonamiento: con la plantilla por defecto (`high`) el modelo consume los 1024 tokens nuevos en su segmento de razonamiento y no llega a emitir el JSON (0,527 F1, 0,70 de validez); con `low` obtiene 0,703 F1, 1,00 de validez y cero fabricación, con salidas más cortas. El adaptador ocupa 0,4 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-30B) con adaptador LoRA (PEFT) |
| Parametros totales | 30 000 millones (modelo base); el adaptador LoRA ocupa 0,4 GB en el repositorio |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (las secuencias de entrenamiento se fijaron en 4200 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el base se carga en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base `meta-models/Muse-Glimmer-30B` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso de 30 000 millones de parámetros (`MuseGlimmerForConditionalGeneration`, clase de Transformers). El post-entrenamiento se realizó con Halo 1.3.0 (rama de competición) usando GRPO sobre el dataset `RJaat/web-extract-v1`, con 3 épocas y secuencias de 4200 tokens. La model card documenta un problema de memoria relevante: un base denso de 30B más LoRA no cabe en 2×H100 con el ZeRO-2 por defecto de Halo; activando `fsdp_reshard_after_forward: true` (ZeRO-3) las 3 épocas se completan en unos 27 minutos en 2×H100.

La innovación práctica del trabajo no está en la arquitectura, sino en el control del esfuerzo de razonamiento. Todos los rollouts, el entrenamiento y la evaluación fijan una plantilla (`muse-glimmer-low-effort.jinja`) con `reasoning_strength` en `low` como valor por defecto. La model card advierte además de que, en vLLM, asignar `tok.chat_template = ...` después de `llm.get_tokenizer()` no cambia lo que renderiza vLLM; hay que pasar `reasoning_strength="low"` como kwarg de plantilla. El prompt de uso es un system prompt de "motor de extracción de datos preciso" y un user con el esquema JSON, el texto de la página y el prefijo `JSON:`.

## Capacidades

- Extracción estructurada de datos web: genera JSON conforme a un esquema proporcionado en el prompt, con alta validez de esquema (0,991 en el conjunto difícil de evaluación).
- Razonamiento controlable: soporta un segmento de razonamiento interno (etiquetas think) con niveles de esfuerzo; el adaptador está optimizado para esfuerzo `low`.
- Generación de texto y comprensión de documentos largos dentro de la ventana del modelo base (contexto exacto no disponible).
- Baja fabricación de datos: tasa de 0,0016 en el conjunto de evaluación, igual que el base.
- Capacidades generales preservadas: 0,675 en la comprobación de habilidad general de 40 ítems, idéntico al base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas como objetivo; el uso previsto es extracción en una sola pasada.
- Capacidades multilingües: solo inglés declarado.
- Visión y audio: no disponibles.

## Casos de uso

- Extracción de fichas de producto en comercio electrónico: dado un esquema con precio, marca, disponibilidad y especificaciones, el adaptador convierte el texto de la página en JSON válido, con la ventaja de que la validez de esquema medida es del 0,991 frente al 0,942 del base.
- Scraping estructurado a escala con validación automática: al reducir los JSON inválidos a menos del 1 %, se puede encadenar un validador de esquema y reintentar solo los fallos, bajando el coste de post-procesado.
- Enriquecimiento de bases de datos de leads o empresas: extraer razón social, sector, dirección y datos de contacto de páginas corporativas con dominios heterogéneos, escenario cubierto por la evaluación en 75 páginas de dominios no vistos.
- Monitorización de precios y catálogos: ejecutar el modelo periódicamente sobre páginas de la competencia y volcar los resultados a una tabla, aprovechando la baja tasa de fabricación (0,0016) para evitar datos inventados en producción.
- Extracción de metadatos de artículos y publicaciones: título, autores, fecha y resumen a partir de HTML textualizado, con salida directamente insertable en un índice de búsqueda.
- Procesamiento de ofertas de empleo: normalizar descripciones libres en campos estructurados (puesto, ubicación, salario, requisitos), un caso realista dado que la model card menciona un conjunto de "fresh job pages" de Linkup (52 páginas sin solapamiento con entrenamiento, resultados pendientes).
- Pipelines de CI/CD para regresión de extracción: usar el adaptador como referencia con esfuerzo `low` fijo para comparar contra nuevas versiones del extractor, ya que la plantilla y la configuración de evaluación están versionadas en el repositorio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre páginas reales retenidas, 3 semillas y esfuerzo de razonamiento bajo:

| Conjunto de evaluacion | Metrica | Base | Este adaptador |
|---|---|---|---|
| real v2 hard (75 paginas de dominios no vistos) | field-F1 | 0,786 | 0,803 |
| real v2 hard | esquema valido | 0,942 | 0,991 |
| real v2 hard | fabricacion | 0,0016 | 0,0016 |
| fresh job pages (Linkup, 52, sin solapamiento) | field-F1 | TBD | TBD |
| comprobacion de habilidad general (40 items) | global | 0,675 | 0,675 |

Comparación de esfuerzo de razonamiento sobre 10 páginas:

| Configuracion | field-F1 | Esquema valido | Fabricacion | Notas |
|---|---|---|---|---|
| Esfuerzo `high` (plantilla por defecto del hub) | 0,527 | 0,70 | no disponible | Agota los 1024 tokens nuevos en el segmento de razonamiento y no emite JSON |
| Esfuerzo `low` | 0,703 | 1,00 | 0 | Salida mas corta |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el base de 30B en bfloat16 requiere aproximadamente 60 GB solo para pesos, más memoria para activaciones y KV cache; en cuantización de 4 bits bajaría a unos 15-18 GB, aunque no se documentan cuantizaciones del adaptador ni del base.
- GPU recomendadas: la model card cita 2×H100 para el entrenamiento con ZeRO-3; para inferencia, una H100 de 80 GB o una A100 de 80 GB cubren el base en bf16 sin cuantizar.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bf16; requeriría cuantización del base, no documentada para este adaptador.
- Despliegue: el ejemplo de uso emplea Transformers con `device_map="cuda"` y PEFT (`PeftModel.from_pretrained`). La model card menciona vLLM y advierte sobre cómo pasar `reasoning_strength="low"` como kwarg de plantilla; llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles. La model card solo indica que el esfuerzo `low` produce salidas más cortas que `high`, lo que reduce el coste de decodificación, y que el entrenamiento de 3 épocas tarda unos 27 minutos en 2×H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muse-glimmer-30b-web-extract-lora (este) | 30B (base denso) + LoRA | no disponible | Extraccion estructurada via GRPO | Apache 2.0 | Hugging Face (adaptador PEFT) |
| meta-models/Muse-Glimmer-30B (base) | 30B denso | no disponible | Modelo general | no disponible en la informacion | Hugging Face |
| Otras entradas del mismo equipo (3 previas, pista `ft-meta`) | no disponible | no disponible | Misma tarea y dataset, modelo y entrenamiento distintos | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada; la comparación cuantitativa directa con otros extractores estructurados no está disponible.

## Limitaciones y advertencias

- Solo inglés declarado: no se garantiza comportamiento en castellano ni en otros idiomas.
- Dependencia crítica del esfuerzo de razonamiento: con la plantilla por defecto (`high`) el modelo falla sistemáticamente en la tarea (0,527 F1, 0,70 de validez); es obligatorio fijar `low` en la plantilla o como kwarg en vLLM.
- Riesgo de alucinación: la tasa de fabricación medida es baja (0,0016) pero no nula; en producción conviene validar el JSON contra el esquema y contra fuentes.
- Resultados pendientes: el conjunto de ofertas de empleo de Linkup (52 páginas) figura como TBD, por lo que la generalización a ese dominio no está confirmada.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 en el adaptador, pero el modelo base `meta-models/Muse-Glimmer-30B` tiene su propia licencia no detallada aquí; hay que verificar sus condiciones antes de uso comercial.
- Sin descargas ni likes en el momento de la consulta (0 y 0), lo que implica poca validación externa.
- El adaptador no incluye los pesos del base: el despliegue requiere descargar el modelo de 30B completo, con el coste de almacenamiento y memoria asociado.
- La configuración de entrenamiento exige ZeRO-3 para caber en 2×H100; con ZeRO-2 falla por memoria.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RJaat/muse-glimmer-30b-web-extract-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/RJaat/web-extract-v1
- Competición White Circle Halo (pista `ft-meta`): no disponible (la model card remite al writeup en el fork de la competición, sin URL)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
