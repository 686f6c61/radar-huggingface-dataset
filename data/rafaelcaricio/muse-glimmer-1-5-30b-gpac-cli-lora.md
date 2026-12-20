# rafaelcaricio/Muse-Glimmer-1.5-30B-GPAC-CLI-LoRA

## Resumen

Muse-Glimmer-1.5-30B-GPAC-CLI-LoRA es un adaptador LoRA de rango 32 publicado por el usuario rafaelcaricio sobre el modelo base `unsloth/Muse-Glimmer-1.5-30B`. Su propósito es especializar un modelo de 30B parámetros en el uso de la interfaz de línea de comandos de GPAC, una herramienta de ingeniería multimedia centrada en CMAF, DASH, HLS, SCTE-35, DRM CBCS/CENC, subtítulos, MPEG-2 TS, reescritura de bitstreams, grafos de filtros de FFmpeg y filtros personalizados QuickJS (`jsf`).

El adaptador se entrenó mediante destilación de contexto sobre un único tool genérico `bash` que ejecuta `gpac` directamente, sin scripts auxiliares predefinidos ni envoltorios de herramientas. El resultado es un adaptador de 209.584.128 parámetros entrenables (solo texto) que puede operar en modo "zero-skill" o combinado con el fichero `skills/gpac-cli/SKILL.md`. Está pensado para flujos agénticos de ingeniería de medios, donde el modelo debe inspeccionar ficheros, construir comandos GPAC y verificar el resultado.

La relevancia actual radica en que demuestra un caso de especialización vertical muy acotada con LoRA de bajo rango sobre un modelo de 30B, con métricas propias de evaluación en un conjunto OOD de 36 tareas reales y una ganancia de hasta +55,5 puntos porcentuales frente al modelo base con el mismo prompt de sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `unsloth/Muse-Glimmer-1.5-30B`; rango r=32, alpha=32, scale=1.0 |
| Parametros totales | No disponible (el modelo base se denomina 30B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 65.536 tokens (configurado en `llama-server -c 65536` y en el `contextWindow` del agente) |
| Tipos de cuantizacion | Adaptador en F16 (GGUF `adapter.gguf`, 399,82 MiB); el modelo base se usa en `UD-Q4_K_XL` |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT) y GGUF (`gguf/adapter.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 32 y escala 1.0, con 209.584.128 parámetros entrenables de solo texto y 0 tensores de visión o normalización. Cubre 832 de 832 tensores GGUF, con 104 de 104 tensores Q/K RoPE verificados y un error máximo relativo de matvec de 0,000766. El adaptador se distribuye como `gguf/adapter.gguf` en F16 (399,82 MiB) y embebe metadatos KV: `gpac.tool_mode="bash"`, `gpac.skill_md` con el contenido literal de `skills/gpac-cli/SKILL.md` y `gpac.skill_sha256`.

El entrenamiento se realizó por destilación de contexto sobre 488 trayectorias verificadas en vivo y libres de bucles de GPAC CLI y QuickJS `jsf`, con 976 vistas de doble esfuerzo y un 88,3 % de prompts sin skill en contexto. No se usan scripts auxiliares predefinidos ni envoltorios de herramientas: el modelo aprende a emitir comandos `gpac` directamente a través de un único tool `bash`. El dataset de entrenamiento es privado.

## Capacidades

- Generación de comandos GPAC CLI para empaquetado CMAF, DASH y HLS, inserción de marcadores SCTE-35, DRM CBCS/CENC, subtítulos, MPEG-2 TS y reescritura de bitstreams.
- Construcción de grafos de filtros de FFmpeg y filtros personalizados QuickJS (`jsf`).
- Uso de un único tool `bash` para ejecutar comandos y verificar resultados en el workspace.
- Razonamiento agéntico multi-turno con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`) mediante `reasoning_effort`.
- Capacidad de "pushback" multi-turno: 8 de 8 casos en ambos modos según la evaluación del autor.
- Tareas de inspección de medios con `ffprobe`: 12 de 12 en modo `xhigh`.
- Funcionamiento en modo zero-skill (sin `SKILL.md`) o con el fichero de skill para mejorar la precisión.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Empaquetado CMAF/DASH/HLS automatizado: el modelo inspecciona un fichero de entrada con `ffprobe` y genera la secuencia de comandos `gpac` para segmentar y empaquetar en 2 segundos con marcadores SCTE-35, verificando la salida en el workspace.
- Inserción de marcadores SCTE-35 en flujos de publicidad: útil en pipelines de broadcast donde hay que insertar y validar marcadores de splice en segmentos MPEG-2 TS o CMAF sin intervención manual.
- Protección de contenido con DRM CBCS/CENC: el adaptador puede construir comandos `gpac` para cifrar y empaquetar contenido con esquemas CBCS/CENC, con una tasa de alucinaciones de `gecrypt` de 0 de 144 según el autor.
- Reescritura de bitstreams y normalización de contenedores: para migrar catálogos de medios entre formatos (TS a CMAF, por ejemplo) mediante comandos `gpac` verificables.
- Filtros personalizados QuickJS `jsf`: el modelo puede escribir y ejecutar filtros `jsf` para transformaciones de medios que no cubren los filtros estándar de GPAC o FFmpeg.
- Agente de ingeniería de medios en CI/CD: integrado en un agente con tool `bash`, puede ejecutar tareas de inspección y empaquetado en pipelines reproducibles, con 54 de 54 verificaciones GPAC superadas con `SKILL.md`.
- Asistente interactivo para operadores de broadcast: con `llama-server` y un agente tipo `pi`, el modelo responde a peticiones en lenguaje natural y ejecuta los comandos `gpac` necesarios en modo one-shot o interactivo.

