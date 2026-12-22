# tuhoiisa/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-MLX-4bit es una cuantizacion en 4 bits en formato MLX de un modelo multimodal de 30.000 millones de parametros, derivado de la familia Muse-Glimmer 1.5. Lo publica el usuario tuhoiisa en Hugging Face y el modelo base es la variante BF16 sin censura y con ajuste agresivo de HauhauCS, pensada para conversacion, roleplay y tareas agente.

El modelo resuelve tareas de imagen-texto-a-texto (image-text-to-text) con soporte declarado de vision, video, codigo y uso agente. Al estar cuantizado a 4 bits en MLX, el objetivo es ejecutarlo en hardware Apple Silicon con memoria unificada, reduciendo el tamano del repositorio a 19,5 GB frente al BF16 del modelo base.

Es relevante para desarrolladores que quieran evaluar un modelo multimodal de 30B en Mac sin depender de GPUs NVIDIA, aunque la informacion publicada es escasa: la model card no incluye especificaciones detalladas, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Muse-Glimmer; transformador multimodal segun tags) |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | ingles, multilingue |
| Licencia | apache-2.0-with-hauhaucs-attribution (etiquetada como "other" en metadatos) |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna en la model card. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text de la familia Muse-Glimmer 1.5, con pipeline de vision y video, y que esta cuantizado a 4 bits para la libreria MLX de Apple. El modelo base es la version BF16 sin censura y con ajuste "Aggressive" de HauhauCS.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otros metodos de alineacion. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y multimodal (imagen-texto-a-texto).
- Procesamiento de vision e imagenes, segun los tags del modelo.
- Soporte declarado de video (tag "video").
- Capacidades de codigo (tag "coding").
- Uso agente y flujos multi-paso (tag "agentic").
- Roleplay y conversacion (tags "roleplay", "rp", "conversational").
- Multilingue, con ingles como idioma principal declarado.
- Variante "uncensored": el autor indica que se ha reducido la censura del modelo base.
- No se documenta soporte explicito de tool calling ni de modo de razonamiento con etiquetas think.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con MLX en Apple Silicon aprovechando la cuantizacion 4-bit, lo que permite conversaciones multi-turno sin conexion a la nube.
- Roleplay y generacion creativa: la variante "uncensored" y los tags de roleplay lo orientan a aplicaciones de ficcion interactiva y personajes, donde el ajuste agresivo reduce rechazos.
- Analisis de imagenes en escritorio: al ser image-text-to-text, puede describir imagenes o responder preguntas sobre capturas y fotografias en un flujo local.
- Prototipado de agentes: el tag "agentic" sugiere uso en pipelines de agentes, aunque no se documenta tool calling explicito, por lo que habria que validarlo.
- Generacion asistida de codigo en entornos locales: el tag "coding" indica capacitacion en codigo, util para autocompletado o explicacion de fragmentos en un IDE local.
- Evaluacion de modelos sin censura: investigadores interesados en estudiar el efecto de la cuantizacion 4-bit MLX sobre un modelo de 30B pueden usar esta ficha como punto de partida.
- Procesamiento de video en local: el tag "video" sugiere soporte para tareas sobre clips, aunque no hay documentacion que lo confirme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 19,5 GB en cuantizacion 4-bit MLX, por lo que se necesita al menos esa cantidad de memoria unificada mas margen para el contexto y el runtime.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente; el formato MLX no esta pensado para GPUs NVIDIA.
- GPU consumer: no aplica directamente; en Mac se recomienda al menos 32 GB de memoria unificada para un modelo de 30B en 4 bits con contexto moderado.
- Despliegue: libreria MLX (mlx-lm / mlx-vlm segun el caso); los tags mencionan transformers y vLLM, pero vLLM no soporta MLX de forma nativa, por lo que habria que usar el modelo base BF16 para ese fin.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (MLX 4-bit) | 30B | no disponible | safetensors MLX | apache-2.0-with-hauhaucs-attribution | Cuantizado 4-bit para Apple Silicon |
| Modelo base BF16 (HauhauCS) | 30B | no disponible | safetensors BF16 | apache-2.0-with-hauhaucs-attribution | Version sin cuantizar, apta para vLLM/transformers |
| Alternativas de 30B multimodal | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento del modelo ni de alternativas concretas en la informacion proporcionada, por lo que la comparativa se limita a la relacion con su propio modelo base.

## Limitaciones y advertencias

- La model card no documenta arquitectura, contexto, datos de entrenamiento ni benchmarks; la evaluacion tecnica es limitada.
- El recuento de parametros (30B) procede del nombre del modelo y no esta verificado.
- La variante "uncensored" y el ajuste "Aggressive" pueden producir contenido inapropiado o no alineado con politicas de seguridad; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion no evaluado; no hay datos de fiabilidad.
- Licencia "apache-2.0-with-hauhaucs-attribution": requiere atribucion a HauhauCS; revisar el archivo LICENSE antes de uso comercial.
- El formato MLX limita el despliegue a Apple Silicon; para servidores con GPU hay que usar el modelo base en BF16.
- Soporte multilingue declarado pero no verificado; el ingles es el idioma principal.
- No hay evidencia documentada de tool calling ni de modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-MLX-4bit
- Modelo base: https://huggingface.co/HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
