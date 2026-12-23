# Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit

## Resumen

Qwen2.5-Coder-14B-Instruct-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen2.5-Coder-14B-Instruct, publicada por Outlier-Ai para ejecucion local en Apple Silicon (chips de la serie M). El modelo original es un transformer decoder-only de 14B parametros especializado en generacion y comprension de codigo, desarrollado por el equipo Qwen de Alibaba, con soporte de instrucciones, tool calling y un amplio conjunto de idiomas.

Esta variante no modifica los pesos originales: solo cambia el formato en disco a safetensors cuantizados en MLX 4-bit (group size 64, simetrico) con `chat_template.jinja` y tokenizer incluidos, de modo que puede cargarse directamente con `mlx-lm` 0.31.x. El objetivo es permitir inferencia offline y privada en Macs (MacBook Air/Pro, Mac mini, Mac Studio) sin depender de la nube.

Es relevante porque combina un modelo de codigo de 14B con una cuantizacion de 4 bits optimizada para Metal, lo que reduce el peso en disco del repositorio a 8,3 GB y lo hace viable en equipos con memoria unificada moderada, manteniendo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado a 4 bits en MLX |
| Parametros totales | 14B (modelo base Qwen2.5-Coder-14B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit MLX, group size 64, simetrica |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX 4-bit, shards) + config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen2.5-Coder-14B-Instruct: un transformer decoder-only de la familia Qwen2, con 14B parametros y entrenamiento orientado a tareas de codigo (generacion, completado, depuracion, refactorizacion) y conversacion instructiva. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion pertenece a la model card del modelo base y no se incluye aqui.

La innovacion tecnica de este repositorio es exclusivamente el formato: cuantizacion 4-bit con group size 64 y simetria, empaquetada en safetensors para MLX, compatible con `mlx-lm` 0.31.x y ejecutable sobre Metal en Apple Silicon. No se documentan cambios en el tokenizer ni en la plantilla de chat respecto al modelo original.

## Capacidades

- Generacion de codigo y completado de codigo en multiples lenguajes de programacion.
- Conversacion instructiva multi-turno con plantilla de chat (`chat_template.jinja`).
- Soporte de tool calling y function calling (segun los tags del repositorio).
- Capacidades de razonamiento y resolucion de problemas de programacion (generacion de funciones, consultas SQL, refactorizacion y deteccion de errores, segun los ejemplos de la model card).
- Multilingue en 15 idiomas declarados: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion local y offline en Apple Silicon, sin dependencia de la nube.

## Casos de uso

- Asistente de programacion en el editor: el modelo puede integrarse via `mlx-lm` en flujos locales de autocompletado y generacion de funciones, aprovechando la cuantizacion 4-bit para mantener el consumo de memoria contenido en un MacBook.
- Revision y refactorizacion de codigo: con la plantilla de chat instructiva, se le pueden pasar fragmentos de codigo y pedir mejoras de legibilidad o deteccion de bugs, como en el ejemplo "Debug refactor" de la model card.
- Generacion de consultas SQL: el ejemplo "SQL join" de la model card muestra el uso para construir consultas analiticas (top 10 usuarios por valor de compra en 90 dias) a partir de lenguaje natural.
- Automatizacion de tareas de desarrollo con tool calling: el soporte de function calling permite conectar el modelo a herramientas locales (ejecucion de tests, lectura de ficheros) en pipelines de agentes.
- Entornos con requisitos de privacidad: al ejecutarse 100% en local sobre Metal, es adecuado para procesar codigo propietario sin enviar datos a servicios externos.
- Prototipado y educacion: permite probar tecnicas de prompting, evaluacion de codigo y experimentos de agentes en un Mac sin coste de API ni infraestructura GPU.
- Generacion de tests y documentacion: puede producir docstrings y casos de prueba unitarios a partir de firmas de funciones, como ilustra el ejemplo "Python prime check".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `humaneval` y que los numeros de la familia Outlier provienen de experimentos internos, pero no incluye cifras concretas para esta conversion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 8,3 GB en disco en 4-bit; la memoria necesaria en inferencia sera algo superior por el contexto y los buffers de ejecucion (estimacion no confirmada en la informacion disponible).
- GPU recomendadas: Apple Silicon con Metal (chips M1, M2, M3 y M4, segun los tags del repositorio); no esta pensado para GPUs NVIDIA.
- Equipos consumer: MacBook Air, MacBook Pro, Mac mini y Mac Studio con memoria unificada suficiente para cargar el modelo cuantizado.
- Opciones de despliegue: `mlx-lm` 0.31.x (CLI `python -m mlx_lm.generate` o API Python `load`/`generate`); tambien puede ejecutarse mediante la aplicacion Outlier de Outlier-Ai en macOS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit | 14B | No disponible | MLX 4-bit safetensors | Apache 2.0 | Conversion cuantizada para Apple Silicon |
| Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit | 7B | No disponible | MLX 4-bit safetensors | Apache 2.0 | Misma familia, menor tamano, 1.450 descargas |
| Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit | 32B | No disponible | MLX 4-bit safetensors | Apache 2.0 | Misma familia, mayor tamano, 650 descargas |
| Qwen/Qwen2.5-Coder-14B-Instruct | 14B | No disponible | Safetensors (BF16/FP16) | Apache 2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de precision respecto al modelo base en BF16/FP16; no se han publicado evaluaciones que cuantifiquen esa degradacion en esta conversion.
- Riesgo de alucinacion en codigo y en afirmaciones tecnicas, comun en modelos de lenguaje; conviene validar la salida con tests.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que no debe asumirse un valor concreto en produccion.
- El modelo esta optimizado para Apple Silicon y MLX; no es directamente utilizable en GPUs NVIDIA ni en despliegues con vLLM/TGI sin reconversion.
- La model card indica que esta conversion no se distribuye dentro de la aplicacion Outlier y que los numeros mencionados provienen de experimentos internos, no de pruebas de release.
- La licencia Apache 2.0 se hereda del modelo base; deben consultarse las restricciones de uso del modelo original en su model card canonica.
- El soporte multilingue esta declarado en 15 idiomas, pero el rendimiento por idioma no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Conversion 7B: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Conversion 32B: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Outlier-Core-27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Aplicacion Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/data/
