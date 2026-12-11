# Pleistocene/ringzero

## Resumen

ringzero es un sistema operativo experimental para x86-64 en el que un modelo de lenguaje y un modelo de embeddings se ejecutan en ring 0 (nivel de kernel) sobre un único motor de inferencia escrito en ensamblador. El repositorio `Pleistocene/ringzero` no contiene pesos en formato estándar, sino imágenes de disco arrancables para QEMU/KVM (ISO con kernel, bootloader Limine y pesos convertidos al formato propietario del motor `.asmbin`) junto con los ficheros de pesos ya convertidos. El autor es Pleistocene, y el proyecto de código se aloja en el repositorio `tcsenpai/ringzero`.

La versión actual es la 0.1.3 "Think Twice" (beta), que distribuye dos ediciones: una de 4B (Qwen3.5-4B afinado como "systemist", cuantizado Q4 en MLP y Q8 en atención) que requiere 8 GB de RAM de invitado, y otra de 2B (Qwen3.5-2B en Q8) que requiere 6 GB. Ambas incluyen el embedder Qwen3-Embedding-0.6B y un "goal judge" basado en un fine-tune de `Mapika/decider-0.8b`, desactivado por defecto. La relevancia del proyecto es fundamentalmente de investigación: explora la integración de LLM en el espacio de kernel sin capas de usuario intermedias, con un motor de inferencia propio en ensamblador (llm.asm) y un formato de pesos específico.

Los pesos en formato estándar (safetensors fusionados y adaptadores LoRA) no están en este repositorio, sino en repositorios separados de la colección "ringzero": `ringzero-qwen3.5-4b-systemist`, `ringzero-qwen3.5-2b-systemist` y `ringzero-decider-0.8b-judge`. El tamaño del repositorio es de 42,3 GB, correspondiente a las imágenes ISO y a los ficheros `.asmbin` de las distintas versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5); motor de inferencia propio en ensamblador (llm.asm) |
| Parametros totales | 4B (edicion 4B) y 2B (edicion 2B); embedder de 0,6B y judge de 0,8B adicionales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (MLP) + Q8 (atencion) en la edicion 4B; Q8 en la edicion 2B; Q8 en embedder y judge |
| Idiomas soportados | No disponible |
| Licencia | ringzero-bundle (licencia propia, `LICENSE.md`); pesos base Apache-2.0; kernel GPL-2.0-or-later; motor llm.asm MIT; Limine BSD-2-Clause |
| Formato de pesos | `.asmbin` (formato del motor); safetensors y LoRA en repositorios separados |
| Requisitos de CPU | AVX2, FMA y F16C |
| RAM de invitado | 8 GB (edicion 4B); 6 GB (edicion 2B) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5 en sus variantes de 4B y 2B, afinado mediante LoRA como "systemist" para tareas de tool calling y gestión de objetivos dentro del sistema operativo. El fine-tune se distribuye tanto en formato estándar (safetensors fusionados y adaptador LoRA, en repositorios aparte) como convertido al formato `.asmbin` que carga el kernel. El "goal judge" es un fine-tune de `Mapika/decider-0.8b`, y el embedder es el Qwen3-Embedding-0.6B original sin modificar.

La innovación técnica principal no está en el modelo sino en el motor: la inferencia se ejecuta en ring 0 sobre un motor escrito en ensamblador (llm.asm, de alesha-pro, licencia MIT), sin separación entre kernel y proceso de inferencia. El arranque se realiza mediante Limine. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del fine-tune ni si se emplearon RLHF o DPO en el proceso.

## Capacidades

- Generación de texto y razonamiento sobre la base Qwen3.5 (4B o 2B según edición).
- Tool calling y gestión de objetivos dentro del sistema operativo (fine-tune "systemist").
- Evaluación de objetivos mediante el "goal judge" (fine-tune de decider-0.8b), desactivado por defecto y activable con `!set judge on`.
- Búsqueda semántica y recuperación mediante el embedder Qwen3-Embedding-0.6B.
- Ejecución de programas del disco de datos: python3, sqlite3, jq, lua, QuickJS, ripgrep, coreutils y un editor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos de visión, audio ni "thinking mode".

## Casos de uso

