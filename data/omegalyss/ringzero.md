# omegalyss/ringzero

## Resumen

`omegalyss/ringzero` no es un modelo de lenguaje en el sentido habitual, sino un paquete de imágenes de disco arrancables (ISO) de ringzero, un sistema operativo experimental x86-64 en el que un modelo de lenguaje (Qwen3.5) y un modelo de embeddings (Qwen3-Embedding-0.6B) se ejecutan en ring 0 sobre un único motor de inferencia escrito en ensamblador. El autor del repositorio es omegalyss y el proyecto original pertenece a tcsenpai.

El repositorio distribuye el kernel, el bootloader Limine y los pesos ya convertidos al formato propietario del motor (`.asmbin`), empaquetados en ISOs para QEMU/KVM. Los pesos en formato estándar (safetensors fusionados y adaptadores LoRA) viven en repositorios separados de la colección "ringzero" bajo el usuario Pleistocene.

Es relevante porque documenta un caso extremo de integración LLM-sistema operativo: inferencia bare-metal en ring 0 sin capas de abstracción, con cuantización mixta (Q4 en las capas MLP, Q8 en atención para la edición de 4B) y un juez de objetivos opcional. La licencia del paquete es propia (`ringzero-bundle`), distinta de las licencias Apache-2.0 de los modelos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete no describe la arquitectura de los modelos; los modelos base son Qwen3.5-4B, Qwen3.5-2B, Qwen3-Embedding-0.6B y decider-0.8b) |
| Parámetros totales | No disponible como cifra única: el paquete combina un modelo de 4B o 2B, un embedder de 0.6B y un juez de 0.8B |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4 en MLP y Q8 en atención (edición 4B); Q8 (edición 2B); Q8 en embedder y juez |
| Idiomas soportados | No disponibles |
| Licencia | `ringzero-bundle` (licencia propia del paquete); kernel GPL-2.0-or-later, motor llm.asm MIT, Limine BSD-2-Clause, pesos Qwen Apache-2.0 |
| Formato de pesos | `.asmbin` (formato propietario del motor); las ISOs contienen kernel, bootloader y pesos convertidos; los safetensors y LoRA están en repositorios separados |

## Arquitectura y entrenamiento

El paquete no describe la arquitectura interna de los modelos, pero sí su procedencia: los agentes "systemist" son fine-tunes de Qwen3.5-4B y Qwen3.5-2B orientados a tool calling, el embedder es Qwen3-Embedding-0.6B sin modificar y el juez de objetivos ("goal judge") es un fine-tune de Mapika/decider-0.8b. Todos los pesos se convierten al formato `.asmbin` que carga el kernel.

La innovación técnica destacable no está en el entrenamiento sino en el despliegue: el motor de inferencia (`llm.asm`, de alesha-pro, MIT) está escrito en ensamblador y ejecuta los modelos en ring 0 del procesador, sin sistema operativo anfitrión. La release 0.2.0 ("Toolbox Release", beta) añade programas preinstalados sobre Wasmtime (python3, sqlite3, jq, lua, QuickJS, ripgrep, coreutils, editor y compilador de C), red cliente (DHCP, DNS, ping, HTTPS), escritorio gráfico y eventos de kernel, estos dos últimos desactivados por defecto. No se han publicado datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto mediante los agentes systemist (fine-tunes de Qwen3.5-4B y Qwen3.5-2B).
- Tool calling y function calling: los systemist están específicamente ajustados para llamadas a herramientas.
- Búsqueda semántica y recuperación mediante el embedder Qwen3-Embedding-0.6B incluido.
- Evaluación de objetivos ("goal judge") con el modelo decider-0.8b, activable con `!set judge on` (desactivado por defecto).
- Ejecución de programas precompilados sobre Wasmtime dentro del propio sistema.
- Conectividad de red cliente: DHCP, DNS, ping y descargas HTTPS.
- Escritorio gráfico y eventos de kernel (ambos desactivados por defecto).
- Capacidades multilingües: no disponibles.
- Modo de razonamiento o visión: no disponible.

## Casos de uso

