# vllm-sr/mobius-1

## Resumen

MOBIUS-1 es un modelo fundacional de decisión multimodal publicado por vllm-sr bajo licencia Apache-2.0. A diferencia de los modelos generativos habituales, no produce texto libre: recibe una entrada (texto o JSON, imágenes, vídeo de hasta 10 minutos o PDF de hasta 50 páginas) y devuelve respuestas estructuradas con probabilidades calibradas para entre 1 y 128 preguntas formuladas en lenguaje natural. Las preguntas pueden ser de tipo Choice (hasta 255 opciones), Yes/No o Score (hasta 10 niveles), y el modelo las responde en una sola pasada de lectura.

El modelo combina un backbone de lenguaje de 26,51B parámetros, una torre de visión con su adaptador y una cabeza de lectura de 1,7M parámetros que sustituye al LM head, sumando unos 28,4B parámetros totales (denominado 30B por su base). Se distribuye en BF16, FP8 e INT4, con una ventana de contexto de 65.536 posiciones. Sobre el núcleo congelado se acoplan extensiones con adaptadores y cabezas propios: Extract, Span, Verify, Relation (96 tipos), Box y Track.

Su relevancia actual radica en que cubre tareas de clasificación zero-shot, extracción de información, detección de PII, detección de alucinaciones, content safety y document AI sin generación de texto, lo que reduce latencia y evita el parseo de salidas. El autor reporta 74,02 ± 0,48 en el Jev Decision Index (edición 0.3) y un error de calibración esperado de 0,03.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de decisión multimodal con backbone de lenguaje, torre de visión con adaptador y cabeza de lectura (readout) de 1,7M parámetros en lugar del LM head; extensiones acopladas con adaptadores y cabezas propios |
| Parámetros totales | ~28,4B (26,51B de lenguaje + torre de visión y adaptador + readout de 1,7M); denominado 30B por su base |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 posiciones para la entrada y la pregunta más larga |
| Tipos de cuantización | BF16 (repo principal), FP8, INT4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

MOBIUS-1 se aparta del paradigma generativo: el LM head se sustituye por un readout de 1,7M parámetros que produce distribuciones de probabilidad sobre opciones, niveles o etiquetas definidas por el usuario. La entrada multimodal se procesa mediante una torre de visión con adaptador que acepta imágenes de hasta 1,6 megapíxeles (hasta 64 por petición), fotogramas de vídeo y páginas de PDF leídas como imagen junto con su capa de texto. El núcleo responde Choice, Yes/No y Score en una única pasada; las extensiones (Extract, Span, Verify, Relation, Box, Track) se leen en una segunda pasada mediante adaptadores y cabezas adicionales de aproximadamente 0,1B parámetros cada una (Relation, unos 0,3B), sin alterar las respuestas del núcleo congelado.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La innovación técnica destacable es la lectura única con respuesta conjunta de hasta 128 preguntas y probabilidades calibradas (ECE de 0,03 en la mitad reservada de la suite pública), además de la extensibilidad por adaptadores sobre un núcleo congelado.

## Capacidades

- Clasificación zero-shot mediante preguntas Choice (hasta 255 opciones), Yes/No y Score (hasta 10 niveles), con probabilidad por cada opción o nivel.
- Respuesta conjunta de 1 a 128 preguntas en una sola lectura de la entrada.
- Entradas multimodales: texto o JSON, imágenes (hasta 1,6 MP, hasta 64 por petición), vídeo de hasta 10 minutos y PDF de hasta 50 páginas.
- Extensión Extract: extracción y normalización de valores de campo (texto, número o fecha) con posición y probabilidad.
- Extensión Span: etiquetado de menciones (token classification) con etiqueta, posición y probabilidad.
- Extensión Verify: verificación de respuestas contra su fuente e identificación de palabras no soportadas (detección de alucinaciones).
- Extensión Relation: clasificación de relaciones entre dos entidades entre 96 tipos, o ninguno.
- Extensión Box: detección de objetos descritos en lenguaje natural sobre imagen, página de PDF o fotograma de vídeo.
- Extensión Track: seguimiento de un objeto a lo largo de fotogramas de vídeo.
- Aplicaciones declaradas de detección de PII, content safety y document AI.
- No genera texto libre, por lo que no hay soporte de tool calling ni de razonamiento multi-paso generativo en el sentido habitual; las decisiones se formulan como preguntas estructuradas.

## Casos de uso