- Investigación en integración de LLM en kernel: permite estudiar el comportamiento de un modelo de lenguaje ejecutándose en ring 0 sin capas de usuario, útil para analizar latencias, aislamiento y superficie de ataque.
- Experimentación con motores de inferencia en ensamblador: el formato `.asmbin` y el motor llm.asm permiten probar optimizaciones de bajo nivel (AVX2, FMA, F16C) en un entorno controlado con QEMU/KVM.
- Automatización de tareas dentro de un SO mínimo: el fine-tune "systemist" gestiona tool calls para encadenar programas preinstalados (python3, sqlite3, jq, lua) y resolver tareas de sistema.
- Evaluación de agentes con juez automático: el "goal judge" permite medir si un objetivo se ha cumplido en un turno, útil para experimentos de evaluación de agentes sin infraestructura externa.
- Recuperación semántica local: el embedder de 0,6B permite indexar y buscar sobre datos del propio sistema sin conexión a red.
- Docencia y demostraciones de sistemas operativos: las imágenes ISO arrancables en QEMU/KVM facilitan reproducir un entorno completo con LLM integrado en el kernel para clases o talleres.
- Pruebas de despliegue en hardware de consumo: la edición 2B en Q8 con 6 GB de RAM de invitado permite ejecutar el sistema en máquinas modestas con AVX2.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del fine-tune "systemist" de 2B en un test sellado (turn outcome) y el recuento de tareas de TASKBENCH para el 4B:

| Metrica | Modelo / edicion | Resultado |
|---|---|---|
| Turn outcome (test sellado) | 2B systemist stock | 73,1 % |
| Turn outcome (test sellado) | 2B systemist 0.1.2 | 88,5 % |
| Turn outcome (test sellado) | 2B systemist 0.1.3 | 94,5 % |
| TASKBENCH (tareas completadas) | 4B systemist 0.1.3 | 71 de 84 |
| TASKBENCH (tareas completadas) | 4B systemist 0.1.2 | 52 de 84 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM de invitado: 8 GB para la edición 4B (Q4 MLP + Q8 atención); 6 GB para la edición 2B (Q8).
- CPU: requiere AVX2, FMA y F16C.
- Virtualización: imágenes pensadas para QEMU/KVM; las líneas de comando exactas están en `docs/BETA.md` del repositorio.
- GPU: no se documenta uso de GPU; la inferencia se ejecuta en el propio kernel sobre CPU.
- Despliegue: arranque de las ISO en QEMU/KVM con Limine; también es posible construir una ISO propia con `make iso MODEL=path` a partir de cualquier fichero `.asmbin`.
- Latencia y throughput: no disponibles.
- Almacenamiento adicional: disco de datos con programas preinstalados (`ringzero-0.1.3-disk.img.xz`) disponible en la página de releases de GitHub.

## Comparativa con modelos similares

No disponible. ringzero no es un modelo en el sentido convencional sino una distribución de sistema operativo con modelos embebidos; no se han identificado en la información proporcionada alternativas comparables de la misma categoría (SO con LLM en ring 0). Como referencia de los modelos base:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ringzero (4B) | 4B + 0,6B embedder + 0,8B judge | No disponible | ringzero-bundle | `.asmbin` / ISO |
| ringzero (2B) | 2B + 0,6B embedder + 0,8B judge | No disponible | ringzero-bundle | `.asmbin` / ISO |
| Qwen3.5-4B (base) | 4B | No disponible | Apache-2.0 | safetensors |
| Qwen3.5-2B (base) | 2B | No disponible | Apache-2.0 | safetensors |

## Limitaciones y advertencias

- Es una beta (0.1.3 "Think Twice"); no está pensada para producción.
- Los pesos no se distribuyen en formato estándar en este repositorio, sino como ISO y `.asmbin`; para safetensors hay que acudir a los repositorios de la colección "ringzero".
- Requiere CPU con AVX2, FMA y F16C; no funciona en hardware sin estas extensiones.
- La licencia `ringzero-bundle` es propia y debe revisarse en `LICENSE.md` antes de cualquier uso comercial; los pesos base son Apache-2.0, pero el conjunto distribuido tiene términos adicionales.
- El "goal judge" está desactivado por defecto; su comportamiento debe habilitarse explícitamente.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas en la información disponible.
- El número de descargas (2) y de likes (0) indica un proyecto muy incipiente, con poca validación externa.
- La ejecución en ring 0 implica que un fallo del motor de inferencia puede comprometer todo el sistema; es un riesgo de diseño relevante para cualquier uso más allá de la experimentación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pleistocene/ringzero
- Código del proyecto: https://github.com/tcsenpai/ringzero
- Sitio web: https://tcsenpai.github.io/ringzero-site/
- Pesos 4B systemist: https://huggingface.co/Pleistocene/ringzero-qwen3.5-4b-systemist
- Pesos 2B systemist: https://huggingface.co/Pleistocene/ringzero-qwen3.5-2b-systemist
- Pesos judge 0.8B: https://huggingface.co/Pleistocene/ringzero-decider-0.8b-judge
- Motor de inferencia llm.asm: https://github.com/alesha-pro/llm.asm
- Revision 0.1.2 de los ficheros del motor: https://huggingface.co/Pleistocene/ringzero/tree/6f17de051947/models
