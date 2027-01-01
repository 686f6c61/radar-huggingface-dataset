# nikolai-bratanov/NemoChonk-Nano-95B-A7B-Preview-MLX-lossless

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-lossless es una conversion no oficial a MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (revision `001e8a39c5a0559a4da5683056bcc5547f0a2a18`), publicada por el usuario nikolai-bratanov. El objetivo es ofrecer una ejecucion en Apple Silicon (via el runtime oMLX) con fidelidad numerica maxima: no se recuantiza ningun peso, sino que se reempaquetan los tensores MXFP4 y MXFP8 del checkpoint original en los formatos nativos de MLX (`mxfp4` y `mxfp8`) y se conservan en BF16 el resto de componentes.

El paquete mantiene la cabeza MTP (multi-token prediction) y el vision tower, por lo que soporta la pipeline `image-text-to-text` con un contexto declarado de hasta 1.048.576 tokens. El repositorio ocupa 61,9 GB (57,61 GiB) en 12 shards, con 58 tensores MXFP4, 94 MXFP8 y 1.053 tensores en coma flotante.

Su relevancia actual reside en que permite desplegar el modelo base en un Mac con 128 GB de memoria unificada con decodificacion especulativa activa por MTP (58-92% de tokens aceptados en carga de agente), sin perder precision respecto al stack de referencia de Mistral, que sirve los pesos con snap a FP8. Es una opcion pensada para inferencia local de alta fidelidad, no para servidores Linux con GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y MQA, FFN con expertos compartidos y enrutados, cabeza MTP tipo EAGLE y torre de vision (herencia del modelo base `mistral_large5`) |
| Parametros totales | 95B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | 7B (segun el identificador del modelo; recuento sin verificar) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (E8M0, escala por grupo de 32) en expertos enrutados; MXFP8 (escalas UE8M0 por bloque 1x32) en tensores con `.qscale_weight`; BF16 en el resto (sesgos de router en F32) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | safetensors en formato MLX (`mxfp4`, `mxfp8`, BF16); repositorio en 12 shards |

## Arquitectura y entrenamiento

La ficha del autor describe la estructura heredada del modelo Mistral Large 5: capas principales con expertos enrutados en MXFP4, expertos compartidos y capas FFN densas, proyecciones MQA `qkv_proj` y `o_proj`, proyecciones de atencion lineal, un indexer con `wq_b`, embeddings, `lm_head`, routers, normas, una torre de vision y una cabeza MTP (`eagle_linear`) para decodificacion especulativa. El stack de referencia de Mistral aplica un snap de FP8 a los tensores que tienen `.qscale_weight` y sirve el resto tal cual; esta conversion reproduce exactamente esos valores, con activaciones y KV cache en BF16 (frente a FP8 en el stack de referencia), por lo que oMLX computa con precision igual o superior.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni las fases de alineamiento (RLHF, DPO u otras) del modelo base. La conversion si documenta los formatos intermedios: 58 tensores MXFP4, 94 tensores MXFP8 y 1.053 tensores en coma flotante; la verificacion afirma que los 94 tensores MXFP8 dequantizan exactamente a los pesos con snap de FP8 del release (94 de 94) y que los 58 expertos MXFP4 son bit-identicos a los del paquete `mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp`.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 1.048.576 tokens.
- Entrada multimodal de imagen y texto (`image-text-to-text`) gracias a la torre de vision incluida.
- Soporte de tool calling y function calling: el autor indica que en carga de agente las llamadas a herramientas se parsean correctamente.
- Razonamiento multi-paso y flujos de agente; la cabeza MTP acelera la decodificacion especulativa con tasas de aceptacion del 58-92% en carga de agente.
- Razona con etiquetas think: la plantilla de chat del paquete `oQ4e-mtp` conserva siempre el razonamiento previo.
- Capa de enrutamiento MoE (7B activos de 95B) que reduce el coste por token.
- Soporte de generacion greedy y muestreada; configuracion recomendada por el autor: temperature 1.0, top_p 1.0, min_p 0.005, MTP activado.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes locales en Mac con contexto muy largo: el modelo mantiene 1.048.576 tokens de ventana y una cache KV BF16 de unos 10 GiB por millon de tokens, lo que permite cargar repositorios, documentacion o historiales completos en un equipo de 128 GB de memoria unificada sin fragmentar el contexto.
- Asistentes de programacion integrados en el escritorio: con tool calling funcional y MTP activo, puede encadenar lecturas de ficheros, ejecuciones y ediciones dentro de un IDE o agente tipo "computer use" mientras decodifica a 64-80 tokens/s en M5 Max.
- Analisis de imagenes y documentos escaneados: la torre de vision incluida permite describir diagramas, extraer informacion de capturas y responder preguntas sobre figuras dentro de conversaciones largas con el mismo modelo.
- Investigacion sobre decodificacion especulativa: la cabeza MTP intacta y las metricas de aceptacion publicadas (58-92%) lo convierten en un banco de pruebas para estudiar el impacto de MTP en latencias por lotes.
- Evaluacion de cuantizacion sin perdida: sirve para comparar el impacto de MXFP4/MXFP8 frente a cuantizacion afines de 8 bits (`oQ4e-mtp` tiene 0,57% de RMS relativo medio, hasta 1,31% maximo), fuera de un estudio controlado de calidad.
- Prototipado de pipelines multimodales en un unico equipo: para desarrolladores que quieren experimentar con un modelo 95B-A7B sin depender de GPU en cloud, el paquete cubre el ciclo completo (texto, imagen, herramientas) en oMLX.
- Despliegue de un asistente corporativo para empresas por debajo de mil millones de dolares de ingresos anuales que no presten servicio como Model-as-a-Service: la licencia permite ese uso sin contrato adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el modelo base. Si hay datos de rendimiento de inferencia de la conversion, medidos en un M5 Max con 128 GB:

