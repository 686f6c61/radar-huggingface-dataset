# Xylolabs/gemma-4-E4B-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E4B-MLX-3bit` es una cuantizacion de 3 bits en formato MLX de `google/gemma-4-E4B`, un modelo multimodal de Google DeepMind de la familia Gemma 4. Lo publica Xylolabs (usuario de Hugging Face) con fecha de creacion 11 de diciembre de 2026 y actualizacion 23 de diciembre de 2026, y esta orientado a inferencia local en hardware Apple Silicon mediante la libreria `mlx-lm`.

El modelo base pertenece a la gama de tamano E4B de Gemma 4, disenada para ejecucion en dispositivo: soporta texto, imagen y audio como entrada, con hasta 128K tokens de contexto en los modelos pequenos de la familia, modo de razonamiento configurable y soporte nativo de llamada a funciones. La cuantizacion reduce el repositorio a 3,7 GB, lo que permite cargar el modelo en equipos con memoria unificada limitada.

Su relevancia practica esta en la relacion tamano-calidad: la tabla publicada por el autor reporta una divergencia KL de 0,126246 frente a la referencia BF16 en WikiText-2 (80x512), con un 84,71 % de acuerdo top-1, y supera 7 de 7 comprobaciones de respuesta en decodificacion greedy. Es una opcion para prototipado y despliegue local en Mac, no para cargas de produccion que exijan fidelidad cercana al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base Gemma 4 combina variantes densas y MoE; no se especifica la de E4B en la informacion proporcionada) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para esta ficha; el modelo base E4B declara 128K tokens segun la documentacion de la familia |
| Tipos de cuantizacion | 3-bit (weight-only), esquema mixto por grupos de capas; cuantizaciones hermanas en 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible en la ficha; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), tamano de repo 3,7 GB |

Mapa de precision publicado por el autor:

| Grupo de capas | Precision |
|---|---|
| `language_model.model.embed_tokens` (con `lm_head` atado) | 6-bit affine, group_size=128 |
| `language_model.model.embed_tokens_per_layer` | 3-bit affine, group_size=128 |
| `per_layer_model_projection`, `per_layer_input_gate`, `per_layer_projection` | 8-bit affine, group_size=64 |
| `layers.*.self_attn.{q,k,v,o}_proj` | 6-bit affine, group_size=64 |
| `layers.*.mlp.down_proj` | 4-bit affine, group_size=128 |
| `layers.*.mlp.{gate,up}_proj` | 3-bit affine, group_size=128 |
| Pesos de RMSNorm y `layer_scalar` | BF16 |

## Arquitectura y entrenamiento

El artefacto es una conversion cuantizada del checkpoint `google/gemma-4-E4B` (hash citado en la model card: `11b8250ef59e`). El autor describe el metodo como cuantizacion OBS/GPTQ para MLX, con asignacion de bits no uniforme por grupo de capas: se preserva mayor precision en embeddings, proyecciones de atencion y proyecciones de entrada/salida por capa, y se comprime mas agresivamente en las proyecciones `gate` y `up` del MLP. La cuantizacion de `embed_tokens_per_layer` aplica recorte L2-MSE y ALS, con una reduccion declarada del 29,6 % en MSE. Las normas y escalares de capa se mantienen en BF16 para limitar la degradacion acumulada.

El entrenamiento del modelo base no se detalla en la informacion disponible: no hay datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO. La model card de Gemma 4 si menciona mejoras en razonamiento con modos de pensamiento configurables, capacidades multimodales ampliadas (texto, imagen con resolucion y relacion de aspecto variables, video y audio en E2B, E4B y 12B), soporte nativo del rol `system` y mejoras en pruebas de codigo con llamada a funciones nativa. Tampoco se documenta si la cuantizacion se calibro con un conjunto de datos concreto ni el numero de muestras usado.

## Capacidades

- Generacion de texto en modo texto puro a traves de `mlx_lm`, el unico modo documentado en la model card de la cuantizacion.
- Razonamiento con modo de pensamiento configurable en el modelo base; la ficha de la cuantizacion menciona "etiquetas think" solo de forma implicita al referirse a los modelos de razonamiento de la familia.
- Capacidades multimodales del modelo base: imagen con resolucion y relacion de aspecto variables, video y audio en los modelos E2B, E4B y 12B. La cuantizacion no documenta si conserva los componentes de audio y vision en precision util.
- Soporte nativo de llamada a funciones y flujos agenticos segun la documentacion de Gemma 4.
- Soporte del rol `system` en conversaciones, segun la documentacion de la familia.
- Multilinguismo: mas de 140 idiomas declarados para el modelo base.
- Codigo: la documentacion de la familia declara mejoras en pruebas de codigo.

## Casos de uso

