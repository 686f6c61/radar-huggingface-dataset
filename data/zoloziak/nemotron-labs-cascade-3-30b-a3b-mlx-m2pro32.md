# zoloziak/Nemotron-Labs-Cascade-3-30B-A3B-mlx-m2pro32

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-mlx-m2pro32 es una cuantización en formato MLX del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario zoloziak el 26 de diciembre de 2026. Se trata de una conversión específica para memoria unificada de Apple, calibrada para ejecutarse en un Apple M2 Pro con 32 GB de memoria unificada, lo que la convierte en una alternativa orientada al ecosistema `mlx-lm` / `mlx-vlm` frente a las distribuciones habituales en GGUF o safetensors pensadas para GPU dedicadas.

El modelo base es un transformer de arquitectura híbrida MoE (etiquetada como `nemotron_h` en los tags), con 30B parámetros totales y 3B activos por token, según la denominación 30B-A3B del identificador. No obstante, el recuento de parámetros exacto y la longitud de contexto no figuran en la información disponible.

Su relevancia radica en que permite ejecutar un MoE de 30B en un portátil Apple Silicon de gama pro sin salir del ecosistema MLX, mediante cuantización mixta por tensor. La evaluación de rendimiento está pendiente según la model card y no hay métricas publicadas, por lo que debe considerarse una publicación experimental con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE, tipo `nemotron_h` (etiqueta de los tags); detalles exactos no disponibles |
| Parámetros totales | 30B según denominación del modelo base; recuento exacto no disponible |
| Parámetros activos | 3B según denominación A3B del modelo base; no verificado en la información |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Mixta affine por tensor (6-bit en el identificador y tag `6-bit`): tensores sensibles (atención, embeddings, `lm_head`, experto compartido, MTP donde aplique) en 8-bit; MLP y expertos en 4–6 bits con tamaños de grupo por tensor |
| Idiomas soportados | No disponibles |
| Licencia | `other` (heredada del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B) |
| Formato de pesos | MLX safetensors con `custom_code`; tamaño del repositorio 26,2 GB |

Otros metadatos: identificador primario de la librería `mlx`; etiquetas `safetensors`, `quantized`, `m2pro32` y `region:us`; receta de cuantización adjunta en `recipe-m2pro32.json`.

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nemotron-Labs Cascade de NVIDIA y utiliza una arquitectura tipo `nemotron_h` con diseño Mixture-of-Experts, como indica la nomenclatura 30B-A3B (30B totales con 3B activos). La model card menciona la presencia de "MTP" (multi-token prediction) como uno de los componentes tratados con mayor precisión durante la cuantización, junto con atención, embeddings, `lm_head` y el experto compartido. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon fases de RLHF, DPO u otras técnicas de alineamiento.

La contribución técnica específica de esta publicación reside en la receta de cuantización mixta: en lugar de aplicar un único número de bits al conjunto de los pesos, los tensores sensibles al error numérico se mantienen en 8-bit y los bloques de MLP y expertos se comprimen a 4–6 bits con tamaños de grupo ajustados por tensor. El objetivo declarado es que un modelo de 30B quepa y se ejecute de forma razonable en 32 GB de memoria unificada de un M2 Pro. La receta completa se publica en `recipe-m2pro32.json`, lo que permite reproducir o adaptar la cuantización a otras configuraciones de memoria. No hay detalles sobre métodos de decodificación especulativa ni sobre atención lineal en la información disponible.

## Capacidades

- Generación de texto y razonamiento general a partir del modelo base MoE; la model card no detalla capacidades concretas más allá de la categoría del modelo.
- Soporte de procesamiento de imágenes/datos visuales inferido indirectamente porque la model card indica que se ejecuta con `mlx-vlm`; no se confirma el modo multimodal del modelo base en la información disponible.
- Pensamiento multi-paso y uso como modelo de razonamiento: no disponible de forma explícita en la model card. Se menciona MTP (multi-token prediction) entre los componentes del modelo, lo que sugiere decodificación con predicción de tokens adicionales, sin que se detalle su uso en inferencia.
- Soporte de `tool calling` / `function calling`: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo `thinking` con etiquetas think: no disponible en la información proporcionada.
- Compatibilidad de ejecución con `mlx-lm` y `mlx-vlm` en Apple Silicon.

## Casos de uso

