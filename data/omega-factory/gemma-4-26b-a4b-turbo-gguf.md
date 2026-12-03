# Omega-Factory/Gemma-4-26B-A4B-Turbo-GGUF

## Resumen

Gemma-4-26B-A4B-Turbo-GGUF es una versión comprimida y cuantizada del modelo multimodal google/gemma-4-26b-a4b, publicada por Omega-Factory. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de visión y lenguaje que ha sido sometido a un proceso de poda de expertos (de 128 a 104 expertos enrutados por capa) y posteriormente cuantizado a formato GGUF en varios niveles (Q8_0, Q4_K_M, Q2_K). El resultado reduce el tamaño en disco de 50,51 GB (BF16) a 14,67 GB en Q4_K_M, un 71,0% menos, manteniendo un rendimiento cercano al modelo base en las pruebas publicadas.

El modelo está pensado para su despliegue en GPUs de consumo y gama media (16-24 GB de VRAM en Q4_K_M), lo que lo hace accesible para desarrolladores que no disponen de hardware de centro de datos. Mantiene la ventana de contexto de 262.144 tokens del modelo base y conserva el proyector de visión en BF16 (1,19 GB) para el procesamiento de imágenes. La licencia es Apache 2.0.

La relevancia de esta ficha radica en que documenta de forma transparente los costes de calidad de cada nivel de cuantización, con intervalos de confianza y análisis de flips a nivel de ítem (prueba de McNemar), algo poco habitual en el ecosistema de modelos cuantizados. El autor advierte explícitamente de que se trata de compresión, no de mejora, y que no se añade ninguna capacidad nueva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 26B-A4B MoE multimodal (visión-lenguaje), transformer con atención deslizante y global |
| Parametros totales | 22,27B (tras poda); 26,54B en el modelo base; 20.948.991.566 según safetensors del repo |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q2_K; proyector de visión en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 30 capas de decodificador que alternan atención de ventana deslizante de 1024 tokens con atención global en una proporción de 5:1. Cada capa contiene 104 expertos enrutados (originalmente 128, podados en esta build) con top-8 activos por token, más un MLP denso compartido siempre activo. Esta configuración permite ~3,8B parámetros activos por token sobre un total de 22,27B, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo. El proyector de visión se distribuye por separado en BF16 (1,19 GB) para el procesamiento de imágenes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card de esta build no los detalla. La innovación técnica destacable de esta publicación es el proceso de poda de expertos (de 128 a 104) combinado con cuantización, con una evaluación rigurosa del impacto en calidad mediante intervalos de confianza al 95% y análisis de flips por ítem. El autor indica que el campo `base_model_relation` de Hugging Face no admite "pruned", por lo que se usa "quantized" como valor más cercano.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa texto e imágenes gracias al proyector de visión incluido.
- Razonamiento matemático: evaluado en GSM8K (75,00% en Q4_K_M) y MATH-500 (36,50% en Q4_K_M).
- Razonamiento de sentido común y conocimiento: evaluado en ARC-Challenge (93,50% en Q4_K_M).
- Procesamiento de imágenes: soportado mediante el archivo mmproj en BF16 y `llama-mtmd-cli`.
- Contexto largo: ventana de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno prolongadas.
- Modo de razonamiento: la model card recomienda temperatura 0.0 (greedy determinista) o 0.6 para muestreo en tareas de razonamiento.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue en GPU de consumo: el archivo Q4_K_M (14,67 GB) cabe en GPUs de 16-24 GB, lo que permite ejecutar un modelo MoE de 22B parámetros en hardware como RTX 4090 o RTX 4080, algo inviable con el modelo base en BF16 (50,51 GB).
- Procesamiento de documentos largos: con 262.144 tokens de contexto, el modelo puede ingerir informes, libros o bases de código completas en una sola pasada, útil para resumen y extracción de información.
- Análisis de imágenes con descripción textual: mediante el proyector mmproj y `llama-mtmd-cli`, se pueden procesar capturas, diagramas o documentos escaneados y generar descripciones o respuestas sobre su contenido.
- Razonamiento matemático asistido: con un 75,00% en GSM8K en Q4_K_M, es adecuado para resolver problemas aritméticos de varios pasos en entornos educativos o de validación de cálculos.
- Asistente de código y explicación técnica: el modelo puede generar y explicar fragmentos de código en inglés, integrándose en editores o pipelines de revisión.
- Prototipado rápido con Ollama o llama.cpp: el comando `ollama run hf.co/Omega-Factory/Gemma-4-26B-A4B-Turbo-GGUF` permite levantar el modelo en local sin infraestructura adicional, ideal para pruebas de concepto y demos.
- Investigación sobre cuantización: los datos de flips por ítem y los intervalos de confianza publicados permiten estudiar el impacto real de la cuantización en tareas específicas, útil para investigadores que evalúan técnicas de compresión.