- Enrutamiento de modelos (model routing): el modelo evalúa en una pasada qué opción de una lista (hasta 255) corresponde a una consulta y devuelve la probabilidad de cada opción, lo que permite decidir a qué modelo o herramienta derivar sin parsear texto generado.
- Guardrails y content safety: preguntas Yes/No y Score sobre contenido de texto, imagen o vídeo devuelven nivel de riesgo y probabilidad calibrada, integrables como filtro previo a un pipeline generativo.
- Grounding para RAG y detección de alucinaciones: la extensión Verify comprueba si una respuesta está soportada por su fuente y señala las palabras no soportadas, útil como señal de recompensa o de rechazo en sistemas de recuperación aumentada.
- Document intelligence: la extensión Extract lee campos de PDF (hasta 50 páginas) normalizando texto, números y fechas con su posición y probabilidad, sin necesidad de plantillas de prompt ni ajuste fino.
- Privacidad y compliance: la extensión Span localiza menciones de etiquetas definidas por el usuario (por ejemplo, datos personales) con posición y probabilidad, adecuada para detección de PII en documentos.
- Construcción de grafos de conocimiento: la extensión Relation clasifica la relación entre dos entidades entre 96 tipos con su probabilidad, permitiendo poblar aristas de un grafo a partir de texto o PDF.
- Visión y vídeo: Box localiza objetos descritos en lenguaje natural en imágenes o páginas de PDF y Track los sigue a lo largo de fotogramas de vídeo de hasta 10 minutos.
- Evaluación de IA y señales de recompensa: Score (hasta 10 niveles) y la calibración reportada (ECE 0,03) permiten usar el modelo como evaluador automático de calidad o urgencia.
- Búsqueda y ranking: Choice con probabilidades por opción sirve para reordenar candidatos o etiquetar resultados con confianza explícita.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Jev Decision Index, suite pública (edición 0.3) | 74,02 ± 0,48 | Medición del autor sobre la mitad reservada que no vio ninguna elección de modelo |
| Error de calibración esperado (ECE) | 0,03 | Sobre la mitad reservada de la suite pública |
| Latencia, 8 preguntas core sobre texto de 2.000 tokens | 333 ms | Medianas, BF16, una AMD Instinct MI325X |
| Latencia, 1 pregunta core sobre texto de 2.000 tokens | 299 ms | Medianas, BF16, una AMD Instinct MI325X |
| Latencia, 128 preguntas core sobre texto de 2.000 tokens | 1,5 s | Medianas, BF16, una AMD Instinct MI325X |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparativas numéricas frente a modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El repositorio en BF16 ocupa 60,8 GB, lo que orienta sobre el orden de magnitud; existen variantes FP8 e INT4 que reducen el requisito.
- GPU recomendadas: el autor reporta mediciones en una AMD Instinct MI325X; no se indican GPU NVIDIA recomendadas.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio en BF16 (60,8 GB) excede la VRAM de las GPU de consumo habituales, y no se confirman cifras para las variantes cuantizadas.
- Opciones de despliegue: librería transformers con custom_code; el tag endpoints_compatible sugiere compatibilidad con endpoints. No se detallan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 299 ms (1 pregunta), 333 ms (8 preguntas) y 1,5 s (128 preguntas) sobre texto de 2.000 tokens, medianas en BF16 sobre una AMD Instinct MI325X. No se reporta throughput.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos de la misma categoría (modelos de decisión multimodal). Como referencia estructural, se indica lo siguiente:

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| MOBIUS-1 (vllm-sr) | ~28,4B | 65.536 | Decisión multimodal sin generación, con probabilidades | Apache-2.0 |
| Alternativas de clasificación zero-shot multimodal | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No genera texto libre: no sirve para tareas generativas ni para tool calling o razonamiento multi-paso en el sentido convencional; las decisiones deben formularse como preguntas estructuradas.
- Los idiomas soportados no están disponibles en la información proporcionada, por lo que no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: el modelo no genera texto, pero las probabilidades pueden estar mal calibradas fuera de la distribución de la suite pública; el ECE de 0,03 se reporta solo sobre la mitad reservada de esa suite.
- Los resultados del Jev Decision Index (74,02 ± 0,48) son una medición del propio autor, no una evaluación independiente.
- Límites de entrada: imágenes de hasta 1,6 MP y 64 por petición, vídeo de hasta 10 minutos y PDF de hasta 50 páginas; las entradas que excedan estos límites requieren particionado.
- Las extensiones añaden una segunda pasada de lectura y parámetros adicionales (unos 0,1B cada una, Relation unos 0,3B), lo que incrementa el coste de memoria y latencia.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El tamaño del recuento de parámetros no está verificado según la propia ficha de Hugging Face; no deben inferirse requisitos de VRAM a partir de él.
- El repositorio tiene 58 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vllm-sr/mobius-1
- Variante FP8: https://huggingface.co/vllm-sr/mobius-1-FP8
- Variante INT4: https://huggingface.co/vllm-sr/mobius-1-INT4
- Space de demostración: https://huggingface.co/spaces/vllm-sr/mobius-1
- API gratuita: https://app.vllm-sr.ai
- Colección MOBIUS 1.0: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
