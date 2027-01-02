# Xylolabs/Ornith-1.5-9B-EXL3-4.0bpw

## Resumen

Ornith-1.5-9B-EXL3-4.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a ~4.0 bits por peso del modelo base ornith-ai/Ornith-1.5-9B, publicada por Xylolabs. Su proposito es reducir el peso en disco y la huella de VRAM del modelo original (teoricamente 9B parametros) hasta los 6,96 GB del archivo safetensors, manteniendo una fidelidad alta frente a los pesos BF16: KL media de 0,0363 y 92,42 % de coincidencia top-1 segun los datos publicados por el autor.

La ficha de Hugging Face declara arquitectura qwen3_5, licencia MIT y libreria exllamav3, con el pipeline text-generation. El repo ocupa 7,0 GB y el campo de parametros del Hub refleja 3.480.931.712 elementos, aunque la nomenclatura 9B del nombre del modelo sugiere un tamano nominal de 9.000 millones de parametros; la discrepancia debe verificarse antes de dimensionar el despliegue.

Es relevante ahora porque permite servir un modelo conversacional de tamano medio en GPUs de consumo de gama alta (24 GB) o en GPUs de datacenter con margen amplio para el cache KV, con una perdida de calidad medida y no estimada. No obstante, el checkpoint acaba de publicarse (1 de enero de 2027) con 0 descargas y 0 likes, por lo que no existe todavia validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (familia Qwen 3.5, transformer denso; detalles de capas y atencion no disponibles) |
| Parametros totales | 9B nominales segun el nombre del modelo; 3.480.931.712 segun los metadatos del Hub (dato no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4.0 bpw (capas de vision habilitadas a 6 bpw) |
| Idiomas soportados | no disponibles |
| Licencia | MIT, con terminos del modelo base en Apache-2.0 (LICENSE.base) |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3), archivo model.safetensors de 6,962109 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint ornith-ai/Ornith-1.5-9B (revision 489cb97981) realizada con ExLlamaV3 y el formato EXL3. La arquitectura subyacente pertenece a la familia qwen3_5, que por nomenclatura corresponde a un transformer denso con soporte multimodal: la model card menciona capas de vision, que se han mantenido a 6 bpw por ser mas sensibles a la cuantizacion, mientras que el resto de capas se han comprimido a ~4.0 bpw. No se dispone de informacion sobre el numero de capas, dimensiones de los tensores, tipo de atencion ni si incorpora mecanismos de razonamiento con etiquetas think.

Tampoco hay datos del proceso de entrenamiento del modelo base: no se indica numero de tokens, composicion del corpus, uso de RLHF, DPO u otro alineamiento. En cuanto a la cuantizacion, el autor reporta la evaluacion con ExLlamaV3 1.7.5 sobre NVIDIA H200 en 80 ventanas de WikiText-2, 40 de chat y 40 held-out: KL de divergencia de 0,0302 en WikiText-2, 0,0469 en chat y 0,0317 en held-out, con un 92,42 % de acuerdo top-1 de media frente a BF16. El repo incluye BENCHMARKS.md y accuracy-by-size.csv con los detalles.

## Capacidades

- Generacion de texto y conversacion multirround (pipeline text-generation, tag conversational).
- Capacidades multimodales de vision a traves de las capas de vision preservadas a 6 bpw (implicitas en la model card; el alcance exacto no se detalla).
- Razonamiento y generacion de codigo: no confirmados en la informacion disponible; dependen del modelo base.
- Tool calling y function calling: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta rellenado).
- Modo de razonamiento explicito (etiquetas think): no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local en GPU de consumo: con 6,96 GB de pesos en 4.0 bpw el modelo cabe en una RTX 4090 (24 GB) o una RTX 3090, dejando margen para cache KV con una ventana modesta; adecuado para prototipos de asistente conversacional en estacion de trabajo.
- Servidor de chat conversacional en produccion: integrarlo en TabbyAPI (el flujo recomendado por el autor) para exponer una API compatible con OpenAI, aprovechando que el formato EXL3 esta pensado para inferencia de baja latencia en GPUs NVIDIA.
- Evaluacion comparativa de cuantizaciones: con KL y coincidencia top-1 medidas frente a BF16, sirve como referencia para decidir si 4.0 bpw es suficiente antes de pasar a servir el modelo base sin cuantizar.
- Clientes con requisitos de licencia permisiva: la combinacion MIT mas terminos Apache-2.0 del base facilita su incorporacion en productos comerciales cerrados, previa revision de LICENSE, LICENSE.base y NOTICE.
- Inferencia en datacenter con GPUs de gama alta: el autor evaluo en H200; en ese entorno la cuantizacion reduce el footprint y permite lotes mayores o mayor numero de instancias por GPU.
- Escenarios con entrada de imagenes: al conservar las capas de vision a 6 bpw, el checkpoint es una opcion para tareas imagen-texto en entornos con la biblioteca exllamav3 y TabbyAPI con soporte multimodal.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor (ExLlamaV3 1.7.5, NVIDIA H200, comparacion con BF16 del modelo base):

