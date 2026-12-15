# Supernova11c/Supernova-Nepali-Tokenizer-V3

## Resumen

Supernova Nepali Tokenizer V3 es un tokenizador personalizado para nepalí (devanagari) desarrollado por Supernova11c, un proyecto independiente. No es un modelo de lenguaje: es una infraestructura de tokenización construida desde cero con un encoder de máxima coincidencia basado en un trie (*Trie-based Max-Match Priority Encoder*), pensada para funcionar íntegramente en CPU y sin dependencia de GPU.

El autor lo presenta como una alternativa a tokenizadores genéricos como Tiktoken o los Fast Tokenizers de Hugging Face, con el objetivo de mejorar la eficiencia en la representación de texto en devanagari y en texto mixto nepalí/inglés. El vocabulario es muy reducido (348 tokens, 92 merges), lo que lo aleja de los tokenizadores BPE estándar con vocabularios de decenas de miles de entradas.

Su relevancia radica en la escasez de herramientas de tokenización específicamente optimizadas para nepalí y en la apuesta por despliegue en dispositivos de borde (*edge devices*). El repositorio incluye un archivo `tokenizer.json` con vocabulario, merges y metadatos de arquitectura, pero no sigue el formato estándar de `AutoTokenizer`, por lo que requiere carga manual mediante JSON. El propio autor indica una versión posterior (`Supernova11c/Supernova-NepaliFast-V4`) como reemplazo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Trie-based Max-Match Priority Encoder (tokenizador, no modelo neuronal) |
| Parámetros totales | No aplica (no es un modelo con pesos) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No aplica (no hay pesos) |
| Idiomas soportados | Nepalí (ne); texto mixto nepalí/inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (formato propio, no estándar `AutoTokenizer`) |
| Tamaño de vocabulario | 348 tokens |
| Merges | 92 |
| Versión | 3.0.0 |
| Entorno objetivo | CPU / dispositivos de borde |

## Arquitectura y entrenamiento

El componente principal es un *Trie-based Max-Match Priority Encoder*: una estructura de árbol de prefijos que permite segmentar el texto buscando la coincidencia más larga disponible en el vocabulario, con reglas de prioridad para resolver ambigüedades. El archivo `tokenizer.json` almacena el vocabulario, las definiciones de merges y los metadatos de arquitectura (nombre del modelo, versión, arquitectura).

No hay información sobre datos de entrenamiento, corpus utilizados, número de tokens procesados, ni procesos de ajuste como RLHF o DPO, ya que no se trata de un modelo entrenado con gradientes sino de un algoritmo de segmentación determinista construido a mano o mediante reglas. El autor no documenta el procedimiento de construcción del vocabulario ni la composición del corpus de referencia.

## Capacidades

- Tokenización y detokenización de texto en nepalí (devanagari) y texto mixto nepalí/inglés.
- Codificación/decodificación mediante lógica propia (`encode`/`decode` en una clase `Supernova`), no mediante la API estándar `AutoTokenizer`.
- Ejecución en CPU sin GPU, orientada a dispositivos de borde.
- Carga directa del archivo `tokenizer.json` con `huggingface_hub.hf_hub_download` y `json.load`.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: es exclusivamente un tokenizador.

## Casos de uso

- Preprocesado de corpus en nepalí para entrenamiento o evaluación de modelos de lenguaje: el tokenizador permite segmentar texto devanagari antes de alimentar un pipeline de entrenamiento o de análisis estadístico.
- Sistemas de búsqueda y recuperación en nepalí: al tokenizar de forma consistente el texto indexado y las consultas, se pueden construir índices invertidos o embeddings de términos sobre corpus nepalíes.
- Procesamiento en dispositivos de borde: al no requerir GPU ni dependencias pesadas, puede integrarse en aplicaciones móviles o embebidas que necesiten tokenizar texto nepalí localmente.
- Análisis de texto mixto nepalí/inglés en redes sociales o foros: el vocabulario reducido y el enfoque en texto mixto facilitan el preprocesado de contenido real con mezcla de idiomas.
- Herramientas de investigación lingüística sobre devanagari: permite medir ratios tokens/carácter y estudiar la segmentación de morfemas o unidades en nepalí.
- Integración en pipelines de NLP personalizados que no dependan de `AutoTokenizer`: al cargar el JSON manualmente, se puede incorporar el tokenizador en servicios ligeros escritos en Python sin arrastrar librerías de transformers.

