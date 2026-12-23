# Outlier-Ai/gpt-oss-20b-MLX-4bit

## Resumen

`Outlier-Ai/gpt-oss-20b-MLX-4bit` es una conversion a 4 bits en formato MLX del modelo `openai/gpt-oss-20b` de OpenAI, empaquetada por Outlier-Ai para su ejecucion en Apple Silicon (familias M1, M2, M3 y M4). No es un modelo nuevo: el repositorio solo cambia el formato en disco (safetensors MLX 4-bit, `config.json`, tokenizer y `chat_template.jinja`) manteniendo los pesos y la licencia originales.

El modelo base es un modelo de lenguaje de tipo chat e instruct con soporte declarado de function calling, orientado a inferencia local y privada sin conexion a la nube. La cuantizacion a 4 bits con group size 64 y cuantizacion simetrica reduce el espacio en disco respecto al modelo original, lo que facilita su despliegue en equipos Apple con memoria unificada limitada.

Su relevancia practica reside en que permite ejecutar un modelo de la familia gpt-oss de OpenAI en Mac con `mlx-lm` 0.31.x, integrandolo en flujos de trabajo on-device donde la privacidad y la ausencia de coste por token son requisitos. El repositorio ocupa 11,2 GB y acumula 618 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: `openai/gpt-oss-20b`) |
| Parametros totales | no disponible (el identificador del modelo base sugiere 20B, dato no verificado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64, simetrica (formato MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX 4-bit), con `config.json`, tokenizer y `chat_template.jinja` |

Datos adicionales del repositorio: tamano del repo 11,2 GB, libreria `mlx`, pipeline `text-generation`, compatibilidad declarada con `mlx-lm` 0.31.x, modelo base `openai/gpt-oss-20b` con relacion `quantized`, autor de la conversion Outlier-Ai.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni los datos de entrenamiento. La model card de esta conversion solo indica que se trata de un repackaging de `openai/gpt-oss-20b` en el que se ha cambiado el formato en disco a safetensors MLX 4-bit, con cuantizacion de grupo de tamano 64 y simetrica, manteniendo los pesos originales y la licencia Apache 2.0.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas del modelo base. Tampoco se documenta si el modelo emplea tecnicas de decodificacion especulativa, atencion lineal u otras optimizaciones. Las etiquetas del repositorio mencionan `gpt-oss`, `function-calling` y `chat`, pero no se aporta detalle tecnico adicional.

## Capacidades

- Generacion de texto en ingles con formato conversacional e instructivo.
- Soporte declarado de function calling (etiqueta `function-calling` en el repositorio).
- Uso como modelo de chat multi-turno mediante la plantilla de chat incluida (`chat_template.jinja`).
- Ejecucion local y offline en Apple Silicon, sin dependencia de servicios en la nube (etiquetas `no-cloud`, `offline`, `on-device`, `private`).
- Inferencia en dispositivo con `mlx-lm` 0.31.x, tanto por linea de comandos como desde Python.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- No se documentan capacidades de vision, audio, modo thinking explicito ni razonamiento multi-paso en la informacion proporcionada.

## Casos de uso

- Asistente de chat local en Mac: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat incluida y ejecutarse integramente en Apple Silicon con `mlx-lm`, lo que permite prototipar asistentes sin enviar datos a la nube.
- Procesamiento de documentos sensibles en dispositivo: dado su caracter offline y privado, es adecuado para resumir o transformar textos que no deben salir del equipo del usuario.
- Automatizacion con function calling en flujos locales: la etiqueta `function-calling` indica soporte para invocar funciones, lo que permite integrarlo en scripts de automatizacion de escritorio o en agentes locales que llamen a APIs internas.
- Prototipado rapido en Python: la carga directa con `mlx_lm.load` y `mlx_lm.generate` facilita pruebas de prompts y evaluacion cualitativa en cuadernos o scripts antes de llevar el modelo a produccion.
- Educacion y experimentacion con cuantizacion: al ser una conversion 4-bit de un modelo de OpenAI, sirve para estudiar el impacto de la cuantizacion en calidad y latencia comparandolo con el modelo base.
- Inferencia en Mac Mini o Mac Studio como servicio interno: al ejecutarse sobre Metal y memoria unificada, puede desplegarse como endpoint local para tareas de generacion de texto en un equipo de desarrollo.
- Generacion de texto en entornos sin conectividad: su condicion de modelo offline lo hace apto para escenarios con requisitos de confidencialidad o redes aisladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las cifras mencionadas en el texto de Outlier proceden de experimentos internos y no de pruebas de release del modelo, y no se incluye ninguna tabla de resultados (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma explicita; el repositorio ocupa 11,2 GB en disco en formato MLX 4-bit, por lo que se requiere al menos esa cantidad de memoria unificada disponible, mas overhead de ejecucion.
- GPU recomendadas: hardware Apple Silicon exclusivamente (M1, M2, M3, M4), segun las etiquetas del repositorio. No es compatible con GPU NVIDIA o AMD mediante MLX.
- Cabe en equipos consumer Apple: MacBook Air, MacBook Pro, Mac Mini y Mac Studio con chip de la serie M; la viabilidad concreta depende de la memoria unificada del equipo, dato no especificado en la informacion.
- Opciones de despliegue: `mlx-lm` 0.31.x (linea de comandos y API Python). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/gpt-oss-20b-MLX-4bit | no disponible (base gpt-oss-20b) | no disponible | MLX 4-bit safetensors | apache-2.0 | Hugging Face, 618 descargas |
| openai/gpt-oss-20b | no disponible | no disponible | safetensors (original) | apache-2.0 | Hugging Face (modelo base) |
| Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit | no disponible | no disponible | MLX 4-bit safetensors | no disponible | Hugging Face, 1.598 descargas |
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit | no disponible | no disponible | MLX 4-bit safetensors | no disponible | Hugging Face, 1.932 descargas |

La comparativa se limita a modelos de la misma familia de conversiones MLX 4-bit publicadas por el mismo autor, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de alternativas. No se dispone de cifras de benchmarks que permitan comparar calidad entre ellos.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language: en`; no hay evidencia de capacidades multilingues.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base `openai/gpt-oss-20b`; no se aportan mediciones del impacto.
- No se han publicado benchmarks oficiales de esta conversion; las cifras de la model card proceden de experimentos internos no verificados.
- Riesgo de alucinacion: no se documenta evaluacion especifica, por lo que debe asumirse el riesgo habitual de los modelos generativos.
- Restricciones de licencia: hereda Apache 2.0 del modelo base; se recomienda consultar la model card original de `openai/gpt-oss-20b` para el texto canonico y posibles restricciones adicionales.
- Compatibilidad limitada a Apple Silicon y `mlx-lm` 0.31.x; no es desplegable en GPU NVIDIA ni en entornos Linux con CUDA.
- La model card incluye contenido promocional de la aplicacion Outlier y enlaces con parametros de seguimiento; debe distinguirse de la informacion tecnica del modelo.
- El repositorio no forma parte de la aplicacion Outlier segun la propia model card ("Not shipped in the Outlier app"), por lo que su soporte y mantenimiento no estan garantizados por el autor de la aplicacion.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/gpt-oss-20b-MLX-4bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Aplicacion Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Benchmarks de Outlier: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard
- Outlier-Nano-4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier-Lite-9B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier-Quick-26B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier-Core-27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B-Instruct (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Qwen2.5-Coder-7B-Instruct (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