| Escenario | oMLX 0.8.10.dev1 (sin PR 7224) | oMLX main con PR 7224 |
|---|---|---|
| Una peticion greedy, 5 prompts cortos | 31-36 tokens/s | 64-80 tokens/s |
| Una peticion muestreada (temp 1.0) | 30 tokens/s | 59-66 tokens/s |
| Carga de agente, mediana | 33 tokens/s (1 peticion a la vez) | 66 tokens/s (hasta 2 simultaneas) |
| MTP desactivado, greedy | 29-31 tokens/s | 50-52 tokens/s |
| Dos peticiones long-context simultaneas | ~40 tokens/s (MTP se desactiva en el lote) | ~40 tokens/s |
| Paquete `oQ4e-mtp` (comparativa) | 105 tokens/s greedy / 95 muestreada | no aplica |

El cuello de botella antes del PR 7224 era la conversion BF16->FP32 de `lm_head` en cada paso (~28 ms). La memoria notificada por oMLX para el modelo cargado es de 57,7 GB, y la cache KV suma unos 10 GiB por millon de tokens.

## Requisitos de hardware

- Memoria unificada: 57,7 GB para los pesos cargados; con contexto corto encaja en un Mac de 64 GB, y la ventana completa de 1.048.576 tokens requiere 128 GB (≈57,7 GB de pesos + ≈10 GiB de KV cache completo).
- GPU recomendadas: Apple Silicon de 128 GB (el autor prueba en M5 Max de 128 GB). No hay soporte documentado para CUDA; no disponible para A100, H100 o RTX 4090.
- ¿Cabe en GPU consumer? Solo en Mac con memoria unificada; en GPUs consumer discretas (24-24 GB) no cabe sin recuantizacion adicional, que este paquete no ofrece.
- Motores de despliegue: exclusivamente el runtime `mistral_large5` de oMLX (probado con oMLX 0.8.10.dev1 y oMLX main en 4d2cf892, fecha 2026-12-30). El autor indica explicitamente que no lo ha probado en otros runtimes MLX; no hay soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: ver tabla de benchmarks; en oMLX main con PR 7224 se alcanzan 64-80 tokens/s greedy y 59-66 muestreados en una peticion, y ~40 tokens/s por peticion con dos peticiones long-context simultaneas.
- Almacenamiento: 61,9 GB de repositorio en 12 shards; conviene reservar al menos 62 GB libres en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-lossless (este) | 95B totales / 7B activos (sin verificar) | 1.048.576 | MLX `mxfp4`/`mxfp8`, oMLX | 64-80 tokens/s greedy en M5 Max | Mistral 5 Ecosystem Open-Weight | HF, 141 descargas, 9 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible en la informacion | Stack de referencia de Mistral (FP8 en tensor con `.qscale_weight`) | no disponible | Mistral 5 Ecosystem Open-Weight | HF |
| mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95B / 7B | no disponible en la informacion | MLX con tronc y cabeza en 8 bits afines | 105 tokens/s greedy / 95 muestreada en M5 Max | no disponible | HF |

La diferencia clave entre las dos conversiones MLX es fidelidad frente a velocidad: `oQ4e-mtp` declara leer aproximadamente la mitad de bytes en tronc y `lm_head` y ser mas rapido, mientras que este build reproduce los pesos exactos del release (bit-identicos en los 58 expertos MXFP4 y con 0,57% de RMS relativo medio respecto a `oQ4e-mtp`).

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre sesgos del modelo base ni de la conversion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo es de tipo generalista con herramientas, por lo que el riesgo persiste y debe mitigarse con validacion externa.
- Compatibilidad limitada: solo funciona en oMLX (runtime `mistral_large5`) y no se ha probado en otros runtimes MLX; su uso en Linux, CUDA o en servicios de inferencia estandar no esta soportado.
- Version minima de oMLX: sin el PR #7224 (incluido en versiones posteriores a 0.8.10.dev1) el rendimiento cae a la mitad por la copia BF16->FP32 de `lm_head` en cada paso.
- Con dos peticiones long-context simultaneas, oMLX desactiva MTP en el lote y el throughput por peticion baja a ~40 tokens/s.
- Licencia: Mistral 5 Ecosystem Open-Weight; la seccion 2 exige licencia comercial separada de Mistral para negocios de Model-as-a-Service y empresas con mas de 1.000 millones de dolares de ingresos anuales. No es una licencia permisiva sin condiciones.
- Conversion no oficial: el autor advierte que no esta afiliado ni respaldada por Mistral AI; no debe tratarse como release oficial.
- Contexto maximo no probado en produccion: el autor valida hasta 1.048.576 tokens y capacity de memoria en 128 GB, pero no publica evaluaciones de degradacion de calidad a longitudes extremas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikolai-bratanov/NemoChonk-Nano-95B-A7B-Preview-MLX-lossless
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision base citada: `001e8a39c5a0559a4da5683056bcc5547f0a2a18`
- Paquete alternativo de 8 bits: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- PR de oMLX con la correccion de `lm_head`: https://github.com/jundot/omlx/pull/7224
- Licencia (LICENSE.md en el repositorio del modelo): https://huggingface.co/nikolai-bratanov/NemoChonk-Nano-95B-A7B-Preview-MLX-lossless/blob/main/LICENSE.md