## Benchmarks y rendimiento

Resultados publicados en la model card (200 ítems por tarea):

| Variante | Disco | Compresión | ARC-MC | GSM8K | MATH-500 |
|---|---:|---|---:|---:|---:|
| BF16 base | 50,51 GB | 1,00x | 97,00% | 77,50% | 34,50% |
| Q8_0 | 22,30 GB | 2,26x | 94,00% (-3,00 pp) | 74,50% (-3,00 pp) | 35,50% (+1,00 pp) |
| Q4_K_M | 14,67 GB | 3,44x | 93,50% (-3,50 pp) | 75,00% (-2,50 pp) | 36,50% (+2,00 pp) |
| Q2_K | 9,33 GB | 5,42x | 92,50% (-4,50 pp) | 63,50% (-14,00 pp) | 24,00% (-10,50 pp) |

Análisis de flips (McNemar) para Q4_K_M: ARC-MC 7 rotos / 0 arreglados; GSM8K 22 rotos / 17 arreglados; MATH-500 19 rotos / 23 arreglados. Los intervalos de confianza al 95% publicados: ARC-Challenge [-6,05, -0,95] pp; GSM8K [-8,63, 3,63] pp; MATH-500 [-4,36, 8,36] pp. El autor señala que GSM8K y MATH-500 quedan dentro del margen de error de medición, mientras que la caída en ARC-Challenge es significativa.

## Requisitos de hardware

- VRAM estimada: no medida por el autor. El tamaño en disco de Q4_K_M es 14,67 GB; el runtime real y la caché KV dependen de la arquitectura, el backend, el batch y la longitud de contexto.
- GPU recomendadas: clase 16-24 GB para Q4_K_M (RTX 4090, RTX 4080, A5000, L4); 80 GB (A100, H100) para el modelo base en BF16.
- Cabe en GPU de consumo: sí, en Q4_K_M (16-24 GB) y Q2_K (9,33 GB, orientado a edge).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli` para visión), Ollama (`ollama run hf.co/...`), descarga vía `huggingface-cli`.
- Latencia y throughput: no disponibles; el autor recomienda validar el despliegue con perfilado de memoria pico.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | ARC-MC | GSM8K | Licencia | Formato |
|---|---|---:|---:|---:|---:|---|---|
| Gemma-4-26B-A4B-Turbo Q4_K_M (este) | 22,27B | ~3,8B | 262.144 | 93,50% | 75,00% | Apache 2.0 | GGUF |
| Gemma-4-26B-A4B base BF16 | 26,54B | ~3,8B | 262.144 | 97,00% | 77,50% | Apache 2.0 | safetensors |
| Gemma-4-26B-A4B-Turbo Q2_K | 22,27B | ~3,8B | 262.144 | 92,50% | 63,50% | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo y su base.

## Limitaciones y advertencias

- Es compresión, no mejora: no se añade ninguna capacidad nueva respecto al modelo base.
- Caída significativa en ARC-Challenge: -3,50 pp con intervalo de confianza al 95% que excluye el cero ([-6,05, -0,95]).
- Q2_K degrada gravemente el razonamiento matemático: -14,00 pp en GSM8K y -10,50 pp en MATH-500; no recomendado para tareas aritméticas.
- Los cambios dentro del intervalo de confianza no prueban ausencia de cambio, solo que no se resuelven con la medición disponible.
- Idiomas: solo inglés según la model card; no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinación: no evaluado en la model card; debe asumirse el comportamiento típico de modelos de lenguaje.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-26b-a4b.
- VRAM real no medida: el tamaño en disco no equivale al consumo en runtime; la caché KV con 262K de contexto puede ser muy exigente.
- El campo `base_model_relation` se declara como "quantized" aunque la build implica poda de expertos; el autor lo aclara en la model card.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Gemma-4-26B-A4B-Turbo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b
- Página de release de Omega Factory: https://omega-factory.ai/models/gemma-4-26b-a4b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
