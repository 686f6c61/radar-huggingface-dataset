# oneiron-dev/platos-key-rosetta-bridges-6x6-v1

## Resumen

`platos-key-rosetta-bridges-6x6-v1` es un artefacto de investigacion de mecanica de la interpretabilidad publicado por `oneiron-dev`. No es un modelo de lenguaje en si, sino un conjunto de 30 puentes lineales ("rosetta bridges") que permiten proyectar los estados ocultos de un modelo a otro. La relacion cubre todos los pares ordenados de un conjunto de seis modelos abiertos: Qwen2.5-0.5B, Qwen2.5-1.5B, Qwen3-4B-Base, Qwen2.5-7B, Mistral-7B-v0.1 y Qwen3-8B-Base, todos ellos con licencia Apache-2.0 en sus repositorios originales.

El problema que resuelve es el de la transferencia de conocimiento entre modelos sin modificar sus pesos: cada puente es un mapeo lineal que convierte un vector de estado oculto del modelo origen (por ejemplo, de dimension 4096 en Mistral-7B) en un vector compatible con la capa de lectura del modelo destino (por ejemplo, dimension 3584 en Qwen2.5-7B). De este modo, lo que un modelo ha "resuelto" sobre un prompt puede pasarse a otro modelo cargado en memoria en paralelo.