- Investigación en inferencia bare-metal: permite estudiar el comportamiento de un LLM ejecutándose en ring 0 sin sistema operativo anfitrión, útil para experimentos de seguridad, aislamiento y latencia mínima.
- Agentes locales con tool calling: los systemist están ajustados para llamadas a herramientas, de modo que el sistema puede encadenar acciones sobre los programas preinstalados (sqlite3, jq, ripgrep) desde el propio kernel.
- Búsqueda semántica embebida: el embedder Qwen3-Embedding-0.6B permite indexar y recuperar documentos locales sin salir del entorno ringzero.
- Evaluación automática de objetivos: el juez decider-0.8b, activado bajo demanda, puede puntuar si una tarea agéntica ha cumplido su objetivo antes de dar por terminada la ejecución.
- Entornos aislados de análisis de datos: con python3, sqlite3 y jq preinstalados sobre Wasmtime, el sistema sirve para procesar datos localmente con asistencia de un LLM, sin dependencias externas.
- Educación y demostraciones: las ISOs para QEMU/KVM permiten reproducir un stack completo (kernel, bootloader, motor y modelos) en una máquina virtual con 6-8 GB de RAM, adecuado para talleres y pruebas de concepto.
- Desarrollo de kernels asistido por IA: el compilador de C incluido y el agente systemist permiten experimentar con generación y compilación de código dentro del propio entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM de invitado: 8 GB para la edición 4B (`ringzero-0.2.0-4b-q4.iso`) y 6 GB para la edición 2B (`ringzero-0.2.0-2b-q8.iso`).
- CPU: requiere AVX2, FMA y F16C.
- Virtualización: QEMU/KVM; las líneas de comando exactas están en `docs/BETA.md` del repositorio.
- GPU: no disponible; el motor descrito no menciona aceleración por GPU.
- Opciones de despliegue: arranque de las ISOs en QEMU/KVM, o generación de una ISO propia con `make iso MODEL=path` usando los archivos `.asmbin` de `models/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se conocen alternativas comparables que distribuyan un sistema operativo con LLM en ring 0 y motor de inferencia en ensamblador. Como referencia de los modelos base, Qwen3.5-4B y Qwen3.5-2B son modelos de la familia Qwen con licencia Apache-2.0, pero no se dispone de datos comparativos de rendimiento en esta información.

## Limitaciones y advertencias

- El repositorio contiene imágenes de disco y pesos en formato propietario (`.asmbin`), no pesos estándar; para usar los modelos fuera de ringzero hay que acudir a los repositorios separados de la colección "ringzero".
- La release actual (0.2.0) es beta; el escritorio gráfico y los eventos de kernel están desactivados por defecto y el juez también.
- Requiere CPU con AVX2, FMA y F16C; no funcionará en hardware sin estas extensiones.
- La licencia `ringzero-bundle` es propia y distinta de las licencias de los componentes; hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- El kernel es GPL-2.0-or-later, el motor MIT y el bootloader BSD-2-Clause, con obligaciones de atribución y distribución de fuentes para el kernel.
- No hay información sobre sesgos, riesgo de alucinación, límites de contexto ni idiomas soportados de los fine-tunes systemist.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- El tamaño del repositorio es de 45.3 GB, lo que implica un coste de descarga y almacenamiento considerable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/omegalyss/ringzero
- Repositorio del proyecto en GitHub: https://github.com/tcsenpai/ringzero
- Sitio web del proyecto: https://tcsenpai.github.io/ringzero-site/
- Motor de inferencia llm.asm: https://github.com/alesha-pro/llm.asm
- Pesos systemist 4B: https://huggingface.co/Pleistocene/ringzero-qwen3.5-4b-systemist
- Pesos systemist 2B: https://huggingface.co/Pleistocene/ringzero-qwen3.5-2b-systemist
- Juez decider 0.8B: https://huggingface.co/Pleistocene/ringzero-decider-0.8b-judge
- Revisión histórica de los archivos del motor 0.1.2: https://huggingface.co/Pleistocene/ringzero/tree/6f17de051947/models
