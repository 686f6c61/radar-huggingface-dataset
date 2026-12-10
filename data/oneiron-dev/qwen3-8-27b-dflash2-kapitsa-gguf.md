# oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF

## Resumen

Qwen3.8-27B-DFlash2-Kapitsa-GGUF es un modelo borrador (draft model) en formato GGUF pensado para decodificacion especulativa con llama.cpp sobre el modelo objetivo Qwen/Qwen3.8-27B. Lo publica oneiron-dev, la organizacion de Oneiron, y deriva de una cadena de modelos de la comunidad: el draft DFlash2 de incoai y su variante Kapitsa de nace-ai. No es un modelo conversacional autonomo, sino un acelerador de inferencia: se carga junto al modelo objetivo y propone bloques de tokens que el modelo grande verifica en paralelo.

El modelo resuelve el problema del throughput en decodificacion de un solo usuario en GPU local. Segun las mediciones del autor en una RTX 4090 con llama.cpp upstream, el uso del draft eleva la generacion de 47,96 tok/s (objetivo solo) a 129,67 tok/s con la cuantizacion Q8_0, un factor de 2,698x, con una longitud media de aceptacion de 4,36 tokens por paso de verificacion y un pico de 20.682 MiB de VRAM incluyendo el objetivo Q4_K_M y cache KV q8_0.

