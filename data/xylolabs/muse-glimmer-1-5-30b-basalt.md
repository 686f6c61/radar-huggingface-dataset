# Xylolabs/Muse-Glimmer-1.5-30B-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Basalt es un empaquetado cuantizado en un unico fichero del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicado por Xylolabs. El modelo base es un transformer causal denso de unos 29,6B parametros con un encoder de percepcion visual ViT-G/14 de ~1,8B parametros, disenado para flujos agenticos y generacion de codigo con enfasis en despliegue local eficiente. Su ventana de contexto supera el millon de tokens y acepta entradas de texto, imagen y video con salida en texto.

La variante Basalt empaqueta en un solo fichero de 19,31 GB los pesos de texto calibrados en NVFP4 (por debajo de 4,5 bits por peso), la torre de vision original de Meta y el drafter DFlash 2 de Meta para decodificacion especulativa. Esta orientada a GPU NVIDIA Blackwell (sm_120/sm_121) y se sirve con el motor `basalt`, que decodifica en W4A16 y hace prefill en W4A4. Segun la model card, en una DGX Spark (GB10, sm_121) alcanza 11,9 tok/s sin especulacion y 44,6 tok/s con el drafter DFlash 2.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de ~30B con contexto de 1M+ tokens en hardware de 24 GB o mas de VRAM, manteniendo una fidelidad declarada de top-1 del 94,41% en decodificacion W4A16 frente al modelo de referencia, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye encoder de vision de ~1,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, <4,5 bits por peso); decodificacion W4A16 y prefill W4A4 en Basalt; tambien existen GGUF, MLX 4-bit y Strata |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso upstream en USAGE_POLICY.md) |
| Formato de pesos | Basalt v8 (fichero unico .basalt); variantes GGUF, MLX 4-bit, NVFP4 y Strata |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas con dimension oculta de 6656, atencion con patron repetido [Local, Local, Local, Global], ventana deslizante de 2048 tokens, atencion con compuerta (gated attention) y GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1), dimension de cabeza 128. El FFN es SwiGLU con dimension intermedia de 19.968. La codificacion posicional es RoPE con theta = 500.000 aplicada solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales).

El encoder de percepcion es un ViT-G/14 de ~1,8B parametros, 50 capas, anchura 1536 y patch de 14, con un maximo de 4.096 tokens visuales por imagen. El entrenamiento combina contenido multimodal de fuentes publicas y de terceros; la model card no detalla el numero de tokens ni si hubo RLHF o DPO. Entre las innovaciones destacadas estan la destilacion con conciencia de cuantizacion, la decodificacion especulativa mediante el drafter DFlash 2 de Meta y el entrenamiento extendido en contexto para soportar 1M+ tokens. La variante Basalt anade escalas de peso compartidas (`weight_scale_2` unificado) en los grupos fusionados `attn_qgkv` y `mlp.gate/up`.

## Capacidades

- Generacion de texto y razonamiento con trazas de razonamiento mas concisas que la version 1.0.
- Generacion de codigo y tareas agenticas multi-paso.
- Entrada multimodal: texto, imagen y video (salida solo texto).
- Soporte de tool calling y uso de herramientas con secuencias de llamadas mas cortas.
- Manejo de contexto largo de 1M+ tokens para flujos de codigo y agentes de larga duracion.
- Decodificacion especulativa integrada mediante el drafter DFlash 2 para acelerar inferencia local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo de larga duracion: el contexto de 1M+ tokens permite mantener repositorios completos y trazas de conversacion extensas sin truncar, adecuado para tareas agenticas multi-paso.
- Asistentes de desarrollo integrados en IDE: el soporte de tool calling y las trazas de razonamiento concisas reducen el coste por tarea en pipelines de edicion y refactorizacion.
- Analisis de documentacion tecnica con imagenes: el encoder ViT-G/14 con hasta 4.096 tokens visuales por imagen permite interpretar diagramas, capturas de pantalla y planos junto a texto.
- Procesamiento de video para resumen y QA: la entrada de video nativa habilita extraccion de informacion de grabaciones sin pipelines externos de vision.
- Despliegue local en estaciones de trabajo: el empaquetado NVFP4 de 19,31 GB cabe en GPU Blackwell de 24 GB o mas, util para entornos con requisitos de privacidad.
- Atencion al cliente multimodal: conversaciones multi-turno con imagenes adjuntas gracias al contexto extendido y a la entrada de imagen.
- Generacion asistida en CI/CD: integracion via tool calling para revision de codigo y generacion de parches en pipelines automatizados.

## Benchmarks y rendimiento

La model card de Basalt publica metricas de fidelidad de cuantizacion (KL frente al modelo de referencia) sobre WikiText-2 (80 chunks), chat (36 chunks) y texto reservado (40 chunks) a 512 tokens por chunk, ademas de comprobaciones greedy:

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| W4A16 (decode) | 19,31 GB | 0,026015 | 0,011910 | 0,033670 | 0,023865 | 94,41% | 7/7 |
| W4A4 (prompt) | 19,31 GB | 0,052481 | 0,024484 | 0,059024 | 0,045330 | 92,12% | 7/7 |

Rendimiento en DGX Spark (Blackwell GB10, sm_121): 11,9 tok/s sin especulacion (`--spec 0`) y 44,6 tok/s con el drafter DFlash 2. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,31 GB de pesos en NVFP4; la model card indica 24 GB+ de VRAM para servir con `basalt`.
- GPU recomendadas: NVIDIA Blackwell (sm_120/sm_121), incluida la DGX Spark con GB10.
- Cabe en GPU de consumo Blackwell de 24 GB o mas; no hay datos para generaciones anteriores.
- Opciones de despliegue: motor `basalt` (rama `release/muse-glimmer` o siguiente release) con `basalt serve Muse-Glimmer-1.5-30B-NVFP4.basalt --kv nvfp4 --vision dynamic`; existen variantes GGUF, MLX 4-bit, NVFP4 y Strata para otros motores.
- Latencia y throughput: 11,9 tok/s sin especulacion y 44,6 tok/s con DFlash 2 en DGX Spark GB10.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia interna es la propia familia Muse Glimmer 1.5, con variantes GGUF, MLX 4-bit, NVFP4 y Strata del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento usa datos publicos y de terceros sin detalle de composicion.
- Riesgo de alucinacion: no cuantificado en la model card; como todo LLM generativo, requiere verificacion en produccion.
- Limitaciones de contexto o idioma: el contexto es de 1M+ tokens, pero los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0, con politica de uso upstream adicional en USAGE_POLICY.md que conviene revisar antes de uso comercial.
- Caveat de hardware: Basalt esta orientado exclusivamente a GPU NVIDIA Blackwell (sm_120/sm_121); en otras GPU hay que usar las variantes GGUF, MLX o NVFP4.
- Caveat de cuantizacion: los pesos NVFP4 estan por debajo de 4,5 bits por peso y la model card los declara pensados para entornos con memoria limitada; la fidelidad cae en modo prefill W4A4 (top-1 92,12% frente a 94,41% en decodificacion).
- Dependencia de motor: requiere la rama `release/muse-glimmer` de `basalt` hasta que se integre en `main` o en el siguiente release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante GGUF: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante NVFP4: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4
- Variante Strata: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Strata-tt-model
- Drafter DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Motor basalt: https://github.com/jesdga95/basalt
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
