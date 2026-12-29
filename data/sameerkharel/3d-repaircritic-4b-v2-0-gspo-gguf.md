# sameerkharel/3D-RepairCritic-4B-v2.0-GSPO-GGUF

## Resumen
3D-RepairCritic-4B-v2.0-GSPO-GGUF es la versión cuantizada en formato GGUF de 3D-RepairCritic-4B-v2.0-GSPO, un modelo multimodal de crítica de defectos en escenas y objetos 3D desarrollado por Sameer Kharel. Está orientado a tareas de inspección visual y verificación de reparaciones en contextos de modelado 3D, cinemática y física, y se distribuye junto a un proyector de visión en BF16 imprescindible para el pipeline multimodal. La arquitectura se basa en Qwen 3.5 (4.326.350.848 parámetros totales según metadatos del Hub) con capacidades de visión y el formato conversacional propio del modelo base.

La relevancia actual del modelo radica en su enfoque RLVR (reinforcement learning con reward verificable) entrenado mediante GRPO/GSPO sobre tareas supervisadas de detección de defectos 3D. El autor reporta en su model card resultados destacados sobre los conjuntos Real ReplicaCAD y Procedural PBR 3D, así como una mejora del 81,8 % (9/11) en tareas de reparación con Blender frente al 63,6 % de un agente sin crítico. Se proporciona bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en herramientas locales como llama-server, Ollama o LM Studio, con descarga verificada de alrededor de 1.014 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 multimodal (visión + texto), según etiquetas del repositorio |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (y proyector de visión BF16 obligatorio) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (incluye archivo `BF16-mmproj.gguf` para visión) |

## Arquitectura y entrenamiento
El modelo es una adaptación multimodal del modelo base Qwen 3.5 de 4.326.350.848 parámetros, según los metadatos del Hub. El modelo base 3D-RepairCritic-4B-v2.0-GSPO se entrenó mediante refuerzo con GSPO (variante de GRPO) sobre tareas de evaluación de defectos 3D, tal como indica el nombre y las etiquetas del repositorio (`grpo`, `gspo`, `vision`). La model card cita el título completo del modelo como "Multimodal Vision-RLVR Defect Critic for Agentic 3D, Kinematics, and Physics Verification", lo que indica un pipeline de aprendizaje por refuerzo con recompensas verificables sobre datos de inspección visual y telemetría de escenas 3D.

La versión GGUF es una conversión del modelo base realizada por el mismo autor, que mantiene el proyector de visión en BF16 (`BF16-mmproj.gguf`) para preservar el detalle de la entrada visual a 864x576 píxeles. La model card indica que este archivo es obligatorio junto con cualquiera de los dos GGUF cuantizados, y no debe omitirse. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de ajuste fino supervisado o RLHF.

## Capacidades
- Inspección visual de escenas y objetos 3D a partir de imágenes, incluyendo hojas de contacto 3x2.
- Detección y clasificación de defectos 3D (defect macro-F1, coincidencia exacta de defecto) en modos "image-only" y "telemetría completa".
- Generación de salida en JSON estricto cuando se solicita (por ejemplo, `Mode: image_only. Inspect the 3x2 contact sheet and return strict JSON`).
- Crítica de reparaciones para agentes de código orientados a Blender, con modo dual-pass.
- Soporte de visión multimodal a través del proyector BF16.
- Uso conversacional, según la etiqueta `conversational` y el renderizador Qwen 3.5.
- Integración con endpoints compatibles con OpenAI (`endpoints_compatible`) mediante `llama-server`.
- Compatibilidad con Ollama, llama.cpp y LM Studio según las etiquetas del repositorio.

## Casos de uso
- Crítica automática de reparaciones en Blender: el modelo actúa como crítico en un bucle dual-pass con un agente de código, identificando defectos residuales y evitando ediciones innecesarias; la model card reporta 9/11 reparaciones en un solo turno y 0 ediciones sobre escenas limpias.
- Verificación de activos 3D en pipelines de generación: a partir de hojas de contacto 3x2 de un objeto, el modelo devuelve JSON estricto con el tipo de defecto, útil como etapa de control de calidad en procesos de creación de mobiliario o ropa procedural.
- Inspección de escenas robóticas y de cinemática: el modo de telemetría completa permite combinar imágenes con datos de estado para validar si una reparación cumple las restricciones físicas o cinemáticas.
- Control de calidad en fabricación aditiva: análisis visual de renders turntable para detectar huecos, interpenetraciones o geometría rota antes del envío a impresión.
- Asistente local de depuración de escenas 3D con coste cero de API: desplegado con `llama-server` o Ollama, se integra con Blender MCP, Claude Code o Cursor sin salida a servicios en la nube.
- Generación de anotaciones para datasets de aprendizaje por refuerzo: el modelo produce etiquetas de defecto sobre escenas sintéticas que pueden reutilizarse como reward en pipelines RLVR.
- Educación y revisión de modelos 3D de terceros: crítica local de assets en un entorno de escritorio con GPU de 6 GB o Apple Silicon de 8 GB usando la cuantización Q4_K_M.

## Benchmarks y rendimiento

Según los datos publicados en la model card:

