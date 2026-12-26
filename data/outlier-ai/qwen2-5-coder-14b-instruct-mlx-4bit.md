# Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit

## Resumen

Qwen2.5-Coder-14B-Instruct-MLX-4bit es una conversion cuantizada en 4 bits para Apple Silicon del modelo Qwen2.5-Coder-14B-Instruct, desarrollado originalmente por Alibaba Qwen. Esta version corre a cargo del equipo de Outlier-Ai y mantiene los pesos, tokenizer y plantilla de chat originales, cambiando unicamente el formato en disco a safetensors MLX 4-bit (group size 64, simetrico) para su ejecucion en chips M1, M2, M3 y M4 mediante el framework MLX.

El modelo resuelve el problema de ejecutar un LLM de generacion de codigo de 14 mil millones de parametros de forma local, privada y sin conexion en un Mac, evitando el envio de codigo a servicios en la nube. El repositorio ocupa 8.3 GB y es compatible con mlx-lm 0.31.x. Su utilidad principal es disponer de autocompletado, generacion y refactorizacion de codigo, tool calling y chat tecnico a nivel de escritorio en macOS.

La relevancia actual radica en que la version 4-bit reduce el peso en memoria del modelo base hasta un tamano manejable en equipos Apple con memoria unificada, manteniendo las capacidades de codigo, function calling multilingue y conversacion del modelo Qwen2.5-Coder-14B-Instruct original. Esta conversion no se distribuye dentro de la app Outlier segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, decoder-only) |
| Parametros totales | 14B (segun denominacion del modelo base Qwen2.5-Coder-14B-Instruct; recuento sin verificar en la ficha de la conversion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit, safetensors, group size 64, simetrico |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit, repartidos en shards) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-Coder-14B-Instruct presenta una arquitectura transformer decoder-only de la familia Qwen2. Esta conversion no aporta cambios en la arquitectura ni en el entrenamiento: se limita a cuantizar los pesos a 4 bits con group size 64 y empaquetarlos en formato MLX safetensors, junto con config.json, tokenizer y chat_template.jinja, para su uso con mlx-lm 0.31.x o superior.

No se dispone en la informacion proporcionada de detalles sobre volumen de tokens de entrenamiento, composicion del dataset, procesos de RLHF/DPO ni innovaciones tecnicas adicionales del modelo base. La model card indica que las cifras de rendimiento, cuando las hubiera, proceden de experimentos internos de Outlier y no de sus pruebas de release.

## Capacidades

- Generacion y completado de codigo en multiples lenguajes, segun las etiquetas del modelo (code-completion, code-generation, humaneval).
- Modo conversacional e instruct (chat, conversacional).
- Soporte de function calling y tool use.
- Capacidades multilingues: 15 idiomas declarados, incluido el castellano.
- Ejecucion local y sin conexion (no-cloud, offline, on-device) sobre Apple Silicon.
- Compatible con flujos de chat via chat_template.jinja incluido en el repositorio.

## Casos de uso

- Autocompletado de codigo en el editor local: con un servidor mlx-lm ejecutandose en el Mac y el modelo cargado localmente, permite completar funciones y fragmentos sin enviar el codigo a la nube, manteniendo la confidencialidad del codigo fuente.
- Refactorizacion y revision de codigo privado: utilidad directa para equipos que no pueden subir su codigo a servicios externos y necesitan un asistente local que sugiera cambios de legibilidad o detecte errores.
- Generacion de consultas SQL y scripts: el modelo puede transformar requisitos en consultas y scripts ejecutables, con soporte de tool calling para integrarse con herramientas internas.
- Chat tecnico multilingue: con 15 idiomas soportados, sirve como asistente de documentacion y preguntas tecnicas para equipos internacionales, en castellano incluido.
- Prototipado de aplicaciones con function calling en macOS: usando mlx-lm en Python, se puede construir un agente local que llame a funciones del sistema o APIs locales sin salida a internet.
- Formacion y demostraciones sin red: para entornos aislados o talleres, la ejecucion offline en Mac permite usar el modelo sin depender de conectividad ni de cuentas en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversion. La model card aclara explicitamente que cualquier cifra interna de Outlier no forma parte de sus pruebas de release, y no se incluye tabla de resultados (MMLU, HumanEval, etc.) en el repositorio. El etiquetado menciona humaneval y coding, pero sin valores numericos.

## Requisitos de hardware

- Pensado para Apple Silicon (M1, M2, M3, M4) con memoria unificada; la model card no indica un minimo de RAM concreto.
- El repositorio ocupa 8.3 GB, por lo que se necesita al menos aproximadamente esa cantidad de memoria unificada disponible para cargar los pesos, mas margen para KV cache y contexto.
- GPU dedicadas (A100, H100, RTX 4090): no aplican directamente; este formato MLX es especifico de Apple Silicon y no funciona en GPU NVIDIA.
- No cabe en GPU consumer NVIDIA en este formato; para NVIDIA se requeriria el modelo base en otro formato (por ejemplo GGUF o safetensors estandar) y cuantizacion equivalente.
- Opciones de despliegue: mlx-lm (0.31.x compatible), con `mlx_lm.generate` desde CLI o la API `load`/`generate` en Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct-MLX-4bit (esta ficha) | 14B (denominacion) | no disponible | MLX 4-bit safetensors, Apple Silicon | apache-2.0 | Conversion de Outlier-Ai, 698 descargas |
| Qwen2.5-Coder-7B-Instruct-MLX-4bit (Outlier-Ai) | 7B | no disponible | MLX 4-bit safetensors | apache-2.0 | Misma familia, menor tamano, 1.450 descargas segun la model card |
| Qwen2.5-Coder-32B-Instruct-MLX-4bit (Outlier-Ai) | 32B | no disponible | MLX 4-bit safetensors | apache-2.0 | Misma familia, mayor tamano, 650 descargas segun la model card |
| Qwen/Qwen2.5-Coder-14B-Instruct (modelo base) | 14B | no disponible | safetensors original | apache-2.0 | Fuente de esta conversion, sin cuantizar |

No se dispone de comparativas de rendimiento numerico frente a otros modelos de codigo (por ejemplo de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion no ha sido publicada con pruebas de release; la model card indica que no se incluyen resultados verificados.
- Requiere Apple Silicon y el framework MLX; no es utilizable en Linux/Windows con GPU NVIDIA o AMD en este formato.
- La cuantizacion a 4 bits puede degradar la precision respecto al modelo base; no hay datos en la informacion disponible para cuantificar esa perdida.
- Riesgo de alucinacion de codigo y de APIs inexistentes, comun en modelos generativos; conviene validar la salida.
- Longitud de contexto no declarada en la model card; hay que consultar el modelo base Qwen2.5-Coder-14B-Instruct para el dato canonico.
- La licencia apache-2.0 se hereda del modelo base; la propia model card remite al repositorio original para el texto canonico y posibles restricciones.
- Los datos de la model card incluyen referencias a la app Outlier y a modelos propios; son material promocional de la conversion y no informacion tecnica del modelo base.
- El recuento de parametros aparece sin verificar en la ficha; no se deben inferir tamano real de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio de la conversion en Hugging Face: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Conversion relacionada 7B: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Conversion relacionada 32B: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Outlier-Core-27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- App Outlier: https://outlier.host/
- Datos de benchmarks de la app: https://outlier.host/data/
- Libreria mlx-lm: https://pypi.org/project/mlx-lm/
