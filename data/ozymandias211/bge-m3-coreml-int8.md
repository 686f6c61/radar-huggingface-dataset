# ozymandias211/bge-m3-coreml-int8

## Resumen

bge-m3-coreml-int8 es una conversión a Core ML del cabezal de embeddings densos del modelo BAAI/bge-m3, publicada por el usuario ozymandias211. El objetivo es ejecutar inferencia de embeddings de texto directamente en dispositivos Apple (macOS e iOS) sin depender de PyTorch ni de un servidor, aprovechando la aceleración nativa de Core ML. El modelo original BAAI/bge-m3 es un encoder multilingüe de XLM-RoBERTa entrenado para recuperación de información y generación de embeddings de frase.

La conversión preserva únicamente la rama densa del modelo base, con pooling sobre el token CLS del último estado oculto y normalización L2 integrada en el grafo. Los pesos se cuantizan a int8 de forma simétrica por canal, lo que reduce el tamaño del artefacto a unos 0,6 GB. La ventana de entrada está fijada en 512 tokens y la salida es un vector de 1024 dimensiones de norma unitaria.

Es relevante para desarrolladores que necesiten búsqueda semántica, deduplicación o clasificación por similitud en aplicaciones nativas de Apple, donde el despliegue de modelos de embeddings suele ser complicado. No es un modelo generativo: es un encoder de embeddings.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) convertido a Core ML ML Program |
| Parámetros totales | no disponible (el artefacto pesa 568.806.784 bytes en pesos int8) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (fijada en la interfaz de entrada) |
| Tipos de cuantización | int8 simétrica por canal (`linear_quantize_weights`); cómputo FLOAT16 |
| Idiomas soportados | multilingüe (heredado de BAAI/bge-m3; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | Core ML `.mlpackage` (ML Program, `weight.bin` + `model.mlmodel`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de BAAI/bge-m3, un encoder XLM-RoBERTa de tipo transformer con atención multi-cabeza estándar. Esta conversión concreta se generó con PyTorch 2.7.0 y transformers 4.46.3 usando `attn_implementation="eager"`, trazado con `torch.jit.trace` y convertido con coremltools a un ML Program con precisión de cómputo FLOAT16 y objetivo mínimo macOS 14. Los pesos lineales se cuantizaron a int8 con esquema simétrico por canal. El pooling es el token CLS del último estado oculto, con normalización L2 aplicada dentro del modelo.

No se aporta información sobre el entrenamiento del modelo base en esta conversión: no hay datos sobre número de tokens, composición del dataset ni si hubo RLHF/DPO. El modelo original BAAI/bge-m3 se entrenó para tareas de recuperación multilingüe, pero los detalles no están disponibles en la información proporcionada. La innovación técnica de esta publicación es la propia conversión: trazado eager, cuantización int8 por canal y pooling embebido, con fidelidad medida frente a PyTorch fp32 mediante similitud coseno (0,99932 en sonda de conversión, 0,99958 en inglés, 0,99942 en alemán, 0,99950 en hindi).

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones con norma unitaria, aptos para similitud coseno y producto escalar.
- Búsqueda semántica y recuperación densa multilingüe (heredada de BAAI/bge-m3).
- Deduplicación y agrupamiento de documentos por similitud vectorial.
- Clasificación zero-shot mediante comparación de embeddings con prototipos textuales.
- Soporte multilingüe por herencia del modelo base (lista exacta de idiomas no disponible).
- Inferencia on-device en Apple Silicon mediante Core ML, sin dependencia de PyTorch en tiempo de ejecución.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No soporta visión, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica local en aplicaciones macOS/iOS: indexar documentos y consultar por similitud coseno usando el vector de 1024 dimensiones, sin enviar datos a un servidor, gracias a la ejecución nativa en Core ML.
- Deduplicación de contenidos en pipelines editoriales: calcular embeddings de artículos y agrupar por umbral de similitud para detectar duplicados o near-duplicates.
- Clasificación de tickets de soporte: comparar el embedding de cada ticket con prototipos de categorías y asignar la más cercana, con latencia baja al ejecutarse en el dispositivo.
- Filtrado de spam o contenido tóxico: usar similitud con ejemplos etiquetados como referencia para puntuar mensajes entrantes en una app de mensajería nativa.
- Recomendación de contenido: construir un índice vectorial de artículos o productos y recuperar los más similares al perfil del usuario, todo on-device para preservar privacidad.
- Análisis de sentimiento o temas en lotes de reseñas: agrupar reseñas por embedding y etiquetar clústeres, aprovechando el soporte multilingüe para corpus en varios idiomas.
- Preprocesado para RAG en apps de Apple: generar embeddings de fragmentos de documentos locales para alimentar un sistema de recuperación aumentada sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad de la conversión (similitud coseno frente a PyTorch fp32):

| Entrada | Coseno vs PyTorch fp32 |
|---|---|
| Sonda de conversión | 0,99932 |
| Frase en inglés | 0,99958 |
| Frase en alemán | 0,99942 |
| Frase en hindi | 0,99950 |

Medido en Mac14,2 (Apple M2) con macOS 27.3.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto pesa unos 0,6 GB; la inferencia en Core ML requiere memoria unificada del dispositivo, no VRAM dedicada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con macOS 14 o superior; también ejecutable en CPU Apple y en iOS compatible con Core ML.
- Cabe en cualquier Mac con Apple Silicon y en iPhone/iPad recientes; no está pensado para GPU NVIDIA.
- Opciones de despliegue: Core ML (framework nativo), integrable desde Swift, Objective-C o Python vía coremltools; no aplica vLLM, llama.cpp, Ollama ni TGI, que no ejecutan `.mlpackage`.
- Latencia y throughput: no disponibles; la model card no reporta tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ozymandias211/bge-m3-coreml-int8 | no disponible (0,6 GB int8) | 512 | Core ML | MIT | Hugging Face |
| BAAI/bge-m3 | no disponible en la información | no disponible | safetensors (PyTorch) | MIT | Hugging Face |
| Otros embeddings multilingües (p. ej. paraphrase-multilingual) | no disponible | no disponible | safetensors | no disponible | Hugging Face |

La comparación con alternativas concretas no está disponible en la información proporcionada. La diferencia principal frente a BAAI/bge-m3 es el formato: esta versión es int8 y Core ML, orientada a Apple, mientras que el original es PyTorch y requiere GPU o CPU convencional.

## Limitaciones y advertencias

- Solo expone la rama densa del modelo base; no incluye las cabezas sparse ni multi-vector de bge-m3, por lo que no sirve para recuperación híbrida tal cual.
- Ventana fija de 512 tokens: textos más largos deben truncarse o dividirse, con pérdida de contexto.
- Es un encoder de embeddings, no un modelo generativo: no produce texto, no razona y no soporta tool calling.
- Riesgo de sesgos heredados del modelo base BAAI/bge-m3; no se documentan sesgos específicos en esta conversión.
- Riesgo de alucinación no aplica en sentido generativo, pero la similitud semántica puede producir falsos positivos en clasificación y búsqueda.
- La cuantización int8 introduce una degradación mínima medida (coseno ≥ 0,9993), pero puede afectar a casos límite no evaluados.
- Licencia MIT, permisiva para uso comercial, heredada del modelo base; conviene verificar los términos del modelo original por si hubiera condiciones adicionales.
- Dependencia de macOS 14 o superior y de hardware Apple; no es portable a Linux o Windows sin reconversión.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026: no hay evidencia de uso en producción ni validación comunitaria.
- La lista de idiomas soportados no está disponible; el soporte multilingüe se asume por herencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ozymandias211/bge-m3-coreml-int8
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Commit del modelo base: `5617a9f61b028005a4858fdac845db406aefb181`
