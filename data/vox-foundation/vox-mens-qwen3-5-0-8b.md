# vox-foundation/vox-mens-qwen3.5-0.8b

## Resumen

Vox Mens 0.8B es un ajuste fino (fine-tune) del modelo Qwen3.5-0.8B, desarrollado por vox-foundation, especializado en la generación y reparación de código del lenguaje de programación Vox (`.vox`). Vox es un lenguaje full-stack en el que un único fichero define tablas de base de datos, consultas y mutaciones de backend, componentes de interfaz web y flujos de trabajo que compilan a Rust y TypeScript. Como Vox es más reciente que los lenguajes convencionales, los modelos de propósito general tienden a generar sintaxis de Rust o TypeScript que no compila; este modelo se ha entrenado sobre ejemplos verificados de `.vox` para paliar ese problema.

El modelo parte de la arquitectura Qwen3.5 (etiquetada como `qwen3_5_text` y con menciones a gated delta networks en los tags) y conserva el modo de razonamiento del modelo base, aunque el ajuste se orienta a la generación de código en modo no-thinking. Con 752.393.024 parámetros reales según los safetensors, es el miembro más ligero de la familia Vox Mens, pensado para ejecutarse en CPU de portátil, en el navegador a través de un playground o mediante despliegues locales con Ollama, vLLM o `vox mens serve`.

Su relevancia actual reside en que demuestra un salto notable en una tarea estrecha y verificable: sobre un banco held-out de 52 ítems, el pass@1 pasa de 0/52 (0,0 %) en el modelo base a 43/52 (82,7 %) tras el ajuste. La licencia Apache 2.0 y el formato de pesos estándar (safetensors más PEFT) facilitan su integración en flujos de desarrollo locales sin depender de APIs de pago por prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5 (`qwen3_5_text`), con referencias a gated delta networks en los tags |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible de forma explícita; el entrenamiento usó QLoRA (cuantización de 4 bits durante el ajuste) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,9 GB) más adaptadores PEFT; compatible con transformers, candle, vLLM y text-generation-inference |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `Qwen/Qwen3.5-0.8B` (revisión `2fc06364715b967f1860aea9cf38778875588b17`) sobre la arquitectura Qwen3.5, un transformer decoder-only de 752 millones de parámetros. Los tags de la model card mencionan gated delta networks, lo que sugiere la presencia de mecanismos de atención lineal o híbridos propios de la familia Qwen3.5, aunque la model card no detalla la configuración exacta de capas ni la ventana de contexto.

El ajuste se realizó con QLoRA y RS-LoRA (rank-stabilized LoRA), según los tags, sobre el dataset `vox-foundation/vox-mens-data-vox-lang`, compuesto por ejemplos verificados de código Vox. La memoria pico medida durante la ejecución de QLoRA para el modelo de 0.8B fue de 13.341 MiB, según el `run_summary` citado en la model card. No se especifican el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. El modelo conserva el modo de razonamiento (thinking) del base, y se han publicado comprobaciones de regresión específicas para ese modo.

## Capacidades

