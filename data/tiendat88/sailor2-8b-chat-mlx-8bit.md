# Tiendat88/Sailor2-8B-Chat-mlx-8bit

## Resumen

Sailor2-8B-Chat-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo sail/Sailor2-8B-Chat, publicada por el usuario Tiendat88. Está pensada para ejecutar el modelo base en ordenadores Mac con chips de Apple mediante la librería mlx-lm, y ocupa 9,08 GB en el repositorio frente a los 17,09 GB del modelo original.

Se trata de una conversión comunitaria, no afiliada a los autores originales de Sailor2. La model card documenta una evaluación del desplazamiento numérico respecto al original sobre 13.797 tokens de vietnamita del conjunto FLEURS, con una perplejidad de 11,72 frente a 11,71 del original, una divergencia KL de 0,0013 y una coincidencia top-1 del 98,1 %.

El modelo base pertenece a la familia Sailor2, orientada a lenguas del sudeste asiático, y cubre doce idiomas: inglés, chino, indonesio, tailandés, vietnamita, malayo, lao, birmano, javanés, jemer, sondanés y tagalo. La relevancia de esta publicación es práctica: permite desplegar un modelo multilingüe de 8B en hardware Apple sin GPU dedicada, con una pérdida de calidad muy limitada según las métricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2 (según las etiquetas del repositorio) |
| Parametros totales | aproximadamente 8B, según el nombre del modelo base; recuento no verificado |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | 8 bits en formato MLX (existe una versión 4 bits no publicada, según la model card) |
| Idiomas soportados | inglés, chino, indonesio, tailandés, vietnamita, malayo, lao, birmano, javanés, jemer, sondanés, tagalo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura declarada es qwen2, es decir, un transformer de tipo decoder-only. El repositorio no contiene sheets de pesos en formato GGUF ni información sobre el número de capas, cabezas de atención o dimensión del modelo; estos datos tampoco figuran en la información proporcionada a partir del modelo base.

Respecto al entrenamiento, la model card remite al repositorio sail/Sailor2-8B-Chat para los detalles de entrenamiento, composición del dataset y métodos de alineación, pero estos no se han incluido en la información disponible. No se dispone de datos sobre tokens de entrenamiento, uso de RLHF o DPO ni de innovaciones técnicas específicas más allá de la cuantización. La única información técnica adicional es la cuantización a 8 bits en MLX, documentada con métricas de fidelidad frente al original.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational" del repositorio.
- Cobertura multilingüe en doce idiomas del sudeste asiático y anglófono, lo que incluye vietnamita, tailandés, indonesio, malayo, birmano, lao, jemer y javanés.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible; depende de las capacidades del modelo base, no documentadas aquí.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible en la información proporcionada.
- Ejecución en Apple Silicon mediante mlx-lm, con interfaz de chat interactiva y uso programático.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede cargarse con mlx-lm en un equipo Apple y utilizarse para conversaciones multi-turno sin conexión, aprovechando que el formato MLX optimiza el uso de memoria unificada del chip.
- Atención al cliente en lenguas del sudeste asiático: la cobertura de doce idiomas, incluidos los de menor tamaño como lao, birmano o sondanés, lo hace útil para atención multiidioma en mercados regionales, con la cautela de que no se han evaluado lenguas distintas del vietnamita.
- Traducción y revisión de contenido regional: el modelo puede usarse para redactar o traducir contenido entre vietnamita, tailandés, indonesio y malayo, aprovechando la afinidad de la familia Sailor2 con estas lenguas.
- Prototipado de aplicaciones multilingües con privacidad: al ejecutarse en local con MLX, resulta adecuado para entornos donde los datos no pueden salir del dispositivo.
- Investigación sobre cuantización: las métricas de divergencia KL y coincidencia top-1 del 98,1 % lo convierten en un punto de referencia para estudiar el impacto de la cuantización a 8 bits frente a 4 bits.
- Bots internos para empresas en Mac: equipos con flota Apple pueden desplegar este modelo como servicio local para clasificación o generación de texto en varios idiomas con una única carga de memoria de algo más de 9 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evaluación disponible es la fidelidad de la cuantización frente al original, medida sobre 13.797 tokens de vietnamita (FLEURS):

| Versión | Tamaño | Perplejidad (menor mejor) | KL (menor mejor) | Coincidencia top-1 (mayor mejor) |
|---|---|---|---|---|
| Original | 17,09 GB | 11,71 | — | — |
| 8 bits (esta) | 9,08 GB | 11,72 | 0,0013 | 98,1 % |
| 4 bits (no publicada) | 4,81 GB | 11,98 | 0,0327 | 88,9 % |

Estos valores indican el grado de desviación respecto al original, no la calidad de las respuestas. No se han medido otros idiomas distintos del vietnamita.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 9,1 GB, por lo que se recomienda disponer de al menos 10-12 GB libres de memoria para la instalación y ejecución con apertura de contexto; no se ha publicado una cifra oficial de uso de memoria en inferencia.
- Hardware recomendado: ordenadores Mac con chip Apple Silicon (series M), ya que mlx-lm está optimizado para memoria unificada; la información no especifica qué generaciones de chip se han probado.
- Compatibilidad con GPU NVIDIA/AMD: no disponible; el formato MLX no funciona en estas plataformas, sería necesario emplear la versión original en otro formato.
- Opciones de despliegue: mlx-lm (única documentada), con comandos mlx_lm.chat y la API de Python load/generate.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Licencia | Ejecución en Mac | Idiomas | Notas |
|---|---|---|---|---|---|---|
| Sailor2-8B-Chat-mlx-8bit (esta) | ~8B | 9,08 GB | Apache 2.0 | Sí (MLX) | 12 (SEA + inglés) | Cuantización comunitaria |
| sail/Sailor2-8B-Chat (original) | ~8B | 17,09 GB | Apache 2.0 | No (formato transformers) | 12 (SEA + inglés) | Modelo de referencia |
| Versión 4 bits (no publicada) | ~8B | 4,81 GB | Apache 2.0 | Sí (MLX) | 12 (SEA + inglés) | No disponible en HF |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada. La comparativa más relevante es frente al modelo original, cuyas métricas ya se recogen en la tabla de fidelidad.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: no está respaldada por los autores de Sailor2, por lo que no hay garantía de soporte ni de reproducibilidad del proceso de cuantización.
- Evaluación limitada a un idioma: las métricas de fidelidad solo se han medido en vietnamita; el comportamiento en los otros once idiomas es desconocido.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad para esta versión.
- Sesgos: no disponibles; dependen del dataset de entrenamiento del modelo base, no documentado en la información proporcionada.
- Longitud de contexto: no disponible; condiciona el uso en tareas con contexto largo.
- Restricciones de uso comercial: la licencia Apache 2.0 del modelo base permite el uso comercial, pero al ser una conversión comunitaria conviene verificar el cumplimiento de la licencia y de los términos del modelo original antes de desplegarlo en producción.
- Compatibilidad de hardware: al usar formato MLX, solo es ejecutable en Apple Silicon; no sirve para servidores Linux con GPU NVIDIA o AMD.
- Estado del repositorio: sin descargas ni likes registrados, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Tiendat88/Sailor2-8B-Chat-mlx-8bit
- Modelo base: https://huggingface.co/sail/Sailor2-8B-Chat
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
