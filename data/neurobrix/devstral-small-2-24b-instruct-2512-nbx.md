# Neurobrix/Devstral-Small-2-24B-Instruct-2512-nbx

## Resumen

Devstral-Small-2-24B-Instruct-2512-nbx es una conversion del modelo Mistral AI Devstral-Small-2-24B-Instruct-2512 al formato nbx de Neurobrix, orientado a inferencia local con kernels Triton. Se trata de un modelo de lenguaje de 24.000 millones de parametros derivado de la familia Devstral de Mistral AI, especializada en tareas de ingenieria de software y uso de herramientas (agentic coding). El repositorio publica unicamente los pesos convertidos al formato nbx, con licencia Apache 2.0 y acceso restringido mediante gating en Hugging Face.

La relevancia del modelo radica en su orientacion a agentes de codigo: el modelo base Devstral esta disenado para integrarse en flujos de trabajo con function calling y ejecucion de herramientas, y esta version nbx anade un backend de inferencia alternativo basado en Triton que busca reducir dependencias del stack CUDA propietario. El tamano del repositorio (96,1 GB) corresponde a los pesos en precision completa o casi completa del modelo de 24B, lo que implica requisitos de hardware de gama alta para su despliegue.

No se dispone de informacion detallada en la ficha de Hugging Face sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks; los datos tecnicos de esta ficha se apoyan en lo que se conoce del modelo base de Mistral AI y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada del modelo base Mistral AI Devstral-Small-2-24B-Instruct-2512; detalles internos no disponibles en la ficha) |
| Parametros totales | 24B (segun nombre del modelo y modelo base) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la ficha (el modelo base Devstral-Small-2 soporta contexto extendido; valor exacto no disponible) |
| Tipos de cuantizacion | No disponible en la ficha; el formato nbx puede requerir cuantizacion propia del runtime Neurobrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | nbx (formato propietario de Neurobrix); tamano del repo 96,1 GB |

## Arquitectura y entrenamiento

La ficha del repositorio no documenta la arquitectura interna ni el proceso de entrenamiento. El modelo es una conversion (finetune/convert) del base `mistralai/Devstral-Small-2-24B-Instruct-2512`, un modelo de Mistral AI de 24B parametros orientado a tareas de codigo y agentes. Segun la informacion disponible, la arquitectura subyacente es un transformer decoder-only de la familia Mistral, aunque no se detallan numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea atencion deslizante o GQA.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF, DPO o instruction tuning adicionales en esta conversion. La innovacion tecnica destacable de esta version es el uso del runtime Neurobrix con kernels Triton para inferencia local, que sustituye el stack de ejecucion habitual por una implementacion propia orientada a portabilidad y rendimiento en GPU. No se documentan tecnicas como decodificacion especulativa ni atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Devstral-Small-2.
- Generacion y edicion de codigo, con orientacion a tareas de ingenieria de software.
- Soporte de tool calling / function calling, caracteristica central de la familia Devstral para agentes.
- Razonamiento multi-paso y uso de agentes, segun el diseno del modelo base.
- Capacidades multilingues: no disponibles en la ficha (el modelo base Mistral suele soportar varios idiomas, pero no se confirma aqui).
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede integrarse en bucles de agente que planifican, editan archivos y ejecutan comandos mediante tool calling, aprovechando su entrenamiento orientado a tareas de software.
- Asistente de programacion en IDE: generacion y refactorizacion de codigo en lenguajes como Python, JavaScript o Rust, con contexto de repositorio si la ventana de contexto del modelo base lo permite.
- Automatizacion de revisiones de codigo: el modelo puede analizar diffs y sugerir correcciones dentro de pipelines de CI/CD, usando function calling para consultar tests o linters.
- Generacion de tests unitarios: a partir de funciones existentes, el modelo produce casos de prueba y los ejecuta mediante herramientas externas.
- Migracion de codigo entre lenguajes o frameworks: tareas de traduccion de fragmentos de codigo con validacion posterior mediante ejecucion.
- Documentacion tecnica automatizada: generacion de docstrings, README y comentarios a partir del codigo fuente, con soporte multi-turno para refinar el resultado.
- Prototipado de scripts de automatizacion: creacion de scripts de shell o Python para tareas de DevOps, con ejecucion controlada en sandbox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 24B parametros, en FP16 se requieren aproximadamente 48 GB de VRAM solo para pesos; en cuantizacion de 8 bits, unos 24-26 GB; en 4 bits, unos 13-15 GB (estimaciones teoricas, no confirmadas para el formato nbx).
- GPU recomendadas: A100 80GB, H100 80GB o multiples GPU para precision completa; una RTX 4090 (24 GB) solo es viable con cuantizacion de 8 bits o inferior.
- Cabe en GPU consumer: si, en RTX 4090 o RTX 3090 con cuantizacion de 4-8 bits, siempre que el runtime Neurobrix soporte dichas cuantizaciones (no confirmado).
- Opciones de despliegue: runtime Neurobrix con kernels Triton (libreria `neurobrix`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Devstral-Small-2-24B-Instruct-2512-nbx (este) | 24B | No disponible | Apache 2.0 | Gated en HF, formato nbx |
| mistralai/Devstral-Small-2-24B-Instruct-2512 | 24B | No disponible en esta ficha | Apache 2.0 (segun modelo base) | HF, formato safetensors |
| Qwen2.5-Coder-32B-Instruct | 32B | 128K (segun documentacion publica del modelo) | Apache 2.0 | HF, safetensors y GGUF |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (MoE, 2.4B activos) | 128K (segun documentacion publica) | Licencia propia de DeepSeek | HF, safetensors |

La comparativa se basa en datos publicos de los modelos alternativos; para este modelo nbx no se dispone de contexto ni benchmarks verificados en la ficha.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar la automatizacion de despliegues.
- Formato propietario nbx: la inferencia depende del runtime Neurobrix y sus kernels Triton; no hay evidencia de soporte en ecosistemas estandar como vLLM, llama.cpp u Ollama.
- Tamano del repositorio de 96,1 GB: implica almacenamiento considerable y tiempos de descarga largos.
- Sesgos conocidos: no documentados en la ficha; al heredar del modelo base, pueden existir sesgos de genero, idioma y dominio propios de los datos de entrenamiento de Mistral.
- Riesgo de alucinacion: presente como en cualquier LLM de 24B; en tareas de codigo puede generar APIs inexistentes o dependencias no verificadas.
- Limitaciones de contexto e idioma: no disponibles; no se confirma el soporte multilingue ni la ventana de contexto efectiva en esta conversion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del gating y los terminos del runtime Neurobrix.
- Caveat para produccion: al ser una conversion no oficial del modelo base, no hay garantia de equivalencia numerica con el original; se recomienda validar calidad antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Devstral-Small-2-24B-Instruct-2512-nbx
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Repositorio Neurobrix: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
