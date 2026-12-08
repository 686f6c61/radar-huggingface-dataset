# uzer4509/gemma-4-26B-A4B-it-qat-q4_0-gguf

## Resumen

Gemma 4 26B A4B es un modelo multimodal de Google DeepMind perteneciente a la cuarta generación de la familia Gemma, publicada bajo licencia Apache 2.0. Esta ficha concreta corresponde a la variante cuantizada en GGUF Q4_0 (repo `uzer4509/gemma-4-26B-A4B-it-qat-q4_0-gguf`), derivada del checkpoint QAT sin cuantizar de Google. El modelo procesa texto e imagen como entrada y genera texto, con una ventana de contexto de 256K tokens y soporte de más de 140 idiomas. Su arquitectura es de tipo Mixture-of-Experts (MoE) con 25.233.142.046 parámetros totales y aproximadamente 4B parámetros activos por token, lo que lo sitúa en la franja de "workstation" o GPU de consumo alta.

La relevancia de esta versión radica en el entrenamiento con Quantization-Aware Training (QAT): el modelo se entrena teniendo en cuenta la cuantización posterior, de modo que la versión Q4_0 conserva una calidad próxima a bfloat16 reduciendo drásticamente los requisitos de memoria. Esto permite ejecutar un modelo MoE de 26B en hardware mucho más modesto que su equivalente en precisión completa, manteniendo capacidades de razonamiento, código y agentes.

El checkpoint está pensado para despliegue directo en el ecosistema GGUF (llama.cpp, Ollama y compatibles), y el repo ocupa 15,6 GB. No se han publicado resultados de benchmarks específicos para esta conversión en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local deslizante intercalada con atención global; Mixture-of-Experts (MoE) |
| Parámetros totales | 25.233.142.046 |
| Parámetros activos | ~4B (denominación A4B) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantización | Q4_0 (GGUF); el pipeline QAT de Google incluye además wNa8o8 y w4a16 (compressed-tensors) para otras variantes |
| Idiomas soportados | Más de 140 idiomas (según model card de la familia) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_0) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de atención que intercala capas de atención local con ventana deslizante y capas de atención global, garantizando que la última capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). La variante 26B A4B es de tipo Mixture-of-Experts: activa aproximadamente 4B parámetros por token sobre un total de 25,2B, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño.

El entrenamiento incluye una fase de Quantization-Aware Training que produce checkpoints Q4_0 con calidad próxima a bfloat16. La familia Gemma 4 incorpora además modos de razonamiento configurables (thinking modes), soporte nativo del rol `system` y decodificación especulativa mediante modelos drafter (multi-token prediction). La model card advierte que, al usar decodificación especulativa con un modelo asistente junto a un modelo objetivo QAT, el asistente debe ser también un checkpoint QAT con la misma precisión. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento ni de la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables.
- Comprensión de imagen con soporte de relación de aspecto y resolución variables.
- Capacidades de código y matemáticas mejoradas respecto a generaciones anteriores (según la model card de la familia).
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas y razonamiento multi-paso.
- Multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Decodificación especulativa mediante modelos drafter (multi-token prediction).
- Nota: el audio está soportado nativamente solo en E2B, E4B y 12B; esta variante 26B A4B es texto e imagen.

## Casos de uso

- Asistente de atención al cliente multi-turno: la ventana de 256K tokens permite mantener historiales largos y documentación de producto en contexto sin truncar, con respuestas en más de 140 idiomas.
- Generación de código en producción: el soporte de tool calling y las mejoras en benchmarks de código permiten integrarlo en pipelines de CI/CD para revisión, generación de tests y parcheo automático.
- Agentes autónomos multi-paso: la combinación de function calling nativo y razonamiento configurable lo hace adecuado para orquestar herramientas y APIs en flujos de trabajo.
- Análisis de documentos con imágenes: al aceptar imagen y texto, puede extraer información de capturas, diagramas o formularios junto con el texto que los acompaña.
- Despliegue en estación de trabajo: al ser MoE con ~4B activos y estar en GGUF Q4_0, cabe en GPU de consumo alta y permite inferencia local sin servidores dedicados.
- Investigación y prototipado: el formato GGUF y la licencia Apache 2.0 facilitan experimentación y compilación downstream sin restricciones de uso comercial.
- Procesamiento de contextos largos: tareas de resumen o QA sobre corpus extensos aprovechando los 256K tokens y la atención híbrida optimizada en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF Q4_0 ocupa 15,6 GB, por lo que se necesita al menos ~16 GB de VRAM para cargar los pesos; el espacio adicional para KV cache depende de la longitud de contexto.
- GPU recomendadas: A100, H100 o RTX 4090 para contextos largos y throughput alto; RTX 3090/4080 con 24/16 GB para uso moderado.
- GPU de consumo: sí cabe en GPUs con 16 GB o más (RTX 4080, RTX 4090, RTX 3090); en 16 GB el margen para KV cache es ajustado.
- Opciones de despliegue: llama.cpp, Ollama y runtimes compatibles con GGUF; para las variantes w4a16 de Google se indica vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 26B A4B (esta ficha) | 25,2B totales / ~4B activos | 256K | Texto, imagen | Apache 2.0 | GGUF Q4_0 |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | Varios (QAT) |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Varios (QAT) |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos generativos; requiere validación en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El audio no está soportado en esta variante (solo en E2B, E4B y 12B).
- La cuantización Q4_0 puede introducir degradación de calidad frente a bfloat16, aunque QAT está diseñado para minimizarla.
- La decodificación especulativa exige que el modelo asistente sea también QAT con la misma precisión.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el enlace de licencia de Gemma 4 de Google para condiciones adicionales.
- Repo con 0 descargas y 0 likes en el momento de la consulta: procede de un autor no oficial, por lo que se recomienda verificar la integridad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/uzer4509/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Colección Gemma 4 QAT Q4_0: https://huggingface.co/collections/google/gemma-4-qat-q4-0
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma: https://deepmind.google/models/gemma/
