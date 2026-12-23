# shunju26/quark-Q5_K_M-GGUF

## Resumen
`shunju26/quark-Q5_K_M-GGUF` es una conversión a formato GGUF (cuantización Q5_K_M) del modelo `FirstPrinciplesLabs/quark`, un modelo multimodal de tipo imagen-texto a texto orientado a física, ciencia, razonamiento y matemáticas. El repositorio lo publica el usuario `shunju26` como paso intermedio para su uso con llama.cpp, y no introduce cambios en los pesos más allá de la cuantización.

El modelo original cuenta con aproximadamente 9.197.093.888 parámetros según los metadatos del Hub y se distribuye bajo licencia Apache 2.0, con el inglés como único idioma declarado. La conversión está etiquetada con la familia `qwen3.5`, lo que sugiere una base arquitectónica derivada de la serie Qwen, aunque la model card no detalla la arquitectura, los datos de entrenamiento ni la longitud de contexto efectiva.

Su relevancia es acotada: se trata de un repositorio recién creado (dos días de 2026), sin descargas ni interacciones registradas, útil principalmente para quienes quieran ejecutar el modelo original en entornos locales con llama.cpp sin depender de infraestructura GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como `qwen3.5`; probable derivación de la familia Qwen, sin confirmar) |
| Parámetros totales | 9.197.093.888 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q5_K_M (GGUF) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`quark-q5_k_m.gguf`) |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo original más allá de la etiqueta `qwen3.5` incluida por el autor de la conversión. El repositorio es una conversión de tipo `finetune` sobre `FirstPrinciplesLabs/quark`, generada mediante el espacio `gguf-my-repo` de ggml.ai a partir de llama.cpp.

No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base en la model card del repositorio GGUF.

## Capacidades
- Procesamiento de imagen y texto como entrada (`image-text-to-text`), con generación de texto como salida.
- Razonamiento matemático y científico, según las etiquetas del repositorio (`physics`, `science`, `reasoning`, `math`).
- Ejecución local mediante llama.cpp (CLI y servidor HTTP).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad multilingüe más allá del inglés.

## Casos de uso
- Inferencia local en portátiles o equipos sin GPU dedicada: al estar en GGUF Q5_K_M, el modelo puede ejecutarse con llama.cpp en CPU o GPU de consumo moderado.
- Resolución de problemas de física en entornos educativos: el modelo está etiquetado específicamente para dominios de física y ciencia, por lo que encaja en asistentes de estudio offline.
- Análisis de diagramas o figuras científicas: al soportar entrada imagen-texto, puede describir o interpretar gráficos e ilustraciones técnicas.
- Asistente de razonamiento matemático en pipelines internos: integrable como servidor (`llama-server`) en un flujo más amplio.
- Despliegue en entornos con requisitos de privacidad: el formato GGUF permite ejecución completamente local sin envío de datos a la nube.
- Prototipado de aplicaciones multimodales: puede usarse como alternativa ligera a modelos propietarios para experimentación con entradas imagen-texto.
- Evaluación y benchmarking interno de modelos científicos: útil para comparar el rendimiento de variantes cuantizadas frente a los pesos originales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 6,6 GB en Q5_K_M (tamaño del repositorio), lo que requiere alrededor de 7-8 GB de memoria total si se incluye contexto.
- GPU recomendadas: RTX 3060/4060 Ti/4070 con 8-12 GB de VRAM pueden ejecutarlo; A100, H100 o RTX 4090 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM, y también en CPU con 16 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`), Ollama y LM Studio pueden utilisar archivos GGUF; la compatibilidad con vLLM o TGI no está confirmada para GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| `shunju26/quark-Q5_K_M-GGUF` | ~9.197 M | No disponible | Apache 2.0 | Sí |
| `FirstPrinciplesLabs/quark` (base) | ~9.197 M | No disponible | Apache 2.0 | No indicado |
| Qwen2.5 7B (referencia de familia) | 7.616 M | 32.768 tokens | Apache 2.0 | Sí |

No hay datos de rendimiento comparado en la información disponible, por lo que la comparativa se limita a especificaciones declaradas.

## Limitaciones y advertencias
- Sesgos: no documentados.
- Riesgo de alucinación: inherente a modelos de razonamiento sin verificación; no hay evaluación disponible.
- Idioma: solo inglés declarado; no se garantiza buen rendimiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no provee garantías adicionales sobre el modelo base.
- Contexto: no se ha especificado la ventana; el ejemplo de llama-server usa `-c 2048`, lo que sugiere un contexto efectivo limitado en ese ejemplo.
- Repositorio recién creado y sin validación comunitaria (0 descargas, 0 likes), por lo que la calidad de la conversión Q5_K_M no está verificada.
- Para tareas críticas o multimodales, debe consultarse la model card original de `FirstPrinciplesLabs/quark`, que contiene la documentación completa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/shunju26/quark-Q5_K_M-GGUF
- Modelo base original: https://huggingface.co/FirstPrinciplesLabs/quark
- Espacio GGUF-my-repo (utilizado para la conversión): https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
