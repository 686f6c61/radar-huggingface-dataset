# sensenova/SenseNova-Loop-9B-GGUF

## Resumen

SenseNova-Loop-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal SenseNova-Loop-9B, desarrollado por SenseNova (el equipo de investigacion de IA de SenseTime). El modelo resuelve tareas de comprension de imagen y texto combinados (pipeline image-text-to-text) y generacion de lenguaje, con soporte de razonamiento explicito y decodificacion especulativa mediante una cabeza MTP (multi-token prediction). Esta publicacion concreta es relevante porque pone el modelo a disposicion de llama.cpp, lo que permite ejecutarlo en hardware de consumo con cuantizaciones de 4 a 8 bits.

El modelo base tiene 9.200.240.000 parametros y una arquitectura propietaria `sensenova_loop` que almacena 32 grupos de capas decodificadoras pero ejecuta 56 capas logicas de tronco, seguida de una cabeza MTP opcional para decodificacion especulativa. El contexto declarado en metadatos es de 524.288 tokens con factor YaRN 2 sobre un contexto original de 262.144 tokens.

La licencia Apache 2.0 y la disponibilidad de pesos en BF16, Q8_0, Q5_K_M y Q4_K_M lo convierten en una opcion atractiva para despliegues locales y entornos de produccion que requieran inferencia multimodal sin dependencia de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `sensenova_loop` (transformer con 32 grupos de capas decodificadoras que ejecutan 56 capas logicas de tronco, mas cabeza MTP opcional) |
| Parametros totales | 9.200.240.000 (9,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens en metadatos (262.144 originales con factor YaRN 2) |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M, Q4_K_M (texto); F16 (proyector de imagen) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y proyector multimodal separados) |

## Arquitectura y entrenamiento

La arquitectura `sensenova_loop` organiza el modelo en 32 grupos de capas decodificadoras que se ejecutan como 56 capas logicas de tronco. Esta organizacion por grupos, junto con tensores especificos de enrutamiento mHC (multi-head routing con convolucion y normalizacion), sugiere un diseno hibrido que combina procesamiento secuencial con algun mecanismo de enrutamiento o reutilizacion de capas. La cabeza MTP (multi-token prediction) permite decodificacion especulativa: el modelo predice varios tokens por paso y valida las propuestas, acelerando la generacion en llama.cpp mediante los flags `--spec-type draft-mtp`.

Los detalles sobre el dataset de entrenamiento (numero de tokens, composicion, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card unicamente indica que los GGUF se basan en la revision `3cc220e9c14bd7a74813c1299765e22147b1a3d5` del modelo oficial y que la exportacion BF16 contiene los 15 tensores de `step9000.safetensors`, lo que sugiere un checkpoint intermedio del entrenamiento. Las cuantizaciones Q8_0, Q5_K_M y Q4_K_M se generaron directamente desde el BF16 GGUF con el cuantizador estandar de llama.cpp sin matriz de importancia, preservando los 280 tensores F32 (enrutamiento mHC, convolucion y normalizacion) con precision completa.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat embebida en cada GGUF.
- Comprension de imagenes: el proyector `mmproj-SenseNova-Loop-9B-F16.gguf` habilita entrada image-text-to-text.
- Razonamiento explicito mediante el flag `--reasoning on`, que activa un modo de pensamiento antes de la respuesta final.
- Decodificacion especulativa con cabeza MTP, que acelera la generacion en llama.cpp (hasta 3 tokens draft por paso con `--spec-draft-n-max 3`).
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de contexto largo declarado (hasta 524.288 tokens en metadatos), aunque la precision en contexto largo no ha sido validada por el autor de la cuantizacion.
- No se documenta soporte explicito de tool calling, function calling ni comportamiento agentico multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local multilingue (en/zh): el modelo puede gestionar dialogos multi-turno con contexto largo gracias a su ventana declarada de hasta 524.288 tokens, desplegado con llama-server y cuantizacion Q4_K_M en una GPU de consumo.
- Descripcion y analisis de imagenes en local: con el proyector F16 y el flag `--image`, se puede usar para generar descripciones, responder preguntas sobre capturas de pantalla o extraer informacion de documentos escaneados sin enviar datos a la nube.
- Razonamiento matematico y logico paso a paso: el modo `--reasoning on` permite obtener cadenas de razonamiento antes de la respuesta, util para tutoria o verificacion de calculos (por ejemplo, "What is 13 times 7?").
- Aceleracion de inferencia en produccion: la cabeza MTP con decodificacion especulativa reduce la latencia en servidores llama.cpp, adecuada para aplicaciones interactivas donde el tiempo de respuesta es critico.
- Procesamiento de documentacion tecnica bilingue: con contextos de hasta 262.144 tokens originales, puede resumir o extraer informacion de manuales y repositorios extensos en ingles o chino.
- Despliegue en entornos con requisitos de soberania de datos: al ser Apache 2.0 y ejecutable en llama.cpp, permite inferencia completamente offline en hardware propio, sin dependencia de APIs externas.
- Prototipado rapido de aplicaciones multimodales: la separacion entre modelo de texto y proyector de imagen permite cambiar la cuantizacion del texto (Q4 a BF16) sin redescargar el proyector, facilitando experimentos en distintas GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "dataset accuracy and long-context inference have not been evaluated for these exports". Las unicas validaciones reportadas son de integridad: los cuatro variantes de texto pasaron comprobaciones de tensores y metadatos, el BF16 contiene los 15 tensores de `step9000.safetensors`, los 280 tensores F32 se preservan exactamente en las versiones cuantizadas y las cuatro variantes generaron tokens con MTP activado.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache ni buffers de trabajo):
  - BF16: 18,42 GB.
  - Q8_0: 9,80 GB.
  - Q5_K_M: 6,67 GB.
  - Q4_K_M: 5,82 GB.
  - Proyector de imagen F16 (adicional si se usa vision): 0,92 GB.
