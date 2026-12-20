# tensorninja2/Muse-Glimmer-1.5-30B-NInfer

## Resumen

Muse-Glimmer-1.5-30B-NInfer es un artefacto de inferencia derivado de Muse-Glimmer-1.5-30B, un modelo multimodal (image-text-to-text) denso de 30.000 millones de parametros desarrollado por Meta. Este repositorio, publicado por el usuario tensorninja2, no contiene el checkpoint original en formato Transformers ni Safetensors: es una conversion al formato nativo `.ninfer` del motor NInfer-4090, un servidor de inferencia en C++/CUDA disenado especificamente para ejecutar este modelo en una unica NVIDIA RTX 4090.

El modelo base fue entrenado con cuantizacion aware (QAT): pesos de 4 bits, activaciones de 8 bits por token y una cache KV global de 4 bits dentro del bucle de entrenamiento. La arquitectura consta de 52 capas densas, con atencion de ventana deslizante de 2.048 tokens con RoPE en tres de cada cuatro capas y atencion global sin codificacion posicional en cada cuarta capa. Un encoder de percepcion de 50 capas procesa imagenes y video.

La relevancia de esta ficha radica en que muestra un caso extremo de optimizacion para hardware de consumo: un modelo de 30B multimodal con contexto declarado de hasta 262.144 tokens (y hasta 1.048.576 en modo de sesion unica) comprimido en un unico archivo de 16,58 GiB, con decodificacion especulativa mediante un asistente DFlash-2 que eleva el throughput de decodificacion de 60,3 a 175,6 tok/s en un solo stream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas, atencion hibrida (ventana deslizante 2.048 con RoPE en 3 de cada 4 capas; atencion global sin posicion en cada cuarta capa); encoder de vision de 50 capas |
| Parametros totales | 30B (modelo base); el artefacto pesa 17.798.758.656 bytes (16,58 GiB) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens por defecto (hasta 1.048.576 en sesion unica); ventana deslizante de 2.048 en 3 de cada 4 capas |
| Tipos de cuantizacion | Pesos 4-bit group-256 con escala FP16 y offset fraccional (`Q4G256_F16SO`); vision: 4-bit group-32 (`Q4G32_F16SM`) y 8-bit group-32 (`W8G32_F16S`); cache KV `fq4g32` de 4 bits; activaciones 8-bit por token |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato nativo de NInfer-4090, contenedor version 2); no es Transformers, Safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un esquema de atencion hibrida: tres de cada cuatro capas aplican atencion de ventana deslizante de 2.048 tokens con RoPE, mientras que cada cuarta capa atiende sobre todo el contexto sin codificacion posicional. Esta combinacion permite escalar la ventana efectiva hasta 262.144 tokens (y hasta 1.048.576 en configuracion de sesion unica) sin que el coste de atencion crezca de forma cuadratica en todas las capas. El componente multimodal es un encoder de percepcion de 50 capas que procesa imagenes y video.

Meta entreno el modelo con cuantizacion aware: pesos de 4 bits, activaciones de 8 bits por token y cache KV global de 4 bits integrados en el bucle de entrenamiento, de modo que el modelo aprende a compensar el error de cuantizacion en lugar de sufrirlo a posteriori. La conversion a `.ninfer` es exacta a nivel de bits: no desquantiza, requantiza, fusiona ni redondea, solo reempaqueta las matrices cuantizadas en los layouts de tile que leen los kernels de NInfer, y un verificador decodifica cada objeto y lo compara bit a bit con el tensor fuente.

El artefacto incluye tres regiones: texto con tabla de tokens (627 objetos, 13,38 GiB), asistente DFlash-2 para decodificacion especulativa (81 objetos, 1,63 GiB) y vision (809 objetos, 1,54 GiB), ademas del tokenizer, chat template y ficheros de generacion y procesador. La decodificacion especulativa usa un asistente con contexto fijo de 2.048 posiciones, por lo que su coste no crece con la profundidad del contexto.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento (thinking) activable.
- Procesamiento de imagen y video mediante el encoder de percepcion de 50 capas (pipeline `image-text-to-text`).
- Decodificacion especulativa integrada con el asistente DFlash-2 (1 a 15 draft tokens configurables).
- Contexto largo: hasta 262.144 tokens por defecto y 1.048.576 tokens en sesion unica.
- Concurrencia de hasta 8 lanes compartiendo un unico pool de cache KV.
- Vision dinamica: el encoder de vision reside en RAM de host y toma prestadas paginas KV solo mientras codifica una imagen o video.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 262.144 tokens de contexto y una tasa de prefill de 6.720 tok/s en 32.768 tokens de codigo, el modelo puede ingerir un repositorio completo o un conjunto de documentacion tecnica y responder preguntas sobre el mismo en una sola pasada.
- Asistentes de codigo en local sobre una RTX 4090: el artefacto ocupa 16,58 GiB y cabe en los 24 GB de una 4090, permitiendo autocompletado y generacion de codigo en un entorno de desarrollo sin depender de la nube.
- Servicio conversacional multimodal con concurrencia: el servidor NInfer admite 8 lanes simultaneas con un pool KV compartido y decodificacion especulativa (1.085,6 tok/s agregados a 8 streams), adecuado para un chatbot de atencion al cliente que reciba imagenes o capturas de pantalla.
- Procesamiento de video y documentos escaneados: la vision dinamica carga el encoder solo durante la codificacion, por lo que se pueden procesar imagenes y video de forma intermitente sin mantener el encoder residente en VRAM.
- Analisis de contexto ultra-largo en una sola sesion: con `--max-context 1048576 --kv-capacity 1048576 --max-concurrency 1` se puede analizar un corpus de mas de un millon de tokens, con una tasa de prefill medida de 1.199 tok/s sobre 1.038.436 tokens.
- Despliegue en contenedor Docker con GPU unica: la imagen de NInfer-4090 permite montar el artefacto y servir el modelo en el puerto 8080, util para entornos de investigacion con una sola 4090 por nodo.
- Evaluacion de tecnicas de cuantizacion QAT y decodificacion especulativa: el repositorio documenta tasas de prefill y decode medibles, lo que lo convierte en una referencia reproducible para comparar configuraciones de draft tokens y cache KV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo proporciona mediciones de rendimiento de inferencia en una RTX 4090 a 480 W con cache KV `fq4g32` y CUDA Graphs activados:

| Carga de trabajo | Resultado |
|---|---:|
| Prefill, 4.096 / 32.768 tokens de codigo | 7.880 / 6.720 tok/s |
| Prefill, 1.038.436 tokens de fuente y documentacion | 1.199 tok/s |
| Decode, un stream, greedy, sin drafter | 60,3 tok/s |
| Decode, un stream, DFlash-2 con 15 draft tokens | 175,6 tok/s |
| Decode, 4 streams simultaneos, DFlash-2 con 15 draft tokens | 684,9 tok/s |
| Decode, 8 streams simultaneos, sin drafter / DFlash-2 con 7 draft tokens | 457,7 / 1.085,6 tok/s |
| Decode a ~1,04M posiciones, sin drafter | 46,7 tok/s |

## Requisitos de hardware

- VRAM: el artefacto pesa 16,58 GiB; con cache KV `fq4g32` y overhead de runtime cabe en los 24 GB de una RTX 4090. La vision dinamica mantiene el encoder (1,54 GiB) en RAM de host, no en VRAM.
- GPU recomendada: NVIDIA GeForce RTX 4090 (`sm_89`) exclusivamente; el motor NInfer-4090 esta compilado para esa arquitectura.
- RAM de host: aproximadamente 2,2 GiB libres, porque la tabla de tokens (0,65 GiB) permanece en memoria mapeada y la vision dinamica fija el encoder (1,54 GiB) en host.
- Sistema operativo: Linux de 64 bits.
- CUDA Toolkit 12.8 o superior.
- Opciones de despliegue: NInfer-4090 compilado desde fuente (`./build-sm89/apps/ninfer-serve`) o la imagen Docker `ghcr.io/tensorninja/ninfer-4090:latest` con el artefacto montado y `ninfer-serve` como comando. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; el throughput de decodificacion en un stream pasa de 60,3 tok/s (sin drafter) a 175,6 tok/s con DFlash-2 y 15 draft tokens.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio repositorio menciona que la imagen Docker de NInfer-4090 descarga por defecto ficheros de Qwen3.8-27B, pero no se ofrecen parametros, contexto ni rendimiento de ese modelo para establecer una comparacion.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NInfer | 30B densos | 262.144 (hasta 1.048.576) | Apache 2.0 | `.ninfer` | 175,6 tok/s decode (1 stream, DFlash-2) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El fichero solo funciona con el motor NInfer-4090; no es un checkpoint de Transformers, ni Safetensors, ni GGUF, y no se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- Requiere una RTX 4090 (`sm_89`) y CUDA 12.8 o superior; no hay soporte declarado para otras GPU.
- El campo `inference: false` en los metadatos indica que no es un modelo de inferencia generico en el Hub, sino un artefacto para un runtime concreto.
- Los idiomas soportados no estan documentados, por lo que no se puede garantizar cobertura multilingue.
- No hay datos publicados de benchmarks de calidad, sesgos conocidos ni tasas de alucinacion; cualquier evaluacion en produccion debe realizarse de forma independiente.
- El contexto de 1.048.576 tokens solo es viable con una sesion unica (`--max-concurrency 1`) y un pool KV dedicado de ese tamano.
- La cuantizacion a 4 bits en pesos y cache KV implica una perdida de precision frente al modelo en precision completa; el entrenamiento QAT mitiga pero no elimina ese efecto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los checkpoints originales son de Meta y deben verificarse sus propios terminos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto reciente sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorninja2/Muse-Glimmer-1.5-30B-NInfer
- Checkpoint base cuantizado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Asistente DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Motor NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Seccion del README de NInfer-4090 sobre Muse Glimmer 1.5 30B: https://github.com/tensorninja/ninfer-4090#muse-glimmer-15-30b
- Imagen Docker: ghcr.io/tensorninja/ninfer-4090:latest
