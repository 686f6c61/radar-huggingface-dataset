# webmp3/Sakura-Whittle-Qwen-3.8-45B-A3B-GGUF

## Resumen

Sakura-Whittle-Qwen-3.8-45B-A3B-GGUF es una cuantizacion GGUF de caracter comunitario del modelo Whittle-Qwen-3.8-45B-A3B, publicado por el usuario webmp3 en Hugging Face. No se trata de un modelo original, sino de una reempaquetacion en formatos de baja precision (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) pensada para ejecutar el modelo en hardware con recursos limitados mediante llama.cpp, LM Studio u Ollama.

El modelo subyacente declara una arquitectura denominada `qwen4exp`, con 45.116.781.696 parametros totales (unos 45,1 mil millones) y una designacion A3B que sugiere un esquema de mezcla de expertos con aproximadamente 3 mil millones de parametros activos por token. El modelo base declarado es una mezcla (merge) de logic65/Whittle-Qwen-3.8-35B-A3B y Qwen/Qwen3.6-35B-A3B, segun la model card del autor original.

La relevancia de esta publicacion es practica: reduce el peso del modelo desde los 48 GB del GGUF Q8_0 original hasta 16,4 GB en Q2_K, lo que permite aproximar su despliegue a estaciones de trabajo con GPU de consumo. La licencia declarada es Apache 2.0 y los idiomas soportados son ingles y chino. No se aportan benchmarks, perplexity ni puntuaciones de calidad medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer tipo MoE, segun designacion A3B) |
| Parametros totales | 45.116.781.696 (45,1 B) |
| Parametros activos | aproximadamente 3 B (por la designacion A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M (Q6_K solicitado pero no publicado) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (requantizado desde un GGUF Q8_0, no desde safetensors/BF16) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `qwen4exp`, lo que apunta a una variante de la familia Qwen con atencion y bloques experimentales. El sufijo A3B y el tamano total de 45,1 mil millones de parametros son coherentes con un transformer de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parametros activos por token, aunque la model card no detalla el numero de expertos, el enrutador ni la dimension oculta. El modelo base declarado es una fusion (merge) de logic65/Whittle-Qwen-3.8-35B-A3B y Qwen/Qwen3.6-35B-A3B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni innovaciones como decodificacion especulativa o atencion lineal. Esta publicacion concreta no entrena nada: realiza una **requantizacion de un GGUF ya cuantizado** (Q8_0, 48 GB) hacia presets de llama.cpp. La propia model card advierte de que no se ejecuto calibracion con matriz de importancia y de que requantizar una fuente ya cuantizada puede anadir error adicional. Los tensores se almacenan en tipos mixtos: por ejemplo, el Q4_K_M contiene 515 tensores Q4_K, 81 Q6_K, 81 Q5_0, 20 Q8_0 y 324 F32, ademas de un F16.

## Capacidades

- Generacion de texto conversacional en ingles y chino, segun los idiomas declarados.
- Razonamiento y respuesta multi-turno: la model card incluye el tag `conversational` y el ejemplo de uso con `llama-server`.
- Compatibilidad con endpoints OpenAI: la model card indica `endpoints_compatible` y expone una API compatible en `/v1`.
- Ejecucion local mediante llama.cpp, LM Studio y Ollama (estos dos ultimos no probados por el autor de la cuantizacion).
- Capacidades de codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- **Asistente conversacional local en ingles o chino**: desplegando el Q4_K_M (27,1 GB) con `llama-server` se obtiene un chat web en `127.0.0.1:8080` y una API compatible con OpenAI, adecuado para prototipos y entornos de desarrollo sin dependencia de la nube.
- **Prototipado de agentes con API compatible OpenAI**: al exponer `/v1`, el modelo puede conectarse a frameworks que esperan el esquema de OpenAI (LangChain, LlamaIndex, etc.) para pruebas de flujos multi-paso, siempre que el contexto configurado (por ejemplo 8192 tokens) sea suficiente.
- **Investigacion de cuantizacion y evaluacion de degradacion**: los cuatro presets (16,4 / 21,3 / 27,1 / 31,9 GB) permiten comparar calidad frente a tamano en un mismo modelo, util para estudiar el impacto de la requantizacion desde Q8_0.
- **Despliegue en estaciones de trabajo con una sola GPU de 24 GB**: el Q2_K (16,4 GB) y el Q3_K_M (21,3 GB) caben en tarjetas como la RTX 4090 o la RTX 3090, permitiendo ejecutar un modelo de 45 B en hardware de consumo.
- **Generacion de texto por lotes en servidores sin GPU dedicada**: con el Q2_K y llama.cpp en CPU, es viable procesar volumenes moderados de texto en ingles o chino, aunque con latencia alta.
- **Integracion en LM Studio u Ollama para pruebas de usuario final**: el modelo puede descargarse desde el catalogo de ambas herramientas (segun la model card, sin probar por el autor) para evaluaciones de calidad subjetiva en escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no reclama ninguna puntuacion de codigo, perplexity ni calidad salvo que se liste un valor medido, y no lo hace. La unica verificacion reportada es estructural y funcional: GGUF valido (`True`) y una generacion de texto correcta con cada fichero en llama.cpp build `b11669-620d2225c`.

## Requisitos de hardware

- **VRAM estimada (solo pesos)**: Q2_K 16,4 GB; Q3_K_M 21,3 GB; Q4_K_M 27,1 GB; Q5_K_M 31,9 GB. Hay que anadir el espacio para la cache KV, que crece con el contexto configurado.
- **GPU recomendadas**: para Q2_K y Q3_K_M, RTX 3090/4090 (24 GB) o A100 40 GB; para Q4_K_M y Q5_K_M, A100 40/80 GB, H100 o L40S.
- **Cabe en GPU de consumo**: si, Q2_K y Q3_K_M en tarjetas de 24 GB; Q4_K_M y Q5_K_M requieren 32 GB o mas, por lo que no entran en GPU de consumo de una sola unidad.
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-server`), LM Studio y Ollama. La model card no menciona vLLM ni TGI, que no soportan GGUF de forma nativa.
- **Latencia y throughput**: no disponibles. El autor no publica mediciones; con una arquitectura MoE de unos 3 B activos se espera un throughput superior al de un modelo denso de 45 B, pero no hay cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sakura-Whittle-Qwen-3.8-45B-A3B (esta ficha) | 45,1 B (MoE, ~3 B activos) | no disponible | Apache 2.0 | GGUF | Cuantizacion comunitaria desde Q8_0 |
| whittleOrg/Whittle-Qwen-3.8-45B-A3B-GGUF (original) | 45,1 B | no disponible | Apache 2.0 | GGUF Q8_0 (48 GB) | Fuente directa, mayor precision |
| Qwen/Qwen3.6-35B-A3B (base declarado) | ~35 B (MoE) | no disponible | no disponible | no disponible | Uno de los modelos fusionados |
| logic65/Whittle-Qwen-3.8-35B-A3B (base declarado) | ~35 B (MoE) | no disponible | no disponible | no disponible | El otro modelo fusionado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- **Requantizacion en cascada**: los ficheros se generan desde un GGUF Q8_0 ya cuantizado, no desde el checkpoint BF16 original, y sin calibracion con matriz de importancia; el autor advierte de que esto puede acumular error de cuantizacion.
- **Sin benchmarks**: no hay evidencia publicada de calidad, perplexity ni rendimiento en tareas; la unica validacion es que el modelo carga y genera texto.
- **Sesgos**: no disponibles; no se documentan evaluaciones de sesgo, toxicidad o alineacion.
- **Alucinacion**: riesgo no cuantificado; al ser un modelo conversacional sin datos de evaluacion, no puede descartarse.
- **Idiomas**: solo ingles y chino declarados; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- **Contexto**: la model card no declara la ventana nativa; el ejemplo de servidor usa 8192 tokens, lo que sugiere un uso practico limitado a ese rango.
- **Compatibilidad de herramientas**: requiere builds de llama.cpp, LM Studio u Ollama que soporten la arquitectura `qwen4exp`; versiones antiguas fallaran al cargar.
- **Licencia**: Apache 2.0 permite uso comercial con atribucion, pero la cadena de modelos base (merge de dos modelos) debe verificarse por el usuario; la model card remite a las licencias de los autores originales.
- **Estado del proyecto**: cuantizacion independiente no oficial, con 1 like y sin garantias de mantenimiento; el Q6_K se excluyo por no pasar todas las comprobaciones.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/webmp3/Sakura-Whittle-Qwen-3.8-45B-A3B-GGUF
- Modelo original: https://huggingface.co/whittleOrg/Whittle-Qwen-3.8-45B-A3B-GGUF
- Modelo base declarado 1: https://huggingface.co/logic65/Whittle-Qwen-3.8-35B-A3B
- Modelo base declarado 2: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Model card del original en el commit de referencia: https://huggingface.co/whittleOrg/Whittle-Qwen-3.8-45B-A3B-GGUF/blob/e2762dbec056f64b5e024ec1298947a09a525321/README.md
