# of1-felix/Qwen4-35B-A3B-W4A16

## Resumen

Qwen4-35B-A3B-W4A16 es una cuantizacion no oficial en INT4 (esquema W4A16) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario of1-felix. El objetivo declarado es permitir la ejecucion del modelo en vLLM sobre una unica GPU NVIDIA A100 de 40 GB, algo inviable con los pesos en BF16. La cuantizacion afecta exclusivamente a los expertos MoE (40 capas mas la cabeza MTP), que se almacenan en INT4 simetrico con grupo de 32 mediante `compressed-tensors` en formato `pack-quantized`; el resto de componentes (atencion, atencion lineal, router, experto compartido, vision, embeddings y `lm_head`) permanecen en BF16.

El modelo mantiene la arquitectura MoE del original, con 35B parametros totales y aproximadamente 3B activos por token, y soporta entrada de imagen y texto (`image-text-to-text`). La cuantizacion es data-free: las escalas por grupo se eligen mediante busqueda MSE con recorte, sin datos de calibracion. La tabla de embeddings n-gram (PLE) se copia sin cambios desde la version FP8 oficial en formato FP8.

Su relevancia practica es acotada pero concreta: reduce el peso de los expertos a 4 bits para que el modelo quepa en 40 GB de VRAM con margen para cache KV, manteniendo las capas sensibles en BF16. No esta afiliado ni respaldado por el equipo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, con atencion lineal y cabeza MTP) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nombre) |
| Longitud de contexto | 131072 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | INT4 W4A16 simetrico, grupo 32, `pack-quantized`; tabla PLE en FP8; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE), atencion lineal en parte de las capas y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. Esta ficha describe la cuantizacion, no un entrenamiento nuevo: no se ha realizado entrenamiento ni ajuste fino, y no se dispone de datos sobre el corpus, numero de tokens o metodo de alineacion del modelo original.

La innovacion tecnica de esta version es el esquema de cuantizacion: los bloques de expertos de 40 capas mas la cabeza MTP se cuantizan a INT4 con grupo de 32 y escalas obtenidas por busqueda MSE con recorte, sin datos de calibracion. Las escalas de cada grupo se eligen de forma independiente, lo que produce un error relativo medio de peso de 0.090 (maximo 0.098) en los bloques de expertos. La tabla de embeddings n-gram (PLE) se hereda en FP8 desde la revision FP8 oficial, y las capas de atencion, router, experto compartido, vision, embeddings y `lm_head` se mantienen en BF16 para preservar precision en los componentes mas sensibles. Se modificaron `config.json` y `model.safetensors.index.json`; tokenizer y processor quedan sin cambios.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y con modo de pensamiento (etiquetas think), con parser de razonamiento `qwen4` en vLLM.
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, con torre de vision en BF16.
- Generacion de codigo y matematicas, con soporte de tool calling y parser de llamadas a herramientas `qwen4`.
- Uso en agentes y razonamiento multi-paso mediante tool calling y decodificacion especulativa MTP.
- Contexto largo de hasta 131072 tokens, con cache de prefijos habilitable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa con la cabeza MTP (3 tokens especulativos en la configuracion de ejemplo).

## Casos de uso

- Despliegue en una unica A100 de 40 GB: el caso de uso principal declarado por el autor. Los pesos ocupan 23.7 GiB y quedan 9.3 GiB para cache KV (unos 353.000 tokens), lo que permite servir el modelo en una GPU de gama de datacenter sin multi-GPU.
- Procesamiento de documentos largos: con 131072 tokens de contexto y cache de prefijos, el modelo puede resumir o consultar documentos extensos; el autor verifico la recuperacion de un dato en un prompt de 55.851 tokens.
- Asistentes con tool calling: el soporte de `--enable-auto-tool-choice` y parser `qwen4` permite integrar el modelo en flujos de agentes que invocan funciones externas.
- Razonamiento matematico en produccion: en GSM8K con 200 preguntas y modo thinking desactivado obtuvo 194/200 y 196/200 en dos ejecuciones, lo que lo hace adecuado para tareas de calculo y resolucion de problemas con verificacion posterior.
- Analisis de imagenes con texto: el pipeline image-text-to-text permite extraer informacion de capturas o documentos escaneados, aunque el autor advierte que en su unica prueba sintetica el modelo omitio parte del texto.
- Servicio de inferencia compatible con OpenAI: vLLM expone un endpoint compatible con la API de OpenAI, util para sustituir modelos propietarios en aplicaciones existentes.
- Evaluacion e investigacion de cuantizacion: sirve como referencia reproducible de un esquema W4A16 data-free sobre un MoE grande, con metricas de error de peso publicadas.

