# thebastowiom/bat01-sft-9b

## Resumen

`thebastowiom/bat01-sft-9b` es un ajuste fino supervisado (SFT) del modelo base `Qwen/Qwen3.5-9B-Base`, publicado por el usuario thebastowiom en Hugging Face. Se distribuye como un modelo multimodal de tipo image-text-to-text dentro de la familia Qwen 3.5, con licencia Apache 2.0 y pesos en formato safetensors compatibles con la librería `transformers`.

El modelo está orientado a conversación y generación de texto, y su pipeline declarado (`image-text-to-text`) indica que conserva la capacidad de procesar imágenes junto con texto heredada del modelo base. El repositorio ocupa 19,4 GB y fue entrenado con las herramientas Unsloth y TRL, lo que sugiere un proceso de ajuste fino eficiente en memoria.

Su relevancia es limitada por ahora: no tiene descargas ni valoraciones, no incluye una model card detallada más allá de los metadatos de entrenamiento, y no se han publicado benchmarks ni detalles del dataset de ajuste. Es, por tanto, un modelo experimental de un autor individual más que un lanzamiento con validación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen 3.5; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre sugiere ~9B, pero el recuento no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B-Base`, un modelo de la familia Qwen 3.5 con capacidad multimodal (entrada de imagen y texto). No se dispone de información sobre el número exacto de capas, dimensiones, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa en el modelo base.

El ajuste se realizó mediante SFT (supervised fine-tuning) usando Unsloth y TRL, según los tags del repositorio. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas posteriores de RLHF o DPO. Tampoco se documenta el proceso de alineación ni el formato conversacional empleado.

## Capacidades

- Generación de texto conversacional (pipeline `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Compatible con `text-generation-inference` y endpoints.
- Capacidad de razonamiento, código y matemáticas: no documentada explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de pensamiento (thinking mode): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno básicos gracias a su formato conversacional, aunque la longitud de contexto no está documentada.
- Experimentación con modelos multimodales de código abierto: al derivar de un base image-text-to-text, permite probar tareas de descripción de imágenes o preguntas visuales en entornos de investigación.
- Evaluación de pipelines de ajuste fino con Unsloth/TRL: sirve como ejemplo reproducible de SFT sobre Qwen 3.5 para quienes quieran replicar el flujo.
- Generación de texto en aplicaciones internas de bajo riesgo: con licencia Apache 2.0, puede integrarse en herramientas internas sin restricciones comerciales estrictas.
- Base para ajustes adicionales: al ser un checkpoint SFT, puede servir de punto de partida para fine-tuning específico de dominio.
- Pruebas de despliegue con TGI: los tags indican compatibilidad con text-generation-inference, útil para validar infraestructura de serving antes de adoptar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parámetros no está verificado y el repo ocupa 19,4 GB en safetensors (probablemente pesos en precisión alta, lo que sugiere un modelo del orden de 9B).
- GPU recomendadas: no disponible; para un modelo de ~9B en fp16 se requerirían aproximadamente 18-20 GB de VRAM, pero es una estimación no confirmada.
- Cabe en GPU de consumo: no confirmado; posible en GPUs de 24 GB solo con cuantización, no documentada.
- Opciones de despliegue: `transformers`, `text-generation-inference` (según tags); no se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thebastowiom/bat01-sft-9b | No verificado (~9B por nombre) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B-Base (modelo base) | ~9B (según nombre) | No disponible | Apache 2.0 | Hugging Face, oficial |
| Otros SFT comunitarios de Qwen 3.5 | Variable | Variable | Variable | Hugging Face |

La comparativa se limita al modelo base del que deriva, ya que no hay datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un SFT comunitario sin model card detallada, no hay evaluación de sesgos.
- Riesgo de alucinación: no evaluado; sin benchmarks ni validación pública.
- Limitaciones de contexto o idioma: solo inglés declarado; longitud de contexto desconocida.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen 3.5.
- Caveats para producción: cero descargas y cero valoraciones; sin dataset de entrenamiento documentado; sin evaluación de seguridad; el recuento de parámetros no está verificado; no se recomienda su uso en producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/thebastowiom/bat01-sft-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Unsloth: https://github.com/unslothai/unsloth
