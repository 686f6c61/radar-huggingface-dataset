# Russ0114/XOver-Retriever

## Resumen
XOver-Retriever es un adaptador LoRA sobre el modelo de embeddings Qwen/Qwen3-Embedding-0.6B, desarrollado por Russ0114 (repositorio de autoría original asociado al proyecto XOver, github.com/zwanah/XOver). Se trata de un codificador de grounding multilingüe (denominado `ml_8x` en el paper) cuya función es puntuar la relevancia de ejemplos en inglés para preguntas formuladas en inglés, mandarín, cantonés, francés, alemán, japonés, coreano y ruso, de cara a la selección de exemplars en un pipeline de Text-to-OverpassQL sobre OpenStreetMap.

El adaptador forma parte del trabajo "XOver: Execution-Calibrated Exemplar Contextualization for Multilingual Text-to-OverpassQL on OpenStreetMap", aceptado en ICDE 2027. No es un modelo generativo: su pipeline de feature-extraction produce vectores de 1.024 dimensiones que se combinan con la similitud semántica del encoder base (sin adaptador) para seleccionar un conjunto diverso de ejemplos antes de la generación.

Su relevancia radica en que aborda el problema del grounding multilingüe en un dominio técnico muy específico (consulta geoespacial en OverpassQL), y lo hace de forma ligera: un adaptador rank-32 sobre un encoder de 0,6B de parámetros, con repositorio de solo 0,1 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank-32) sobre transformer encoder Qwen3-Embedding-0.6B |
| Parametros totales | No disponible (adaptador LoRA sobre base de 0,6B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la demo trunca a 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh, yue, fr, de, ja, ko, ru |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador PEFT/LoRA de rango 32 sobre el encoder Qwen/Qwen3-Embedding-0.6B. La inferencia de grounding emplea el prefijo literal `text: ` en consultas y ejemplos, padding a la izquierda, pooling del último token y vectores de 1.024 dimensiones sin normalizar. La selección final combina esta señal de grounding (llamada `influence` en el código) con la similitud semántica obtenida del encoder base con el adaptador desactivado, usando preguntas sin prefijo y vectores L2-normalizados.

No se dispone de información detallada sobre el dataset de entrenamiento, número de tokens, composición ni técnicas de alineación (RLHF, DPO u otras). La model card indica únicamente que el adaptador se ha entrenado para la tarea de retrieval de exemplars de grounding en el pipeline XOver. La documentación recomienda Transformers 4.57.1 y PEFT 0.19.1.

## Capacidades
- Feature-extraction: generación de embeddings de 1.024 dimensiones para grounding de preguntas y ejemplos.
- Retrieval multilingüe: recupera ejemplos en inglés para preguntas en inglés, mandarín, cantonés, francés, alemán, japonés, coreano y ruso.
- Puntuación de grounding (`influence`): produce una señal complementaria a la similitud semántica del encoder base.
- Integración con selección de exemplars: los vectores se combinan con los del encoder base en el selector del pipeline XOver.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso
- Generación de consultas OverpassQL para OpenStreetMap: el adaptador recupera ejemplos en inglés relevantes para preguntas multilingües, mejorando la contextualización de un generador separado en el pipeline XOver.
- Asistentes geoespaciales multilingües: permite que usuarios en cantonés, japonés o ruso formulen preguntas sobre puntos de interés y el sistema recupere ejemplos técnicos en inglés.
- Búsqueda de ejemplos en datasets de entrenamiento de texto-a-SQL/OverpassQL: la puntuación de grounding ayuda a seleccionar exemplars diversos y ejecutables en lugar de los meramente similares semánticamente.
- Construcción de índices de recuperación especializados en consultas OSM: los embeddings de 1.024 dimensiones se pueden precomputar para un corpus de ejemplos en inglés y consultar en tiempo real.
- Investigación en grounding de dominio: como baseline reproducible de ICDE 2027 para experimentos de selección de exemplars en lenguajes de consulta técnicos.
- Pipelines de evaluación de generadores OverpassQL: la señal `influence` puede servir para analizar la sensibilidad del generador al contexto de ejemplos elegido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia cualitativa, el tamaño del repositorio es de 0,1 GB y el adaptador se aplica sobre un modelo base de 0,6B de parámetros, por lo que la inferencia en float32 es viable en GPU de consumo; la cifra exacta no está documentada.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible explícitamente, pero el modelo base de 0,6B sugiere que es viable en GPUs convencionales; sin cifras confirmadas.
- Opciones de despliegue: la model card muestra uso con PyTorch, Transformers 4.57.1 y PEFT 0.19.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Renderimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XOver-Retriever | LoRA rank-32 sobre base 0,6B | No disponible (demo a 512) | No disponible | No disponible | Hugging Face (PEFT) |
| Qwen/Qwen3-Embedding-0.6B | No disponible en esta ficha | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es con el encoder base Qwen/Qwen3-Embedding-0.6B, del que el adaptador reutiliza la arquitectura y el tokenizador; el adaptador añade la señal de grounding sobre la similitud semántica del base. No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Ámbito muy especializado: el adaptador está entrenado para grounding de examples en el dominio OverpassQL/OpenStreetMap; su rendimiento fuera de ese dominio no está documentado.
- Requiere el pipeline completo: la model card indica que los pesos base, los índices precomputados, los perfiles de selección y el generador OverpassQL son elementos separados del adaptador. El adaptador por sí solo no produce resultados sobre benchmarks del pipeline.
- El detalle de preprocesado es crítico: el prefijo literal `text: `, el padding a la izquierda, el pooling del último token y la ausencia de normalización deben respetarse, según la model card.
- La inferencia de grounding se muestra con `max_length=512`; el contexto real del base no está explícitamente documentado.
- No hay datos sobre sesgos, tasas de alucinación ni evaluaciones de robustez publicados en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Russ0114/XOver-Retriever
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio de código: https://github.com/zwanah/XOver
- Benchmark MOsmNL: https://github.com/zwanah/XOver/tree/main/dataset
- Selección de exemplars: https://github.com/zwanah/XOver/tree/main/pipeline/c2_retrieval
- Código de retrieval de la demo: https://github.com/zwanah/XOver/blob/main/demo/xover_demo/retrieval.py
