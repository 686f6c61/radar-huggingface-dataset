# Scalattice/Qwen_Qwen3-8B-GGUF

## Resumen

Qwen3-8B es un modelo de lenguaje de gran escala desarrollado por el equipo Qwen de Alibaba, publicado originalmente bajo licencia Apache 2.0. Esta ficha describe la versión cuantizada en formato GGUF creada por Scalattice (a partir del trabajo de cuantización de bartowski), que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base cuenta con 8.190.735.360 parámetros y está orientado a generación de texto, razonamiento y conversación.

La relevancia de esta variante GGUF radica en que reduce drásticamente los requisitos de memoria: desde los 16,39 GB del peso completo en BF16 hasta los 3,05 GB de la cuantización IQ2_M, lo que hace viable su despliegue en GPUs de consumo, portátiles y sistemas con CPU. El repositorio ofrece más de veinte niveles de cuantización, lo que permite ajustar el equilibrio entre calidad y consumo de recursos según el caso de uso.

Al tratarse de una cuantización del modelo base Qwen3-8B, las capacidades, arquitectura y datos de entrenamiento corresponden al modelo original de Qwen, mientras que esta ficha se centra en las características del empaquetado GGUF y sus implicaciones prácticas para el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-8B; detalles arquitectónicos del base no disponibles en la información proporcionada) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, Q3_K_XL, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, Q2_K_L, Q3_K_S, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones para llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de aproximadamente 8,19 mil millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden a la model card original de Qwen y no están incluidos en esta ficha.

La contribución específica de este repositorio es la cuantización en formato GGUF realizada con llama.cpp (release b5200) utilizando el método imatrix, que emplea un dataset de calibración para minimizar la pérdida de calidad en cada nivel de compresión. Algunas cuantizaciones (Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_XL, Q2_K_L) usan Q8_0 para los pesos de embedding y salida, lo que preserva mejor la calidad en esas capas críticas. El formato de prompt empleado es el estilo ChatML con etiquetas `im_start` e `im_end`.

## Capacidades

- Generación de texto y conversación multi-turno en formato ChatML.
- Razonamiento y resolución de problemas (heredado del modelo base Qwen3-8B).
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en esta ficha).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el repositorio).
- Ejecución en LM Studio, llama.cpp y cualquier proyecto basado en llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada para esta variante.

## Casos de uso

- Despliegue en portátiles y equipos de sobremesa: con la cuantización Q4_K_M (5,03 GB) el modelo cabe en GPUs de consumo con 8 GB de VRAM, permitiendo asistentes locales sin conexión a la nube.
- Prototipado rápido en LM Studio: la disponibilidad de más de veinte cuantizaciones permite probar distintos equilibrios calidad/velocidad sin reentrenar ni reconvertir pesos.
- Inferencia en CPU: las cuantizaciones Q4_0 e IQ4_NL ofrecen repacking online para ARM y AVX, lo que facilita su uso en servidores sin GPU o en Apple Silicon.
- Integración en pipelines de llama.cpp: el formato GGUF es el estándar de facto para herramientas de inferencia local, lo que simplifica la incorporación a aplicaciones existentes.
- Entornos con restricciones de memoria: la cuantización IQ2_M (3,05 GB) permite ejecutar el modelo en sistemas con 4-6 GB de RAM, útil para dispositivos embebidos o contenedores limitados.
- Evaluación comparativa de cuantizaciones: investigadores pueden medir la degradación de calidad entre niveles (bf16 frente a Q4_K_M o IQ2_M) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad entre cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de archivo GGUF):
  - bf16: 16,39 GB.
  - Q8_0: 8,71 GB.
  - Q6_K: 6,73 GB.
  - Q5_K_M: 5,85 GB.
  - Q4_K_M: 5,03 GB (recomendada por el autor para la mayoría de casos).
  - Q3_K_M: 4,12 GB.
  - IQ2_M: 3,05 GB.
- GPU recomendadas: no especificadas en la información proporcionada. Por tamaño, una RTX 4090 (24 GB) permite bf16; una RTX 4060 Ti (16 GB) permite Q8_0; GPUs de 8 GB admiten Q4_K_M.
- Cabe en GPU de consumo: sí, desde cuantizaciones Q4 en adelante en GPUs de 8 GB; las cuantizaciones IQ2/IQ3 en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (release b5200 o superior), LM Studio, y cualquier proyecto basado en llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B (GGUF, esta ficha) | 8,19 B | No disponible | Apache 2.0 | GGUF | Cuantizaciones imatrix de bartowski/Scalattice |
| Qwen3-8B (original) | 8,19 B | No disponible | Apache 2.0 | safetensors | Pesos completos en BF16 |
| Alternativas de 7-8 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar con modelos alternativos de la misma categoría en términos de rendimiento o benchmarks.

## Limitaciones y advertencias

- Las cuantizaciones de baja precisión (Q2_K, IQ2_M, Q3_K_S) degradan la calidad de forma notable; el autor las describe como "muy baja calidad" o "no recomendadas".
- El modelo base Qwen3-8B puede presentar sesgos y alucinaciones inherentes a los modelos de lenguaje; esta variante no corrige esos comportamientos.
- La longitud de contexto real no está documentada en esta ficha; conviene verificar la model card original de Qwen3-8B antes de usarla en producción.
- Los idiomas soportados no están especificados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base original.
- El repositorio tiene 129,8 GB de tamaño total por acumulación de cuantizaciones; descargar solo el archivo necesario, no la rama completa.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detalla en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Scalattice/Qwen_Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de cuantización original de bartowski: https://huggingface.co/bartowski/Qwen_Qwen3-8B-GGUF
- llama.cpp: https://github.com/ggerganov/llama.cpp/
- Release de llama.cpp b5200: https://github.com/ggerganov/llama.cpp/releases/tag/b5200
- LM Studio: https://lmstudio.ai/
- Dataset de calibración imatrix: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
