# PhilippSpohn/obelus-1-teachers

## Resumen

Obelus-1 Teachers es un conjunto de artefactos de investigacion publicados por PhilippSpohn que contiene los adaptadores LoRA y las cabezas de clasificacion de los dos modelos "profesor" empleados para destilar la familia Obelus-1, un detector multilingue de texto generado por IA. El repositorio no distribuye un modelo generativo completo, sino los pesos entrenados (`teacher_gemma4_31b.pt` y `teacher_qwen35_27b.pt`) que se aplican sobre `google/gemma-4-31B` y `Qwen/Qwen3.5-27B` respectivamente para producir dos salidas: probabilidad de que el texto contenga IA y fraccion estimada de texto generado por IA.

La relevancia del artefacto es metodologica: documenta como se construyen los profesores de un pipeline de destilacion para deteccion de IA, con una arquitectura de clasificacion concreta (pooling por concatenacion de media y ultimo token, cabeza `LayerNorm -> Dropout -> Linear`) y adaptadores de rango bajo (`r=16`, `alpha=32`) que permiten reutilizar modelos base de 27-31 mil millones de parametros sin reentrenarlos por completo. El repositorio ocupa 0,9 GB y su model card remite a un informe tecnico externo para los detalles de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (`r=16`, `alpha=32`) + cabeza de clasificacion de dos salidas sobre transformers (Gemma-4-31B y Qwen3.5-27B) |
| Parametros totales | No disponible (depende del modelo base: 31B y 27B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la familia Obelus-1 se describe como multilingue) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`.pt`) |
| Pooling | Concatenacion de hidden states con mean-pooling y del ultimo token (`2H`) |
| Cabeza de clasificacion | `LayerNorm(2H) -> Dropout(0.1) -> Linear(2H, 2)` |
| Salidas | `logits[:, 0]` (Contains-AI) y `logits[:, 1]` (AI-fraction) |
| Tamano del repositorio | 0,9 GB |
| Pipeline | `text-classification` |

## Arquitectura y entrenamiento

Cada profesor es un modelo base de gran tamano (Gemma-4-31B o Qwen3.5-27B) adaptado mediante LoRA con rango 16 y alpha 32, al que se anade una cabeza de clasificacion de dos neuronas. La representacion de entrada a la cabeza se obtiene concatenando el hidden state promediado sobre la secuencia con el hidden state del ultimo token, lo que da una dimension `2H`; sobre esa representacion se aplica normalizacion de capa, dropout de 0,1 y una capa lineal que produce dos logits: uno para la etiqueta binaria "Contains-AI" y otro para la "AI-fraction" (proporcion estimada de texto generado por IA).

El objetivo declarado de estos checkpoints es servir como profesores en la destilacion de la familia Obelus-1 de detectores multilingues de texto IA. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste adicionales como RLHF o DPO; toda esa informacion se remite al informe tecnico enlazado. El script `load_teachers.py` del repositorio documenta el procedimiento de carga de los checkpoints.

## Capacidades

- Clasificacion binaria de texto: deteccion de si un texto contiene contenido generado por IA (`logits[:, 0]`).
- Regresion de fraccion de IA: estimacion continua de la proporcion de texto generado por IA (`logits[:, 1]`).
- Operacion sobre modelos base multilingues de 27B y 31B, lo que permite procesar textos en varios idiomas (la familia Obelus-1 se presenta como multilingue).
- Reutilizacion eficiente mediante LoRA: los adaptadores se pueden cargar sobre los pesos base sin duplicar el modelo completo.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: el artefacto es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido en plataformas educativas: aplicar el profesor sobre ensayos o trabajos para obtener una probabilidad de "Contains-AI" y una fraccion estimada de texto generado, como senal previa a revision humana.
- Construccion de datasets de entrenamiento para destilacion: usar las salidas de los dos profesores sobre un corpus multilingue para etiquetar ejemplos y entrenar el detector final Obelus-1 mas pequeno.
- Auditoria de contenidos editoriales: puntuar articulos o informes antes de su publicacion para detectar secciones generadas automaticamente y decidir si requieren reescritura.
- Investigacion sobre deteccion de IA: comparar el comportamiento de dos profesores de arquitecturas distintas (Gemma-4 y Qwen3.5) sobre el mismo corpus para analizar sesgos y calibracion.
- Filtrado de datos en pipelines de crawling: descartar paginas web con alto contenido generado por IA antes de incorporarlas a un dataset de entrenamiento.
- Evaluacion de sistemas de generacion: medir la "AI-fraction" de las salidas de un modelo propio para cuantificar deriva estilistica o detectar contaminacion en conjuntos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al informe tecnico de Obelus-1 para los detalles de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, los modelos base son de 27B y 31B parametros, por lo que la inferencia en precision completa requiere GPUs de clase A100/H100 de 80 GB o superiores; los adaptadores LoRA anaden una sobrecarga marginal.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base, se requiere al menos una A100 80 GB o H100 para cargar Gemma-4-31B o Qwen3.5-27B en bf16; con cuantizacion a 8 bits o 4 bits podria ejecutarse en GPUs de 24-48 GB, aunque no se documentan recetas de cuantizacion.
- Cabe en GPU de consumo: no disponible; con los modelos base en precision completa no cabe en GPUs de consumo (RTX 4090 de 24 GB), y no se publican pesos cuantizados.
- Opciones de despliegue: no disponibles. El repositorio incluye `load_teachers.py` para cargar los checkpoints en PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de modelos comparables en la informacion disponible; la model card solo referencia el informe tecnico externo de Obelus-1.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si se permite uso comercial, por lo que debe consultarse con el autor antes de cualquier despliegue en produccion.
- Artefacto de investigacion: son profesores de destilacion, no un detector listo para produccion; su uso previsto es generar etiquetas para entrenar el modelo final Obelus-1.
- Dependencia de los modelos base: la carga requiere acceso a `google/gemma-4-31B` y `Qwen/Qwen3.5-27B`, cuyas licencias y condiciones de uso son independientes de este repositorio.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser un clasificador, el riesgo se traslada a falsos positivos y falsos negativos en la deteccion de IA, que no se cuantifican en la informacion disponible.
- Cobertura idiomatica: aunque la familia se describe como multilingue, no se detallan los idiomas evaluados ni el rendimiento por idioma.
- Sin datos de calibracion: no se publican umbrales recomendados ni metricas de calibracion de las dos salidas.
- Fecha de creacion del repositorio (2026-12-19) y ausencia de descargas o likes: el artefacto no cuenta con validacion comunitaria visible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PhilippSpohn/obelus-1-teachers
- Informe tecnico de Obelus-1: https://athetize.com/#obelus-1
- Script de carga de checkpoints: `load_teachers.py` (incluido en el repositorio)
- Modelo base Gemma-4-31B: https://huggingface.co/google/gemma-4-31B
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
