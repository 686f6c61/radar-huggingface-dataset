# verycoololiver/Nanbeige4.3-3B-Godot4-GDScript-GGUF

## Resumen

Nanbeige4.3-3B-Godot4-GDScript-GGUF es un ajuste fino QLoRA del modelo base Nanbeige/Nanbeige4.3-3B, publicado por el desarrollador independiente Oliver (obstudio.org) bajo licencia Apache-2.0. El modelo está especializado en la generación de código GDScript para Godot 4.x, y se distribuye en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y PocketPal. El repositorio incluye además el adaptador PEFT LoRA completo en formato safetensors.

El problema que aborda es la contaminación del corpus de entrenamiento generalista con sintaxis heredada de Godot 3 (KinematicBody, Spatial, export var, onready var, move_and_slide con argumento), que provoca errores en modelos genéricos al generar código para proyectos Godot 4. El ajuste se ha realizado sobre 1.954 ejemplos filtrados procedentes de seis datasets públicos de Godot, descartando explícitamente construcciones de la versión 3.

El modelo base es un transformer de 3B parámetros con arquitectura "looped" (según la model card), y el ajuste resultante tiene 4.169.800.704 parámetros totales según los safetensors del repositorio. Es relevante para desarrolladores de videojuegos que necesiten asistencia de código local y ligera, aunque la propia evaluación del autor muestra una degradación significativa frente al modelo base en el benchmark de API de Godot 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (modelo base Nanbeige4.3-3B); ajuste QLoRA sobre el mismo |
| Parametros totales | 4.169.800.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card sugiere `num_ctx 8192` en Ollama, sin confirmar el máximo del modelo base) |
| Tipos de cuantizacion | Q4_K_M (~2,1 GB) y Q8_0 (~3,5 GB); adaptador LoRA en safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado) y safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige/Nanbeige4.3-3B, descrito en la model card como un transformer "looped" de 3B parámetros. Sobre esta base se aplicó un ajuste fino QLoRA con adaptadores de rango `r=16` y `alpha=32`, entrenado durante 80,8 minutos en una Tesla T4. El conjunto de entrenamiento final consta de 1.954 ejemplos filtrados, extraídos de seis fuentes: `0xRavenBlack/godot-gamedev-instruct` (200 de 503 filas aceptadas), `glaiveai/godot_4_docs` (221 de 3.494), `arunsrajan/godot4_training_data_sphinx_v2` (684 de 30.749), `arunsrajan/godot-docs-dataset` (325 de 24.631), `wallstoneai/godot-gdscript-dataset` (404 de 18.936) y `matzejo/godot-lora-dataset` (120 de 428).

El filtrado descarta explícitamente construcciones de Godot 3 como `KinematicBody`, `Spatial`, `export var`, `onready var` y `move_and_slide(vel)` con argumento. La cuantización se realizó con llama.cpp en el commit `ad4b0a3092d6`. No se documentan fases de RLHF ni DPO, ni el número de tokens de entrenamiento del modelo base. La pérdida de evaluación sobre 97 ejemplos reservados de Godot 4 fue de 1,3587.

## Capacidades

- Generación de código GDScript orientado a Godot 4.x, con énfasis en evitar sintaxis obsoleta de Godot 3.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Asistencia en patrones de API de Godot 4: controladores `CharacterBody3D`, gravedad, salto y otros patrones cubiertos por el benchmark de 24 tareas del autor.
- Uso como adaptador LoRA sobre el modelo base para experimentación o reajuste posterior.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Asistencia de código local para desarrolladores de Godot 4: el modelo puede generar scripts GDScript en un portátil con la cuantización Q4_K_M (~2,1 GB), integrándose en LM Studio u Ollama sin conexión a servicios en la nube.
- Autocompletado y generación de controladores de personaje: entrenado específicamente para patrones como `CharacterBody3D` con gravedad y salto, cubre el caso de uso más frecuente en prototipado de gameplay.
- Migración de proyectos de Godot 3 a Godot 4: el filtrado del dataset busca reducir la aparición de `KinematicBody`, `Spatial`, `export var` y `onready var`, por lo que puede emplearse como apoyo en la reescritura de scripts legacy, siempre con revisión manual.
- Herramientas de documentación interna: dado su tamaño reducido, puede desplegarse en un servidor modesto para generar explicaciones o ejemplos de API de Godot 4 en inglés para el equipo.
- Prototipado rápido en game jams: su baja huella de memoria permite ejecutarlo junto al editor de Godot en equipos de gama media sin GPU dedicada de gran capacidad.
- Base para ajustes adicionales: el adaptador PEFT (`r=16`, `alpha=32`) incluido en `adapter/` permite continuar el entrenamiento con datos propios del estudio sin partir del modelo base.
- Evaluación comparativa de sintaxis: útil en pipelines de investigación para medir la tasa de alucinación de sintaxis Godot 3 en modelos pequeños, replicando el benchmark de 24 tareas del autor.

