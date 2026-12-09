# OReOOreoaaaa/karukan-v3.gguf

## Resumen

karukan-v3 (GGUF) es un modelo de lenguaje especializado en conversion kana-kanji (la transcripcion de silabario japones a caracteres kanji) pensado para integrarse en el IME karukan, un motor de entrada para Windows desarrollado por el mismo autor. No se trata de un modelo de proposito general, sino de una herramienta de componente: recibe una secuencia de kana y devuelve la hipotesis de conversion a kanji mas probable. El autor lo publica como pesos GGUF listos para usar dentro de la aplicacion karukan v0.3.0, donde actua como modelo por defecto.

El repositorio incluye dos variantes con roles distintos: un modelo principal ligero (`g6-500-q8_0.gguf`, 94,4 MiB) que realiza la conversion de primera etapa con alta velocidad, y un modelo de reranking selectivo (`t310-1500-q4_k_m.gguf`, 197,2 MiB) que solo se activa cuando la entrada resulta ambigua. El modelo total declarado en safetensors es de 90.450.432 parametros, lo que lo situa en la categoria de modelos muy pequenos, disenados para ejecutarse en CPU con latencia de teclado.

Su relevancia es acotada pero clara: demuestra que un modelo de ~90 M de parametros, cuantizado a Q8_0 y Q4_K_M, puede alcanzar un 72,83 % de coincidencia exacta y un 91,14 % de aceptacion practica en un test ciego de 10.000 casos de conversion, con un reranking selectivo que eleva la exactitud al 75,30 %. La licencia CC BY-SA 4.0 y el soporte exclusivo del japones condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje para generacion de texto; arquitectura base no especificada en la model card) |
| Parametros totales | 90.450.432 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (modelo principal), Q4_K_M (modelo de reranking) |
| Idiomas soportados | japones (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (con `tokenizer.json` compartido) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de transformer, numero de capas, dimensiones de atencion ni mecanismo de atencion). Lo que si se especifica es la organizacion en dos etapas: un modelo principal `g6-500` cuantizado a Q8_0 que resuelve la conversion kana-kanji en primera instancia, y un modelo `t310-1500` cuantizado a Q4_K_M que actua como reranker selectivo. El reranking se dispara solo en conversiones con espacios y bajo umbral de ambiguedad (`rerank_mode = "space"`, `rerank_tau = 1.5`, `rerank_weight = 0.7`), con una tasa de activacion de aproximadamente el 28 % de las entradas.

No se publican datos sobre el volumen de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion arquitectonica mas alla del esquema de dos etapas con reranking condicional. El nombre de los ficheros (`g6-500`, `t310-1500`) sugiere hiperparametros de entrenamiento o de configuracion del motor, pero su significado no se explica en la informacion disponible.

## Capacidades

- Conversion kana-kanji: tarea principal del modelo, orientada a IME japones.
- Generacion de texto condicionada a la entrada de kana, con salida de hipotesis de kanji.
- Reranking selectivo de candidatos en entradas ambiguas mediante el modelo secundario.
- Integracion nativa con karukan v0.3.0 como modelo por defecto, con descarga automatica desde Hugging Face en el primer arranque.
- Soporte de configuracion manual via `config.toml` (modelo principal, modelo ligero y modelo de reranking configurables por separado).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el repositorio).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Entrada de texto japones en Windows: el modelo se usa dentro del IME karukan para convertir kana a kanji mientras el usuario escribe, con latencia compatible con la escritura interactiva gracias a su tamano reducido y cuantizacion Q8_0.
- Correccion de conversiones ambiguas: el reranker `t310-1500` se activa solo en el 28 % de entradas con espacios, mejorando la exactitud sin penalizar el caso comun; util en editores de texto y formularios donde la precision importa.
- Despliegue en equipos sin GPU: los 94,4 MiB del modelo principal y los 197,2 MiB del reranker permiten ejecucion en CPU y en maquinas de bajos recursos, algo relevante para aplicaciones de escritorio.
- Integracion en pipelines de procesamiento de texto japones: normalizacion o generacion de lecturas kanji en herramientas de accesibilidad, subtitulado o indexacion de documentos en japones.
- Prototipado de sistemas IME personalizados: la configuracion por `config.toml` permite sustituir modelo principal, ligero y reranker de forma independiente para experimentar con variantes.
- Evaluacion de tecnicas de reranking selectivo: el esquema de dos etapas con umbral y peso configurables sirve como referencia para investigar reranking condicional en tareas de generacion corta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test ciego `check10k.json` v2.1:

| Configuracion | Exact | Usable | RealErr | Notas |
|---|---:|---:|---:|---|
| `g6-500-q8_0.gguf` solo (n = 10.000) | 72,83 % | 91,14 % | 8,86 % | Modelo principal, primera etapa |
| Reranking selectivo (primeras 2.000 muestras) | 73,70 % → 75,30 % | no disponible | 8,25 % → 7,70 % | +1,60 pt, McNemar p = 0,00111 |

El reranking selectivo mejora la coincidencia exacta en 1,60 puntos y reduce la tasa de error real en 0,55 puntos, con una tasa de activacion del 28 % en conversiones con espacios. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es coherente con la naturaleza especializada del modelo.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo esta pensado para inferencia en CPU. El modelo principal ocupa 94,4 MiB en disco y el reranker 197,2 MiB, por lo que caben en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no se especifican; no requiere GPU dedicada.
- Cabe en cualquier GPU consumer, e incluso en sistemas integrados, dado el tamano del modelo.
- Opciones de despliegue: el uso previsto es a traves de karukan v0.3.0, que descarga y carga los GGUF automaticamente. Al ser formato GGUF, es compatible con runtimes de inferencia GGUF (llama.cpp y derivados), aunque la model card solo documenta la integracion con karukan.
- Latencia y throughput: no disponibles de forma numerica; la model card describe el modelo principal como "rapido" y el reranking como selectivo para no penalizar el caso comun.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karukan-v3 (este modelo) | 90,45 M | no disponible | Conversion kana-kanji para IME | CC BY-SA 4.0 | Hugging Face (GGUF) |
| Modelos de conversion kana-kanji alternativos | no disponible | no disponible | Conversion kana-kanji | no disponible | no disponible |
| LLM de proposito general (p. ej. modelos de ~100 M) | ~100 M | variable | Generacion de texto general | variable | variable |

No se dispone de informacion sobre modelos comparables de la misma categoria (motores de conversion kana-kanji basados en modelos de lenguaje) en la documentacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: no esta disenado para generacion de texto general, razonamiento, codigo ni tareas fuera de la conversion kana-kanji.
- Solo soporta japones; no hay capacidades multilingues documentadas.
- La longitud de contexto no se especifica, lo que impide evaluar su comportamiento en entradas largas.
- Riesgo de alucinacion inherente a la generacion de texto: el 8,86 % de error real en el modelo principal implica conversiones incorrectas en produccion.
- La mejora por reranking se valido sobre las primeras 2.000 muestras del test, no sobre el conjunto completo de 10.000.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente y sin validacion externa independiente.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del test ciego del autor.

## Enlaces

- Hugging Face: https://huggingface.co/OReOOreoaaaa/karukan-v3.gguf
- Repositorio del IME karukan para Windows: https://github.com/0Re0-8192/karukan-windows
- Licencia CC BY-SA 4.0 (japones): https://creativecommons.org/licenses/by-sa/4.0/deed.ja