- GPU recomendadas: el autor no especifica modelos concretos. Por tamano, Q4_K_M y Q5_K_M caben en GPUs de consumo con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB). Q8_0 requiere 12-16 GB (RTX 4080, RTX 4090, A10). BF16 requiere 24 GB o mas (RTX 3090, RTX 4090, A100 40 GB, H100).
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_M y Q5_K_M con GPUs de 8 GB o mas, siempre que se ajuste el contexto para limitar el KV cache.
- Opciones de despliegue: llama.cpp (unica opcion documentada), con `llama-cli` para uso interactivo y `llama-server` para servicio HTTP. Requiere una build con soporte de la arquitectura `sensenova_loop` y MTP (PR #32588, commit `2683845da`).
- Latencia y throughput estimados: no disponibles. La decodificacion especulativa con MTP esta disenada para reducir latencia, pero el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Modalidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-GGUF | 9,2 B | 524.288 (metadatos) | Apache 2.0 | Si (BF16, Q8_0, Q5_K_M, Q4_K_M) | Texto + imagen |
| Qwen2.5-VL-7B (referencia) | 7 B | 128 K | Apache 2.0 | Si (comunidad) | Texto + imagen |
| Llama 3.2 11B Vision (referencia) | 11 B | 128 K | Llama 3.2 Community | Si (comunidad) | Texto + imagen |
| InternVL2.5-8B (referencia) | 8 B | 32 K | MIT | Si (comunidad) | Texto + imagen |

Nota: los datos de los modelos de referencia corresponden a conocimiento general y no proceden de la informacion proporcionada en esta busqueda; se incluyen solo como orientacion de categoria. No se dispone de comparaciones de rendimiento (benchmarks) entre SenseNova-Loop-9B y estos modelos.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se declara soporte de castellano ni de otros idiomas, por lo que el rendimiento en espanol es incierto.
- La precision en contexto largo (hasta 524.288 tokens) no ha sido evaluada por el autor de la cuantizacion; el uso de YaRN factor 2 puede degradar la calidad en secuencias muy largas.
- No se han publicado evaluaciones de exactitud en datasets; el rendimiento real en tareas concretas (razonamiento, matematicas, vision) es desconocido.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos sobre tasas de alucinacion en este modelo.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse presumiblemente con datos en ingles y chino, puede reflejar sesgos culturales y linguisticos de esas fuentes.
- Requiere una build especifica de llama.cpp (PR #32588) con soporte de `sensenova_loop` y MTP; las builds estables pueden no ser compatibles.
- Las cuantizaciones se generaron sin matriz de importancia, lo que puede reducir la calidad en comparacion con cuantizaciones calibradas, especialmente en Q4_K_M.
- El KV cache y los buffers de trabajo no estan incluidos en los tamanos de archivo; con contextos largos el consumo de VRAM puede superar ampliamente el de los pesos.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base y del proyecto upstream (OpenSenseNova/SenseNova-Loop) para confirmar terminos de uso comercial.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/sensenova/SenseNova-Loop-9B-GGUF
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Revision del modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B/tree/3cc220e9c14bd7a74813c1299765e22147b1a3d5
- Repositorio upstream: https://github.com/OpenSenseNova/SenseNova-Loop
- PR de llama.cpp con soporte de la arquitectura: https://github.com/ggml-org/llama.cpp/pull/32588
- Issue de seguimiento de arquitectura en llama.cpp: https://github.com/ggml-org/llama.cpp/issues/31571