## Benchmarks y rendimiento

Evaluación del autor sobre un conjunto OOD de 36 ítems reales con `bash` desnudo, sin scripts auxiliares, `T=0.0`, `repeat_penalty=1.0` y criterio `Strict == Workspace`:

| Modelo | Prompt de sistema | `low` (Strict / Live) | `xhigh` (Strict / Live) | `avg_tc` (`low`/`xhigh`) |
|---|---|---|---|---|
| Base `Muse-Glimmer-1.5-30B-UD-Q4_K_XL` | `SKILL.md` | 24/36 (66,7 %) | 11/36 (30,6 %) | 6,19 / 9,06 |
| Este LoRA (zero-skill, destilado) | Ninguno | 20/36 (55,6 %) / 23/36 (63,9 %) | 24/36 (66,7 %) / 25/36 (69,4 %) | 5,64 / 5,86 |
| Este LoRA + `SKILL.md` (recomendado) | `SKILL.md` | 31/36 (86,1 %) / 32/36 (88,9 %) | 31/36 (86,1 %) | 4,31 / 4,22 |

Otras métricas reportadas por el autor: 54/54 (100 %) de verificaciones GPAC superadas con `SKILL.md`, 0/144 de bucles de repetición o HTTP 500 de PEG con `repeat_penalty=1.0`, 0/144 de alucinaciones de `gecrypt`, +55,5 puntos en `xhigh` y +19,4 puntos en `low` frente al base con `SKILL.md`, 8/8 (100 %) de pushback multi-turno en ambos modos y 12/12 (100 %) de tareas `ffprobe` en `xhigh`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base se denomina 30B y se sirve en cuantización `UD-Q4_K_XL`; el adaptador añade 399,82 MiB en F16. El recuento de parámetros del repo no está verificado y no debe inferirse el tamaño de pesos a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; depende de la cuantización del modelo base elegida.
- Opciones de despliegue: `llama.cpp` (`llama-server`) con `--lora ./glimmer-gpac/gguf/adapter.gguf`, `--jinja -c 65536 -ngl 99 --flash-attn on`; también uso PEFT con `transformers` y `peft` (`PeftModel.from_pretrained`).
- Latencia y throughput estimados: no disponibles.
- Integración con agentes: el autor documenta configuración para el agente `pi` con proveedor `llama-gpac` en `~/.pi/agent/models.json`, `contextWindow` de 65.536 y `maxTokens` de 8.192.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el suite del autor (Strict, `xhigh`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Base `Muse-Glimmer-1.5-30B-UD-Q4_K_XL` + `SKILL.md` | 30B (denominación) | No disponible | 11/36 (30,6 %) | No disponible | Hugging Face (`unsloth/Muse-Glimmer-1.5-30B-GGUF`) |
| Este LoRA (zero-skill) | Adaptador de 209.584.128 parámetros entrenables sobre base 30B | 65.536 | 24/36 (66,7 %) | Apache-2.0 | Hugging Face (`rafaelcaricio/Muse-Glimmer-1.5-30B-GPAC-CLI-LoRA`) |
| Este LoRA + `SKILL.md` | Adaptador de 209.584.128 parámetros entrenables sobre base 30B | 65.536 | 31/36 (86,1 %) | Apache-2.0 | Hugging Face (`rafaelcaricio/Muse-Glimmer-1.5-30B-GPAC-CLI-LoRA`) |

No se dispone de comparativas con otros adaptadores LoRA especializados en GPAC o en ingeniería de medios en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: el autor reporta 0/144 alucinaciones de `gecrypt` en su suite, pero no hay datos independientes; el riesgo general de alucinación en comandos GPAC fuera de la distribución de entrenamiento no está cuantificado.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el adaptador está especializado en GPAC CLI y QuickJS `jsf`, por lo que su rendimiento fuera de ese dominio no está evaluado.
- Restricciones de licencia: Apache-2.0 en el adaptador; deben verificarse las condiciones del modelo base `unsloth/Muse-Glimmer-1.5-30B` antes de uso comercial.
- El dataset de entrenamiento es privado, lo que dificulta la reproducibilidad completa del ajuste.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El adaptador está entrenado con un único tool `bash`; el uso con otros esquemas de tool calling o con envoltorios adicionales no está validado.
- El modo recomendado requiere cargar `SKILL.md` en el prompt de sistema; el modo zero-skill rinde entre 55,6 % y 69,4 % en la suite del autor, por debajo del modo con skill.
- El modelo base se sirve en `UD-Q4_K_XL`; otras cuantizaciones pueden degradar el comportamiento del adaptador y no están evaluadas.

## Enlaces

- Hugging Face: https://huggingface.co/rafaelcaricio/Muse-Glimmer-1.5-30B-GPAC-CLI-LoRA
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B
- GGUF del modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Informes de evaluación y entrenamiento: carpeta `reports/` dentro del repositorio de Hugging Face
- Skill de GPAC CLI: `skills/gpac-cli/SKILL.md` dentro del repositorio de Hugging Face
