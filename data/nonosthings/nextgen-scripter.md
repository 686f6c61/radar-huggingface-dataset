# nonosthings/NextGen-Scripter

## Resumen

NextGen Scripter es un asistente de programación especializado publicado por el usuario nonosthings en Hugging Face, obtenido mediante ajuste fino (LoRA) sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. Su objetivo es escribir código limpio y funcional en un conjunto amplio de lenguajes (Python, Swift/SwiftUI, JavaScript, TypeScript, Rust, Go, C/C++, Java, Kotlin, SQL, Bash, HTML/CSS, Ruby, C#, PHP, Lua) y, de forma destacada, en NonoScript v1, un lenguaje propio del autor con ficheros `.nnw` y `.nnmm`.

El modelo tiene 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) en pesos safetensors, se distribuye bajo licencia Apache 2.0 y está etiquetado únicamente para inglés. Es relevante por ser un ejemplo de destilación práctica con MLX LoRA a partir de un modelo de 7B cuantizado, con un dataset filtrado por comprobaciones automáticas (validación de sintaxis, tests unitarios y validador de NonoScript), lo que ilustra un flujo de trabajo reproducible de ajuste fino local.

El repositorio es muy reciente (creado el 2026-12-24), con 0 descargas y 0 likes en el momento de la consulta, y ocupa 3,1 GB. No se publican datos de benchmarks ni de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, según el tag `qwen2` y el modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors sin especificar; el modelo usa la etiqueta MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

NextGen Scripter es un transformer decoder-only derivado de Qwen2.5-Coder-1.5B-Instruct, con 1,54 mil millones de parámetros. El ajuste se realizó con MLX LoRA (adaptaciones de bajo rango bajo el framework MLX) usando pérdida con máscara de prompt (`--mask-prompt`), es decir, la pérdida se calcula solo sobre las respuestas generadas y no sobre el prompt. Los pesos LoRA se fusionaron posteriormente en un modelo standalone de pesos safetensors.

El entrenamiento utilizó destilación desde el profesor `mlx-community/Qwen2.5-Coder-7B-Instruct-4bit` sobre el dataset público [nonosthings/NextGen-Scripter-Data](https://huggingface.co/datasets/nonosthings/NextGen-Scripter-Data). Este dataset fue filtrado con comprobaciones automáticas: validación de sintaxis para algunos lenguajes, tests unitarios para ejemplos de Python y JavaScript, y un validador específico de NonoScript v1. No se indica el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de código en múltiples lenguajes: Python, Swift/SwiftUI, JavaScript, TypeScript, Rust, Go, C/C++, Java, Kotlin, SQL, Bash, HTML/CSS, Ruby, C#, PHP y Lua.
- Soporte específico de NonoScript v1: ficheros `.nnw` (widgets) y `.nnmm` (mood files musicales), con validador propio durante la curación del dataset.
- Diagnóstico y corrección de errores (debugging), con explicaciones claras del fallo y de la corrección.
- Explicación de algoritmos, características de lenguajes y arquitecturas de software de forma concisa.
- Formato conversacional (etiqueta `conversational` y pipeline `text-generation`), compatible con Transformers y con la librería de inferencia de texto.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento encadenado explícito ni visión o audio en la información disponible.
- Capacidad multilingüe limitada al inglés (`language: en`).

## Casos de uso

- Asistencia de codificación en el editor: el modelo se integra como autocompletado o chat lateral para generar funciones, clases y scripts a partir de una descripción en inglés, aprovechando su formato instructivo y la máscara de prompt para responder de forma directa.
- Generación de widgets NonoScript: al estar entrenado con el validador de NonoScript v1, resulta adecuado para producir ficheros `.nnw` y `.nnmm` válidos en proyectos del ecosistema NextGen.
- Depuración de errores en pipelines de desarrollo: dado un traceback o fragmento de código, el modelo explica la causa y propone una corrección en lenguajes como Python, JavaScript o Rust.
- Generación de tests y scripts auxiliares: puede redactar scripts de Bash, SQL o Python para tareas repetitivas de automatización, como migraciones de datos o tareas de integración continua.
- E-learning y documentación técnica: sirve como ayuda didáctica para explicar algoritmos, patrones o características de un lenguaje en inglés, dado su tono conciso.
- Despliegue local en entornos con restricciones de recursos: con 1,5 B parámetros y pesos safetensors, cabe en GPU de consumo (por ejemplo, RTX 3060 o 4060 con cuantización ligera) y permite ejecución offline como asistente de código en portátil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1,54 B de parámetros en float16 se requieren aproximadamente 3 GB de VRAM más el overhead de contexto, y en cuantización de 8 bits o 4 bits el requisito baja aproximadamente a 1,5-2 GB y 1 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no se indica ninguna de forma explícita en la model card; por tamaño, sería adecuado en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en entornos de servidor como A100 o H100 para batched serving.
- Cabe en GPU de consumo: sí, por tamaño (aproximadamente 1,5 B parámetros y repositorio de 3,1 GB en safetensors); conviene cuantizar para GPUs con 4 GB o menos.
- Opciones de despliegue: etiquetado `endpoints_compatible` y `text-generation-inference`, además de la librería `transformers`; el tag `mlx` sugiere compatibilidad con el ecosistema MLX de Apple. No se mencionan vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NextGen Scripter (nonosthings) | 1,54 B | No disponible | Sin benchmarks públicos | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5 B | No disponible en esta ficha (depende del modelo base) | Benchmarks publicados por Qwen en su model card (no incluidos aquí) | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Coder-7B-Instruct-4bit (profesor MLX) | ~7 B (cuantizado a 4 bits) | No disponible en esta ficha | Benchmarks publicados por Qwen (no incluidos aquí) | Apache 2.0 | Hugging Face, ecosistema MLX |

La diferencia principal frente al modelo base Qwen2.5-Coder-1.5B-Instruct es la especialización en NonoScript v1 y la destilación desde el profesor de 7 bits cuantizado a 4 bits, a costa de un alcance limitado al inglés y de la ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni frente a otros asistentes de código.
- Sólo inglés: la model card declara `language: en`; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación en APIs y librerías: como todo asistente de código ajustado, puede inventar funciones o parámetros, especialmente en lenguajes con menos ejemplos en el dataset.
- Longitud de contexto no especificada: no se documenta la ventana del modelo, lo que obliga a consultar la del modelo base Qwen2.5-Coder-1.5B-Instruct si se requiere contexto largo.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin revisión comunitaria ni issues documentadas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de licencia y el reconocimiento al modelo base Qwen.
- Dependencia del dataset propietario: la calidad en NonoScript depende del validador y del dataset `nonosthings/NextGen-Scripter-Data`, con posible sobreajuste a ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nonosthings/NextGen-Scripter
- Dataset de entrenamiento: https://huggingface.co/datasets/nonosthings/NextGen-Scripter-Data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Profesor de destilación: https://huggingface.co/mlx-community/Qwen2.5-Coder-7B-Instruct-4bit
- Perfil del autor: https://huggingface.co/nonosthings
