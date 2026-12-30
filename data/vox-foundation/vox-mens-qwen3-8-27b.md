# vox-foundation/vox-mens-qwen3.8-27b

## Resumen

Vox Mens 27B es un adaptador PEFT (QLoRA con RS LoRA) sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por vox-foundation para la generación y corrección de código en el lenguaje Vox (`.vox`), un lenguaje de programación mantenido por el propio proyecto. El modelo no se distribuye como pesos completos, sino como un adaptador entrenado sobre el checkpoint de Qwen3.8-27B, con la etiqueta `gate-passed` que indica que ha superado la comprobación de calidad del lineup Vox Mens.

Su relevancia radica en el enfoque de despliegue: está pensado como el ancla de "infraestructura privada" de la familia, de modo que los equipos puedan mantener código propietario Vox dentro de su propia red sin enviar nada a servicios en la nube, y a la vez obtener una tasa alta de compilación a la primera en tablas, consultas, mutaciones, vistas de UI y flujos de trabajo escritos en Vox.

El modelo se publica bajo licencia Apache 2.0, se declara únicamente en inglés (`en`), y en el repositorio de Hugging Face ocupa 55,1 GB, lo que corresponde a los artefactos del adaptador y los ficheros asociados, no a un cómputo fiable de parámetros del modelo completo. La model card documenta un fine-tuning verificado por compilador que eleva el pass@1 en held-out de 35/52 (67,3%) a 45/52 (86,5%) sin degradar el razonamiento matemático en modo think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (QLoRA + RS LoRA) sobre transformer Qwen3.8-27B; tag de arquitectura `qwen3_5` |
| Parametros totales | No disponible (el ID indica 27B en el modelo base; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se documenta entrenamiento QLoRA; no se listan formatos de cuantizacion de inferencia) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), con soporte Candle |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.8-27B (revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0) |
| Tamano del repo | 55,1 GB |
| Pipeline | text-generation |
| Descargas / likes | 91 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo QLoRA con RS LoRA (rank-stabilized LoRA) acoplado a Qwen/Qwen3.8-27B. No se especifica en la información disponible la arquitectura interna completa del backbone (número de capas, dimensiones, mecanismos de atención), más allá de la etiqueta `qwen3_5` y de su naturaleza de transformer de 27B. El adaptador se distribuye en formato safetensors y la model card menciona soporte explícito de Candle como runtime de carga del adaptador, además de PEFT.

El entrenamiento combina datasets propios del proyecto (`vox-foundation/vox-mens-data-vox-lang` y `vox-foundation/vox-mens-eval-vox-lang-bench`) con un esquema de verificación por compilador: la model card describe el proceso como "compiler-checked fine-tuning", es decir, la corrección de las muestras se valida con el compilador de Vox antes de darse por buena. La memoria pico medida durante el entrenamiento QLoRA en el modelo de 27B fue de 28.492 MiB, según el resumen de ejecución del autor. No se informa del número de tokens de entrenamiento, de la composición detallada del dataset ni de si se aplicó RLHF o DPO. Existen además comprobaciones de regresión en modo think (etiquetas think) sobre GSM8K, MATH-500 y un conjunto propio, lo que indica que el ajuste se diseñó para no degradar el razonamiento latente del modelo base.

## Capacidades

- Generación de código en Vox (`.vox`): funciones, tests con anotaciones `@test`, comentarios de metadatos, expresiones con genéricos y tipos como `list[int]` con `Option`, etc.
- Corrección de código Vox existente: la model card lo describe como "writing & fixing Vox", orientado a edición y reparación de ficheros `.vox`.
- Generación full-stack en Vox: tablas, consultas, mutaciones, vistas de UI y flujos de trabajo.
- Modo think (etiquetas think) para razonamiento y planificación, con datos de regresión en GSM8K, MATH-500 y un benchmark propio.
- Conmutación de modo: en generación de código se desactiva el modo think (`enable_thinking=False`) para devolver código `.vox` limpio de forma inmediata.
- Conversacional: etiquetado como `conversational`, con soporte de interacción en inglés.
- Capacidad de ejecución local: pensado para GPUs de estación de trabajo y servidores privados de equipo.
- Tool calling / function calling: no documentado explícitamente en la información disponible (el ejemplo de test recoge estructuras de tipo `@test`, pero no se describe soporte de herramientas externas).
- Multilingüe fuera del inglés: no soportado; el modelo declara únicamente `en`.

## Casos de uso