- Generación de código en Vox (`.vox`): funciones, tablas de base de datos, consultas, mutaciones, componentes de interfaz y flujos de trabajo.
- Reparación de código: el bucle de feedback con `vox check` permite iterar hasta que la sintaxis y los tipos compilan.
- Generación de código en modo no-thinking, optimizada para tareas cortas y feedback rápido del compilador.
- Conserva el modo de razonamiento (thinking) del modelo base, con etiquetas think, aunque con rendimiento limitado en las pruebas de regresión publicadas.
- Conversación multi-turno y generación de texto general, heredadas del modelo base.
- Compatibilidad con tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: el modelo está diseñado para encajar en un orquestador que delega tareas abiertas a modelos mayores (2B, 4B o en la nube).
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Aprendizaje del lenguaje Vox: un desarrollador puede pedir funciones cortas o definiciones de tablas y obtener código `.vox` válido, con la ventaja de ejecutarse en local sin coste por prompt.
- Generación de funciones utilitarias en local: tareas como invertir una lista, calcular el n-ésimo primo o fusionar listas ordenadas, que el modelo resuelve con ejemplos publicados en la propia model card.
- Reparación iterativa de código: integrado en un bucle que ejecuta `vox check` tras cada generación, el modelo corrige errores de sintaxis y tipos hasta que el código compila, lo que reduce la intervención manual.
- Prototipado de esquemas de base de datos: generar tablas, consultas y mutaciones en un único fichero `.vox` para validar un diseño de datos antes de escribirlo a mano.
- Pruebas en el navegador: el playground de Hugging Face Spaces permite probar el modelo sin instalar nada, útil para evaluar si encaja en un flujo de trabajo antes de descargar los pesos.
- Despliegue en portátiles sin GPU dedicada: al ser el modelo más ligero de la familia, sirve para generar fragmentos de Vox en Windows, Linux o macOS con Ollama o `vox mens serve`, con memoria mínima.
- Integración en pipelines de CI: un paso automatizado puede generar o reparar fragmentos `.vox` y validarlos con el compilador antes de fusionar cambios, usando el modelo como primer filtro y delegando casos complejos a modelos mayores.
- Orquestación por capas: usar el 0.8B para tareas cortas y derivar handlers multi-paso al 2B o 4B, y arquitectura abierta a un modelo en la nube, según describe la propia model card.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Generación de código Vox | Vox held-out bench (52 ítems) | pass@1 (qwen3_non_thinking_codegen_v1) | 0,8269 (43/52) |
| Comprobación de regresión de razonamiento (thinking) | gsm8k_think (128 ítems) | accuracy | 0,3594 |
| Comprobación de regresión de razonamiento (thinking) | math500_think (128 ítems) | accuracy | 0,1641 |
| Comprobación de regresión de razonamiento (thinking) | vox_think (128 ítems) | accuracy | 0,2188 |

El modelo base obtiene 0/52 (0,0 %) en el banco held-out de código Vox, frente al 82,7 % del modelo ajustado, según la tabla comparativa de la model card. No se han publicado resultados en benchmarks estándar como MMLU o HumanEval en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 752 millones de parámetros, en fp16 ocuparía aproximadamente 1,5 GB de pesos, y en cuantizaciones de 4 bits alrededor de 0,4-0,5 GB, aunque estos cálculos no los proporciona la model card.
- Memoria de entrenamiento: 13.341 MiB de pico medidos durante el ajuste con QLoRA en la ejecución del 0.8B.
- GPU recomendadas: no especificadas; el modelo está pensado para CPU de portátil y para el playground en navegador, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, por tamaño, aunque no se detallan modelos concretos.
- Opciones de despliegue: Ollama, vLLM, text-generation-inference, candle, Python con transformers, `vox mens serve` y Hugging Face Inference Providers (`:auto` o `:featherless-ai`) con clientes compatibles con OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 en código Vox | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vox Mens 0.8B | 752.393.024 | no disponible | 0,8269 (43/52, held-out) | Apache 2.0 | Hugging Face, playground, Inference Providers |
| Qwen3.5-0.8B (base) | no disponible | no disponible | 0,0 (0/52, held-out) | no disponible en la información | Hugging Face |
| Vox Mens 2B | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |
| Vox Mens 4B | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |

La model card menciona los modelos Vox Mens 2B y 4B como pasos superiores de la familia para tareas multi-paso, pero no aporta sus especificaciones ni sus resultados. No se dispone de datos de otros modelos comparables de propósito general especializados en Vox.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para Vox y su rendimiento en tareas generales de código o razonamiento puede degradarse respecto al base.
- Razonamiento en modo thinking limitado: las comprobaciones de regresión publicadas muestran una precisión baja (0,1641 en math500_think, 0,3594 en gsm8k_think, 0,2188 en vox_think), por lo que no es adecuado para matemáticas o razonamiento complejo.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: como todo modelo generativo, puede producir código `.vox` sintácticamente plausible pero incorrecto; el flujo previsto incluye validación con `vox check`.
- Longitud de contexto: no documentada, lo que impide garantizar el manejo de ficheros `.vox` largos o conversaciones extensas.
- Resultados no verificados: los benchmarks del model-index figuran con `verified: false` y proceden del propio autor.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B, cuyos términos no se detallan en la información disponible.
- Ejemplos de la model card con posibles errores: algunos fragmentos publicados (por ejemplo, la implementación de `nth_prime`) no parecen correctos lógicamente, lo que refuerza la necesidad de validar la salida con el compilador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-0.8b
- Playground: https://huggingface.co/spaces/vox-foundation/vox-mens-playground?model=vox-foundation/vox-mens-qwen3.5-0.8b
- Documentación de modelos Vox Mens: https://voxlang.org/reference/mens-models/
- Lenguaje Vox: https://voxlang.org
- Dataset de evaluación: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