## Benchmarks y rendimiento

El autor afirma una eficiencia de representación «7x» superior a tokenizadores genéricos y una velocidad «1.37x+» frente a la versión anterior en CPU estándar. Sin embargo, la propia model card advierte de que las afirmaciones de rendimiento deben reportarse a partir de mediciones reales y no de ventajas arquitectónicas asumidas, e indica que no se deben comparar solo recuentos de tokens.

No se han publicado resultados de benchmarks reproducibles en la información disponible: no hay hardware/CPU especificado, tamaño del dataset, composición, número de repeticiones, procedimiento de warm-up, versiones exactas de los tokenizadores comparados ni código de benchmark.

| Métrica | Resultado |
|---|---|
| Eficiencia de representación (claim del autor) | «7x» frente a tokenizadores genéricos |
| Velocidad en CPU (claim del autor) | «1.37x+» frente a la versión anterior |
| Benchmarks reproducibles | No disponibles |

## Requisitos de hardware

- No requiere GPU: el diseño está orientado a inferencia en CPU y dispositivos de borde.
- No hay pesos que cargar en VRAM; el consumo de memoria se limita al tamaño del `tokenizer.json` y a las estructuras del trie en RAM.
- Compatible con cualquier CPU estándar; no se especifican requisitos mínimos de RAM ni de arquitectura.
- Opciones de despliegue: carga manual del JSON con `huggingface_hub` y Python estándar; no es compatible con `AutoTokenizer`, vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma verificable; las cifras del autor carecen de condiciones de medición detalladas.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Supernova Nepali Tokenizer V3 | Trie Max-Match | 348 tokens, 92 merges | Nepalí / mixto nepalí-inglés | Apache 2.0 | `tokenizer.json` propio |
| Tiktoken (OpenAI) | BPE | Decenas de miles | Multilingüe | MIT | Propio |
| Hugging Face Fast Tokenizers | BPE / Unigram | Configurable (típicamente 30k-250k) | Multilingüe | Apache 2.0 | `tokenizer.json` estándar |
| Supernova NepaliFast-V4 | No disponible | No disponible | Nepalí | No disponible | No disponible |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada; la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene capacidades de razonamiento, visión o tool calling.
- El formato `tokenizer.json` es propio y no es compatible con `AutoTokenizer` de Hugging Face, lo que limita su integración directa en pipelines estándar.
- El vocabulario de 348 tokens es extremadamente pequeño; no hay documentación sobre cobertura de caracteres raros, signos de puntuación, números o préstamos del inglés.
- Las afirmaciones de rendimiento («7x», «1.37x+») no están respaldadas por benchmarks reproducibles con hardware, dataset y código detallados.
- No hay información sobre sesgos, tasa de alucinación (no aplica al no ser un modelo generativo) ni evaluación de precisión de reconstrucción round-trip.
- La model card indica una versión posterior (`Supernova11c/Supernova-NepaliFast-V4`) como reemplazo, por lo que esta V3 podría considerarse obsoleta.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero no hay documentación sobre patentes, atribución requerida ni condiciones adicionales del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Supernova11c/Supernova-Nepali-Tokenizer-V3
- Versión posterior indicada por el autor: https://huggingface.co/Supernova11c/Supernova-NepaliFast-V4
- Contacto del autor (según model card): Supernova11c.np@gmail.com
