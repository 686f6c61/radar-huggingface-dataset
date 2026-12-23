# Outlier-Ai/Outlier-Code-27B-MLX-4bit

## Resumen

Outlier Code 27B MLX 4-bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de Qwen/Qwen3.6-27B, publicada por Outlier-Ai. No es un modelo entrenado desde cero: la model card lo describe explicitamente como un "artefacto de conversion" con una configuracion orientada a codigo (plantilla de chat propia, temperatura mas baja y system prompt especializado en programacion) sobre los mismos pesos safetensors que su variante Core 27B.

El modelo esta pensado para ejecucion local y offline en macOS con chips de la serie M de Apple (M1 a M4), mediante la libreria mlx-lm y el backend Metal. La model card lo marca como checkpoint de investigacion, no distribuido en la aplicacion Outlier, y advierte de que las cifras que publica proceden de experimentos internos y no de sus pruebas de release.

Su relevancia practica es acotada pero clara: ofrece un modelo de 27B en 4 bits, con licencia Apache 2.0 heredada del modelo base, soporte declarado de tool calling, razonamiento y 15 idiomas, y un flujo de carga directa con mlx-lm sin dependencia de la nube. El repositorio ocupa 15,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia `qwen3_5`; modelo base Qwen/Qwen3.6-27B) |
| Parametros totales | no disponible (el identificador indica 27B; el recuento de parametros de Hugging Face aparece sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), etiquetas `4-bit` y `4bit` |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx` / `mlx-lm`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.6-27B: no se especifica si es un transformer denso, un MoE ni el tipo de atencion empleado. Lo unico documentado es que el artefacto es una conversion a 4 bits en formato MLX de los pesos safetensors del modelo base, y que la variante Code comparte exactamente esos pesos con Outlier Core 27B, diferenciandose solo en la plantilla de chat, la temperatura recomendada y el system prompt orientado a codigo.

No hay datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre tecnicas de ajuste como RLHF, DPO o SFT. La model card tampoco documenta innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, etc.). Las etiquetas del repositorio mencionan `thinking` y `reasoning`, lo que sugiere soporte de modo de razonamiento con etiquetas think, pero no se describe su funcionamiento.

## Capacidades

- Generacion de texto conversacional y modo instruct.
- Generacion y completado de codigo, con etiquetas especificas `code`, `code-generation`, `code-completion` y `coding`.
- Razonamiento explicito mediante etiquetas think (segun las etiquetas `reasoning` y `thinking`).
- Tool calling y function calling (etiquetas `tool-use` y `function-calling`).
- Flujos agenticos (etiqueta `agentic`), aunque la model card no detalla el numero de pasos ni el protocolo.
- Multilingue en 15 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.
- Ejecucion local y sin conexion en Apple Silicon (`no-cloud`, `offline`, `on-device`, `private-ai`).
- No se declaran capacidades de vision, audio ni multimodalidad en esta variante.

## Casos de uso

- Asistente de programacion local en macOS: cargando el modelo con `mlx_lm.load` y generando con `mlx_lm.generate`, se puede integrar en un editor o CLI para autocompletado y generacion de funciones sin enviar codigo a servicios externos, gracias a su condicion de modelo offline.
- Edicion de repositorios con contexto de codigo: la model card lo recomienda explicitamente para flujos de "repo-aware editing", usando la plantilla de chat y el system prompt de codigo incluidos en la configuracion.
- Agentes con tool calling en local: las etiquetas `tool-use` y `function-calling` permiten construir agentes que invoquen herramientas locales (ejecucion de tests, lectura de ficheros) manteniendo los datos en la maquina.
- Generacion de codigo en pipelines de desarrollo: al soportar modo instruct y razonamiento con etiquetas think, puede emplearse para generar parches o tests en tareas de revision, con temperatura baja segun la configuracion recomendada.
- Prototipado de investigacion sobre cuantizacion: al ser un checkpoint de investigacion con pesos 4-bit MLX, sirve para medir degradacion de calidad frente al modelo base en tareas de codigo.
- Atencion multilingue en local: con 15 idiomas declarados, es util para equipos que necesitan asistencia de codigo y documentacion tecnica en espanol, frances, aleman, chino, japones, etc., sin salida a la nube.
- Evaluacion comparativa de configuraciones: al compartir pesos con Core 27B, permite aislar el efecto de la plantilla de chat y el system prompt en el rendimiento sobre codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a outlier.host/data para los benchmarks de los modelos que distribuye la aplicacion Outlier, pero advierte de que este checkpoint no se distribuye en la aplicacion y de que las cifras mencionadas provienen de experimentos internos, no de sus pruebas de release. No se ofrecen valores de MMLU, HumanEval, GSM8K ni de ninguna otra prueba.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma verificada. El repositorio pesa 15,2 GB, lo que da una referencia del espacio en disco necesario; el recuento de parametros de Hugging Face no esta verificado y no debe usarse para inferir el tamano de pesos.
- GPU recomendadas: chips Apple Silicon de la serie M (M1, M2, M3 y M4), segun las etiquetas del repositorio; el modelo usa Metal como backend.
- Equipos objetivo declarados: MacBook Air, MacBook Pro, Mac mini y Mac Studio con macOS.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato es MLX, especifico de Apple Silicon.
- Opciones de despliegue: `mlx-lm` (carga directa con `load`/`generate` o `python -m mlx_lm.generate`), y la aplicacion Outlier para macOS (`brew install --cask outlier-host/tap/outlier`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Code 27B MLX 4-bit | no disponible (nombre indica 27B) | no disponible | 4-bit MLX | apache-2.0 | Hugging Face, checkpoint de investigacion |
| Outlier Core 27B MLX 4-bit | no disponible (nombre indica 27B) | no disponible | 4-bit MLX | apache-2.0 | Hugging Face, distribuido en la app Outlier |
| Outlier Quick 26B MLX 4-bit | no disponible (nombre indica 26B) | no disponible | 4-bit MLX | no disponible en la informacion | Hugging Face, Pro para Mac |
| Outlier Lite 9B MLX 4-bit | no disponible (nombre indica 9B) | no disponible | 4-bit MLX | no disponible en la informacion | Hugging Face, gratuito |
| Qwen/Qwen3.6-27B (modelo base) | no disponible | no disponible | pesos originales | apache-2.0 | Hugging Face |

La diferencia principal frente a Outlier Core 27B es exclusivamente de configuracion (plantilla de chat, temperatura y system prompt de codigo), ya que comparten los mismos pesos safetensors. No hay datos de rendimiento que permitan comparar calidad entre variantes.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica explicitamente que no se distribuye en la aplicacion Outlier y que las cifras publicadas proceden de experimentos internos, no de pruebas de release.
- Ausencia de benchmarks verificados para esta variante; no hay evidencia publicada de su rendimiento en HumanEval ni en otras pruebas pese a la etiqueta `humaneval`.
- Artefacto de conversion: la calidad final depende del modelo base Qwen/Qwen3.6-27B y de la cuantizacion a 4 bits, con la degradacion que ello implica; no se documenta la perdida de calidad respecto a los pesos originales.
- Exclusivo de Apple Silicon: el formato MLX no es portable a GPUs NVIDIA ni a CPUs x86 sin conversion adicional.
- Sin datos de longitud de contexto: no se puede garantizar el manejo de repositorios grandes ni conversaciones multi-turno extensas.
- Riesgo de alucinacion en generacion de codigo no cuantificado; no hay informes de evaluacion al respecto.
- Sesgos conocidos no documentados en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero el autor precisa que los pesos subyacentes se rigen por la licencia del modelo base.
- La model card incluye contenido promocional de la aplicacion Outlier y de sus planes de pago; no debe interpretarse como documentacion tecnica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Code-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Aplicacion Outlier: https://outlier.host/
- Benchmarks de la aplicacion: https://outlier.host/data/
- Nota: los resultados de busqueda web devuelven outlier.ai, app.outlier.ai, clipsie.app y playoutlier.com, que corresponden a entidades distintas (red de expertos y juegos de palabras) y no estan relacionados con este modelo.