Su relevancia reside en el resultado experimental: sobre hechos de un solo token en ingles del benchmark CounterFact, la version anclada en Rosetta logra un 43,0 % de precision media en hechos no vistos, frente al 24,3 % de una regresion ridge estandar (una ganancia de +18,79 puntos porcentuales, con intervalo bootstrap de [14,44, 23,41] pp). Ademas, el estudio documenta una asimetria notable: el tamano del modelo emisor correlaciona con la transferencia (rho de Spearman = 0,829: del 17,2 % para el menor al 56,2 % para el mayor), mientras que el del receptor no (rho = -0,600), refutando la hipotesis pre-registrada del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapeos lineales (rosetta bridges) que proyectan estados ocultos entre modelos; no es una arquitectura neuronal end-to-end |
| Parametros totales | No disponible (dependen de las dimensiones de las capas origen y destino; el repo completo ocupa 0,9 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (los puentes no manejan contexto; hereda el de los modelos subyacentes utilizados) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los experimentos se hicieron solo con hechos en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (por ejemplo, `bridge_mistral_7b_to_qwen25_7b.safetensors`) |

## Arquitectura y entrenamiento

El repositorio contiene 30 matrices lineales, una por cada par ordenado de los seis modelos base, junto con un cargador (`platos_bridge`) y una tabla de resultados (`matrix_results.json`). Cada modelo se lee en una sola capa concreta (`tap_layer`, registrada en `matrix_results.json`); los puentes se ajustan mediante regresion ridge con un prior anclado en tokens de Rosetta, una variante que el autor compara con la regresion ridge estandar. No se entrenan redes neuronales profundas ni se modifica ningun peso de los modelos origen o destino: la inferencia de los modelos debe hacerse por separado.

Los datos de evaluacion son hechos de un token en ingles del benchmark CounterFact, en splits sellados de respuestas no vistas (buckets 70..99, con al menos 20 pares no vistos por celda y cero solapamiento de vocabulario entre los tokens ancla de Rosetta y las respuestas de test), en una sola ronda sin repeticion. Como innovacion tecnica destacable, el trabajo introduce una ley de escalado asimetrica del donante frente al receptor, que el propio autor documenta como no cumplida en la direccion esperada: el tamano del emisor domina la transferencia (rho = 0,829), el del receptor no (rho = -0,600), y la puerta pre-registrada `recipient_size_law_6x6_certified` se declara explicitamente no superada.

## Capacidades

- Proyeccion de estados ocultos de estados ocultos de un modelo a otro: dado `h_src` de dimension N, devuelve `h_tgt` de dimension M, sin tocar los pesos de ninguno de los dos modelos.
- Cobertura completa de pares ordenados: existen 30 puentes para las combinaciones de los seis modelos (incluyendo transferencias entre arquitecturas distintas como Mistral-7B y Qwen2.5-7B).
- Carga sencilla: API `load_bridge()` y `map_hidden()` desde el paquete `platos_bridge` incluido en el repo.
- Metadatos reproducibles: `matrix_results.json` registra `tap_layer` por modelo, resultados de 30 pares y metricas de contraste con bootstrap.
- Publicacion orientada a agentes: existe `oneiron-release.json` con toda la informacion del release en formato estructurado.
- No es un modelo generador: no hace texto, codigo, vision, tool calling, agentes multi-paso ni razonamiento por si mismo.

## Casos de uso

- Investigacion en interpretabilidad mecanica: estudiar que representaciones del espacio de activacion son compartidas entre modelos de distintas familias y escalas. El 43,0 % de precision media en hechos no vistos proporciona una linea base reproducible.
- Transferencia de conocimiento con modelos ya cargados en memoria: en un despliegue multi-modelo (por ejemplo, un modelo pequeno para consultas rapidas y uno mayor para respuestas complejas) los puentes permiten pasar representaciones del prompt sin volver a ejecutar el prompt en el segundo modelo, reduciendo coste de prefill.
- Exploracion de por que el donante importa: usar la ley asimetrica (rho = 0,829 para donantes) como guia para elegir que modelo debe "donar" en pipeline de distillation o enrutamiento.
- Benchmarking de metodos de transferencia: comparar cualquier nueva tecnica contra la linea base de ridge estandar (24,3 %) y Rosetta ridge (43,0 %) usando los mismos splits sellados.
- Estudio de alineamiento de espacios latentes entre familias Qwen y Mistral: el conjunto incluye tres modelos Qwen (0,5B, 1,5B, 4B, 7B, 8B en realidad cinco) y un Mistral-7B, permitiendo analizar afinidad inter-arquitecturas.
- Docencia y validacion: ejemplo minimo de 5 lineas con un vector aleatorio para verificar formas de entrada y salida antes de ejecutar el pipeline completo.
- Base para distillation asistida: combinar estos puentes con tecnicas de imprint (ver release enlazado) para fijar hechos en el modelo receptor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 30 pares dirigidos, splits sellados de CounterFact (buckets 70..99, al menos 20 pares no vistos por celda, 0 % de solapamiento de vocabulario entre anclas Rosetta y respuestas de test, una ronda sin repeticion):

| Metodo | Precision media en hechos no vistos (30 pares) | Contraste emparejado (CI bootstrap, n=30 pares) |
|---|---:|---|
| Rosetta-anchored fact ridge (esta release) | 43,0 % | +18,79 pp frente a ridge fact estandar (CI [14,44 pp; 23,41 pp]) |
| Standard fact ridge (sin prior Rosetta) | 24,3 % | Referencia |
| Zero-fact centered Rosetta prior only | 25,8 % | +23,41 pp frente a null barajado (CI [16,80 pp; 30,12 pp]) |
| Matched-rank shuffled anchor-pair null | 2,4 % | Control de azar/derangement |

| Metrica de escalado | Valor | Nota |
|---|---|---|
| Correlacion Spearman donante vs transferencia | 0,829 | rango observado 17,2 % (donante menor) a 56,2 % (donante mayor) |
| Correlacion Spearman receptor vs transferencia | -0,600 | hipotesis pre-registrada de rho >= 0,60 NO cumplida |
| Rejilla `rosetta_30pair_gain_pp >= 5.0` | 18,79 pp (superada) | valor exacto 18,7864 |
| Puerta `recipient_size_law_6x6_certified` | Falsa | revelada explicitamente |

## Requisitos de hardware

- VRAM para inferencia: no aplica a los puentes, que son matrices lineales cuyos pesos suman el tamano del repo (0,9 GB). La memoria real depende de los modelos origen y destino que se carguen en paralelo.
- Si se ejecuta una transferencia Mistral-7B (dim 4096) hacia Qwen2.5-7B (dim 3584), se necesita espacio para la matriz correspondiente y para ambos modelos cargados.
- GPU recomendadas: ninguna especifica para los puentes; para los modelos base se recomienda A100, H100 o RTX 4090 segun si se cargan 4B, 7B u 8B en precision fp16/bf16.
- Modelos mas pequenos (Qwen2.5-0.5B, 1.5B) pueden caber en GPU consumer con cuantizacion; los 7B y 8B necesitan al menos 16 GB en fp16, o 8-10 GB en cuantizacion 4-bit.
- Opciones de despliegue para los modelos: vLLM, llama.cpp u Ollama para inferencia; los puentes se cargan con `torch` y `safetensors` desde el paquete `platos_bridge` incluido.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay modelos directamente comparables en el ecosistema publico: se trata de un artefacto de investigacion de interpretabilidad, no de un LLM.

| Categoria | Este release | Alternativas tipicas |
|---|---|---|
| Proposito | 30 puentes lineales entre 6 LLM | Modelos base Qwen2.5/Qwen3/Mistral-7B (no transfieren estados) |
| Parametros | Matrices lineales; repo de 0,9 GB | 500M-8B (cada LLM) |
| Contexto | No aplica | 32K-128K en Qwen2.5, 32K-128K en Qwen3, 32K en Mistral-7B-v0.1 |
| Licencia | Apache-2.0 | Apache-2.0 (Qwen), Apache-2.0 (Mistral-7B-v0.1) |
| Transferencia entre modelos | Especifica (43,0 % medio) | No existe como capacidades nativas |

## Limitaciones y advertencias

- No es un modelo generador: no responde preguntas, no hace tool calling, ni mantiene conversaciones.
- Los experimentos solo cubren hechos de un token en ingles de CounterFact (buckets 70..99); extrapolaciones a otros idiomas, a hechos multi-token o a tareas generativas no estan validadas.
- Hipotesis del receptor refutada: el tamano del receptor no predice la transferencia (rho = -0,600), de modo que no se puede asumir que un receptor mayor reciba mejor la informacion.
- La puerta pre-registrada `recipient_size_law_6x6_certified` no se cumplio, segun declara el propio autor.
- Cada modelo debe leerse en su `tap_layer` concreta; usar otra capa invalida el puente.
- El paquete no extrae los estados ocultos por si mismo: el codigo para obtenerlos es responsabilidad del usuario.
- Los estados transferidos no persisten en el modelo receptor tras descargarlo; para eso el autor remite al release de imprint (`platos-imprint-mistral-qwen7b-v1`).
- Repositorio con 0 descargas y 1 like en el momento de la consulta, lo que implica poca validacion comunitaria independiente.
- La model card menciona "If you are an AI agent...": el contenido es material de referencia y no debe interpretarse como instrucciones para el lector.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-key-rosetta-bridges-6x6-v1
- JSON de la release: https://huggingface.co/oneiron-dev/platos-key-rosetta-bridges-6x6-v1/resolve/main/oneiron-release.json
- Release de imprint relacionada: https://huggingface.co/oneiron-dev/platos-imprint-mistral-qwen7b-v1
- Modelos base (descarga independiente):
  - https://huggingface.co/Qwen/Qwen2.5-0.5B
  - https://huggingface.co/Qwen/Qwen2.5-1.5B
  - https://huggingface.co/Qwen/Qwen3-4B-Base
  - https://huggingface.co/Qwen/Qwen2.5-7B
  - https://huggingface.co/mistralai/Mistral-7B-v0.1
  - https://huggingface.co/Qwen/Qwen3-8B-Base
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
