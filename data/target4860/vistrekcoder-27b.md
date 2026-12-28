# target4860/VisTrekCoder-27B

## Resumen

VisTrekCoder-27B es un modelo de generacion y edicion de codigo orientado a artefactos visuales (SVG, HTML, graficos interactivos) desarrollado por target4860. Se trata de un ajuste fino del modelo base Qwen3.5-27B, con 27.356.728.560 parametros, y se distribuye en formato transformers/safetensors con un pipeline `image-text-to-text`. Genera o edita codigo fuente completo a partir de instrucciones en texto y, opcionalmente, de una imagen de referencia.

El modelo esta disenado para un flujo de trabajo conversacional de varios turnos: en cada respuesta devuelve un archivo fuente completo, de modo que la siguiente peticion puede revisar el resultado manteniendo requisitos previos (por ejemplo, cambiar el orden de un grafico conservando colores y tooltips). Forma parte de la familia VisTrekCoder, junto a las variantes de 4B y 9B, y se ha entrenado con el dataset target4860/VisTrek-180K.

Es relevante porque cubre una tarea concreta y poco habitual -la generacion iterativa de codigo para visualizaciones con control por imagen y por instruccion- y lo hace sobre una base que ya soporta entrada multimodal. El repositorio ocupa 54,7 GB y el modelo se publico el 25 de diciembre de 2026, con 19 descargas en el momento de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5 (tags del Hub: `qwen3_5`, `image-text-to-text`) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija `max_model_len=16384` en vLLM |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

VisTrekCoder-27B parte de Qwen/Qwen3.5-27B, un modelo de la familia Qwen3.5 con capacidad de entrada imagen-texto (pipeline `image-text-to-text`). El ajuste fino se ha realizado sobre el dataset target4860/VisTrek-180K, orientado a "visual coding": generacion y edicion de codigo fuente que produce artefactos visuales, con soporte para instrucciones multi-turno y para referencias visuales.

La model card no detalla el tipo exacto de bloque (transformer denso o MoE), el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion descrita es funcional: el modelo trabaja con un protocolo de edicion por archivo completo, de modo que cada turno aporta la peticion actual, el historial de peticiones y el codigo fuente previo, y el modelo devuelve el archivo actualizado sin explicaciones ni bloques Markdown. La plantilla de chat emplea el formato ChatML de Qwen con etiquetas think para el modo de razonamiento. Para entradas guiadas por imagen se antepone la secuencia `vision_start` / `image_pad` / `vision_end` al contenido del usuario y se pasa la imagen en `multi_modal_data`.

## Capacidades

- Generacion de codigo fuente completo para artefactos visuales: SVG, HTML, graficos interactivos.
- Edicion iterativa multi-turno: el modelo recibe el historial de peticiones y el codigo previo y devuelve el archivo completo actualizado.
- Preservacion de requisitos anteriores: mantiene estilos, colores y tooltips al cambiar el orden o los datos, si se le indica explicitamente.
- Entrada multimodal: admite una imagen de referencia o guia en la peticion del usuario.
- Modo de razonamiento con etiquetas think en la plantilla de chat.
- Conversacion multi-turno con rol de sistema personalizable ("visualization coding agent").
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub) y con vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agentes automaticos y multi-step reasoning: no disponibles (el flujo de edicion es manual y gestionado por el llamador).

## Casos de uso

- Generacion de graficos interactivos en HTML a partir de instrucciones: se pide un grafico de barras con datos concretos y tooltips, y el modelo devuelve el archivo HTML completo listo para renderizar.
- Edicion iterativa de visualizaciones: cambiar el criterio de orden, los colores o las etiquetas indicando los requisitos que deben preservarse, pasando el codigo anterior en el turno siguiente.
- Creacion de diagramas SVG tecnicos: arquitecturas de sistemas, flujos de proceso o esquemas con estilos especificos, que el usuario puede refinar por turnos.
- Iteracion guiada por imagen: el usuario adjunta una captura o maqueta y el modelo genera o ajusta el codigo para aproximarse a ella, usando la secuencia de vision en el prompt.
- Prototipado de dashboards estaticos: generacion rapida de vistas exploratorias ventriculares sin dependencias externas, adecuadas para exportar o incrustar.
- Automatizacion de informes con graficos: integracion en un pipeline que, dado un conjunto de datos tabulares, solicite el codigo de visualizacion por peticion y lo ejecute en un entorno aislado.
- Evaluacion comparativa de codigo visual: uso del protocolo de edicion por archivo completo para medir la capacidad de conservar requisitos entre turnos con VisTrekBench.

