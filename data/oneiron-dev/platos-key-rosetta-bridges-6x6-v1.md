# oneiron-dev/platos-key-rosetta-bridges-6x6-v1

## Resumen

`platos-key-rosetta-bridges-6x6-v1` es un artefacto de investigación en interpretabilidad mecanicista publicado por Oneiron (oneiron.dev) que contiene 30 puentes lineales dirigidos ("Rosetta bridges") entre los estados ocultos de seis modelos base Apache-2.0: Qwen2.5-0.5B, Qwen2.5-1.5B, Qwen3-4B-Base, Qwen2.5-7B, Mistral-7B-v0.1 y Qwen3-8B-Base. Cada puente es una transformación lineal que proyecta una activación del modelo donante al espacio de representación del modelo receptor, permitiendo transferir hechos sin reentrenar pesos.

El objetivo del release es medir si la escala del donante o la del receptor gobierna la transferibilidad de conocimiento en una matriz completa de 6x6 pares dirigidos sobre CounterFact. El resultado principal es que la escala del donante correlaciona fuertemente con la transferencia (Spearman rho = 0.829), mientras que la escala del receptor no escala de forma monótona (rho = -0.600), invalidando la hipótesis pre-registrada por el autor.

No es un modelo de lenguaje desplegable para generación de texto, sino un conjunto de pesos de puentes (0.9 GB en total) acompañado de una matriz de resultados experimentales y un script de inferencia (`platos_bridge.py`). Es relevante para investigadores en interpretabilidad, edición de conocimiento y transferencia entre modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puentes lineales (ridge con prior Rosetta) entre estados ocultos de transformers; no es un modelo generativo |
| Parametros totales | No disponible (30 puentes lineales; el repo ocupa 0.9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base usado en cada puente) |
| Tipos de cuantizacion | No disponible (los puentes se distribuyen en safetensors) |
| Idiomas soportados | No disponible (los experimentos se hicieron con prompts en inglés de CounterFact) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (p. ej. `bridge_mistral_7b_to_qwen25_7b.safetensors`) |

## Arquitectura y entrenamiento

El release no entrena un modelo nuevo, sino que ajusta 30 transformaciones lineales (una por cada par ordenado donante -> receptor) sobre activaciones ocultas extraídas de una única capa tardía (`tap_layer`) de cada modelo base. El ajuste es una regresión ridge con un prior denominado Rosetta, que ancla tokens de vocabulario compartido entre modelos para estabilizar la proyección. Las dimensiones de entrada y salida varían según el par: por ejemplo, el puente Mistral-7B -> Qwen2.5-7B mapea vectores de 4096 dimensiones a 3584.

La evaluación se realizó sobre particiones de test de CounterFact con respuestas no vistas (buckets 70..99, al menos 20 pares no vistos por celda, sin solapamiento de vocabulario entre los tokens ancla de Rosetta y las respuestas de test). Se trata de una única ronda sin repetición, con intervalos de confianza bootstrap emparejados sobre los 30 pares dirigidos. El entrenamiento completo se ejecutó en una sola RTX 4090 (run `PK-R2-03b-rosetta-size-law-6model-matrix`).

## Capacidades

- Proyección lineal de estados ocultos de un modelo donante al espacio de representación de un modelo receptor.
- Transferencia de hechos (knowledge transfer) entre modelos de distinto tamaño y familia sin reentrenar pesos.
- Evaluación de leyes de escala en transferencia cross-model (matriz 6x6 completa de 30 pares dirigidos).
- Script de inferencia `platos_bridge.py` con funciones `load_bridge` y `map_hidden`.
- No es un modelo de generación de texto: no tiene capacidades de chat, razonamiento, código, visión, tool calling ni agentes.
- No soporta etiquetas think ni modos de razonamiento extendido.
- Los experimentos documentados son en inglés y con prompts de un solo token (single-token CounterFact).

## Casos de uso

- Investigación en interpretabilidad mecanicista: analizar cómo se representan hechos en capas tardías de modelos de 0.5B a 8B y comparar geometrías de representación entre familias (Qwen vs Mistral).
- Estudio de leyes de escala en transferencia cross-model: reproducir o extender la matriz 6x6 para validar que el tamaño del donante (rho = 0.829) pesa más que el del receptor (rho = -0.600).
- Edición de conocimiento sin reentrenamiento: usar un puente para inyectar hechos de un modelo grande en uno pequeño en tiempo de inferencia, modificando activaciones en lugar de pesos.
- Auditoría de representaciones: comparar qué hechos sobreviven a la proyección lineal entre modelos de distinta escala y familia, útil para estudiar sesgos y cobertura factual.
- Baseline para métodos de weight imprinting: el propio autor referencia `platos-imprint-mistral-qwen7b-v1` como alternativa con borrado ciego, por lo que estos puentes sirven de comparación.
- Prototipado de pipelines de transferencia en un solo equipo: todo el flujo (extracción de activaciones, ajuste ridge, evaluación) cabe en una RTX 4090, lo que permite experimentar sin clúster.
- Docencia y reproducción de experimentos: el release incluye `matrix_results.json` y código mínimo para mapear un vector de 4096 a 3584 dimensiones, adecuado para demostrar conceptos de representación distribuida.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre CounterFact (respuestas no vistas, buckets 70..99, n=30 pares dirigidos):

