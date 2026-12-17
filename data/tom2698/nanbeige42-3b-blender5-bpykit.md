# tom2698/nanbeige42-3b-blender5-bpykit

## Resumen

`tom2698/nanbeige42-3b-blender5-bpykit` es un ajuste fino del modelo base `Nanbeige/Nanbeige4.2-3B`, un transformer de tipo "looped" de 3B parámetros no-embedding (4,17B totales), especializado en generar scripts ejecutables de Python para Blender 5.0 (`bpy`) a partir de descripciones en lenguaje natural. El objetivo es la generación texto-a-3D: el modelo produce código que construye geometría 3D con materiales procedurales (`Principled BSDF`), bevels y anclaje automático al plano `z=0`, además de soportar edición iterativa multi-turno.

Lo relevante de este modelo es su enfoque de eficiencia: la arquitectura looped almacena solo 22 capas de decoder únicas pero ejecuta 44 pasos efectivos por token, lo que permite correr en GPUs de consumo (el autor reporta ~2,4 GiB en GGUF `Q4_K_M` y 116,6 tok/s en `llama.cpp` con CUDA). El ajuste se realizó con QLoRA en dos etapas sobre una única RTX 4060 Ti de 16 GB, con un dataset sintético de 11.370 scripts validados en Blender 5.0 headless.

