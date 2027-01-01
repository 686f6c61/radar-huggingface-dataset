# Xylolabs/Qwen3.5-4B-Uncensored-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-4B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX (el framework de inferencia de Apple Silicon) del modelo Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text de aproximadamente 4 mil millones de parametros desarrollado por Alibaba (equipo Qwen). El autor, Xylolabs, ha publicado una variante denominada "Uncensored" y etiquetada como "abliterated", lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo a peticiones sensibles.

El modelo base resuelve tareas de generacion de texto y comprension de imagenes (entrada de imagen y texto, salida textual) con un tamano lo suficientemente pequeno para ejecutarse en equipos Apple Silicon de consumo. La ficha es relevante porque combina tres peculiaridades que conviene evaluar antes de utilizarlo: es una cuantizacion MLX de 4 bits (por tanto, de uso practico en Mac), procede de un modelo multimodal y ha sido modificada para eliminar restricciones de contenido, lo que afecta al cumplimiento de politicas de uso responsable en produccion.

El repositorio ocupa 2.4 GB, tiene acceso restringido (gated, requiere aceptar condiciones en Hugging Face), acumula 555 descargas y no tiene likes en la fecha de consulta. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; arquitectura exacta del modelo base no disponible en la informacion proporcionada |
| Parametros totales | 4B segun el nombre del modelo y el base model (Qwen/Qwen3.5-4B); numero exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`), cuantizado a 4 bits |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un derivado de Qwen/Qwen3.5-4B, un modelo de la familia Qwen3.5 de Alibaba con capacidad de entrada imagen y texto (pipeline `image-text-to-text`), lo que implica un componente de vision (encoder de imagenes) junto con un modelo de lenguaje de tipo transformer de unos 4 mil millones de parametros. La arquitectura interna detallada (tipo de atencion, atencion lineal, decodificacion especulativa, composicion exacta del dataset, numero de tokens de entrenamiento, uso de RLHF/DPO) no se detalla en la informacion proporcionada.

Sobre el proceso de entrenamiento, lo unico acreditado por la informacion disponible es que se trata de un fine-tune del base model Qwen/Qwen3.5-4B (`base_model:finetune:Qwen/Qwen3.5-4B`) con las etiquetas "abliterated" y "uncensored", que indican una intervencion sobre el comportamiento de rechazo del modelo (tipicamente ablacion de componentes direccionales en las capas para reducir la probabilidad de respuestas negativas). No se aportan datos sobre el metodo concreto de ablacion, el conjunto de datos utilizado ni sobre la calibracion posterior a la cuantizacion a 4 bits.

## Capacidades

- Generacion de texto conversacional en ingles, incluyendo conversaciones multi-turno (tag `conversational`).
- Comprension de imagenes combinada con texto (pipeline `image-text-to-text`), heredada del modelo base Qwen3.5-4B.
- Comportamiento "uncensored"/"abliterated": reduce las negativas a peticiones sobre temas sensibles; no implica capacidades adicionales verificadas.
- Ejecucion nativa en Apple Silicon mediante MLX, con pesos cuantizados a 4 bits.
- Razonamiento, generacion de codigo, matematicas, tool calling y function calling: no disponible como datos explicitos en la informacion proporcionada (se asumen heredadas del base model, pero no se confirman).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas (`en`); no se declaran otros.
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes locales en Mac con Apple Silicon: al estar cuantizado a 4 bits en formato MLX, el modelo se puede cargar en memoria unificada de un MacBook o Mac mini para generar texto conversacional sin conexion, con 2.4 GB de pesos en disco.
- Analisis de capturas e imagenes en flujo local: el pipeline image-text-to-text permite describir capturas de pantalla, extraer texto de imagenes o resumir diagramas en aplicaciones de escritorio, evitando enviar datos a la nube.
- Prototipado de prototipos de vision-lenguaje para investigacion: util para validar pipelines VLM en un portatil antes de escalar a modelos mayores o a GPUs dedicadas.
- Generacion creativa sin filtros editoriales: el ajuste abliterated reduce rechazos en tareas de escritura creativa o analisis de contenido sensible, lo que resulta util en investigacion sobre seguridad de modelos.
- Estudio de alineacion y ablacion: investigatoria que quieren comparar el comportamiento del modelo base frente a la version abliterated pueden usar esta cuantizacion para analisis cualitativos rapidos en local.
- Aplicaciones de escritorio con inferencia embebida via MLX: desarrolladores que quieran integrar un VLM pequeno en apps nativas de macOS usando la libreria `mlx` y pesos safetensors ya preparados.
- Evaluacion comparativa de cuantizaciones 4-bit: util como punto de medicion de la degradacion de calidad al cuantizar un VLM de 4B a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada.

No hay datos de MMLU, HumanEval, GSM8K, evaluaciones multimodales (MMMU, DocVQA) ni comparativas con el modelo base sin cuantizar. Tampoco se informa de perplejidad tras la cuantizacion a 4 bits ni de la degradacion medida respecto a FP16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 2.4 GB en pesos cuantizados a 4 bits; en inferencia, sumando cache KV y el encoder de vision, cabe razonablemente en un Mac con 8 GB o 16 GB de memoria unificada. Cifra exacta de pico de memoria no disponible.
- Plataforma recomendada: Apple Silicon (series M1, M2, M3, M4, incluidos Pro/Max/Ultra) por el formato MLX; en GPUs NVIDIA/AMD no se pueden usar estos pesos directamente (harria falta convertir a otro formato o usar otra cuantizacion).
- Cabe en GPU de consumo? En sentido estricto, una GPU dedicada de 8 GB o mas podria alojar los pesos en teoria, pero al ser pesos MLX la ejecucion practica es en Apple Silicon.
- Opciones de despliegue: libreria `mlx` / `mlx-lm` (con soporte multimodal segun la version instalada). No esta publicado en formato GGUF, por lo que Ollama y llama.cpp no lo consumen directamente; vLLM y TGI no soportan MLX como backend de ejecucion (otros deployments basados en PyTorch requeririan otra publicacion del modelo).
- Latencia y throughput: no disponible (no se publican medidas en la informacion proporcionada).
- Almacenamiento en disco: 2.4 GB para los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Uncensored-MLX-4bit | ~4B (4-bit) | no disponible | texto + imagen a texto | Apache 2.0 | Hugging Face, acceso restringido (gated), formato MLX | Variante abliterated del base Qwen3.5-4B |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | texto + imagen a texto | Apache 2.0 | Hugging Face (modelo original) | Referencia oficial, sin cuantizar a MLX y sin ablacionar |
| Otras cuantizaciones del Qwen3.5-4B (GGUF, AWQ, etc.) | ~4B | no disponible | texto + imagen a texto | Apache 2.0 | Segun autor | En la informacion proporcionada no se listan otras variantes concretas; dato no disponible |

No se dispone en la informacion proporcionada de resultados numericos comparativos entre estas variantes.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos del modelo ni del proceso de ablacion; un modelo abliterated pierde parte de sus salvaguardas y puede generar contenido inapropiado de forma involuntaria.
- Alucinacion: los modelos VLM de 4B cuantizados a 4 bits son propensos a inventar contenido al describir imagenes o citar datos; no se ha publicado evaluacion de fiabilidad.
- Idiomas: solo se declara ingles (`en`), por lo que la calidad en castellano u otros idiomas no esta garantizada.
- Licencia: se declara Apache 2.0, pero la intervencion para eliminar el rechazo ("uncensored", "abliterated") traslada al usuario la responsabilidad sobre el uso; conviene revisar las condiciones del modelo base Qwen3.5-4B y las politicas de la plataforma donde se despliegue.
- Acceso restringido: el repositorio es gated, requiere aceptar condiciones en Hugging Face antes de descargar.
- Cuantizacion: la cuantizacion a 4 bits degrada precision y puede empeorar tareas de razonamiento, matematicas o extraccion fina de texto de imagenes; no se ha publicado la magnitud de esa degradacion.
- Plataforma: los pesos son MLX; no son portables directamente a ecosistemas PyTorch, vLLM, llama.cpp u Ollama sin conversion o uso de otra publicacion.
- Contexto: longitud de contexto no disponible; no se debe asumir la del modelo base.
- Uso en produccion: faltan benchmarks publicados, versionado claro del metodo de ablacion y pruebas de cumplimiento; se recomienda validacion propia antes de desplegarlo en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Framework MLX: https://github.com/ml-explore/mlx
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos especificos de esta publicacion.
