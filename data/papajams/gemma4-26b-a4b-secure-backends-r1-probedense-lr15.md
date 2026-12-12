# Papajams/gemma4-26b-a4b-secure-backends-r1-probedense-lr15

## Resumen

Gemma 4 26B A4B es un modelo multimodal de Google DeepMind publicado bajo licencia Apache 2.0, diseñado para entrada de texto e imagen y salida de texto. Emplea una arquitectura Mixture-of-Experts (MoE) con 25,2 mil millones de parámetros totales y 3,8 mil millones de parámetros activos por token, lo que permite un despliegue relativamente económico para su tamaño efectivo. Soporta una ventana de contexto de hasta 256K tokens y mantiene soporte multilingüe en más de 140 idiomas.

El checkpoint aquí descrito (`Papajams/gemma4-26b-a4b-secure-backends-r1-probedense-lr15`) es un ajuste fino derivado de `google/gemma-4-26B-A4B`, con 25.805.936.206 parámetros reales según los pesos en safetensors y un repositorio de 51,6 GB. La model card del autor reproduce la documentación oficial de la familia Gemma 4 y añade la etiqueta `halo`, sin detallar la composición del dataset de ajuste ni la metodología de entrenamiento específica de esta variante.

La relevancia de esta ficha radica en que combina las capacidades de razonamiento configurable, tool calling nativo y comprensión de imágenes de la familia Gemma 4 con un ajuste fino de terceros. No obstante, la información publicada sobre el proceso de fine-tuning es muy limitada, por lo que conviene tratar los resultados de esta variante con cautela hasta disponer de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (MoE) y atención híbrida (sliding window local + global) |
| Parametros totales | 25.805.936.206 (25,2B según model card del modelo base) |
| Parametros activos | 3,8B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precisión original) |
| Idiomas soportados | más de 140 idiomas (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 30 capas, 8 expertos activos de un total de 128 más un experto compartido, y una ventana de atención deslizante de 1024 tokens combinada con capas de atención global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El vocabulario es de 262K tokens e incluye un codificador de visión de aproximadamente 550M de parámetros para el procesamiento de imágenes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Respecto a este checkpoint concreto (`...secure-backends-r1-probedense-lr15`), la model card no documenta el dataset de ajuste, la tasa de aprendizaje efectiva ni el procedimiento de entrenamiento; el sufijo del nombre sugiere un ajuste con learning rate 1.5e-5 y alguna variante de "probe dense", pero no hay confirmación oficial en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Codificación y tareas de programación con mejoras notables en benchmarks de código según la model card.
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas para flujos autónomos y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Procesamiento de vídeo como modalidad de entrada en la familia Gemma 4 (la model card lo menciona a nivel de familia; no se confirma de forma explícita para la variante 26B A4B).
- Audio no soportado en esta variante (solo E2B, E4B y 12B lo incluyen de forma nativa).

## Casos de uso

- Atención al cliente automatizada: la ventana de 256K tokens permite gestionar conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar contexto.
- Generación de código en producción: el soporte nativo de tool calling facilita su integración en pipelines de CI/CD para revisión automática, generación de tests y corrección de errores.
- Agentes autónomos multi-paso: la combinación de razonamiento configurable y function calling permite construir agentes que planifican, invocan herramientas y verifican resultados.
- Análisis de documentos con imágenes: al aceptar entrada image-text-to-text, puede procesar facturas, capturas de pantalla o diagramas junto con texto explicativo.
- Asistencia en investigación: con 140 idiomas y contexto largo, resulta útil para resumir y comparar literatura científica multilingüe.
- Despliegue en estaciones de trabajo: al activar solo 3,8B parámetros por token, el coste de inferencia es menor que el de un modelo denso de 26B, lo que lo hace viable en GPUs de gama alta para consumo.
- Extracción estructurada de información: el soporte del rol `system` y de tool calling permite definir esquemas de salida y validar respuestas en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (bf16/fp16): en torno a 52 GB solo para pesos, más overhead de KV cache y activaciones; se recomienda al menos 80 GB para contextos largos.
- En cuantización de 8 bits: aproximadamente 26-28 GB de VRAM, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o con offloading parcial.
- En cuantización de 4 bits: en torno a 14-16 GB, lo que permite ejecución en GPUs consumer como RTX 4090, RTX 3090 o RTX 4080.
- GPU recomendadas para producción: A100 80GB, H100 80GB o H200 para precisión completa y contextos de 256K.
- Opciones de despliegue: transformers (formato del repo), vLLM y TGI para serving de alto rendimiento; llama.cpp y Ollama para cuantizaciones GGUF (no incluidas en el repo, requerirían conversión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Modalidades |
|---|---|---|---|---|---|
| Gemma 4 26B A4B (este checkpoint) | 25,2B | 3,8B | 256K | Apache 2.0 | Texto, imagen |
| Gemma 4 31B Dense | 30,7B | 30,7B (denso) | 256K | Apache 2.0 | Texto, imagen |
| Gemma 4 12B Unified | 11,95B | 11,95B (denso) | 256K | Apache 2.0 | Texto, imagen, audio |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | no aplica (denso) | 128K | Apache 2.0 | Texto, imagen, audio |

La principal ventaja del 26B A4B frente al 31B Dense es el menor coste de inferencia por token (3,8B activos frente a 30,7B), a costa de una arquitectura más compleja. Frente al 12B Unified, ofrece mayor capacidad total pero pierde el soporte nativo de audio y la arquitectura sin codificadores. No se dispone de datos de rendimiento comparativo en benchmarks para esta variante ajustada.

## Limitaciones y advertencias

- La model card de este checkpoint no documenta el dataset de ajuste ni el procedimiento de entrenamiento, lo que impide evaluar posibles sesgos introducidos por el fine-tuning.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad para esta variante.
- El sufijo del nombre (`secure-backends`, `probedense`) sugiere un ajuste orientado a un dominio concreto, pero no hay información pública que lo confirme; el comportamiento fuera de ese dominio es incierto.
- El modelo no soporta audio, a diferencia de las variantes E2B, E4B y 12B de la familia.
- Aunque la licencia declarada es Apache 2.0, la model card enlaza a la licencia específica de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar los términos de uso comercial antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria de su calidad.
- El tamaño del repo (51,6 GB) y la ausencia de cuantizaciones publicadas dificultan el despliegue en hardware consumer sin conversión previa.

## Enlaces

- [Hugging Face: Papajams/gemma4-26b-a4b-secure-backends-r1-probedense-lr15](https://huggingface.co/Papajams/gemma4-26b-a4b-secure-backends-r1-probedense-lr15)
- [Modelo base: google/gemma-4-26B-A4B](https://huggingface.co/google/gemma-4-26B-A4B)
- [Colección Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [GitHub de Google Gemma](https://github.com/google-gemma)
- [Blog de lanzamiento de Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)
- [Documentación de Gemma](https://ai.google.dev/gemma/docs/core)
- [Informe técnico (arXiv:2607.02770)](https://arxiv.org/abs/2607.02770)
- [Licencia de Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Página de modelos Gemma de Google DeepMind](https://deepmind.google/models/gemma/)
