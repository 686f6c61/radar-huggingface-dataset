# woofwoof61/zils-mini-m29

## Resumen

Zils mini m29 es un merge experimental de pesos publicado por el usuario woofwoof61 en Hugging Face, presentado como candidato al "mini pool" de la subnet Zils (subnet 127). No se trata de un modelo entrenado desde cero ni de un checkpoint autónomo de Transformers, sino de una combinación de pesos procedente de tres modelos base: malkolm777/zils-mini-m24-teacher-mlp, joamCriff123/zils-mini-m1124a y Valen-Team/Valen-Decision-1.5-4B. El autor indica que los tensores de lenguaje se obtienen mediante una media de igual peso de las tres fuentes, mientras que los tensores de visión provienen del chasis fijado del pool.

El modelo cuenta con aproximadamente 4.539 millones de parámetros (4,54 mil millones) en formato safetensors, con un repositorio de 9,1 GB. Está etiquetado como "decision-model" y "d3-mini", lo que sugiere un uso orientado a tareas de decisión dentro del ecosistema Zils. La relevancia de esta ficha es limitada: se trata de un artefacto de investigación sin métricas publicadas, sin recompensa demostrada y sin garantías de funcionamiento fuera de su entorno de pool.

Es importante subrayar que el propio autor advierte de que el repositorio contiene un "cuerpo de pool", no un checkpoint independiente, y que requiere el chasis, tokenizer y capa de respuesta compatibles del pool. No hubo un nuevo entrenamiento en este merge. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (merge de pesos; presumiblemente transformer con componentes de visión, sin confirmar) |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de lo que se deduce de los modelos base y de la mención a "tensores de lenguaje" y "tensores de visión". El proceso de creación no es un entrenamiento, sino un merge de pesos: los tensores de lenguaje se calculan como media de igual peso de los tres modelos fuente, y los tensores de visión se toman del chasis fijado del pool. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que este artefacto no implica una nueva fase de entrenamiento.

El autor indica que las revisiones exactas de las fuentes y los avisos originales se conservan en el archivo NOTICE. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas. La naturaleza del merge (media aritmética de pesos) es una técnica conocida de model merging, pero no se aportan detalles sobre la metodología exacta, la selección de capas ni los criterios de ponderación más allá de la mención a "igual peso".

## Capacidades

- No se documentan capacidades específicas verificadas en la información disponible.
- Por herencia de los modelos base (incluido Valen-Decision-1.5-4B) podría esperarse capacidad de decisión o clasificación, pero no está confirmado.
- Presencia de tensores de visión según la model card, lo que sugiere algún tipo de procesamiento multimodal, sin especificar tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación sobre model merging: el artefacto puede servir para estudiar el efecto de la media de pesos sobre modelos de 4B en tareas de decisión, comparando el comportamiento del merge con el de sus fuentes.
- Evaluación dentro del pool Zils: uso previsto como candidato en la subnet 127, donde se mediría su recompensa frente a otros cuerpos del pool, siempre que se disponga del chasis y tokenizer compatibles.
- Reproducción de experimentos de fusión: permite a investigadores replicar el proceso de merge con las mismas fuentes y verificar la conservación de los avisos en NOTICE.
- Análisis de degradación por merge: útil para medir si la media de pesos preserva capacidades de los modelos originales o introduce pérdida de rendimiento en tareas concretas.
- Estudio de atribución de licencias: el repositorio conserva las notices upstream, lo que facilita analizar el cumplimiento de Apache-2.0 en cadenas de merges.
- Docencia sobre ecosistemas de subnets: ejemplo práctico de cómo se publican artefactos experimentales en Hugging Face con metadatos de base_model y relación de merge.

No se recomienda su uso en producción sin una evaluación previa, dado que el autor no reclama recompensa ni rendimiento demostrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el modelo "no tiene recompensa en vivo ni reclamo de rendimiento demostrado".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para 4,54B parámetros en fp16 se necesitarían aproximadamente 9,1 GB solo de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible; por tamaño, una GPU con 16-24 GB (RTX 4090, A10, L4) podría alojar los pesos en fp16, pero al no ser un checkpoint autónomo no se garantiza su carga directa.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) o RTX 3090 (24 GB) si se convierte a un formato estándar, aunque no está confirmado.
- Opciones de despliegue: no disponible; el autor indica que requiere el chasis, tokenizer y capa de respuesta del pool, por lo que vLLM, llama.cpp, Ollama o TGI no funcionarían sin adaptación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada, y las fuentes del merge no publican métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un checkpoint autónomo: requiere el chasis, tokenizer y capa de respuesta del pool Zils para funcionar.
- Sin métricas de rendimiento ni recompensa demostrada; el autor lo declara explícitamente.
- Riesgo de alucinación y degradación por merge: la media de pesos puede producir comportamientos impredecibles no presentes en las fuentes.
- Sesgos desconocidos: no se documentan sesgos de los modelos base ni del proceso de merge.
- Idiomas y contexto no especificados, lo que impide garantizar soporte multilingüe o ventanas largas.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones upstream recogidas en NOTICE y LICENSE.
- Fecha de creación futura (2026-11-29) en los metadatos, lo que puede indicar un artefacto de prueba o un error de registro; conviene verificar antes de cualquier uso.
- Cero descargas y cero likes en el momento de la consulta, lo que refleja una ausencia total de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/woofwoof61/zils-mini-m29
- Modelo base 1: https://huggingface.co/malkolm777/zils-mini-m24-teacher-mlp
- Modelo base 2: https://huggingface.co/joamCriff123/zils-mini-m1124a
- Modelo base 3: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