- Prototipado de asistentes conversacionales en Mac: cargar el modelo con `mlx_lm.generate` o `mlx-lm` dentro de una aplicacion local y mantener conversaciones multi-turno con un contexto nominal de 128K tokens en el modelo base. La cuantizacion de 3 bits permite iterar rapido en equipos con memoria unificada de 16 GB o menos.
- Generacion de codigo en local para desarrolladores: usar el modelo como asistente offline en un portatil Apple Silicon, con el sesgo de que la calidad degradada (84,71 % de acuerdo top-1 frente a BF16) lo hace mas apropiado para borradores que para aceptar codigo sin revision.
- Extraccion estructurada de informacion en pipelines de documentos: aprovechar el soporte de rol `system` y de llamada a funciones del modelo base para emitir salidas en JSON o llamar a herramientas, con validacion posterior en el pipeline.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica tablas de KL y acuerdo top-1 entre 3, 4, 6 y 8 bits, lo que convierte este repo en un punto de referencia para investigadores que midan la relacion entre bits por peso y fidelidad en arquitecturas Gemma 4.
- Clasificacion y resumen de texto en entornos sin conexion: tareas de baja latencia y sin requisitos estrictos de fidelidad al modelo original, ejecutadas con decodificacion greedy como en las comprobaciones del autor.
- Preprocesado de audio en local en los submodelos con soporte nativo de audio, siempre que se verifique antes que la cuantizacion de 3 bits no degrada en exceso el codificador de audio del modelo base.
- Integracion en bucle de agentes exploratorios: el modelo base declara soporte de agentes y razonamiento multi-paso; esta variante sirve para pruebas de concepto en local antes de desplegar el modelo completo en infraestructura.

## Benchmarks y rendimiento

La model card publica mediciones de fidelidad frente a la referencia BF16 en `mlx-lm` (WikiText-2 con 80x512 y prosa reservada con 40x512). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Prosa reservada KL | top-1 | Comprobacion de respuesta |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta ficha) | 3,715 | 0,126246 | 84,71 % | 0,106294 | 85,57 % | 7/7 |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34 % | 0,023972 | 93,23 % | 7/7 |
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50 % | 0,007882 | 95,87 % | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64 % | 0,007503 | 95,92 % | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon mediante `mlx-lm`; el formato de pesos es MLX, por lo que no es utilizable directamente con motores CUDA como vLLM o TGI sin reconversion.
- Tamano del repositorio: 3,7 GB de pesos; la memoria unificada necesaria es superior al tamano de pesos para las estructuras de cuantizacion, el tokenizador y la caché KV. El autor no publica la huella exacta de memoria en ejecucion.
- Encaje en hardware de consumo: el objetivo declarado por el autor es "uso con memoria limitada"; cabe en equipos Apple Silicon de 16 GB o mas, siempre que se verifique la memoria real ocupada. No hay datos de ejecucion en GPU CUDA.
- Paralelo del autor: la version de 8 bits ocupa 7,930 GB y la de 4 bits 5,282 GB, lo que da una referencia de la escala de memoria del modelo base en BF16 (superior a 3,7 GB de forma significativa).
- Opciones de despliegue: `mlx_lm.generate` de `mlx-lm` y, segun la documentacion del autor, una guia en el Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B MLX 3-bit | no disponible | no disponible (base: 128K) | MLX safetensors | 3,715 GB | apache-2.0 | top-1 84,71 % (WikiText-2) |
| Xylolabs gemma-4-E4B MLX 4-bit | no disponible | no disponible (base: 128K) | MLX safetensors | 5,282 GB | apache-2.0 | top-1 92,34 % |
| Xylolabs gemma-4-E4B MLX 6-bit | no disponible | no disponible (base: 128K) | MLX safetensors | 6,400 GB | apache-2.0 | top-1 95,50 % |
| Xylolabs gemma-4-E4B MLX 8-bit | no disponible | no disponible (base: 128K) | MLX safetensors | 7,930 GB | apache-2.0 | top-1 95,64 % |
| google/gemma-4-E4B (base) | no disponible | 128K | no disponible | no disponible | apache-2.0 | referencia BF16 |

La comparativa mas util es interna a la propia familia de cuantizaciones de Xylolabs: cada paso de 3 a 4 bits anade 1,57 GB y sube el acuerdo top-1 del 84,71 % al 92,34 %. No hay comparaciones con modelos cuantizados equivalentes de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Degradacion medible frente a BF16: la divergencia KL de 0,126246 en WikiText-2 y el 84,71 % de acuerdo top-1 implican que aproximadamente 1 de cada 6 tokens generados difiere del modelo de referencia, con posible impacto en tareas de razonamiento y codigo.
- La cuantizacion es weight-only con bits no uniformes; no se documenta tratamiento especifico de activaciones ni calibracion reproducible.
- No esta claro que los componentes de audio y vision del modelo base sobrevivan a la cuantizacion de 3 bits: la model card solo demuestra ejecucion de generacion de texto.
- Formato MLX: no portable a vLLM, TGI o llama.cpp sin trabajo adicional de conversion; creado solo para Apple Silicon.
- Solo 446 descargas y 0 me gusta en el momento de la consulta, con publicacion reciente (diciembre de 2026): el artefacto carece de validacion independiente y de una comunidad de usuarios que reporte incidencias.
- El recuento de parametros del repositorio esta marcado como no verificado; no conviene inferir tamano de memoria o de pesos a partir de el.
- Idiomas no especificados en la ficha del artefacto; el soporte de mas de 140 idiomas proviene del modelo base y no hay pruebas de que la cuantizacion conserve la misma calidad en todos ellos.
- La licencia declarada es apache-2.0; conviene revisar los terminos de la licencia de Gemma 4 enlazados por Google, ya que la model card mezcla la declaracion de licencia de Xylolabs con la documentacion del modelo base.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible; para uso en produccion se recomienda validacion humana y filtros de salida.
- El autor no publica huella de memoria en ejecucion ni latencias, por lo que las estimaciones de despliegue deben medirse en el equipo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Cuantizaciones hermanas: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit, https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit, https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-3bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Informe tecnico de Gemma 4 (arXiv): https://arxiv.org/abs/2607.02770
- Repositorio de la herramienta de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