Aunque la ficha del modelo base habla de 27B, el dato real de parametros del artefacto publicado es de 1.924.404.480 parametros (unos 1,92B), coherente con un draft pequeno que comparte embeddings y lm_head con el objetivo. El repositorio ocupa 3,2 GB y contiene dos cuantizaciones: Q8_0 y Q4_K_M. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo borrador para decodificacion especulativa DFlash2 con block_size=16) |
| Parametros totales | 1.924.404.480 (aprox. 1,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma independiente; las pruebas se ejecutaron con -c 4096 |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es una conversion GGUF del modelo nace-ai/Qwen3.8-27B-DFlash2-Kapitsa, que a su vez deriva de incoai/Qwen3.8-27B-DFlash2 y, en ultima instancia, de Qwen/Qwen3.8-27B. Se trata de un draft model para decodificacion especulativa basada en bloques paralelos (DFlash2) con block_size=16: el borrador genera un bloque de hasta 16 tokens candidatos y el modelo objetivo los verifica en una sola pasada. Comparte los embeddings y la lm_head del modelo objetivo, lo que reduce el coste de memoria y mantiene alineado el espacio de vocabulario.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo fases de RLHF o DPO. La model card solo documenta el proceso de conversion, verificacion y medicion por parte de Oneiron. La innovacion practica es la integracion en llama.cpp upstream (build b12377 o superior) mediante el tipo de especulacion `draft-dflash2`, sin necesidad de parches ni cambios en el cliente. La verificacion multirfila puede alterar argmax en empates cercanos bajo cuantizacion; el autor reporta 0 divergencias con margen de logit superior a 0,50 en las 80 peticiones de la prueba.

## Capacidades

- Aceleracion de decodificacion especulativa: propone bloques de hasta 16 tokens que el objetivo Qwen3.8-27B verifica en paralelo.
- Generacion de texto delegada: no produce respuestas finales por si mismo, sino candidatos que el modelo objetivo acepta o rechaza.
- Soporte de sampling greedy y probabilistico (con `--spec-draft-sampling probabilistic`).
- Compatibilidad con llama.cpp upstream desde b12377 mediante `--spec-type draft-dflash2`.
- Integracion con llama-server y endpoints compatibles (`endpoints_compatible`).
- Rendimiento medido en cargas de coding, matematicas, razonamiento, extraccion, humanidades, roleplay, stem y writing.
- Capacidades multilingues: solo se declara ingles (en).
- No dispone de vision, audio ni modo thinking propio; hereda el comportamiento del modelo objetivo.

## Casos de uso

- Asistencia de codigo en local: con una RTX 4090 y el objetivo Q4_K_M, el draft permite alcanzar unos 129 tok/s en tareas de coding (2,564x frente a decodificacion plana), lo que hace viable un asistente de autocompletado interactivo en una sola GPU.
- Razonamiento matematico interactivo: la categoria math alcanza 3,638x de aceleracion con longitud de aceptacion de 5,95, adecuada para sesiones de resolucion paso a paso donde la latencia percibida importa.
- Extraccion de datos estructurados: la categoria extraction logra 3,631x, lo que permite procesar lotes de documentos con un unico usuario y latencia baja.
- Chat y roleplay local: con 2,455x en roleplay y 2,128x en humanidades, el modelo acelera conversaciones multi-turno en equipos de consumo sin renunciar al objetivo de 27B.
- Despliegue en estaciones de trabajo con 24 GB: el pico medido de 20.682 MiB con cache KV q8_0 y contexto 4096 deja margen para usar el objetivo cuantizado en una RTX 4090.
- Evaluacion de pipelines de inferencia: sirve como referencia para medir el impacto de la decodificacion especulativa frente a `ngram-mod` (2,416x) o MTP (2,168x) en un mismo servidor.
- Prototipado de agentes con llama-server: la compatibilidad con endpoints permite integrarlo en servicios existentes sin modificar el cliente.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con llama.cpp upstream, 80 peticiones (question.jsonl), decodificacion greedy, un usuario, `-c 4096` y cache KV q8_0:

| Configuracion | tok/s ponderados | vs plano | Longitud de aceptacion |
|---|---:|---:|---:|
| Objetivo solo (dos ejecuciones en frio) | 47,96 | baseline | — |
| `ngram-mod` | 53,57 | 1,117x | — |
| Unsloth MTP | 103,97 | 2,168x | 3,11 |
| IncoAI DFlash2 | 125,46 | 2,616x | 3,99 |
| Kapitsa DFlash2 Q4_K_M (draft corto) | 126,08 | 2,621x | 3,91 |
| Kapitsa DFlash2 Q4_K_M | 128,80 | 2,680x | 4,35 |
| Kapitsa DFlash2 Q8_0 | 129,67 | 2,698x | 4,36 |

Desglose por categoria para Kapitsa DFlash2 Q8_0:

| Categoria | vs plano | Longitud de aceptacion |
|---|---:|---:|
| coding | 2,564x | 4,11 |
| extraction | 3,631x | 5,91 |
| humanities | 2,128x | 3,40 |
| math | 3,638x | 5,95 |
| reasoning | 3,183x | 5,32 |
| roleplay | 2,455x | 3,96 |
| stem | 2,208x | 3,55 |
| writing | 2,672x | 4,27 |

## Requisitos de hardware

- VRAM pico medida: 20.682 MiB con objetivo Qwen3.8-27B-UD-Q4_K_M, draft Q8_0 y cache KV q8_0 a contexto 4096.
- GPU recomendada: RTX 4090 (24 GB) para el objetivo de 27B cuantizado; tarjetas mas pequenas pueden alojar objetivos de 2B segun el autor.
- Cabe en GPU de consumo: si, en RTX 4090 con el objetivo Q4_K_M; en GPUs de menor VRAM solo con objetivos mas pequenos.
- Despliegue: llama.cpp upstream b12377 o superior mediante llama-server; requiere `-md` para el draft y `--spec-type draft-dflash2`.
- Parametros sugeridos: `-ngl 99 -ngld 99 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-draft-n-max 15 --spec-draft-p-min 0`.
- Concurrencia: para 2-4 slots, usar `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; en batching intenso la decodificacion plana es mas rapida.
- Throughput: 129,67 tok/s en un solo usuario con la configuracion medida; no se publican cifras de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Aceleracion vs plano | Licencia |
|---|---|---:|---:|---|
| Kapitsa DFlash2 Q8_0 (este) | 1,92B | Draft DFlash2, block_size=16 | 2,698x | apache-2.0 |
| IncoAI DFlash2 | no disponible | Draft DFlash2 | 2,616x | no disponible |
| Unsloth MTP | no disponible | Multi-token prediction | 2,168x | no disponible |
| `ngram-mod` (llama.cpp) | n/a | Especulacion por n-gramas | 1,117x | MIT (llama.cpp) |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo Qwen3.8-27B cargado no genera respuestas utiles.
- Alta concurrencia: con batching intenso, la decodificacion plana supera al esquema especulativo; hay que ajustar `--spec-draft-n-max` y flags de cache.
- Empates cercanos en greedy: la verificacion multirfila puede invertir argmax en empates proximos bajo cuantizacion; el autor reporta 0 divergencias con margen superior a 0,50, pero el riesgo existe en otros dominios.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta medido.
- Contexto: las pruebas se limitan a 4096 tokens; no hay datos sobre ventanas mayores.
- Dependencia de version: requiere llama.cpp b12377 o superior; versiones anteriores no soportan `--spec-type draft-dflash2`.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos de la cadena (Qwen, incoai, nace-ai).
- Los datos de rendimiento provienen de un unico entorno (RTX 4090, un usuario) y no deben extrapolarse sin medir.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Draft intermedio: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Draft Kapitsa: https://huggingface.co/nace-ai/Qwen3.8-27B-DFlash2-Kapitsa
- Objetivo cuantizado: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Organizacion: https://oneiron.dev
- Contacto: contact@oneiron.dev
