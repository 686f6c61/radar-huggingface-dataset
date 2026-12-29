# sameerkharel/3D-RepairCritic-4B-v1.1-GGUF

## Resumen

3D-RepairCritic-4B-v1.1 en formato GGUF es la distribucion cuantizada para inferencia local del modelo sameerkharel/3D-RepairCritic-4B-v1.1, un modelo multimodal de vision y lenguaje de 4,33 mil millones de parametros orientado a la inspeccion y el diagnostico de escenas y activos 3D generados en Blender. El modelo recibe una imagen renderizada de una escena y, opcionalmente, telemetria textual del proyecto (nombres de piezas o datos completos del MCP de Blender) y devuelve un JSON estricto con los defectos detectados, identificando tanto el tipo de fallo como la pieza afectada.

El autor, sameerkharel, publica esta version como build GGUF con un proyector de vision separado (mmproj), lo que permite ejecutarlo en una GPU de 6 GB o en un Mac con Apple Silicon mediante llama.cpp u Ollama, sin coste de API y junto al servidor MCP 3d-critic-mcp. La relevancia practica esta en su precision en tareas de control de calidad: frente a la base Qwen3.5-4B, pasa de 12,0 % a 89,2 % de F1 en modo solo imagen y de 17,2 % a 95,8 % con telemetria completa, manteniendo un JSON valido en el 100 % de los casos.

