# Wrapzii/xenithium-qsa-v3-qwen3.8-27b

## Resumen

Xenithium QSA v3 es un banco de selectores de atencion dispersa consciente de la consulta (query-aware sparse attention, QSA) entrenado para modelos de la clase Qwen3.8-27B, en concreto la familia Swift-1.5 27B. No se trata de un modelo de lenguaje completo, sino de un componente auxiliar de inferencia: un conjunto de tensores de indexado en F32 que permite al motor Xenithium leer unicamente las paginas relevantes de la cache KV cuando el contexto supera los 8K tokens, en lugar de recorrerla entera. El resultado es una decodificacion de contexto largo sensiblemente mas rapida sin reentrenar el modelo base.

El banco esta pensado para modelos con 5.120 dimensiones ocultas, 64 capas y 16 capas de atencion completa (3, 7, ..., 63), operando sobre un pool KV `int8-v4` (K8V4). Lo publica el usuario Wrapzii como fine-tune del indexador v2 de kuraneko1, autor del diseno QSA y de la forja de entrenamiento. La licencia es Apache 2.0 y el repositorio ocupa unos 0,2 GB, con un unico fichero de pesos de aproximadamente 210 MB.

Su relevancia es practica: la atencion dispersa entrenada es una de las vias mas eficientes para sostener ventanas de contexto de 64K-128K con latencia de decodificacion contenida, y este banco mejora de forma medible la recuperacion de informacion frente al banco v1 del mismo autor manteniendo la velocidad de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Banco de indexadores para atencion dispersa query-aware (QSA) sobre transformer denso Qwen3.8-27B |
| Parametros totales | no disponible (banco de indexadores, no modelo generativo; fichero de ~210 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | entrenado en dos etapas a 16K y 64K; evaluado con holdout a 128K |
| Tipos de cuantizacion | tensores de indexado en F32; pool KV asociado `int8-v4` (K8V4) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3.8-27B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`qsa-indexers.safetensors`) |

## Arquitectura y entrenamiento

El banco contiene tensores de indexado F32 para las 16 capas de atencion completa del modelo base. En tiempo de inferencia, el motor Xenithium usa esos indexadores para puntuar paginas de la cache KV y seleccionar solo las que se leen durante la decodificacion cuando el contexto excede los 8K tokens. El pool KV subyacente es `int8-v4`, una representacion K8V4 que reduce el coste de memoria de la cache.

El entrenamiento parte del indexador publico v2 del autor de QSA (repositorio kuraneko1/qsa-indexer-forge, sha 6a6bb0de) y se realiza sobre filas de entrada QSA volcadas por el motor a partir de un fine-tune basado en Qwen3.8-27B. Se estructuro en dos etapas: 16K y despues 64K. Los datos de entrenamiento combinan registros de recall de la forja, texto de PG-19 y sesiones de agente y secuencias de imagenes procedentes del despliegue propio del autor. La receta completa esta en `PROVENANCE.md` del repositorio.

## Capacidades

- Seleccion de paginas KV para decodificacion de contexto largo: por encima de 8K tokens, el motor lee solo las paginas elegidas por el selector.
- Recuperacion de informacion en contextos de 64K-128K, medida mediante pruebas de recall y capture.
- Compatibilidad con el pool KV `int8-v4` (K8V4) del motor Xenithium.
- Soporte de sondas multimodales: el autor reporta 4/4 en una prueba de 2 imagenes.
- Integracion con los conmutadores recomendados del motor (`XEN_TRAINED_QSA_TILED_SCORE`, `XEN_TRAINED_QSA_POOL_FP16`, `XEN_TRAINED_QSA_TREE`, `XEN_QSA_XMX_SCORE`, `XEN_QSA_GATHER`, `XEN_QSA_RESIDENT_SNAPSHOTS`, `XEN_QSA_RESIDENT_FORK_COPY`).
- No incluye capacidades generativas propias: no genera texto, codigo ni razonamiento por si mismo; esas capacidades dependen del modelo base Qwen3.8-27B sobre el que se aplica.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada (depende del modelo base).

## Casos de uso