## Benchmarks y rendimiento

Los únicos datos publicados son los del benchmark de 24 tareas de API de Godot 4 del propio autor, que comparan el modelo base con el ajuste fino:

| Métrica | Base (Nanbeige4.3-3B) | Ajuste fino | Notas |
|---|---:|---:|---|
| Media en benchmark de API/patrones Godot 4 | 70,8 % | 43,8 % | 24 tareas; ver `eval_results.json` |
| Tasa de alucinación de Godot 3 legacy | 0,0 % | 0,0 % | Menor es mejor |
| Pérdida de evaluación en held-out | — | 1,3587 | 97 ejemplos reservados de Godot 4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El propio autor advierte que el benchmark de 24 tareas mide patrones de API esperados y evitación de sintaxis legacy, no compilación real en el motor Godot.

## Requisitos de hardware

- VRAM estimada: ~2,1 GB para Q4_K_M y ~3,5 GB para Q8_0 en inferencia; el adaptador LoRA en safetensors requiere cargar el modelo base de 3B, con una huella mayor no especificada.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4 (80,8 minutos para 1.954 ejemplos); para inferencia basta con GPU consumer de gama media o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM para Q4_K_M, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (con `num_ctx 8192` y `temperature 0.2` en el Modelfile sugerido), LM Studio y PocketPal.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Godot4-GDScript (este) | 4,17B | No disponible | GDScript Godot 4 | Apache-2.0 | GGUF, safetensors (LoRA) |
| Nanbeige/Nanbeige4.3-3B (base) | 3B (según model card) | No disponible | Generalista | Apache-2.0 | safetensors |
| Alternativas de código pequeñas (p. ej. Qwen2.5-Coder-3B, CodeLlama-7B) | No disponible en la información | No disponible | Código generalista | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de código en la información proporcionada; la única comparación medida es contra el modelo base, que obtiene 70,8 % frente al 43,8 % del ajuste fino en el benchmark propio del autor.

## Limitaciones y advertencias

- El ajuste fino rinde peor que el modelo base en el benchmark propio del autor (43,8 % frente a 70,8 %), lo que sugiere una degradación de capacidades generales tras el entrenamiento con solo 1.954 ejemplos.
- El benchmark de 24 tareas no verifica compilación en el motor Godot; el autor recomienda probar siempre el GDScript generado en la versión menor de Godot 4.x objetivo.
- El modelo está etiquetado únicamente en inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación de API: aunque la tasa medida de sintaxis legacy es 0,0 % en el benchmark del autor, la muestra es pequeña y no cubre toda la superficie de la API de Godot 4.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Nanbeige4.3-3B, que conviene verificar por separado.
- El contexto máximo real no está documentado; el valor de 8192 en Ollama es una recomendación de configuración, no una especificación confirmada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Godot4-GDScript-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Sitio del autor: https://obstudio.org
- Dataset `0xRavenBlack/godot-gamedev-instruct`: https://huggingface.co/datasets/0xRavenBlack/godot-gamedev-instruct
- Dataset `glaiveai/godot_4_docs`: https://huggingface.co/datasets/glaiveai/godot_4_docs
- Dataset `arunsrajan/godot4_training_data_sphinx_v2`: https://huggingface.co/datasets/arunsrajan/godot4_training_data_sphinx_v2
- Dataset `arunsrajan/godot-docs-dataset`: https://huggingface.co/datasets/arunsrajan/godot-docs-dataset
- Dataset `wallstoneai/godot-gdscript-dataset`: https://huggingface.co/datasets/wallstoneai/godot-gdscript-dataset
- Dataset `matzejo/godot-lora-dataset`: https://huggingface.co/datasets/matzejo/godot-lora-dataset
