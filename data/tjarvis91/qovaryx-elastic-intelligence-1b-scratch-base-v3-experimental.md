# tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental

## Resumen

Qovaryx Elastic Intelligence 1B scratch base v3 es un modelo de investigación experimental publicado por el usuario tjarvis91 (JE Horizon) en Hugging Face. No es un modelo entrenado: se trata de una plantilla de arquitectura con pesos inicializados aleatoriamente, pensada para que terceros la entrenen desde cero. La model card lo declara explícitamente: "estos son pesos de partida aleatorios, no generan texto útil" y "no se ha entrenado esta arquitectura".

La propuesta técnica es una arquitectura modular "elástica" de 1.000.457.166 parámetros distribuidos en tres decodificadores causales de tamaño desigual (un núcleo de razonamiento de 602,9M y dos especialistas de 269,5M y 125,3M), conectados mediante cinco aristas de acoplamiento de bajo rango con compuerta. El modelo define nueve modos de ejecución que activan subconjuntos fijos de componentes y aristas, de modo que una petición puede ejecutar desde el 12,5 % hasta el 99,8 % de los pesos.

Es relevante ahora como objeto de estudio de diseños modulares y de ejecución selectiva de subconjuntos, no como modelo de producción: no hay benchmarks, no hay entrenamiento y la propia model card evita cualquier afirmación de calidad, velocidad o eficiencia. La licencia es Apache-2.0 con requisito de atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only modular; tres decodificadores causales independientes con embeddings de tokens propios y convención RoPE compartida |
| Parámetros totales | 1.000.457.166 |
| Parámetros activos | No es MoE; ejecución selectiva por modos: de 125.264.640 (12,5 %) a 998.408.453 (99,8 %) según el modo |
| Longitud de contexto | 4.096 posiciones (convención rotary compartida) |
| Tipos de cuantización | No disponible (pesos publicados en float32; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 con atribución |
| Formato de pesos | safetensors (un único `model.safetensors`, float32, 4,0 GB) |

Desglose de componentes:

| Componente | Rol | Capas x ancho | Cabezas / KV heads | Parámetros |
|---|---|---|---:|---:|
| `core` | base de razonamiento | 22 x 1536 | 24 / 8 | 602.869.248 |
| `spec_a` | especialista | 21 x 1024 | 16 / 4 | 269.528.064 |
| `spec_b` | especialista | 16 x 768 | 12 / 4 | 125.264.640 |
| 5 aristas conectoras | residual con compuerta, rango 64 | — | — | 746.501 |
| Router (candidato) | puntuador de ruta solo por prompt | — | — | 2.048.713 |
| Total | | | | 1.000.457.166 |

## Arquitectura y entrenamiento

La arquitectura consta de tres decodificadores causales de tamaño fijo y desigual, cada uno con su propio embedding de tokens reutilizado como cabeza de salida, de forma que cada componente puede ejecutarse por separado. Los tres comparten un tokenizador de 32.000 entradas y la misma convención de posición rotary con 4.096 posiciones. Las aristas conectoras mapean el último estado oculto de un componente al de otro de anchura distinta mediante una transformación de bajo rango con compuerta: `m = U * silu(D * LayerNorm(h_source))`, `h_target <- h_target + sigmoid(a) * m`. La matriz `U` se inicializa a cero, por lo que una arista sin entrenar no aporta nada (no-op exacto al inicio). Existen aristas de cada especialista hacia el núcleo en dos puntos (estado final y entrada del bloque 11) y de `spec_a` hacia `spec_b` (bloque 8).

No hay entrenamiento: los pesos son inicializaciones aleatorias reproducibles de forma bit-exacta a partir de la semilla 20261211, y el script `init_weights.py --check` regenera los pesos y compara el SHA-256. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO. La "elasticidad" se implementa como participación de componentes (anchura) y profundidad de conexión (ninguna, estado final, capa intermedia o todas las aristas disponibles); no hay capas "slimmable" ni salida temprana. La ejecución selectiva está implementada y verificada: los componentes no seleccionados no se invocan, y se rechazan planes que nombren partes desconocidas o aristas cuya fuente no se ejecute.

## Capacidades

- Generación de texto: la arquitectura es decoder-only y la pipeline declarada es `text-generation`, pero con pesos aleatorios no produce texto coherente.
- Extracción de características: etiquetada como `feature-extraction` en los tags.
- Conversacional: etiquetada como `conversational` en los tags, sin entrenamiento que lo respalde.
- Ejecución selectiva de subconjuntos: nueve modos predefinidos y paso de subconjuntos propios mediante `active_components` y `active_edges`.
- Contabilidad de parámetros por petición: cada salida incluye `P_catalog`, `P_request` y `P_eval` en `out.trace`.
- Rechazo de planes inválidos: validación de componentes y aristas antes de ejecutar.
- Router candidato de puntuación de ruta solo por prompt (2.048.713 parámetros), incluido en el recuento pero sin entrenar.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento; no hay evidencia de capacidades multilingües más allá del inglés declarado.

## Casos de uso

- Investigación sobre arquitecturas modulares: sirve como banco de pruebas para estudiar cómo se comportan conectores de bajo rango entre subredes de distinta anchura durante el preentrenamiento, partiendo de una base reproducible por semilla.
- Estudio de ejecución selectiva de subconjuntos: los nueve modos permiten medir empíricamente qué componentes se invocan y contabilizar parámetros ejecutados por petición, útil para investigar enrutamiento condicionado por prompt.
- Reproducibilidad de inicializaciones: el script de verificación con SHA-256 y la semilla fija permiten replicar exactamente el estado inicial en experimentos comparativos entre grupos de investigación.
- Docencia de arquitecturas transformer: los tres decodificadores con anchuras y cabezas distintas, junto con las comprobaciones de mecánica (`verify_base.py`, 25 comprobaciones en CPU con unos 8 GB de memoria), sirven para ilustrar atención multi-cabeza con KV heads agrupadas y conexiones entre anchuras.
- Base para preentrenamiento propio: un equipo con presupuesto de cómputo puede partir de esta plantilla y entrenar los componentes por separado o en conjunto, ajustando tamaños en `config.json` según su evidencia.
- Evaluación de routers: el router candidato de 2M de parámetros permite experimentar con puntuación de ruta solo por prompt antes de integrarlo en un pipeline de inferencia selectiva.
- Pruebas de integración de código personalizado: al requerir `trust_remote_code=True`, es útil para validar flujos de carga segura y auditoría de `modeling_elastic_intelligence.py` en entornos de I+D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se hace ninguna afirmación de calidad, velocidad o eficiencia, y que los pesos son aleatorios y no generan texto útil.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en float32 y ocupan 4,0 GB; cargar el modelo en float32 requiere aproximadamente 4 GB de VRAM más memoria para activaciones y KV cache. No se documentan versiones cuantizadas.
- Memoria para verificación: `verify_base.py` ejecuta 25 comprobaciones de mecánica en CPU con unos 8 GB de memoria.
- GPU recomendadas: no disponible; al ser un modelo sin entrenar y sin benchmarks, no hay recomendaciones del autor. Por tamaño, cabría en GPUs de consumo con al menos 8 GB de VRAM en float32, aunque no hay datos de rendimiento que lo confirmen.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay validación publicada.
- Opciones de despliegue: carga mediante `transformers` (probado con 4.45.0 y 5.27.1) con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El pipeline declara `inference: false`.
- Latencia y throughput: no disponible. La contabilidad de parámetros ejecutados es un recuento de pesos tocados, no una medida de tiempo, memoria o energía, y cargar el modelo carga los 4,0 GB completos sea cual sea el modo invocado.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (plantillas modulares sin entrenar con ejecución selectiva de subconjuntos). Como referencia de tamaño, un transformer decoder-only denso de ~1B parámetros comparte orden de magnitud de pesos, pero no la arquitectura de tres componentes ni los modos de ejecución.

## Limitaciones y advertencias

- Pesos aleatorios sin entrenar: el modelo no genera texto útil y no debe usarse en producción ni en evaluaciones de calidad.
- Sin evidencia empírica: no se conoce cómo aprende la arquitectura ni si los conectores aportan ventaja; la model card lo declara explícitamente.
- Tamaños de componentes son elecciones contables para acercarse a 1B, no resultado de una búsqueda de capacidad; el autor invita a cambiarlos en `config.json`.
- Código personalizado: la carga requiere `trust_remote_code=True`; es imprescindible auditar `modeling_elastic_intelligence.py` antes de ejecutarlo.
- Idiomas: solo se declara inglés; no hay soporte multilingüe documentado.
- Contexto limitado a 4.096 posiciones.
- Sin datos de sesgos ni de alucinación, al no haber entrenamiento ni evaluación.
- Licencia Apache-2.0 con requisito de atribución adicional: conviene revisar la sección de atribución de la model card antes de uso comercial o derivado.
- El router candidato está incluido en el recuento de parámetros pero no entrenado; su comportamiento es el de una inicialización aleatoria.
- La contabilidad de parámetros ejecutados no implica ahorro real de memoria: el modelo completo se carga siempre.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- Código de modelado: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental/blob/main/modeling_elastic_intelligence.py
- Script de verificación: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental/blob/main/verify_base.py
- Script de inicialización de pesos: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental/blob/main/init_weights.py
- Paper de referencia citado (Chinchilla, arXiv:2203.15556): https://arxiv.org/abs/2203.15556
- Paper de referencia citado (arXiv:2502.02737): https://arxiv.org/abs/2502.02737