La ficha se basa únicamente en la información pública del repositorio; no hay datos de benchmarks estándar (MMLU, HumanEval, etc.) publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas físicas × 2 loops = 44 capas efectivas) |
| Parametros totales | 4,17B (según la model card); ~3B no-embedding |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el entrenamiento usó `max_seq_length=1024` en etapa 1 y `1600` en etapa 2 |
| Tipos de cuantizacion | GGUF `Q4_K_M` mencionado en la model card; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 8,3 GB); GGUF disponible en el ecosistema `llama.cpp` según la model card |
| Modelo base | Nanbeige/Nanbeige4.2-3B |
| Librería | transformers (`trust_remote_code=True`, probado con `transformers==4.48.3`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura looped transformer de Nanbeige4.2-3B: 22 capas de decoder únicas que se ejecutan dos veces por token, dando 44 pasos efectivos con solo 22 conjuntos de pesos almacenados. Requiere código de modelado personalizado (`trust_remote_code=True`) y fue escrito para `transformers==4.48.3`.

El ajuste fino se realizó con QLoRA en dos etapas (`r=32`, `alpha=64`, todas las proyecciones lineales de atención y MLP, base NF4 4-bit con cómputo `bf16`, `adamw_8bit`, atención SDPA, `group_by_length=True`), fusionado a safetensors `bf16`. La etapa 1 usó 250 pasos con `max_seq_length=1024` y `lr=2e-4`; la etapa 2 añadió 500 pasos con `max_seq_length=1600` y `lr=1e-4`, alcanzando `eval_loss=0.0174`. El dataset sintético v4 contiene 11.370 scripts sobre 123 familias de assets 3D más 1.800 trayectorias de refinamiento iterativo multi-turno; todos los scripts fueron ejecutados y verificados en Blender 5.0.0 headless. El entrenamiento se hizo en una RTX 4060 Ti de 16 GB.

Una innovación destacable es `bpy_kit.py`, un DSL incluido en el repo que encapsula materiales procedurales, primitivas con bisel (`box`, `cyl`, `strut`, `sphere`, `torus`, `lathe`, `rock`, `tube`, `wedge`) y `ground_all()` para anclar la geometría a `z=0`, reduciendo más del 50% los tokens generados.

## Capacidades

- Generación de código Python ejecutable para Blender 5.0 (`bpy`) a partir de prompts de texto.
- Generación texto-a-3D: construye geometría procedural con materiales `Principled BSDF`, biseles y anclaje automático al suelo.
- Edición iterativa multi-turno: soporta trayectorias de refinamiento conversacional (1.800 ejemplos en el dataset de entrenamiento).
- Modo de razonamiento con etiquetas think: el prompt de sistema del autor pide planificar el layout espacial antes de emitir el script.
- Cobertura amplia de familias de assets: orgánico/naturaleza, arquitectura, vehículos, sci-fi/mechs, hardware de gaming, RPG/fantasía, instrumentos musicales, mobiliario, props vintage, personajes/juguetes.
- Capacidad multilingüe: limitada al inglés.
- Tool calling / function calling: no disponible explícitamente.
- Agentes y razonamiento multi-paso: parcialmente, mediante edición iterativa conversacional.
- Visión, audio: no disponible.

## Casos de uso

- Generación automática de assets 3D para prototipado rápido: el modelo produce un script `bpy` completo a partir de una descripción textual, que se ejecuta en Blender 5.0 headless para obtener un `.blend` o render inicial. Es adecuado porque el dataset fue validado ejecutando cada script en Blender 5.0.
- Edición iterativa de escenas: en un pipeline conversacional, el usuario pide cambios ("haz la base octogonal", "cambia el material a madera de caoba") y el modelo regenera o modifica el script manteniendo el contexto de turnos previos, gracias a sus 1.800 trayectorias de refinamiento entrenadas.
- Generación de props para videojuegos o escenas RPG: la cobertura de 123 familias incluye mobiliario, instrumentos, props vintage y personajes/juguetes, lo que permite generar variantes rápidas sin modelado manual.
- Automatización de pipelines de renderizado: el script generado termina con `ground_all()`, lo que facilita integrarlo en pipelines CI que renderizan contact sheets en Cycles sin intervención manual.
- Educación y documentación técnica de Blender: el modelo puede usarse para generar ejemplos de código `bpy` con `bpy_kit` que ilustren construcción procedural de geometría y materiales.
- Prototipado de escenas sci-fi/mechs y vehículos: familias específicas del dataset permiten generar estructuras complejas (brazos de mech, telescopios steampunk, máquinas expendedoras) con proporciones razonables en un solo turno.
- Generación de datasets sintéticos de código 3D: el modelo puede producir scripts etiquetados para alimentar otros entrenamientos o evaluaciones de generación texto-a-3D.

## Benchmarks y rendimiento

La model card reporta métricas de evaluación interna (no benchmarks estándar como MMLU o HumanEval):

| Metrica | Round 1 (250 pasos, seq=1024) | Round 2 (+500 pasos, seq=1600) |
|---|---|---|
| Eval loss | 0,063 (train) | 0,0174 |
| Tasa de éxito Blender 5.0 turno 1 | 3/10 (30%) | 6/10 (60%) |
| Tasa de éxito OOD no visto | 1/6 | 3/6 |
| Throughput generación (Q4_K_M, `llama.cpp` CUDA) | — | 116,6 tok/s |
| Throughput prompt processing (Q4_K_M, `llama.cpp` CUDA) | — | 4.728 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,4 GiB en GGUF `Q4_K_M` según la model card; en `bf16` completo (safetensors de 8,3 GB) se estima en torno a 8-9 GiB, aunque no está confirmado en la información disponible.
- GPU recomendadas: el autor entrenó en una RTX 4060 Ti de 16 GB; para inferencia en `bf16` se recomienda al menos 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090, A10, L4). En `Q4_K_M` cabe en GPUs de 4-6 GB (RTX 3050, RTX 3060).
- Cabe en GPU de consumo: sí, en cuantización `Q4_K_M` en GPUs de 4 GB o más; en `bf16` en GPUs de 12 GB o más.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (probado con `transformers==4.48.3`); `llama.cpp` con GGUF (benchmark reportado por el autor); vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput: 116,6 tok/s de generación y 4.728 tok/s de procesamiento de prompt en `llama.cpp` con CUDA y `Q4_K_M`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tom2698/nanbeige42-3b-blender5-bpykit` | 4,17B totales (~3B no-embedding) | No disponible (entrenado hasta 1.600) | Generación de scripts Blender 5.0 `bpy` | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `Nanbeige/Nanbeige4.2-3B` (base) | ~3B no-embedding | No disponible | LLM generalista | No disponible en la información | Hugging Face |
| Alternativas texto-a-3D basadas en LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en scripts Blender 5.0 con `bpy_kit`; fuera de ese dominio su utilidad es muy limitada y puede degradarse respecto al modelo base.
- La tasa de éxito en turno 1 es del 60% (6/10) según la evaluación del autor; un 40% de las generaciones requieren corrección o reintento.
- En prompts fuera de dominio (OOD) la tasa de éxito baja al 50% (3/6).
- Solo soporta inglés; no hay datos de rendimiento en castellano.
- Requiere `trust_remote_code=True` y una versión concreta de `transformers` (4.48.3); esto implica ejecutar código de modelado personalizado y puede romperse con actualizaciones de la librería.
- Requiere instalar `bpy_kit.py` manualmente en el directorio de módulos de Blender 5.0 para que los scripts generados funcionen.
- Riesgo de alucinación de APIs o parámetros de `bpy` no presentes en el dataset; los scripts deben validarse ejecutándolos en Blender 5.0 headless antes de usarlos en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `Nanbeige/Nanbeige4.2-3B`, cuya licencia no está detallada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; el uso en producción conlleva riesgo de falta de soporte.
- El contexto de entrenamiento (1.024 y 1.600 tokens) es corto; prompts o scripts largos pueden truncarse, como el propio autor diagnosticó en la etapa 1.

## Enlaces

- Hugging Face: https://huggingface.co/tom2698/nanbeige42-3b-blender5-bpykit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- `bpy_kit.py`: incluido en el repositorio del modelo (ruta no especificada en la información disponible)
- Contact sheets de resultados visuales: `assets/v4_r2_grade_sheet.png`, `assets/v4_r1_grade_sheet.png`, `assets/v4_contact_sheet_1.png`, `assets/v4_contact_sheet_2.png` (dentro del repositorio)
- Paper, blog o demo: no disponible en la información proporcionada.