- Despliegue de agentes con contexto largo: al mantener la decodificacion rapida con contextos de 64K-128K, permite sostener sesiones de agente multi-turno con historial extenso sin que la latencia crezca de forma lineal con el contexto.
- Analisis de documentacion extensa: con una tasa de respuesta en el top-512 del 0,92 a 64K, es adecuado para tareas de pregunta-respuesta sobre corpus largos donde el fragmento relevante debe quedar dentro de las paginas seleccionadas.
- Procesamiento de transcripciones y registros de reunion: el contexto largo con recall alto (175/240 en holdout de 128K) facilita resumir o consultar conversaciones de horas sin truncar.
- RAG de alta concurrencia: al reducir las lecturas de cache KV, mejora el throughput por GPU en servicios de recuperacion aumentada con contextos de decenas de miles de tokens.
- Inferencia multimodal ligera: las pruebas con imagenes (4/4 en sonda de 2 imagenes) lo hacen utilizable en pipelines que intercalan texto e imagenes dentro de la misma ventana.
- Sustitucion del banco QSA v1 en despliegues existentes: al ser compatible con el mismo motor y configuracion, se puede actualizar sin cambios de infraestructura y obtener mejoras de capture y de respuesta en top-512.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando este banco con su v1 sobre el mismo motor:

| Metrica | v1 | este banco |
|---|---:|---:|
| Recall en holdout de 128K | 173/240 | 175/240 |
| Capture a 64K: doc / q | 0,762 / 0,679 | 0,786 / 0,744 |
| Respuesta en top-512 a 64K | 0,69 | 0,92 |
| Velocidad de decodificacion | igual | igual |

Datos de referencia del autor de QSA en su propia rejilla de recall: atencion densa 227/240 y su banco v2 215/240. El autor reporta ademas 2-image probe 4/4 y calidad "easy" al 100 % con ambos bancos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el banco no es un modelo generativo evaluable de forma independiente.

## Requisitos de hardware

- VRAM estimada para el banco: unos 210 MB adicionales en disco y en memoria para los tensores F32 de indexado; el consumo principal lo determina el modelo base Qwen3.8-27B y su cache KV en `int8-v4`.
- GPU recomendadas: no disponible en la informacion proporcionada; depende del modelo base. Para un modelo de 27B en int4 se requiere tipicamente una GPU de 24 GB o superior, pero el autor no especifica requisitos.
- Compatibilidad con GPU de consumo: no disponible; condicionada por el modelo base y por el soporte del motor Xenithium.
- Opciones de despliegue: exclusivamente el motor Xenithium, iniciando el servidor con `XEN_TRAINED_QSA_DELTA_DIR=<directorio>` y `--kv int8-v4`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no implementan QSA entrenada.
- Latencia y throughput: el autor indica velocidad de decodificacion igual al banco v1; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Banco | Autor | Base | Recall 128K | Respuesta top-512 a 64K | Licencia |
|---|---|---|---:|---:|---|
| QSA v1 | Wrapzii | QSA | 173/240 | 0,69 | Apache 2.0 |
| QSA v3 (este) | Wrapzii | QSA v2 fine-tune | 175/240 | 0,92 | Apache 2.0 |
| QSA v2 | kuraneko1 | QSA | 215/240 (rejilla propia) | no disponible | no disponible |
| Atencion densa | referencia | Qwen3.8-27B | 227/240 (rejilla propia) | no disponible | no disponible |

La comparacion con bancos de otros motores (por ejemplo, selectores de atencion dispersa en vLLM o implementaciones de attention sinks) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el motor Xenithium y un modelo base Qwen3.8-27B compatible no tiene utilidad.
- Requisitos estrictos de arquitectura: solo encaja en modelos con 5.120 de hidden size, 64 capas y 16 capas de atencion completa en las posiciones 3, 7, ..., 63.
- Incompatible con `--attn-select`; combinarlo con ese flag puede producir comportamiento incorrecto.
- El recall a 128K (175/240) queda por debajo de la atencion densa (227/240) y del banco v2 del autor de QSA (215/240) en sus respectivas rejillas, por lo que hay perdida de recuperacion en contextos muy largos.
- Las cifras de capture y top-512 proceden del autor y no han sido replicadas de forma independiente; el repositorio no tiene descargas ni likes en el momento de la consulta.
- Riesgo de sesgo y alucinacion: no evaluado en la informacion disponible; heredado del modelo base.
- Idiomas soportados: no declarados; dependen del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el modelo base y sobre los datos de entrenamiento del banco (PG-19, sesiones propias) recae en el desplegador.
- El banco se inicializa a partir del v2 de terceros (kuraneko1); conviene revisar `PROVENANCE.md` y el checksum sha256 publicado antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Wrapzii/xenithium-qsa-v3-qwen3.8-27b
- Repositorio del motor Xenithium: https://github.com/Niluthon/Xenithium
- Documentacion de QSA entrenada K8V4: https://github.com/Niluthon/Xenithium/blob/master/docs/trained-k8v4-qsa.md
- Ajustes recomendados: https://github.com/Niluthon/Xenithium/blob/master/docs/recommended-settings.md
- Forja de indexadores QSA (autor original): https://github.com/kuraneko1/qsa-indexer-forge
