# StuartRiffle/Muse-Glimmer-1.5-30B-Flashbang

## Resumen

Muse-Glimmer-1.5-30B-Flashbang es un paquete de distribucion del modelo Muse-Glimmer-1.5-30B de meta-models, preparado por StuartRiffle para Flashbang, un servidor de modelos local y compatible con la API de OpenAI disenado para GPUs NVIDIA y orientado al rendimiento con muchos agentes concurrentes. No se trata de un modelo nuevo ni de un fine-tune con cambios en los pesos: es un empaquetado en ZIP sin comprimir que contiene los bytes de los tensores del GGUF, el drafter DFlash2, el codificador de vision, el tokenizador y la plantilla de chat.

El paquete se ofrece en tres cuantizaciones (Q2, Q3 y Q4). Las variantes Q2 y Q3 son cuantizaciones propias de Flashbang generadas con `llama-quantize` a partir del GGUF BF16 de ggml-org usando una matriz de importancia (IQ2_M e IQ3_M), mientras que la Q4 es el GGUF Q4_K de Meta tal cual. El repositorio ocupa 21,4 GB e incluye ademas una edicion de abliteracion de la comunidad (OpenUncensored) aplicada en tiempo de ejecucion, desactivada por defecto.

Su relevancia es practica: permite desplegar un modelo de 30B con vision y decodificacion especulativa en un servidor local pensado para cargas de agentes, siempre que se use el motor Flashbang. No es compatible con llama.cpp, Ollama ni otros motores habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun el formato GGUF de pesos) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_M (Q2), IQ3_M (Q3), Q4_K (Q4); BF16 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ZIP de paquete Flashbang con tensores GGUF sin comprimir, drafter DFlash2, codificador de vision, tokenizador y plantilla de chat |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de atencion, capas, dimensiones, datos de entrenamiento, uso de RLHF o DPO). Lo que si se documenta es la estructura del paquete: los tensores se almacenan en formato GGUF dentro de un ZIP sin comprimir, acompanados del drafter DFlash2 procedente de meta-models/Muse-Glimmer-1.5-30B-assistant (revision `f8417c12`), con matrices tomadas de `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, bajo licencia Apache-2.0. Este drafter habilita decodificacion especulativa por defecto en Flashbang (modo `dflash`).

Las cuantizaciones Q2 y Q3 se generaron con `llama-quantize` sobre el GGUF BF16 de ggml-org, con una matriz de importancia calculada con `llama-imatrix` sobre el Q4_K de Meta, usando 122 fragmentos de 512 tokens de `calibration_datav3.txt` de bartowski. La mezcla exacta de cada paquete esta fijada en `tool/model_sources.json` de Flashbang. Ademas, cada paquete incluye una abliteracion de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored como unos pocos MB de ediciones junto a los pesos: una direccion de rechazo r de la capa 28, extraida sobre el propio razonamiento del modelo, se resta de lo que cada atencion y FFN de los bloques 0-51 anade al flujo residual, con fuerza 1 y normalizada por la ganancia de su post-norm.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Muse-Glimmer-1.5-30B.
- Vision: el paquete incluye el codificador de vision del modelo base.
- Decodificacion especulativa mediante el drafter DFlash2, activada por defecto en Flashbang.
- Servidor compatible con la API de OpenAI, orientado a muchos agentes concurrentes.
- Plantilla de chat incluida en el paquete.
- Modo abliterado opcional (desactivado por defecto) que elimina las negativas del modelo original.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de agentes concurrentes: Flashbang esta disenado para throughput con muchos agentes simultaneos, y el paquete incluye el drafter DFlash2 para acelerar la generacion especulativa, lo que reduce la latencia por token en cargas de muchos hilos.
- Asistente con vision en estacion de trabajo NVIDIA: el codificador de vision incluido permite procesar imagenes junto con texto usando el servidor local, sin depender de APIs externas.
- Entorno de investigacion con API compatible OpenAI: al exponer una API equivalente a la de OpenAI, permite conectar clientes y frameworks existentes sin cambiar el codigo de integracion.
- Evaluacion de cuantizaciones en produccion: los tres paquetes (Q2, Q3, Q4) permiten comparar calidad y huella de memoria en el mismo motor, con Q4 como referencia de Meta y Q2/Q3 como opciones de menor consumo.
- Experimentos de seguridad y alineacion: la edicion de abliteracion incluida, activable por ajuste, permite estudiar el comportamiento del modelo sin guardrails integrados, siempre con moderacion propia.
- Prototipado de pipelines de agentes multi-paso en local: la combinacion de servidor local, plantilla de chat y drafter permite iterar sobre flujos de agentes sin coste de API y con control total del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA obligatoria: Flashbang es un servidor para GPUs NVIDIA; no se documenta soporte para otros aceleradores.
- VRAM estimada: no disponible de forma explicita. Como referencia orientativa, un modelo de 30B en Q4_K ocupa del orden de 18-19 GB de pesos, en Q3 del orden de 14-15 GB y en Q2 del orden de 11-12 GB, a lo que hay que sumar el drafter DFlash2, el codificador de vision y las cachés de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encajan tarjetas de 24 GB o mas (por ejemplo, RTX 4090) para Q2/Q3, y de 24-48 GB para Q4.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con Q2 o Q3; no confirmado en la documentacion.
- Opciones de despliegue: exclusivamente Flashbang (instalador en Windows disponible en su pagina de releases). No es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible; el drafter DFlash2 esta pensado para mejorar el throughput en cargas concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Flashbang (este) | 30B | no disponible | Apache-2.0 | Paquete Flashbang (ZIP con GGUF) | Hugging Face, solo con Flashbang |
| Muse-Glimmer-1.5-30B (base, meta-models) | 30B | no disponible | Apache-2.0 | GGUF / safetensors (no confirmado) | Hugging Face |
| Muse-Glimmer-1.5-30B-GGUF (ggml-org) | 30B | no disponible | Apache-2.0 | GGUF (BF16 y cuantizaciones) | Hugging Face, compatible con llama.cpp |
| Muse-Glimmer-1.5-30B-GGUF (meta-models) | 30B | no disponible | Apache-2.0 | GGUF (Q4_K) | Hugging Face, compatible con llama.cpp |

La diferencia clave frente a los GGUF convencionales es el motor: este paquete solo carga en Flashbang, a cambio de incluir drafter especulativo, codificador de vision y la edicion de abliteracion integrada.

## Limitaciones y advertencias

- No es un GGUF estandar: llama.cpp, Ollama y otros motores no pueden cargarlo; requiere Flashbang.
- Solo funciona en GPUs NVIDIA.
- La abliteracion incluida elimina los guardrails del modelo cuando se activa (su autor cuenta 5 negativas de 100 peticiones daninas frente a 99 del modelo original); debe usarse solo con moderacion propia.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados no documentados.
- Licencia Apache-2.0 para los pesos del modelo base y el drafter; las ediciones de abliteracion heredan la licencia del modelo base.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El paquete Q2/Q3 usa cuantizaciones agresivas con matriz de importancia, con la perdida de calidad asociada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StuartRiffle/Muse-Glimmer-1.5-30B-Flashbang
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- GGUF de meta-models: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Modelo asistente (drafter DFlash2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Abliteracion de la comunidad: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Motor Flashbang: https://github.com/StuartRiffle/Flashbang
- Releases de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