| Metrica | Valor |
|---|---|
| Tamano del archivo | 6,962109 GB |
| KL WikiText-2 (80 ventanas) | 0,030220363 |
| KL chat (40 ventanas) | 0,046939237 |
| KL held-out (40 ventanas) | 0,031675758 |
| KL media | 0,036278453 |
| Coincidencia top-1 media | 92,4186 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores miden fidelidad de la cuantizacion, no calidad del modelo en tareas.

## Requisitos de hardware

- VRAM para inferencia: 6,96 GB solo de pesos; con cache KV, activaciones y overhead de ExLlamaV3, el consumo tipico se situara aproximadamente entre 9 y 14 GB, variable segun longitud de contexto y lote (no hay cifras oficiales).
- GPU recomendadas: NVIDIA H200 (entorno usado en la evaluacion del autor); en la practica, cualquier GPU NVIDIA con compute capability compatible con ExLlamaV3 y al menos 12-16 GB de VRAM.
- GPU de consumo: cabe en una RTX 4090, RTX 3090 o RTX 4080 Super (16 GB) con contexto moderado; no se recomienda la gama RTX 4060 de 8 GB porque apenas deja margen para el cache KV.
- Opciones de despliegue: TabbyAPI (recomendado en la model card, con hf download y start.sh); ExLlamaV3 como libreria. No es compatible directamente con llama.cpp, Ollama ni vLLM, que requieren GGUF o formatos propios; para esos entornos habria que usar otros checkpoints del mismo base.
- Latencia y throughput: no disponibles; no se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/Ornith-1.5-9B-EXL3-4.0bpw | 9B nominales (3,48 mil millones en metadatos del Hub) | no disponible | EXL3/safetensors | MIT (base Apache-2.0) | Publicado el 1 de enero de 2027, 0 descargas |
| ornith-ai/Ornith-1.5-9B (base) | 9B nominales | no disponible | no disponible | Apache-2.0 (segun LICENSE.base) | Referencia BF16 completa |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 9B | no disponible | GGUF, AWQ, GPTQ | Segun publicador | No verificadas en la informacion disponible |

No hay datos suficientes para comparar con alternativas de otros fabricantes de caracteristicas equivalentes; la comparativa aqui se limita al modelo base y a otras cuantizaciones del mismo.

## Limitaciones y advertencias

- Riesgo de degradacion por cuantizacion: la coincidencia top-1 media del 92,4 % implica que aproximadamente 7,6 de cada 100 predicciones difieren del BF16; sensible en tareas de codigo, matematicas o razonamiento de precision.
- Incoherencia en el conteo de parametros: 3.480.931.712 en los metadatos del Hub frente a los 9B del nombre; hay que verificar la configuracion real antes de planificar recursos.
- Sin validacion independiente: 0 descargas y 0 likes; publicacion del 1 de enero de 2027, sin informes de terceros.
- Idiomas no declarados: el campo de idiomas esta vacio, por lo que no hay garantia de rendimiento en castellano ni en otros idiomas distintos del predominante en el base.
- Contexto desconocido: no se publica la longitud maxima de contexto, lo que impide planificar el cache KV sin consultar la configuracion del modelo.
- Dependencia del ecosistema: formato EXL3/ExLlamaV3; no es portatil a vLLM, llama.cpp ni Ollama sin reconvertir.
- Licencia: MIT con terminos heredados Apache-2.0 del modelo base; hay que revisar LICENSE, LICENSE.base y NOTICE para obligaciones de atribucion.
- Alucinacion: no hay evaluaciones de alucinacion publicadas para el modelo base ni para esta cuantizacion; en un producto conversacional habra que anadir verificacion y filtros.
- Capacidades multimodales: la model card menciona capas de vision, pero no se documenta el formato de imagen admitido ni el pipeline de uso; no asumir soporte vision sin probarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio del autor referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark y CSV (en el repo del modelo): BENCHMARKS.md y accuracy-by-size.csv, accesibles desde la pagina del modelo en Hugging Face
