# staccs/Qwen3-32B-lecore-GGUF

## Resumen

Qwen3-32B-lecore-GGUF es una compilación cuantizada en formato GGUF del modelo Qwen/Qwen3-32B, publicado por el usuario staccs. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de 32.762.123.264 parámetros (aproximadamente 32,8 mil millones) liberado bajo licencia Apache 2.0. Esta versión no introduce reentrenamiento ni modificación de los pesos base: se trata exclusivamente de una conversión a cuantizaciones K-quant de llama.cpp, acompañada de artefactos adicionales del ecosistema propio del autor (denominado Qwencoin y Leanify).

El interés práctico de esta ficha reside en que ofrece dos builds GGUF listos para llama.cpp, Ollama y LM Studio: un Q4_K_M estándar de 19,76 GB y un mix por tensor llamado `lecore-mix` de 13,12 GB, en el que cada capa lineal recibe el ancho de bits que la herramienta leCore del autor estimó adecuado según su medida de daño KL. Esto permite ejecutar un modelo de 32B en equipos con 18-25 GiB de RAM/VRAM, un umbral que excluye a la mayoría de GPUs de consumo pero que encaja en estaciones de trabajo y Macs de gama alta.

Es relevante ahora porque Qwen3-32B es uno de los modelos abiertos densos de referencia en su categoría, y disponer de cuantizaciones GGUF verificadas con números de perplejidad medidos (aunque sea en subconjuntos) facilita su despliegue local. Conviene advertir que la model card incluye elementos promocionales ajenos al modelo (circuitos criptográficos embebidos, servicios alojados) que deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-32B); esta ficha describe la conversion GGUF |
| Parametros totales | 32.762.123.264 (32,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens segun el ejemplo de `llama-server` de la model card (`-c 65536`); contexto nativo del modelo base no detallado en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (19,76 GB) y `lecore-mix` por tensor (2→Q2_K, 3→Q3_K, 4→Q4_K, 8→Q8_0; 13,12 GB) |
| Idiomas soportados | Ingles declarado en la model card; el modelo base Qwen3 es multilingue, pero esta ficha no detalla la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 35,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-32B, un transformer denso de 32,8B parametros. Esta publicacion no entrena ni ajusta el modelo: la model card afirma explicitamente que solo se realizo cuantizacion, sin reentrenamiento, y que los pesos base permanecen sin modificar en `0` bits. Por tanto, no hay informacion en esta ficha sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo original; esos datos pertenecen a la model card oficial de Qwen/Qwen3-32B, no incluida aqui.

La innovacion tecnica de esta compilacion es la asignacion de bits por tensor del archivo `lecore-mix`: en lugar de aplicar una cuantizacion uniforme, cada capa lineal recibe el K-quant de llama.cpp correspondiente al ancho de bits que la herramienta leCore midio como optimo segun el dano KL estimado. La model card advierte de que algunos anchos de tensor no son multiplos de 256, por lo que llama.cpp puede recurrir a un tipo compatible para esos tensores. Ademas, el repositorio incluye shards laterales (archivos safetensors con circuitos Qwencoin y Leanify) que no forman parte de los pesos del modelo y que no afectan a la inferencia con cargadores estandar.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con soporte de plantilla de chat via `--jinja` en llama.cpp.
- Razonamiento y matematicas basicas, aunque con degradacion severa en GSM8K segun los benchmarks reportados (ver seccion siguiente).
- Generacion de codigo, heredada del modelo base Qwen3-32B.
- Capacidades multilingues del modelo base (Qwen3), aunque la model card solo declara ingles.
- Contexto largo de hasta 65.536 tokens en la configuracion de ejemplo de llama-server.
- Integracion con Ollama, LM Studio, llama.cpp y API compatible con OpenAI `/v1` mediante el servicio alojado del autor.
- No se documentan en esta ficha capacidades de vision, audio, tool calling nativo ni modo thinking; deben consultarse en la model card de Qwen/Qwen3-32B.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con el archivo `lecore-mix` (13,12 GB) y 18 GiB de RAM/VRAM, se puede mantener un chatbot multi-turno con contexto de decenas de miles de tokens sin conexion a la nube.
- Procesamiento de documentos largos en local: los 65.536 tokens de contexto permiten resumir o extraer informacion de contratos, informes o transcripciones en un solo pase, siempre que el equipo disponga de memoria suficiente.
- Generacion de codigo en entornos aislados: al ser un GGUF ejecutable con llama.cpp, encaja en maquinas sin GPU dedicada o con acceso restringido a internet, para autocompletado y explicacion de fragmentos de codigo.
- Prototipado de pipelines de IA en Mac de gama alta: el autor indica que en un Mac de 36 GB el archivo `lecore-mix` es el que cabe, lo que permite desarrollar aplicaciones con el modelo antes de migrar a infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: el par Q4_K_M frente a `lecore-mix` sirve para medir en produccion el compromiso entre tamano (19,76 GB frente a 13,12 GB) y calidad, con los numeros de referencia de la model card.
- Despliegue con API compatible OpenAI: mediante el servicio alojado `aichat.fyi` o el comando `uvx qwencoin run`, se puede exponer un endpoint `/v1` para integrar el modelo en aplicaciones existentes sin gestionar servidores propios.
- Filtrado y clasificacion de texto por lotes: con llama.cpp en modo CLI o servidor, se pueden procesar grandes volumenes de texto con un modelo de 32B cuantizado, aunque el throughput sera limitado en hardware de consumo.

## Benchmarks y rendimiento

Los datos proceden de lm-eval-harness 0.4.9, ejecutado sobre los pesos publicados desquantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 80,0% | 25,0% | 44,0% |
| stock 3-bit affine, group 64 (simulado) | 80,9% | 83,0% | 78,0% |

La discrepancia en GSM8K entre ambas filas es muy grande y la model card no la explica; conviene tratar el resultado de GSM8K del mix con escepticismo hasta disponer de una evaluacion completa. No se han publicado en la informacion disponible resultados de HumanEval ni de otros benchmarks.

## Requisitos de hardware

- VRAM/RAM minima segun la model card: 18 GiB o mas para `lecore-mix` (12,22 GiB de pesos) y 25 GiB o mas para Q4_K_M (18,40 GiB de pesos).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, un modelo de 32B en Q4 requiere GPUs de 24 GB o mas (RTX 3090, RTX 4090, A5000, A6000) o multiples GPUs para repartir capas.
- GPU de consumo: no cabe completo en GPUs de 8-16 GB; seria necesario offloading parcial a RAM con penalizacion de latencia. Si cabe en Macs Apple Silicon de 36 GB o mas, segun el autor.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (`ollama run hf.co/staccs/Qwen3-32B-lecore-GGUF:Q4_K_M`), LM Studio, y el servicio alojado del autor con API compatible OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-32B-lecore-GGUF (este repo) | 32,8B | 65.536 (config. ejemplo) | GGUF Q4_K_M / mix | Apache 2.0 | Cuantizacion con asignacion de bits por tensor |
| Qwen/Qwen3-32B (base) | 32,8B | No detallado aqui | safetensors bf16 | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| Qwen3-32B-lecore-mlx (mismo autor) | 32,8B | No disponible | MLX | Apache 2.0 | Export para Apple Silicon con perplejidad medida |
| Qwen3-32B-lecore-19g-GGUF (mismo autor) | 32,8B | No disponible | GGUF | Apache 2.0 | Variante de mayor tamano (38,40 GB) |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros fabricantes de la misma categoria (por ejemplo, Llama o Mistral de 30B+); esos datos no estan disponibles.

## Limitaciones y advertencias

- La model card declara solo ingles como idioma; el rendimiento en castellano no esta documentado y debe validarse antes de usarlo en produccion.
- El resultado de GSM8K del mix (25,0% strict) es muy inferior al de la cuantizacion simulada de referencia (83,0%), lo que sugiere una posible perdida de calidad en razonamiento matematico con esta asignacion de bits; verificar con una evaluacion propia.
- Los benchmarks se ejecutaron sobre subconjuntos pequenos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ruido de ±2-4 puntos.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 32B; no se documentan mitigaciones especificas en esta publicacion.
- Sesgos conocidos: no documentados en la informacion disponible; deben evaluarse los del modelo base Qwen3-32B.
- La model card incluye elementos promocionales y un ecosistema propio (Qwencoin, Leanify) con circuitos criptograficos embebidos en shards laterales; estos artefactos no son necesarios para la inferencia y conviene no ejecutar los comandos de terceros sin revisarlos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3-32B y sus terminos de uso aceptable.
- Algunos tensores del mix no son multiplos de 256 y llama.cpp puede sustituir su tipo por uno compatible, lo que introduce variabilidad respecto a la asignacion teorica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-32B/blob/main/LICENSE
- Export MLX con perplejidad medida: https://huggingface.co/staccs/Qwen3-32B-lecore-mlx
- Variante GGUF de mayor tamano: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-GGUF
- Variante MLX de mayor tamano: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-mlx
- Shards de puertas HRR: https://huggingface.co/staccs/Qwen3-32B-lecore-hrr
- Chat alojado: https://aichat.fyi/?model=staccs/Qwen3-32B-lecore-GGUF
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen3-32B-lecore-GGUF
- Coleccion Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Kernel Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
- Verificador de circuitos en navegador: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Codigo fuente: https://github.com/staccdotsol/qwencoin