## Benchmarks y rendimiento

La model card referencia dos figuras externas alojadas en el dataset VisTrekBench-Harbor (table-3 y table-4) que contienen resultados sobre tareas "text-centric" y "vision-centric". Esos resultados no vienen incluidos en la informacion proporcionada, por lo que no se pueden reproducir cifras concretas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,35 mil millones de parametros, los pesos en safetensors de precision completa o 16 bits rondan los 54,7 GB; en cuantizacion de 8 bits se situaria en torno a 28 GB y en 4 bits en torno a 14-16 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: para precision completa, varias A100 80GB o H100 80GB en tensor parallel; una sola A100 o H100 de 80 GB permite inferencia en 16 bits con holgura limitada.
- Consumer GPU: no cabe en GPUs de gama consumer con 16-24 GB en precision completa; requeriria cuantizacion agresiva (no publicada) para acercarse a una RTX 4090 de 24 GB.
- Opciones de despliegue: la model card documenta vLLM (`tensor_parallel_size` configurable, `max_model_len=16384` en el ejemplo). No se documentan vLLM, llama.cpp, Ollama ni TGI como alternativas soportadas; llama.cpp y Ollama no son viables sin pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Autor | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| VisTrekCoder-27B | target4860 | 27.356.728.560 | no disponible (ejemplo con 16.384) | no disponible | Hugging Face, safetensors | Base Qwen3.5-27B, enfocado a codigo de visualizaciones |
| VisTrekCoder-9B | target4860 | no disponible | no disponible | no disponible | Hugging Face | Variante de la misma familia, menor tamano |
| VisTrekCoder-4B | target4860 | no disponible | no disponible | no disponible | Hugging Face | Variante de la misma familia, menor tamano |
| Qwen/Qwen3.5-27B | Qwen | no disponible | no disponible | no disponible | Hugging Face | Modelo base sobre el que se ajusta VisTrekCoder-27B |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta indicada en el Hub: no se puede confirmar que se permita el uso comercial sin contactar con el autor.
- El modelo debe ejecutar el codigo generado solo en un entorno aislado; la propia model card advierte de que se ejecute en un entorno aislado y se compruebe el resultado renderizado tras cada edicion.
- Riesgo de alucinacion en codigo y en datos: no se documentan evaluaciones al respecto.
- Idiomas e idiomas soportados no declarados; el comportamiento en español o en otros idiomas distintos del ingles no esta verificado.
- Longitud de contexto real no documentada; el ejemplo la fija a 16.384 tokens.
- El protocolo requiere pasar el historial y el codigo anterior en cada turno, lo que consume contexto y hace crecer el prompt de forma acumulativa.
- Al devolver siempre un archivo completo, la edicion puede reescribir partes no solicitadas si el prompt no indica explicitamente que se conserven.
- No hay pesos cuantizados publicados ni soporte contrastado para llama.cpp, Ollama o TGI; el despliegue recomendado es vLLM.
- El modelo tiene 19 descargas y 0 likes en el momento de redactar esta ficha, por lo que la validacion de la comunidad es minima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/target4860/VisTrekCoder-27B
- Dataset de entrenamiento VisTrek-180K: https://huggingface.co/datasets/target4860/VisTrek-180K
- Benchmark VisTrekBench-Harbor: https://huggingface.co/datasets/target4860/VisTrekBench-Harbor
- Figura de resultados en tareas text-centric (table-3): https://huggingface.co/datasets/target4860/VisTrekBench-Harbor/resolve/main/figures/table-3.png
- Figura de resultados en tareas vision-centric (table-4): https://huggingface.co/datasets/target4860/VisTrekBench-Harbor/resolve/main/figures/table-4.png
- Variante 4B: https://huggingface.co/target4860/VisTrekCoder-4B
- Variante 9B: https://huggingface.co/target4860/VisTrekCoder-9B
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
