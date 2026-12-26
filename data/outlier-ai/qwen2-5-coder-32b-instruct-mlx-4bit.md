# Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit

## Resumen

Qwen2.5-Coder-32B-Instruct-MLX-4bit es una conversion al formato MLX en cuantizacion de 4 bits del modelo Qwen/Qwen2.5-Coder-32B-Instruct, realizada por Outlier-Ai y publicada en Hugging Face. El modelo original lo desarrolla el equipo Qwen (Alibaba) y esta especializado en generacion y comprension de codigo, con soporte conversacional, tool calling y capacidades multilingues. Esta version concreta solo cambia el formato en disco para apuntar a Apple Silicon: pesos safetensors cuantizados a 4 bits, `chat_template.jinja` y tokenizer.

La relevancia de esta conversion es practica: permite ejecutar en local un modelo de 32B orientado a codigo en ordenadores Mac con chips M1 a M4 y Metal, sin depender de una nube. Con cuantizacion 4-bit y un repositorio de 18,4 GB, se busca un equilibrio entre fidelidad respecto al modelo original y requisitos de memoria asumibles en hardware de sobremesa.

Se distribuye bajo licencia Apache 2.0, heredada del modelo base, y el autor indica que no se incorpora como modelo enviado por defecto en la aplicacion Outlier, sino como conversion publicada para su uso con `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), segun model card del modelo base |
| Parametros totales | 32B (denominacion del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit MLX, group size 64, simetrica |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit), shards, `config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

Se trata de una conversion de formato, no de un modelo reentrenado. La arquitectura subyacente es la del modelo Qwen2.5-Coder-32B-Instruct de Qwen, un transformer autoregresivo dense de 32B parametros orientado a tareas de programacion e instrucciones conversacionales. La conversion aplica cuantizacion 4-bit en formato MLX con group size 64 y cuantizacion simetrica, compatible con `mlx-lm` 0.31.x.

La model card de esta conversion no detalla datos de entrenamiento, numero de tokens, composicion del corpus ni si hubo RLHF o DPO, ya que el trabajo de Outlier-Ai se limita al formato en disco: pesos safetensors cuantizados, plantilla de chat y tokenizer. Para conocer el proceso de entrenamiento del modelo original hay que consultar la model card de Qwen/Qwen2.5-Coder-32B-Instruct.

## Capacidades

- Generacion y completado de codigo (tags `code-generation`, `code-completion`).
- Conversacion multi-turno en modo instruct (tags `chat`, `conversational`, `instruct`).
- Tool calling y function calling (tags `tool-use`, `function-calling`).
- Razonamiento aplicado a tareas de programacion, depuracion y refactorizacion, segun los ejemplos del widget (comprobacion de primalidad en Python, consultas SQL, refactor con identificacion de bugs).
- Capacidades multilingues en 15 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion local y offline en Apple Silicon (tags `on-device`, `offline`, `no-cloud`, `apple-silicon`, `metal`).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking) en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: integrado via `mlx-lm`, permite completar funciones, generar tests y explicar codigo sin salida a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generacion de consultas SQL: el modelo puede traducir requisitos en lenguaje natural a consultas SQL, como ilustra el ejemplo del widget sobre usuarios con mayor valor de compra en los ultimos 90 dias.
- Refactorizacion y revision de codigo: dado un fragmento, el modelo reescribe el codigo para mejorar legibilidad y senala bugs, lo que lo hace util en revisiones previas a commit.
- Automatizacion con function calling: su soporte de tool calling permite conectarlo a herramientas propias (APIs, scripts, bases de datos) en flujos de agentes en local.
- Prototipado de pipelines de software: puede generar esqueletos de proyectos, scripts de shell o funciones de Python en entornos de experimentacion sin coste de API.
- Atencion tecnica en varios idiomas: su cobertura de 15 idiomas permite atender documentacion, dudas de programacion o incidencias en espanol, chino, frances, aleman, japones, etc.
- Formacion y estudio de programacion: como asistente conversacional en local, puede explicar conceptos, revisar ejercicios y proponer soluciones alternativas a estudiantes.
- Despliegue en puesto de trabajo macOS sin conectividad: su formato MLX y la cuantizacion 4-bit permiten usarlo en portatiles Mac en escenarios sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el tag `humaneval` en las etiquetas, pero no aporta puntuaciones numericas de HumanEval ni de otros benchmarks (MMLU, GSM8K, etc.), y tampoco ofrece comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 18,4 GB en formato MLX 4-bit; como referencia practica, se necesita aproximadamente esa cantidad de memoria libre de GPU/unified memory para cargar los pesos, mas margen para el contexto y la cache KV (no cuantificado en la informacion disponible).
- Plataforma recomendada: Apple Silicon (M1, M2, M3, M4) con Metal, segun las etiquetas; el modelo esta disenado para macOS, MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- Configuraciones practicas: equipos con 24 GB o 32 GB de memoria unificada en adelante son los candidatos mas razonables; en configuraciones de 16 GB el margen sera muy justo al necesitar 18,4 GB solo para pesos.
- No esta pensado para GPU NVIDIA; el formato MLX no es compatible con CUDA. Para CUDA habria que usar el modelo original en safetensors o versiones GGUF.
- Opciones de despliegue: `mlx-lm` (0.31.x), con `python -m mlx_lm.generate` o carga en Python. No hay soporte documentado en la card para vLLM, TGI, llama.cpp ni Ollama con estos pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Plataforma |
|---|---|---|---|---|
| Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit | 32B | no disponible | Apache 2.0 | MLX 4-bit, Apple Silicon |
| Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit | 14B | no disponible | Apache 2.0 | MLX 4-bit, Apple Silicon |
| Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit | 7B | no disponible | Apache 2.0 | MLX 4-bit, Apple Silicon |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32B | no disponible en esta ficha | Apache 2.0 | safetensors original, multihardware |

La comparativa natural es dentro de la misma familia Qwen2.5-Coder: las versiones 7B y 14B de Outlier-Ai permiten ejecucion en equipos con menos memoria unificada a cambio de menor capacidad; esta version 32B ofrece el mayor tamano de la familia para Mac. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce perdida de fidelidad respecto al modelo original de 32B; el comportamiento en tareas de codigo complejo puede degradarse respecto al checkpoint sin cuantizar.
- Riesgo de alucinacion de APIs, dependencias o sintaxis invalida, comun en modelos de codigo; conviene validar salidas con compiladores, linters o tests.
- La model card no documenta sesgos conocidos ni limitaciones de idioma o contexto; la ausencia de datos no equivale a ausencia de sesgos.
- Aunque la licencia es Apache 2.0, la model card remite a la del modelo base para el texto canonico y posibles restricciones; debe revisarse antes de uso comercial.
- Compatibilidad ligada a Apple Silicon: no es portable a CUDA sin reconvertir a otro formato.
- El autor indica que los numeros de sus experimentos internos no corresponden a pruebas de release del modelo, y que esta conversion no se envia en la aplicacion Outlier; se ofrece como artefacto independiente.
- El repositorio tiene un numero de descargas bajo (224) y un like; existe poca validacion comunitaria frente a alternativas de mlx-community o GGUF.
- La model card incluye contenido promocional de la aplicacion Outlier; hay que separar esas referencias del uso tecnico del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Outlier (aplicacion): https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Benchmarks de Outlier: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard
- Outlier Nano 4B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Qwen2.5-Coder-7B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Qwen2.5-Coder-14B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B MLX 4-bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