- Autocompletado y generación de código Vox en entornos propietarios: el adaptador se carga sobre Qwen3.8-27B dentro de la propia red, de modo que los ficheros `.vox` no salen de la organización; la model card lo plantea explícitamente como "private infrastructure anchor" para este escenario.
- Reparación automática de funciones que no compilan: el modelo se entrenó con verificación por compilador, por lo que su escenario natural es el de recibir un error de compilación y devolver un parche `.vox`; los ejemplos de la model card (selection sort, bubble sort, test `smoke`) muestran el estilo de salida esperado.
- Generación de tests `@test` a partir de una especificación funcional: la sección de uso descrita sirve directamente para que el modelo escriba aserciones sobre funciones existentes.
- Edición rutinaria de código para reducir gasto en API: la model card sugiere específicamente "cutting metered cloud token spend on routine edits", es decir, delegar cambios repetitivos al modelo local y reservar modelos en la nube para decisiones de arquitectura.
- Generación de piezas full-stack en Vox (tablas, consultas, mutaciones, vistas de UI, flujos): cubre la superficie completa del lenguaje según la model card.
- Planificación previa a la edición con modo think activado: el modelo conserva el razonamiento De Qwen3.8-27B cuando se deja activado, lo que permite usarlo para diseñar el plan de cambio antes de desactivar el think para emitir el código.
- Pipeline de revisión con un gate de calidad en CI: la comparativa de la model card registra un salto de 35/52 a 45/52 en held-out, lo que apoya su uso como filtro de compilación en un pipeline de CI interno.
- Uso en estaciones de trabajo con GPU consumer: el pico de entrenamiento QLoRA se midió en 28.492 MiB, dato que, aunque corresponde al entrenamiento, sirve como referencia para dimensionar ejecuciones locales (el consumo real de inferencia no se detalla).

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente, `verified: false`):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| Vox code generation — Vox held-out bench (52 items) | pass@1 (`qwen3_non_thinking_codegen_v1`) | 86,54% (45/52) |
| Reasoning regression — gsm8k_think (128 items) | accuracy | 85,16% |
| Reasoning regression — math500_think (128 items) | accuracy | 60,94% |
| Reasoning regression — vox_think (128 items) | accuracy | 99,22% |
| Vox code generation — mejor pasada mostrada en la tabla de la model card | held-out pass@1 | 35/52 (67,3%) → 45/52 (86,5%) |

Las cifras de GSM8K y MATH-500 corresponden a porciones de 128 ítems y a la ejecución en modo think, con la etiqueta "regression check": su función declarada es confirmar que el ajuste en Vox no degrada el razonamiento del base. No se publican resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Amarrado al modelo base: el adaptador no funciona sin cargar Qwen/Qwen3.8-27B, de ahí que el despliegue exija cargar el base completo (etiqueta del modelo, 27B) más el adaptador.
- VRAM de entrenamiento (dato del autor): QLoRA de 27B con pico de 28.492 MiB (`run_summary`).
- VRAM de inferencia: no disponible en la información proporcionada; no debe inferirse del recuento de parámetros del repo (55,1 GB), que no está verificado.
- Estaciones de trabajo y servidores privados: la model card lo recomienda para "workstation GPUs and private team servers", sin nombrar GPU concretas (A100, H100 o RTX 4090 no aparecen citadas).
- Encaje en GPU consumer: no confirmado para los modelos de 27B de este lineup; la model card remite a las variantes de 9B y 4B para máquinas más pequeñas.
- Runtime: soporte PEFT (librería declarada) y Candle (tag `candle` y mención explícita en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Ejemplo de ejecución: el playground del autor permite probar el modelo en Hugging Face Spaces (enlace en la sección de enlaces).

## Comparativa con modelos similares

La información disponible no incluye comparaciones con modelos externos, pero sí con las otras variantes del propio lineup Vox Mens, que la model card menciona de forma explícita.

| Modelo | Held-out pass@1 | Pesos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vox Mens 27B (este modelo) | 45/52 (86,5%) | PEFT + Candle Adapter | apache-2.0 | Hugging Face + Playground |
| Vox Mens 9B | No disponible | No disponible | No disponible | No disponible |
| Vox Mens 4B | No disponible | No disponible | No disponible | No disponible |
| Qwen/Qwen3.8-27B (modelo base) | No disponible como referencia de Vox | Pesos completos | No disponible | Hugging Face |

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés (`en`); no hay indicación de soporte multilingüe, por lo que su uso con instrucciones en castellano u otros idiomas no está garantizado.
- Modelo base obligatorio: sin el checkpoint Qwen3.8-27B (revisión concreta indicada en la model card) el adaptador es inutilizable.
- Tarea estrecha: está afinado específicamente para código Vox; su comportamiento fuera de este dominio puede degradarse respecto al base, aunque los datos de regresión en modo think apuntan a preservación del razonamiento matemático.
- Benchmarks no verificados: todas las métricas del `model-index` tienen `verified: false` y provienen de conjuntos propios (held-out de 52 ítems, porciones de 128 ítems), lo que limita su generalización a modelos externos y aumenta el riesgo de sobreajuste al estilo del conjunto de evaluación.
- Recuento de parámetros no verificado: la información de la ficha advierte explícitamente de que el alcance del recuento de parámetros del repo no debe usarse para inferir tamaño de pesos ni VRAM; el directorio de 55,1 GB no se traduce de forma directa en requisitos.
- Riesgo de alucinación: como cualquier modelo de código, puede emitir API de Vox que no exista o funciones que no compilen; la model card apoya su uso precisamente en la verificación por compilador, por lo que conviene mantenerla en producción.
- Contexto: la longitud de contexto no está documentada en la información disponible; no debe asumirse la del modelo base sin comprobar la versión concreta de Qwen3.8-27B.
- Licencia Apache 2.0: permite uso comercial sin obligación de compartir pesos; conviene, no obstante, revisar la licencia del modelo base Qwen3.8-27B antes de un uso comercial, ya que no aparece en la información proporcionada.
- Adopción muy baja en el momento de redactar la ficha (91 descargas, 0 likes), lo que limita la evidencia de comunidad sobre su comportamiento real.
- Caveat de producción: las etiquetas think del formato de Qwen requieren manejo explícito; la model card indica que en generación de código se desactiva el modo think, pero no detalla la configuración equivalente en el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/vox-foundation/vox-mens-qwen3.8-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground?model=vox-foundation/vox-mens-qwen3.8-27b
- Documentación Vox Mens: https://voxlang.org/reference/mens-models/
- Leyenda de estados: https://voxlang.org/reference/mens-models/#state-legend
- Hub y spoke: https://voxlang.org/reference/mens-models/#hub-and-spoke
- Documentación de Vox: https://voxlang.org
- Datasets: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang y https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
