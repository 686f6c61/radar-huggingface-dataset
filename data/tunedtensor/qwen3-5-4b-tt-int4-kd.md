# tunedtensor/Qwen3.5-4B-TT-INT4-KD

## Resumen

Qwen3.5-4B-TT-INT4-KD es un checkpoint de investigacion de solo texto publicado por tunedtensor el 26 de diciembre de 2026. Se trata de una version cuantizada a INT4 del modelo Qwen/Qwen3.5-4B (del que se ha extraido unicamente el modelo de texto, descartando los pesos de vision y auxiliares) a la que se ha aplicado una correccion de rango 8 entrenada mediante destilacion de conocimiento contra el profesor original en BF16.

El objetivo del checkpoint es experimental: comprobar si una correccion aprendida de pequeno tamano (15,2 millones de parametros, unos 30,5 MB) mejora de forma consistente a un modelo cuantizado a 4 bits. Los resultados publicados muestran una mejora marginal e inestable: +8 respuestas correctas sobre 2.000 en la ejecucion original y -1 en una repeticion del entrenamiento, por lo que el propio autor recomienda partir del control INT4 sin correccion.

Su relevancia actual es doble: por un lado, documenta un flujo de compresion reproducible con la herramienta TT de tunedtensor; por otro, sirve como caso practico de evaluacion de cuantizacion con un formato de pesos propietario que exige el cargador de TT (Transformers y llama.cpp no pueden cargarlo directamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo texto (extraido de Qwen/Qwen3.5-4B, sin pesos de vision ni auxiliares) |
| Parametros totales | 4.206 mil millones (modelo de texto del estudiante); 15.237.120 parametros de correccion de rango 8 |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 con escala y desplazamiento afines por cada 64 pesos; los parametros pequenos y sensibles conservan su precision original; correccion de rango 8; reconstruccion a BF16 en inferencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato empaquetado propio de TT (dos ficheros de pesos, 2,40 GB en disco); requiere el cargador de TT |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 2,4 GB |
| Version de TT requerida | 0.38.1 (etiqueta v0.38.1) |
| Revision del checkpoint | f3fd37c1e8353660f4f8e966fcd6d11dc8cf4716 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, del que se extrae exclusivamente el submodelo de texto con 4.206 millones de parametros, excluyendo vision y pesos auxiliares. Las matrices elegibles para cuantizacion usan una escala y un desplazamiento afines por cada 64 pesos, mientras que los parametros mas pequenos y sensibles mantienen su precision original. Tanto el profesor en BF16 como el estudiante empaquetado permanecieron congelados durante el proceso.

Sobre esa base se entrena una correccion de rango 8 de 15.237.120 parametros (30,5 MB) durante 96 pasos de AdamW sobre 49.152 tokens procedentes de 2.872 prompts deduplicados del dataset `mlabonne/harmless_alpaca`, haciendo coincidir las probabilidades de siguiente token del profesor. La seleccion empleo una muestra de validacion disjunta de 2.048 tokens. El trabajo original de Spark requirio aproximadamente 26,3 GB de asignaciones de tensores en CUDA durante el entrenamiento, ademas de memoria de host y sobrecarga del runtime. No se menciona el uso de RLHF, DPO ni datos multilingues en el entrenamiento de la correccion.

La innovacion tecnica principal es el pipeline de compresion de TT (`tunedtensor`): empaquetado de pesos, entrenamiento de la correccion y evaluacion reproducible mediante `tt pipeline run --spec builtin:qwen35-4b-int4`. La version 0.38.1 del cargador reconstruye la tabla de embeddings en fragmentos mas pequenos, lo que reduce la asignacion pico de PyTorch un 40,7% en el flujo medido (de 15,37 GiB a 9,11 GiB, y de 16,83 GiB a 9,13 GiB reservados) en una NVIDIA GB10 con memoria compartida.

## Capacidades

- Generacion de texto y respuesta conversacional en ingles, segun la etiqueta `conversational` y la tarea declarada `text-generation`.
- Evaluacion en tareas de conocimiento y razonamiento mediante preguntas de opcion multiple de ARC-Challenge, WinoGrande, HellaSwag y MMLU (solo seleccion de opciones).
- Version de control INT4 y version con correccion destilada incluidas en el mismo descargable, seleccionables mediante el indicador `--before-distillation`.
- Capacidades multilingues: no disponibles; la model card declara unicamente ingles.
- Tool calling y function calling: no disponibles; el autor indica expresamente que los resultados no miden estas capacidades.
- Modo de razonamiento o pensamiento explicito: no disponible; la model card no describe un modo de este tipo.
- Vision: no disponible (los pesos de vision se excluyeron deliberadamente).
- Soporte de agentes y razonamiento multi-paso: no disponible; no hay evaluacion al respecto.

## Casos de uso

- Investigacion sobre cuantizacion de modelos: el checkpoint permite reproducir la comparativa entre profesor BF16, control INT4 y control INT4 con correccion de rango 8, usando `bf16`, `packed` y `distilled` en `report.json`, para validar si merece la pena entrenar correcciones de bajo rango.
- Evaluacion de pipelines de compresion: sirve para probar el pipeline `builtin:qwen35-4b-int4` de TT con `--dry-run` antes de lanzar un trabajo completo de cuantizacion sobre hardware CUDA con capacidad BF16.
- Banco de pruebas de memoria de inferencia: el repositorio incluye `measure.py` y `loader-gb10.csv`, pensados para medir la asignacion y reserva pico de memoria de PyTorch en procesos nuevos por ejecucion; es adecuado para validar cambios en el cargador antes de desplegar.
- Educacion y demostracion tecnica: el repositorio permite ejecutar una consulta sencilla sobre un modelo de 4 bits (por ejemplo, capitales) en un equipo con GPU CUDA, con el comando de inferencia documentado y sin descargar ningun profesor.
- Comparacion de variantes sin reevaluacion propia: los datos publicados de dos muestras disjuntas de 2.000 preguntas con 250 por conjunto permiten contrastar el efecto de la correccion sobre la seleccion de opciones en tareas de sentido comun y conocimiento.
- Reproduccion de experimentos de destilacion: permite repetir el entrenamiento de la correccion con `tt pipeline run --spec builtin:qwen35-4b-int4 --output ./qwen-int4` sobre el profesor fijado y el dataset de harmless Alpaca, y verificar la variabilidad observada entre ejecuciones.
- Integracion como base para pruebas de seguridad ligera: el dataset de entrenamiento de la correccion es de contexto inocuo, pero la model card senala que no se realizo evaluacion de seguridad, por lo que solo resulta util como base experimental, no como filtro de seguridad.

## Benchmarks y rendimiento

Los resultados publicados corresponden a dos muestras disjuntas de 2.000 preguntas de opcion multiple, 250 por conjunto (ARC-Challenge, WinoGrande, HellaSwag y MMLU). La puntuacion restringe la comparacion a la seleccion de opciones.

| Variante | Pesos de texto | Ejecucion original | Repeticion |
|---|---:|---:|---:|
| Profesor BF16 | 8,412 GB | 78,15% | 78,15% |
| Control 4 bits | 2,373 GB | 76,60% | 76,60% |
| 4 bits con correccion de rango 8 | 2,403 GB | 77,00% | 76,55% |

Tradducido a aciertos sobre 2.000 preguntas: el estudiante publicado acerto 1.540, el profesor BF16 1.563 y el control 1.532. La correccion de 30,5 MB arreglo 29 de los errores del control e introdujo 21 nuevos. En la repeticion, con el mismo equipo y las mismas preguntas, se reprodujeron exactamente los pesos de 4 bits pero se aprendio una correccion distinta, que acerto 1.531 de 2.000. El autor concluye que no se encontro una ganancia consistente.

Medicion de memoria del cargador en DGX Spark (NVIDIA GB10, memoria compartida, PyTorch 2.13.0+cu130, Transformers 5.15.0, limite de generacion de 64 tokens, cuatro ejecuciones por version en procesos nuevos):

| Version de TT | Asignacion pico | Reserva pico | Ejecuciones |
|---|---:|---:|---:|
| 0.38.0 | 15,37 GiB | 16,83 GiB | 4 |
| 0.38.1 | 9,11 GiB | 9,13 GiB | 4 |

No se han publicado resultados de tool calling, seguridad, chat abierto, calidad multilingue ni latencia en la informacion disponible.

## Requisitos de hardware

- GPU con soporte de BF16 y CUDA, junto con Git y `uv`, ademas de todo lo necesario para el cargador de TT 0.38.1. La reconstruccion a BF16 exige capacidad de computo en BF16.
- VRAM estimada: no se publica una cifra minima. Los pesos en disco ocupan 2,40 GB y se reconstruyen a BF16 en inferencia; las mediciones en DGX Spark reportan 9,11 GiB de asignacion pico de PyTorch y 9,13 GiB de reserva pico para un prompt corto con limite de 64 tokens generados. El autor advierte de que esos picos incluyen carga y generacion, excluyen asignaciones ajenas a PyTorch y no permiten establecer un tamano minimo de GPU; prompts mas largos consumen mas memoria.
- Entrenamiento: alrededor de 26,3 GB de asignaciones de tensores en CUDA en el trabajo original de Spark, mas memoria de host y sobrecarga del runtime.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es el unico hardware con medicion documentada. No hay resultados publicados en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; no se ha documentado el comportamiento en GTX/RX de consumo.
- Opciones de despliegue: exclusivamente el cargador de TT 0.38.1 (checkout con la etiqueta v0.38.1). Transformers y llama.cpp no pueden cargar el formato empaquetado; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica expresamente que no mide latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-TT-INT4-KD | 4.206 M (texto) + 15,24 M de correccion | No disponible | 77,00% original / 76,55% repeticion (2.000 preguntas, 4 suites) | Apache 2.0 | Hugging Face, requiere TT 0.38.1 |
| Control INT4 (mismo repo) | 4.206 M (texto) | No disponible | 76,60% en ambas ejecuciones | Apache 2.0 | Hugging Face, incluido en la misma descarga |
| Qwen/Qwen3.5-4B en BF16 | No disponible; 8,412 GB de pesos de texto | No disponible | 78,15% | No disponible | Hugging Face, revision fijada 851bf6e8 |

No se dispone de datos comparativos con modelos de otros desarrolladores del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento inconsistente: la ganancia de la correccion varria entre +8 aciertos y -1 aciertos sobre 2.000 preguntas; el propio autor recomienda usar el control sin correccion.
- Formato no estandar: los pesos requieren el cargador de TT; no funcionan con Transformers ni llama.cpp por defecto.
- Evaluacion limitada: los resultados solo miden seleccion de opciones en cuatro suites de opcion multiple y no cubren tool calling, seguridad, chat abierto, calidad multilingue ni latencia.
- Sin evaluacion de seguridad: el dataset de entrenamiento es de contenido inocuo, pero no se realizo ninguna evaluacion especifica de seguridad; las respuestas deben tratarse como no verificadas.
- Sesgos: no disponibles; no hay analisis de sesgos publicado.
- Alucinacion: el autor advierte de que las respuestas generadas no estan verificadas; no hay medidas de mitigacion documentadas.
- Idioma: soporte unicamente en ingles.
- Contexto: no se documenta la longitud de contexto; la medicion de memoria solo cubre prompts cortos y 64 tokens generados, y prompts largos consumen mas memoria.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen/Qwen3.5-4B conviene revisar las condiciones del modelo base.
- Estado experimental: el checkpoint se etiqueta como `experimental` y tiene 47 descargas, lo que sugiere poca validacion por terceros.
- Restriccion practica: para construir una nueva cuantizacion se requiere Node.js 22.19 o superior, `uv` y una GPU CUDA con capacidad BF16; el autor recomienda revisar el `--dry-run` antes de lanzar el trabajo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tunedtensor/Qwen3.5-4B-TT-INT4-KD
- Revision del checkpoint: https://huggingface.co/tunedtensor/Qwen3.5-4B-TT-INT4-KD/tree/f3fd37c1e8353660f4f8e966fcd6d11dc8cf4716
- Repositorio TT (etiqueta v0.38.1): https://github.com/tunedtensor/TT
- Pull request 228 de TT (cargador de memoria): https://github.com/tunedtensor/TT/pull/228
- Ejemplo de especificacion de compresion: https://github.com/tunedtensor/TT/tree/v0.38.1/examples/single-spec/compression
- Resultados de comparacion: https://github.com/tunedtensor/TT/tree/v0.36.0/scripts/spark-kd/results-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/harmless_alpaca
