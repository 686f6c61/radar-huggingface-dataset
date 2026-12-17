# TyKaoz/Luciole-8B-Instruct-1.1-6bit

## Resumen

Luciole-8B-Instruct-1.1-6bit es una cuantizacion en 6 bits del modelo OpenLLM-France/Luciole-8B-Instruct-1.1, realizada por TyKaoz con la libreria mlx-lm de Apple y destinada a ejecucion en Apple Silicon. El modelo base pertenece a la familia Luciole, desarrollada por LINAGORA y el consorcio OpenLLM-France, orientada a generacion de texto multilingue en frances e ingles con soporte de tool calling.

La arquitectura del modelo base es Nemotron-H, una arquitectura hibrida que combina capas de atencion con capas SSM (state space model). Con aproximadamente 8.000 millones de parametros y una ventana de entrenamiento instruct de 16.384 tokens, se posiciona como una alternativa abierta para despliegue local en equipos con memoria unificada de Apple, con un peso en disco de unos 6,1 GB tras la cuantizacion.

Su relevancia actual radica en ofrecer un modelo instructivo de tamano medio, con licencia Apache 2.0 y soporte de llamadas a herramientas, ejecutable de forma nativa en macOS sin GPU dedicada. Esta ficha describe la version cuantizada; los datos tecnicos del modelo base se indican cuando estan disponibles y se marcan como no disponibles cuando no lo estan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida: atencion + SSM) |
| Parametros totales | no disponible (etiqueta de 8B en el nombre; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrenamiento instruct con secuencias de 16.384 tokens) |
| Tipos de cuantizacion | 6 bits, group size 64 (MLX) |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (cuantizados) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura Nemotron-H, una arquitectura hibrida que intercala capas de atencion con capas de modelo de espacio de estados (SSM). Esta combinacion busca reducir el coste computacional y de memoria de la atencion completa manteniendo la calidad de generacion. El entrenamiento instruct del modelo base empleo secuencias de 16.384 tokens, casi exclusivamente en ingles.

La version aqui descrita es una cuantizacion post-entrenamiento en 6 bits con group size 64, generada con mlx-lm a partir de los pesos originales. El tokenizer ha sido modificado respecto al original: swift-transformers ignora la opcion `split: false` de su pre-tokenizador `Metaspace` y divide cada secuencia de espacios en espacios individuales, lo que afecta a codigo indentado, listas anidadas y tablas. La regla se ha reescrito sin `Metaspace`, de modo que en modo chat los token ids coinciden con los del original, mientras que en completado sin plantilla la primera palabra pierde el prefijo `▁`. La plantilla de chat conserva las llamadas a herramientas como JSON entre etiquetas tool_call.

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Soporte de tool calling / function calling mediante llamadas JSON entre etiquetas tool_call.
- Razonamiento multi-turno dentro de la ventana de contexto del modelo base.
- Capacidad multilingue limitada a frances e ingles.
- Ejecucion nativa en Apple Silicon mediante MLX.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con mlx-lm sobre memoria unificada de Apple y responde en frances e ingles, adecuado para aplicaciones de chat con requisitos de privacidad que no quieren enviar datos a la nube.
- Integracion de tool calling en agentes ligeros: la plantilla de chat admite llamadas a herramientas en JSON entre etiquetas tool_call, lo que permite conectar el modelo a funciones locales (busqueda, calculo, acceso a ficheros) en un cliente de escritorio.
- Generacion de codigo asistida en equipos de desarrollo con Apple Silicon: con unos 6,1 GB de pesos cabe en portatiles con 16 GB o mas de memoria unificada y puede usarse en tareas de autocompletado o explicacion de codigo, teniendo en cuenta la modificacion del tokenizer para codigo indentado.
- Prototipado de pipelines RAG en frances: el modelo puede actuar como generador final de respuestas sobre documentos recuperados, con la ventaja de ejecutarse sin GPU dedicada durante las fases de desarrollo.
- Aplicaciones de escritorio privacy-first: al ser una cuantizacion MLX pensada para clientes nativos de macOS, encaja en herramientas que procesan texto sensible sin salida de red.
- Evaluacion comparativa de arquitecturas hibridas: investigadores pueden medir el comportamiento de un modelo Nemotron-H cuantizado frente a transformers clasicos en tareas de generacion y tool calling.
- Despliegue en entornos sin internet: el repositorio de 6,6 GB puede descargarse una vez y usarse de forma completamente offline en equipos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,1 GB de pesos en 6 bits; con overhead de contexto y KV cache se recomienda al menos 8-10 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es ejecutable en GPU NVIDIA o AMD con MLX.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada; en equipos de 8 GB puede ser ajustado.
- Opciones de despliegue: mlx-lm (libreria nativa), con `mlx_lm.generate` como comando de referencia. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| TyKaoz/Luciole-8B-Instruct-1.1-6bit | ~8B (sin verificar) | no disponible | fr, en | Apache 2.0 | MLX 6-bit, Apple Silicon |
| OpenLLM-France/Luciole-8B-Instruct-1.1 | ~8B | no disponible | fr, en | Apache 2.0 | Pesos originales (formato no indicado) |
| Modelos 7-8B instructivos de proposito general | ~7-8B | variable | multilingue | variable | GGUF, safetensors, etc. |

La comparativa con alternativas concretas no puede completarse con los datos proporcionados; el unico comparable directo documentado es el modelo base sin cuantizar, del que esta version deriva.

## Limitaciones y advertencias

- El entrenamiento instruct del modelo base se realizo casi exclusivamente en ingles, por lo que el rendimiento en frances puede ser inferior al de modelos entrenados en frances de forma nativa.
- La cuantizacion en 6 bits introduce una perdida de precision respecto a los pesos originales; no se han publicado evaluaciones del impacto.
- El tokenizer modificado cambia el comportamiento en completado sin plantilla (la primera palabra pierde el prefijo `▁`); en modo chat los token ids coinciden con el original.
- Riesgo de alucinacion no cuantificado en la informacion disponible, como en cualquier modelo de 8B.
- Solo soporta frances e ingles; no hay soporte documentado de espanol.
- La licencia Apache 2.0 permite uso comercial, pero el copyright del modelo base corresponde a LINAGORA SAS (2025-2026) y debe conservarse.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de la etiqueta del nombre.
- Al ser un formato MLX, no es portable a entornos con GPU NVIDIA sin reconversion.

## Enlaces

- Hugging Face: https://huggingface.co/TyKaoz/Luciole-8B-Instruct-1.1-6bit
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-8B-Instruct-1.1
- MLX: https://github.com/ml-explore/mlx
- Autor: https://www.tykaoz.bzh
