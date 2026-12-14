# Omega-Factory/Gemma-4-31B-Turbo-GGUF

## Resumen

Gemma-4-31B-Turbo-GGUF es una compilación cuantizada y podada del modelo denso multimodal google/gemma-4-31b, publicada por Omega-Factory. El artefacto reduce el peso original de 61,41 GB a 21,33 GB en su variante recomendada Q4_K_M, lo que supone una compresión del 65,3 %. No se trata de un modelo nuevo, sino de una redistribución optimizada para inferencia local y despliegue en llama.cpp, Ollama y servidores compatibles con GGUF.

El modelo base es un transformer denso de 60 capas con 27.724.632.636 parámetros totales y una longitud de contexto declarada de 262.144 tokens. Mantiene la modalidad image-text-to-text del original, gracias a un proyector multimodal separado (mmproj) que se distribuye junto a los pesos principales. La licencia declarada es Apache 2.0, con enlace a la licencia específica de Gemma 4 de Google.

Su relevancia actual radica en que permite ejecutar un modelo de 31B multimillonario en hardware de gama alta para consumidores y en servidores con una sola GPU, algo inviable con los pesos BF16 originales. Omega-Factory publica además una matriz de precisión con benchmarks emparejados y pruebas de McNemar para documentar el impacto real de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (60 capas, FFN 21504 -> 18432) |
| Parametros totales | 27.724.632.636 (27,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q3_K_M; proyector multimodal en BF16 |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 (con enlace a la licencia Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 separado |
| Tamano en disco | 29,48 GB (Q8_0), 21,33 GB (Q4_K_M), 18,19 GB (Q3_K_M) |
| Repositorio total | 139,2 GB |
| Modelo base | google/gemma-4-31b (rev 5bbc2fb1c1b2) |
| Modalidades | Texto e imagen (image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 60 capas con anchura FFN reducida de 21504 a 18432 en esta compilación. Omega-Factory indica que el proceso de derivación consistió en podar estructuralmente las capas feed-forward del modelo denso original y, a continuación, cuantizar el resultado. Esta poda explica la diferencia entre los 28.300.373.552 parámetros citados en la descripción del repositorio y los 27.724.632.636 registrados en los metadatos del Hub.

No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), ni innovaciones de decodificación específicas. La model card se centra en el proceso de compresión y en la verificación de precisión, no en el entrenamiento original. El proyector multimodal se distribuye como archivo independiente en BF16 para preservar la calidad de la codificación visual.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Gemma 4 de 31B.
- Procesamiento de imágenes en modo image-text-to-text mediante el proyector mmproj incluido.
- Razonamiento matemático y resolución de problemas tipo GSM8K y MATH-500, con degradación medible tras la cuantización.
- Comprensión de lenguaje natural evaluada con ARC-MC (ARC Challenge).
- Inferencia local mediante llama.cpp, llama-server, llama-mtmd-cli y Ollama.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Soporte de Flash Attention (-fa on) y offload completo de capas a GPU (-ngl 99).
- Capacidades de tool calling y agentes: no documentadas en la información disponible.

## Casos de uso

- Despliegue local de un modelo multimodal de 31B en una estación de trabajo con GPU única: la variante Q4_K_M (21,33 GB) permite cargar pesos y proyector en GPUs de 24 GB o superiores, algo imposible con los 61,41 GB en BF16.
- Asistencia sobre documentos con imágenes: el modelo puede describir fotografías, capturas o diagramas mediante llama-mtmd-cli con el flag --image, útil para tareas de accesibilidad o indexación de contenido visual.
- Evaluación comparativa de cuantizaciones: los artefactos Q8_0, Q4_K_M y Q3_K_M con hashes SHA-256 y benchmarks emparejados permiten a un equipo medir la degradación real antes de fijar una variante en producción.
- Servicio HTTP de inferencia: llama-server con -ngl 99 -fa on expone el modelo en el puerto 8080, adecuado para prototipos internos o backends de aplicaciones con requisitos moderados de tráfico.
- Razonamiento matemático asistido: con temperatura 0,0 y seed 42 para evaluación determinista, el modelo mantiene un 78,5 % en GSM8K en Q4_K_M, suficiente para tutoría o verificación de cálculos en entornos controlados.
- Experimentación en investigación: el contexto de 262.144 tokens permite probar tareas de ventana larga (resumen de corpus extensos, análisis de conversaciones prolongadas) en hardware asequible.
- Integración en flujos Ollama: el comando ollama run hf.co/Omega-Factory/Gemma-4-31B-Turbo-GGUF facilita pruebas rápidas en equipos de desarrollo sin gestionar archivos manualmente.

## Benchmarks y rendimiento

Datos publicados por Omega-Factory en la model card (evaluación emparejada, 200 ítems por categoría, decodificación greedy con seed 42):

| Variante | ARC-MC | GSM8K | MATH-500 | Delta vs BF16 |
|---|---:|---:|---:|---|
| Base-BF16 | 25,00 % | 87,50 % | 43,00 % | referencia |
| Q8_0 | 28,50 % | 82,50 % | 42,50 % | -5,00 pp en GSM8K |
| Q4_K_M | 29,50 % | 78,50 % | 43,00 % | -9,00 pp en GSM8K |
| Q3_K_M | 23,50 % | 78,50 % | 33,50 % | -9,50 pp en MATH-500 |

Análisis de McNemar para Q4_K_M: en GSM8K se rompieron 22 ítems y se arreglaron 4 (delta neto -9,00 pp, IC 95 % [-13,85, -4,15]); en ARC-MC se rompieron 30 y se arreglaron 39 (+4,50 pp, IC [-3,64, 12,64]); en MATH-500 hubo 23 roturas y 23 arreglos (0,00 pp, IC [-6,66, 6,66]). El propio autor advierte que las mejoras aparentes en muestras de 200 ítems son varianza de evaluación, no capacidad añadida.

## Requisitos de hardware

- VRAM estimada: el tamaño en disco no equivale a VRAM; con Q4_K_M (21,33 GB) se necesita al menos una GPU de 24 GB para offload completo, más memoria para el KV cache según contexto y batch.
- GPU recomendadas: NVIDIA H200 (host evaluado por el autor), A100 40/80 GB, RTX 4090 (24 GB) para Q4_K_M ajustado; Q8_0 (29,48 GB) requiere GPU de 40 GB o particionado en varias.
- Consumer GPU: Q4_K_M y Q3_K_M caben en RTX 4090 y, con margen limitado, en GPUs de 24 GB; Q8_0 no cabe en una sola consumer de 24 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama-mtmd-cli), Ollama, y cualquier backend compatible con GGUF y endpoints.
- Flags recomendados: -ngl 99 -fa on para offload completo con Flash Attention.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---:|---|---|---|---|
| Gemma-4-31B-Turbo Q4_K_M | 27,7B | 262.144 | Texto + imagen | Apache 2.0 | GGUF |
| google/gemma-4-31b (BF16) | ~28,3B | 262.144 | Texto + imagen | Apache 2.0 | safetensors |
| Q8_0 (misma familia) | 27,7B | 262.144 | Texto + imagen | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de otros fabricantes en la información proporcionada; la comparativa se limita a las variantes de la propia familia.

## Limitaciones y advertencias

- Degradación medible en razonamiento matemático: Q4_K_M pierde 9,00 pp en GSM8K frente a BF16, con IC 95 % que no cruza cero; no es una diferencia atribuible a varianza.
- Q3_K_M degrada además MATH-500 en 9,50 pp y ARC-MC en 1,50 pp; el autor la etiqueta como "constrained edge".
- El modelo está podado estructuralmente, no solo cuantizado; el Hub no tiene un valor base_model_relation para "pruned" y se usa "quantized" como aproximación, lo que puede confundir a consumidores automáticos.
- Idiomas: solo se declara inglés; el rendimiento multilingüe no está documentado.
- El tamaño en disco no equivale a VRAM: el KV cache con contexto de 262.144 tokens puede consumir decenas de GB adicionales y debe perfilarse con el backend real.
- La evaluación se limita a 200 ítems por categoría; las conclusiones sobre capacidades no evaluadas (código, tool calling, agentes) no están respaldadas.
- Riesgo de alucinación y sesgos del modelo base: no documentados en esta model card.
- Uso comercial: la licencia Apache 2.0 se declara, pero enlaza a la licencia Gemma 4 de Google, que puede imponer términos adicionales; conviene revisarla antes de producción.
- El repositorio ocupa 139,2 GB por incluir todas las variantes; descargar solo los archivos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Gemma-4-31B-Turbo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31b
- Página de release y benchmarks: https://omega-factory.ai/models/gemma-4-31b-turbo-gguf-v1
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