- Inferencia local en portátiles Apple Silicon: ejecutar un MoE de 30B (3B activos) en un M2 Pro de 32 GB mediante `mlx-lm`, aprovechando que la cuantización mixta reduce el peso del repositorio a 26,2 GB y deja margen para el contexto y el KV cache en memoria unificada.
- Desarrollo y prototipado sin GPU dedicada: ingenieros que trabajen en macOS pueden validar prompts, cadenas de razonamiento y pipelines de generación de texto antes de desplegar la versión completa del modelo en un servidor con GPU.
- Evaluación comparativa de cuantizaciones: al publicarse junto a `recipe-m2pro32.json`, sirve como punto de partida para estudiar el impacto de los bits por tensor (8-bit en atención y expertos compartidos, 4–6 bits en MLP y expertos) en perplejidad y calidad de generación frente al modelo base sin cuantizar.
- Aplicaciones de asistencia y generación de texto en un entorno privado: al ejecutarse localmente, permite procesar documentos o conversaciones sin enviar datos a servicios en la nube, siempre que el licenciamiento del modelo base lo permita.
- Experimentación con arquitecturas MoE en investigación: útil para probar técnicas de enrutamiento de expertos, comparar latencias con modelos densos de tamaño equivalente o estudiar la degradación introducida por cuantizaciones agresivas en las capas de expertos.
- Integración en aplicaciones macOS con `mlx-vlm`: la model card indica compatibilidad con `mlx-vlm`, lo que abre la puerta a uso en pipelines visuales si el modelo base expone esa modalidad, algo no confirmado en la información disponible.
- Base para cuantizaciones específicas de otros chips Apple (M1 Max 64 GB, M3 Max, M4 Pro): la receta por tensor puede adaptarse y publicarse como variantes separadas con identificadores análogos al `m2pro32` actual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Evaluation pending - no benchmark claims yet", por lo que no existen datos de MMLU, HumanEval, GSM8K u otras métricas para esta cuantización ni para el modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM / memoria unificada estimada: el repositorio pesa 26,2 GB; con pesos cargados en memoria unificada se requiere al menos ese espacio más el margen para el KV cache y activaciones, lo que encaja en los 32 GB de un M2 Pro, configuración objetivo declarada.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada para la configuración objetivo (M2 Pro 32 GB). En GPU dedicadas, esta cuantización MLX no es la opción nativa; sería preferible ejecutar el modelo base o sus versiones GGUF en GPU con VRAM suficiente para 30B en 4–8 bits, aunque no se proporcionan requisitos oficiales del base.
- ¿Cabe en GPU de consumo? En Apple Silicon, sí al menos en M2 Pro 32 GB. En GPU dedicadas (RTX 4090 24 GB, por ejemplo), 26,2 GB de pesos no caben sin cuantización adicional, y esa cuantización no es compatible con MLX fuera de Apple Silicon.
- Opciones de despliegue: `mlx-lm` y `mlx-vlm` (herramientas indicadas en la model card); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no cargan pesos MLX.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B activos, es de esperar una velocidad mayor que un modelo denso de 30B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Destino principal |
|---|---|---|---|---|---|
| zoloziak/Nemotron-Labs-Cascade-3-30B-A3B-mlx-m2pro32 | 30B totales, 3B activos (según denominación) | No disponible | MLX safetensors, cuantización mixta 4–8 bits | `other` (heredada del base) | Apple M2 Pro 32 GB (`mlx-lm` / `mlx-vlm`) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B (3B activos según denominación) | No disponible | Safetensors sin cuantizar | No disponible en esta información | Servidores con GPU; base de cuantizaciones |
| Versiones GGUF de modelos MoE de 30B (p. ej. familia Qwen3-30B-A3B) | ~30B totales, ~3B activos | No disponible en esta información | GGUF | Varía según el modelo | GPU dedicada y Apple Silicon vía llama.cpp/Ollama |

La comparación con otras cuantizaciones MLX del mismo modelo base o con alternativas GGUF equivalentes no dispone de datos de rendimiento que permitan una comparación cuantitativa: la model card no incluye benchmarks y el repositorio no cuenta todavía con descargas ni likes, por lo que no hay señales de uso que indiquen madurez.

## Limitaciones y advertencias

- Evaluación pendiente: la model card declara explícitamente que no hay resultados de benchmarks, por lo que la pérdida de calidad frente al modelo base es desconocida.
- Cuantización agresiva en expertos: los bloques de MLP y expertos se cuantizan a 4–6 bits con grupos por tensor; en modelos MoE esto puede degradar el enrutamiento o la coherencia de respuestas, aunque es precisamente lo que debe medirse en una evaluación posterior.
- Licencia `other`: las condiciones de uso heredan del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B y no se detallan en esta ficha; debe revisarse el archivo de licencia del modelo base antes de cualquier uso comercial.
- Restricción de plataforma: los pesos en MLX solo se ejecutan en Apple Silicon con `mlx`/`mlx-lm`/`mlx-vlm`. No son cargables por vLLM, TGI, llama.cpp u Ollama, lo que limita su uso en producción con GPU NVIDIA.
- `custom_code`: el modelo requiere ejecutar código personalizado al cargarse, lo que implica revisar los archivos de la librería `mlx` y el código asociado antes de confiar en la ejecución.
- Idiomas no especificados: no hay información sobre cobertura multilingüe, por lo que no debe asumirse buen rendimiento en español u otros idiomas sin pruebas.
- Ventana de contexto no disponible: no puede planificarse el tamaño máximo de prompt ni de salida sin consultar la configuración de `config.json` del repositorio.
- Sin historial de uso: 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicación reciente o de uso puramente personal.
- Recuento de parámetros sin verificar: el tamaño 30B-A3B proviene de la denominación del modelo y no ha sido confirmado en la información de la Hugging Face page.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zoloziak/Nemotron-Labs-Cascade-3-30B-A3B-mlx-m2pro32
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Receta de cuantización: `recipe-m2pro32.json` (dentro del repositorio anterior)
- Librería de ejecución mencionada: `mlx-lm` y `mlx-vlm` (no se han proporcionado URLs directas en la información disponible)