| Benchmark | Modo | Defect Macro-F1 | Exact Defect Match | 2-Bug Hard Exact | Clean False Alarms |
|---|---:|---:|---:|---:|---:|
| Real ReplicaCAD Furniture + Cloth (n=80, no visto) | Image-Only | 97,5 % | 96,2 % | 100,0 % | 0,0 % |
| Real ReplicaCAD Furniture + Cloth (n=80, no visto) | Telemetría completa | 100,0 % | 100,0 % | 100,0 % | 0,0 % |
| Procedural PBR 3D (n=200, no visto) | Image-Only | 94,2 % (base: 12,0 %) | 92,0 % | 91,1 % | 0,0 % |
| Procedural PBR 3D (n=200, no visto) | Telemetría completa | 98,2 % (base: 17,2 %) | 97,5 % | 95,6 % | 0,0 % |

| Condición en Blender 5.2 (11 rotos + 1 trampa limpia) | Roto reparado | Limpio preservado | Tokens totales |
|---|---:|---:|---:|
| Agente de código sin crítico | 7/11 (63,6 %) | Sí | 236 |
| Agente de código + crítico base Qwen 3.5-4B sin tocar | 7/11 (63,6 %) | No (lo rompió) | 3.312 |
| Agente de código + 3D-RepairCritic-4B-v2.0-GSPO (dual-pass) | 9/11 (81,8 %, todas en 1 turno) | Sí (0 ediciones) | 1.910 (-42 % frente al base) |

No se han publicado resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Q4_K_M (~2,82 GB): cabe en GPU de 6 GB, Apple Silicon de 8 GB o portátil con CPU; recomendado por el autor por su equilibrio velocidad/calidad.
- Q8_0 (~4,61 GB): recomendado para GPU de 8 GB o más o Apple Silicon de 16 GB; precisión casi sin pérdida.
- `BF16-mmproj.gguf` (~676 MB): imprescindible junto a cualquiera de los dos GGUF para mantener el detalle visual a 864x576.
- GPU recomendadas: no se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible; los requisitos indicados son por tamaño de memoria (6 GB para Q4_K_M, 8 GB para Q8_0).
- Despliegue con `llama-server` (`llama-server -hf sameerkharel/3D-RepairCritic-4B-v2.0-GSPO-GGUF:Q4_K_M --port 8080`), `llama-mtmd-cli` para prueba CLI con imagen, y Ollama mediante Modelfile que carga `Qwen3.5-4B.Q4_K_M.gguf` y `Qwen3.5-4B.BF16-mmproj.gguf` con `RENDERER qwen3.5`, `PARSER qwen3.5` y `temperature 0.0`. También compatible con LM Studio según etiquetas.
- Latencia y throughput no disponibles. La model card reporta un uso de 1.910 tokens totales para la tarea dual-pass frente a 3.312 tokens del crítico base, lo que implica un coste computacional aproximadamente un 42 % menor en esa condición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-4B-v2.0-GSPO-GGUF (este) | 4.326.350.848 | No disponible | Sí (proyector BF16) | Apache 2.0 | Hugging Face, GGUF para llama.cpp/Ollama |
| sameerkharel/3D-RepairCritic-4B-v2.0-GSPO (base) | 4.326.350.848 | No disponible | Sí | Apache 2.0 | Hugging Face, pesos sin cuantizar |
| Qwen 3.5-4B (modelo base sin ajustar) | ~4B | No disponible | Sí | No disponible | Hugging Face |
| 3D-RepairCritic-4B-v2.0-GSPO (crítico base Qwen 3.5-4B sin ajustar) | ~4B | No disponible | Sí | No disponible | Uso como crítico en la tabla de benchmarks |

En la condición dual-pass del benchmark del autor, el crítico base sin ajustar rompe la escena limpia (falso positivo), mientras que este modelo la preserva sin ediciones y consume un 42 % menos de tokens. No hay modelos comparables adicionales documentados en la información proporcionada.

## Limitaciones y advertencias
- Sesgos demográficos y sociales: no disponibles. El dominio de entrenamiento se centra en escenas 3D, cinemática y física, por lo que no hay evidencia de su comportamiento en dominios generales de texto.
- Riesgo de alucinación: la model card no documenta tasas de alucinación en texto generativo. El benchmark declarado mide falsos positivos estructurales (0 % en las condiciones probadas), no alucinaciones textuales.
- Limitaciones de contexto y longitud: no se especifica la ventana de contexto; el uso en producción con conversaciones largas no está documentado.
- Idiomas: no se indica lista de idiomas soportados; no se recomienda asumir cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se describen términos adicionales de uso prohibido.
- Dependencia crítica del proyector de visión: omitir `Qwen3.5-4B.BF16-mmproj.gguf` degrada o rompe la modalidad visual. La model card lo marca explícitamente como obligatorio.
- Configuración de temperatura: la receta de Ollama recomienda `temperature 0.0`; valores más altos pueden degradar la salida JSON estricta.
- Reputación del autor: el repositorio tiene 1.014 descargas y 1 like en el momento de la ficha; los benchmarks provienen del propio autor y no de evaluaciones independientes.

## Enlaces
- Hugging Face: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO-GGUF
- Repositorio del modelo base: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO
- Cita BibTeX del autor: `https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO`