## Benchmarks y rendimiento

El autor no publica una evaluacion completa; solo comprobaciones pequenas y sin comparacion contra el BF16 original.

| Prueba | Resultado | Notas |
|---|---|---|
| Error relativo medio de peso (bloques de expertos) | 0.090 (maximo 0.098) | Cuantizacion INT4 grupo 32 |
| GSM8K, 200 preguntas, thinking off | 194/200 y 196/200 | Dos ejecuciones |
| Recuperacion de un dato en prompt de 55.851 tokens | Correcta | Prueba de contexto largo |
| Vision, imagen sintetica de lectura de texto | Parcial | El modelo omitio parte del texto |

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos: 23.7 GiB en la configuracion probada por el autor.
- VRAM para cache KV: 9.3 GiB restantes en A100 40 GB, equivalentes a unos 353.000 tokens con `--gpu-memory-utilization 0.90`.
- Memoria host: la tabla n-gram (PLE) permanece en RAM del sistema; la maquina de prueba tenia 64 GB de RAM.
- GPU recomendada: NVIDIA A100 40 GB, unico hardware probado por el autor.
- GPU consumer: no disponible; no hay pruebas en RTX 4090 ni similares, y el peso de 23.7 GiB mas cache KV excede la VRAM de 24 GB en la mayoria de configuraciones.
- Motor de despliegue: vLLM 0.36 o nightly; probado solo con `vllm/vllm-openai:nightly-9192bb291ca9f67c264152a46458a9dbf97daf48`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| of1-felix/Qwen4-35B-A3B-W4A16 | 35B totales, aprox. 3B activos | 131072 | INT4 W4A16 (expertos) + FP8 (PLE) + BF16 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, aprox. 3B activos | no disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales, aprox. 3B activos | no disponible en esta ficha | FP8 | Apache 2.0 | Hugging Face |

La ventaja de la version W4A16 frente a BF16 y FP8 es el menor consumo de VRAM en los expertos, a costa de un error de cuantizacion medido de 0.090 en esos bloques. No se dispone de comparativas de rendimiento frente a otras cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta afiliada ni respaldada por el equipo de Qwen; el autor recomienda precaucion en produccion.
- Error de cuantizacion: error relativo medio de peso de 0.090 (maximo 0.098) en los bloques de expertos; no se comparo contra el BF16 original, por lo que no se cuantifica la perdida de calidad global.
- Vision poco validada: en la unica prueba sintetica de lectura de texto el modelo omitio parte del contenido; el autor recomienda probar entradas de imagen antes de confiar en ella.
- Compatibilidad de software restringida: requiere vLLM 0.36 o nightly y la flag `--trust-remote-code`; probado solo con una imagen concreta de vLLM.
- Memoria host: la tabla n-gram permanece en RAM del sistema, lo que exige decenas de GB de memoria host (64 GB en la maquina de prueba).
- Idiomas: no se especifican los idiomas soportados.
- Sesgos y alucinacion: no hay informacion proporcionada sobre sesgos; como cualquier modelo generativo, puede alucinar, y no se han publicado evaluaciones de fiabilidad.
- Licencia: Apache 2.0, igual que el modelo original, sin restricciones adicionales conocidas para uso comercial.
- Recuento de parametros no verificado: el tamano de 35B y los 3B activos proceden del nombre del modelo, no de un recuento verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/of1-felix/Qwen4-35B-A3B-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