| Metodo | Precision media en 30 pares | Contraste emparejado (IC bootstrap, n=30) |
|---|---:|---|
| Rosetta-anchored fact ridge (este release) | 43.0% | +18.79 pp vs standard fact ridge (IC [14.44%, 23.41%]) |
| Standard fact ridge (sin prior Rosetta) | 24.3% | Referencia baseline |
| Zero-fact centered Rosetta prior only | 25.8% | +23.41 pp vs null aleatorio (IC [16.80%, 30.12%]) |
| Matched-rank shuffled anchor-pair null | 2.4% | Control de azar / derangement |

Rendimiento por modelo (media como donante y como receptor):

| Modelo | Escala | Media como donante (5 destinos) | Media como receptor (5 donantes) |
|---|---:|---:|---:|
| Qwen/Qwen2.5-0.5B | 0.5B | 17.2% | 43.4% |
| Qwen/Qwen2.5-1.5B | 1.5B | 38.9% | 52.6% |
| Qwen/Qwen3-4B-Base | 4B | 50.3% | 48.1% |
| Qwen/Qwen2.5-7B | 7B | 41.2% | 39.1% |
| mistralai/Mistral-7B-v0.1 | 7B | 54.4% | 35.4% |
| Qwen/Qwen3-8B-Base | 8B | 56.2% | 39.7% |

Leyes de escala reportadas: Spearman rho = 0.829 para tamaño del donante (span 39.09 pp, de 17.2% a 56.2%); Spearman rho = -0.600 para tamaño del receptor (span 17.19 pp, ratio receptor/donante 0.44x). La puerta pre-registrada `recipient_size_law_6x6_certified` resultó `false`.

## Requisitos de hardware

- Inferencia de un puente: trivial. Un puente lineal mapea vectores de 4096 a 3584 dimensiones; cabe en cualquier GPU consumer y en CPU.
- Extracción de activaciones del modelo base: depende del modelo donante/receptor. Qwen2.5-0.5B (1.5B) cabe en GPUs consumer de 8-12 GB en fp16; Mistral-7B y Qwen2.5-7B requieren ~14-16 GB en fp16 o ~5-6 GB en 4 bits; Qwen3-8B-Base ronda los 16 GB en fp16.
- GPU recomendadas: RTX 4090 (el autor completó toda la matriz 6x6 en una sola RTX 4090). Para reproducir con modelos de 7B-8B en fp16 también sirven A100, H100 o L40S.
- Cabe en GPU consumer: sí, para los modelos base pequeños (0.5B-1.5B) en cualquier RTX; los de 7B-8B en cuantización de 4 bits caben en RTX 3060/4060 de 8-12 GB.
- Opciones de despliegue: no es un modelo servible con vLLM, llama.cpp, Ollama o TGI. El uso es mediante Python (`platos_bridge.py`) sobre activaciones extraídas con Hugging Face Transformers.
- Latencia y throughput: no disponibles. El cuello de botella es la extracción de activaciones del modelo base, no la proyección lineal.

## Comparativa con modelos similares

| Aspecto | platos-key-rosetta-bridges-6x6-v1 | platos-imprint-mistral-qwen7b-v1 | Standard fact ridge (baseline) |
|---|---|---|---|
| Tipo | 30 puentes lineales dirigidos entre 6 modelos | Weight imprinting donante-OFF con borrado ciego | Regresión ridge sin prior Rosetta |
| Parametros | 30 puentes lineales (0.9 GB repo) | No disponible | No disponible |
| Contexto | Depende del modelo base | Depende del modelo base | Depende del modelo base |
| Precisión reportada | 43.0% media (30 pares) | No disponible en esta ficha | 24.3% |
| Licencia | Apache-2.0 | No disponible en esta ficha | No aplica |
| Disponibilidad | Hugging Face (oneiron-dev) | Hugging Face (oneiron-dev) | Método de referencia |

No se han identificado otros releases públicos directamente comparables en la información disponible; la alternativa más cercana es el release hermano de weight imprinting del mismo autor.

## Limitaciones y advertencias

- Una única capa tardía por modelo (`tap_layer`); no se exploran capas intermedias ni múltiples puntos de extracción.
- Evaluación restringida a prompts de un solo token en inglés (CounterFact), una sola ronda y sin repetición; no hay evidencia de generalización a otros idiomas ni a secuencias largas.
- La puerta pre-registrada de ley de escala del receptor no se cumplió (`recipient_size_law_6x6_certified = false`), lo que indica que el resultado es asimétrico y no debe extrapolarse a otros paneles de modelos.
- Son puentes de mapeo de activaciones en vivo, no weight imprinting; no hay borrado ciego del conocimiento en el donante.
- No es un modelo generativo: no debe usarse para chat, código, razonamiento ni tareas de agente.
- Riesgo de alucinación no aplica al puente en sí, pero la transferencia de hechos puede propagar errores del donante al receptor.
- Los datos de sesión del agente investigador están sujetos a licencia comercial separada (contacto: contact@oneiron.dev); revisar términos antes de uso comercial del material de sesión.
- La licencia Apache-2.0 cubre los pesos del puente; el uso de los modelos base subyacentes (Qwen, Mistral) está sujeto a sus propias licencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/platos-key-rosetta-bridges-6x6-v1
- Release hermano (weight imprinting): https://huggingface.co/oneiron-dev/platos-imprint-mistral-qwen7b-v1
- Oneiron: https://oneiron.dev
- Modelos base referenciados:
  - https://huggingface.co/Qwen/Qwen2.5-0.5B
  - https://huggingface.co/Qwen/Qwen2.5-1.5B
  - https://huggingface.co/Qwen/Qwen3-4B-Base
  - https://huggingface.co/Qwen/Qwen2.5-7B
  - https://huggingface.co/mistralai/Mistral-7B-v0.1
  - https://huggingface.co/Qwen/Qwen3-8B-Base