El autor indica que esta version ha sido superada por sameerkharel/3D-RepairCritic-4B-v2.0-GSPO (que anade muebles de ReplicaCAD, fisica de tela en Blender y RLVR con GSPO) y mantiene v1.1 archivada por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + lenguaje), base Qwen3.5 con proyector de vision mmproj; familia de etiquetas qwen3_5 |
| Parametros totales | 4.326.350.848 (4,33 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (recomendada, ~2,8 GB) y Q8_0 (~4,6 GB); proyector de vision BF16 (BF16-mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) + GGUF mmproj de vision |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer multimodal de 4,33 B de parametros, y se especializa mediante ajuste para la tarea de critica de reparaciones 3D. En el build GGUF la parte visual se despacha a un proyector independiente en BF16 (`Qwen3.5-4B.BF16-mmproj.gguf`), que debe cargarse de forma obligatoria junto al modelo de lenguaje cuantizado; el renderer y el parser del chat emplean la plantilla `qwen3.5`.

El entrenamiento combina tres regimenes de entrada: solo imagen (sin telemetria), telemetria parcial con nombres de piezas y telemetria completa en modo Blender MCP. Segun los datos del autor, el ajuste eleva el F1 de deteccion de defectos desde el 12,0 % de la base hasta el 89,2 % en modo imagen pura, y reduce las falsas alarmas en escenas limpias del 91,1 % al 2,2 %. La version v1.1 emplea renders a 512 px (la v1.0 tambien a 512 px, segun la tabla comparativa). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la tecnica de alineacion (RLHF, DPO, etc.); si se documenta que la version posterior v2.0 incorpora RLVR con GSPO, lo que sugiere que v1.1 se apoya en tecnicas de ajuste supervisado y preferencias.

## Capacidades

- Diagnostico de defectos en escenas 3D a partir de una imagen renderizada, devolviendo JSON estricto con defectos y piezas afectadas.
- Deteccion de multiples defectos simultaneos: 86,7 % de acierto exacto en el modo dificil de dos bugs (frente al 0 % de la base).
- Vision: procesamiento de imagenes renderizadas mediante el proyector mmproj, con renders de 512 px.
- Tres modos de operacion: solo imagen (cero telemetria), telemetria parcial (nombres de piezas) y telemetria completa (integrador Blender MCP).
- Salida estructurada estable: 100 % de JSON valido en las 200 escenas de test no vistas.
- Capacidad conversacional (etiqueta `conversational` y `endpoints_compatible` en metadatos del Hub), con temperatura recomendada 0,0 para salida determinista.
- Integracion con herramientas externas via MCP (`3d-critic-mcp`) sobre la API compatible con OpenAI de `llama-server`.
- Multilingue: no disponible (no se documentan idiomas).

## Casos de uso

- Control de calidad automatizado en pipelines de Blender: antes de aprobar un activo, un script renderiza la escena y llama a `llama-server` para obtener un JSON de defectos; el 0 % de falsas alarmas en modo telemetria completa lo hace viable como puerta de calidad sin revision manual.
- Revision por lotes de bibliotecas de activos: ejecutar la version Q4_K_M en una GPU de 6 GB permite pasar cientos de escenas por hora a coste cero de API, filtrando las que requieren intervencion humana.
- Asistencia en el diseño de escenas para artistas 3D: el modelo actua como critico automatico en modo solo imagen, senalando defectos con 89,2 % de F1 cuando no hay acceso a los metadatos del proyecto.
- Integracion con agentes MCP en Blender: mediante `3d-critic-mcp` sobre la API local compatible con OpenAI, un agente puede solicitar criticas y aplicar reparaciones iterativas; el modo de telemetria completa (95,8 % de F1) es el adecuado para ese bucle.
- Generacion de datos de entrenamiento para modelos de critica 3D: la salida JSON etiquetada y determinista (temperatura 0) sirve para destilar el critico en modelos mas pequenos o para construir datasets supervisados.
- Validacion de escenas en herramientas de realidad virtual / Arquitectura: comprobar defectos geometricos y de colocacion en escenas de interiores antes de exportar, archivando la version v1.1 por reproducibilidad de resultados junto a la recomendada v2.0.
- Investigacion en visual grounding sobre imagenes de escenas: el modelo ejemplifica una tarea de grounding 3D->2D con telemetria y ofrece un benchmark reproducible de 200 escenas no vistas.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 200 escenas de test no vistas (mayor es mejor, salvo falsas alarmas):

| Benchmark (n = 200) | Base Qwen3.5-4B | v1.0 (512 px) | v1.1 (esta version) | Ganancia vs. base |
|---|---|---|---|---|
| JSON estricto valido (modo imagen) | 100,0 % | 100,0 % | 100,0 % | — |
| F1 de defectos (modo solo imagen) | 12,0 % | 59,3 % | 89,2 % | +77,2 pts (7,4x) |
| Acierto exacto, un defecto (modo imagen) | 8,0 % | 46,5 % | 86,0 % | +78,0 pts |
| Acierto exacto, dos bugs (modo dificil) | 0,0 % | 57,8 % | 86,7 % | +86,7 pts |
| Falsas alarmas en escena limpia (modo imagen) | 91,1 % | 93,3 % | 2,2 % | -88,9 pts |
| F1 de defectos (telemetria parcial) | — | 58,5 % | 86,8 % | +28,3 pts vs. v1.0 |
| Falsas alarmas en escena limpia (telemetria parcial) | — | 93,3 % | 0,0 % | — |
| F1 de defectos (telemetria completa, Blender MCP) | 17,2 % | 84,8 % | 95,8 % | +78,6 pts |
| Acierto exacto, un defecto (telemetria completa) | 13,5 % | 80,5 % | 93,5 % | +80,0 pts |
| Acierto exacto defecto + pieza (telemetria completa) | 10,0 % | 77,5 % | 92,0 % | +82,0 pts |
| Falsas alarmas en escena limpia (telemetria completa) | 88,9 % | 37,8 % | 0,0 % | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2,8 GB para `Qwen3.5-4B.Q4_K_M.gguf` y ~4,6 GB para `Qwen3.5-4B.Q8_0.gguf`, mas el proyector de vision BF16 que debe cargarse en paralelo.
- El propio autor indica que el modelo se ejecuta en una GPU de 6 GB o en un Mac con Apple Silicon; no menciona modelos de GPU concretos.
- Opciones de despliegue: `llama-server` (recomendado para 3d-critic-mcp; expone API compatible con OpenAI en `http://localhost:8080/v1/chat/completions`), Ollama (con `RENDERER qwen3.5`, `PARSER qwen3.5` y `temperature 0.0`) y llama.cpp.
- Latencia y throughput: no disponibles.
- Tamano total del repositorio en el Hub: 8,1 GB (incluye todas las cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D-RepairCritic-4B-v1.1 (GGUF) | 4,33 B | No disponible | F1 89,2 % (solo imagen) / 95,8 % (telemetria completa) | Apache 2.0 | GGUF, Ollama, llama.cpp |
| 3D-RepairCritic-4B-v2.0-GSPO | No disponible | No disponible | 0,0 % de falsas alarmas en todos los modos (segun el autor) | No disponible | Recomendada por el autor, sucede a v1.1 |
| Qwen3.5-4B (base) | ~4 B | No disponible | F1 12,0 % (solo imagen) / 17,2 % (telemetria) | No disponible | Si, modelo base del ajuste |
| 3D-RepairCritic-4B-v1.1 (safetensors original) | 4,33 B | No disponible | Igual que esta version (mismo ajuste) | Apache 2.0 | Hugging Face |

No se identifican en la informacion disponible otros modelos especializados en critica de reparaciones 3D comparables fuera de la propia familia del autor.

## Limitaciones y advertencias

- Version superseded: el autor recomienda v2.0-GSPO sobre esta v1.1; usar v1.1 solo si se necesita reproducibilidad de resultados anteriores.
- El proyector de vision `Qwen3.5-4B.BF16-mmproj.gguf` es obligatorio para el modo de vision; cargar solo el GGUF de lenguaje inutiliza la capacidad visual.
- La ventana de contexto no esta documentada; no es posible planificar tareas con contexto largo sin verificar con el modelo base.
- Idiomas no documentados: no se garantiza su comportamiento en castellano ni en otras lenguas; el entrenamiento esta orientado a JSON estructurado en ingles.
- El 2,2 % de falsas alarmas en modo solo imagen y el 86,7 % de acierto en el modo dificil de dos bugs implican que la revision humana sigue siendo necesaria para activos criticos.
- Riesgo de alucinacion en defectos inexistentes cuando la escena contiene geometrias ambiguas; el autor mitiga parcialmente este riesgo con telemetria, pero no lo elimina.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin obligacion de publicar derivados, pero conviene revisar las condiciones de la licencia del modelo base Qwen3.5-4B antes de redistribuir.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v1.1-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v1.1
- Version recomendada: https://huggingface.co/sameerkharel/3D-RepairCritic-4B-v2.0-GSPO
- Integrador MCP mencionado: `3d-critic-mcp` (sin enlace en la informacion disponible)
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
