# Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit

## Resumen

DeepSeek-R1-Distill-Qwen-32B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo DeepSeek-R1-Distill-Qwen-32B, realizada por Outlier-Ai para su ejecucion en Apple Silicon (M1, M2, M3 y M4). Se trata de un modelo de razonamiento derivado de la familia DeepSeek-R1, destilado sobre la arquitectura Qwen2, que genera cadenas de pensamiento antes de producir la respuesta final.

La relevancia de esta conversion radica en que reduce el peso en disco del modelo base a un repositorio de 18,4 GB, manteniendo los pesos originales y la licencia MIT del modelo upstream, lo que permite desplegar un modelo de razonamiento de 32B de parametros en equipos Mac con memoria unificada, sin depender de la nube. La cuantizacion usa group size 64 y simetria, y es compatible con `mlx-lm` 0.31.x.

El modelo soporta diez idiomas (ingles, chino, frances, espanol, portugues, aleman, ruso, japones, coreano y arabe), etiquetas think para el modo de razonamiento y function calling. El autor indica que esta conversion no se distribuye dentro de su aplicacion Outlier y que las cifras de la model card corresponden a experimentos internos, no a pruebas de release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer) segun el campo `model_type: qwen2` del modelo base; detalles de capas no disponibles |
| Parametros totales | No disponible (el nombre del modelo base indica 32B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit MLX, group size 64, simetrica |
| Idiomas soportados | en, zh, fr, es, pt, de, ru, ja, ko, ar |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (MLX 4-bit) con `config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2, segun los metadatos del modelo base DeepSeek-R1-Distill-Qwen-32B. Se trata de un transformer denso de la familia de modelos Qwen2 destilado por DeepSeek a partir de DeepSeek-R1. Esta conversion de Outlier-Ai no modifica los pesos originales: solo cambia el formato en disco a safetensors MLX 4-bit, anade `chat_template.jinja` y empaqueta el tokenizer para su carga con `mlx-lm`.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el proceso de destilacion original de DeepSeek. La conversion emplea cuantizacion 4-bit simetrica con group size 64, un esquema orientado a reducir el peso en memoria unificada de Apple Silicon a costa de una degradacion controlada de precision.

## Capacidades

- Generacion de texto conversacional con formato chat y plantilla de mensajes (`chat_template.jinja`).
- Razonamiento en cadena de pensamiento (chain-of-thought) mediante etiquetas think, que permiten separar el razonamiento interno de la respuesta final.
- Resolucion de problemas matematicos y logicos de varios pasos (los ejemplos de la model card incluyen problemas de proporcionalidad, cuadros logicos y problemas de cinematica).
- Soporte de function calling y tool calling, segun las etiquetas del repositorio.
- Capacidades multilingues en diez idiomas: ingles, chino, frances, espanol, portugues, aleman, ruso, japones, coreano y arabe.
- Ejecucion local y offline en Apple Silicon (M1, M2, M3, M4) con el runtime MLX y la libreria `mlx-lm`.
- Integracion como modelo de generacion de texto (`pipeline_tag: text-generation`) en entornos con Metal.

## Casos de uso

- Razonamiento matematico local en un Mac: el modelo puede resolver problemas de proporciones, ecuaciones o logica de varias soluciones mostrando el paso a paso con las etiquetas think, sin enviar los datos a la nube. Es adecuado porque el modelo esta destilado especificamente para razonamiento y la conversion 4-bit cabe en memoria unificada de equipos Apple Silicon.
- Asistente de programacion con function calling: puede actuar como backend para herramientas que invocan funciones o APIs locales, integrandose en editores o scripts mediante `mlx-lm`, al soportar tool calling y preservar el idioma espanol entre sus idiomas.
- Automatizacion de tareas de oficina en local: generacion de resumenes, redaccion y reescritura de textos en un Mac sin conexion, aprovechando la ventana de contexto del modelo base (no cuantificada en la ficha) y la privacidad de la inferencia on-device.
- Prototipado de agentes multi-paso en estaciones de desarrollo Mac: el modelo puede planificar y descomponer tareas con razonamiento explicito, lo que simplifica la depuracion de trazas de pensamiento antes de migrar a despliegues en servidor.
- Investigacion academica sobre cuantizacion y destilacion: al ser una conversion cuantizada y reproducible con `mlx-lm`, sirve para medir la perdida de calidad 4-bit frente al modelo base en tareas de razonamiento y codigo.
- Asistencia educativa en razonamiento logico y algebra: los ejemplos de la model card (problemas de proporciones, cuadros logicos y encuentros entre trenes) muestran un uso directo en plataformas de tutoria que generan explicaciones paso a paso.
- Despliegue en entornos sin GPU NVIDIA: el modelo permite ejecutar un LLM de 32B de razonamiento en MacBook Pro, Mac Studio o Mac mini con memoria unificada suficiente, casos en los que el formato GGUF o safetensors estandar no aprovecha el motor Metal de MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que sus cifras corresponden a experimentos internos y no a pruebas de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni equivalentes para esta conversion.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 18,4 GB en disco, por lo que se requiere al menos ~20 GB de memoria unificada disponible en inferencia. No se infieren cifras adicionales de VRAM a partir del contador de parametros no verificado.
- GPU/equipo recomendado: Apple Silicon (M1, M2, M3, M4) con Metal; Mac con 24 GB o mas de memoria unificada para dejar margen al contexto y al runtime.
- Cabe en GPU de consumo: si, en ordenadores Apple (MacBook Air/Pro, Mac mini, Mac Studio) con memoria unificada suficiente; no aplica a GPU NVIDIA porque el formato es MLX.
- Opciones de despliegue: `mlx-lm` 0.31.x (CLI `python -m mlx_lm.generate` o API `load`/`generate`), con soporte documentado para Metal. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan soportados para este formato.
- Latencia y throughput: no disponibles; dependen del chip Apple Silicon y de la longitud del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit | 32B (segun nombre base, no verificado) | No disponible | Etiquetas think, cadena de pensamiento | MIT | MLX 4-bit safetensors, 782 descargas |
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit | 7B | No disponible | Etiquetas think | MIT | MLX 4-bit, 1.932 descargas |
| Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit | 14B | No disponible | Etiquetas think | MIT | MLX 4-bit, 1.087 descargas |
| Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit | 8B | No disponible | Etiquetas think | MIT | MLX 4-bit, 1.148 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 32B | No disponible | Etiquetas think | MIT | Pesos originales, upstream |

Las alternativas listadas son conversiones del mismo autor del ecosistema DeepSeek-R1-Distill, con licencia MIT y el mismo formato MLX 4-bit. La version de 32B es la mayor de la serie Qwen destilada ofrecida por Outlier-Ai.

## Limitaciones y advertencias

- Alucinacion: como todo LLM de razonamiento, puede generar cadenas de pensamiento plausibles pero incorrectas, especialmente en problemas de varios pasos; conviene verificar la respuesta final.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; el modelo base puede heredar sesgos de los datos de entrenamiento.
- Contexto: la longitud de contexto no esta declarada en la informacion proporcionada, por lo que debe validarse en el `config.json` del modelo base antes de uso en produccion.
- Idioma: aunque se declaran diez idiomas, la calidad por idioma no se ha medido en esta conversion; el espanol figura en la lista pero no hay evaluacion especifica.
- Licencia: MIT, heredada del modelo base. La conversion no anade restricciones propias, pero conviene consultar la model card de `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B` para el texto canonico.
- Plataforma: exclusivo para Apple Silicon y MLX; no es ejecutable con vLLM, llama.cpp, TGI u Ollama.
- Cuantizacion: la reduccion a 4 bits con group size 64 implica perdida de precision frente al modelo original; no hay datos publicados de esa degradacion.
- Estado del proyecto: la model card indica que la conversion no se distribuye en la aplicacion Outlier y que las cifras de la misma son experimentos internos, no pruebas de release.
- Conteo de parametros: el repositorio advierte de que el recuento no esta verificado; no conviene inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- [Hugging Face: Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit](https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit)
- [Modelo base: deepseek-ai/DeepSeek-R1-Distill-Qwen-32B](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B)
- [Aplicacion Outlier](https://outlier.host/?utm_source=huggingface&utm_medium=modelcard)
- [Benchmarks de Outlier](https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard)
- [DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit)](https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit)
- [DeepSeek-R1-Distill-Qwen-14B (MLX 4-bit)](https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit)
- [DeepSeek-R1-Distill-Llama-8B (MLX 4-bit)](https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit)
- [Outlier-Core-27B (MLX 4-bit)](https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit)
- [Outlier-Nano-4B (MLX 4-bit)](https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit)
