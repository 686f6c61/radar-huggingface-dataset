# Xylolabs/Hy4.1-flash-EXL3-3.0bpw

## Resumen

Hy4.1-flash-EXL3-3.0bpw es una cuantizacion EXL3 (ExLlamaV3) a 3,0 bits por peso del modelo multimodal Hy4.1-flash de Tencent, realizada por Xylolabs a partir de los pesos BF16 oficiales (revision `0db369642c`). El modelo base es un Mixture-of-Experts de 220.000 millones de parametros totales —de los cuales 64.000 millones corresponden a parametros Engram— con solo 12.000 millones activos por token, y acepta de forma nativa texto e imagen como entrada para generar texto.

La cuantizacion reduce el repositorio a 96,2 GB y la memoria de GPU necesaria para inferencia a unos 65 GB (67 GB con 131.072 tokens de contexto), lo que permite servir un modelo de 220B en una unica GPU de 80 GB. Ademas, el modelo requiere una tabla n-gram de 33 GB (`ngram_embedding.safetensors`) que se lee desde disco, por lo que conviene alojarla en SSD.

Es relevante ahora porque demuestra que un MoE multimodal de 220B con ventana de 1M tokens del modelo original puede desplegarse en hardware de un solo nodo con perdida de calidad medida (KL 0,0458 frente al BF16 en sus propias respuestas, con 95,6% de acuerdo Top-1), a costa de una licencia propia de Tencent y de requerir ExLlamaV3 y TabbyAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 42 capas de backbone linguistico: 1 capa densa feed-forward y 41 capas MoE; Hyper-Connections de identidad (iHC); parametros Engram |
| Parametros totales | 220.000 millones en el modelo base (64.000 millones son parametros Engram); 31.565.945.933 parametros segun metadatos del Hub para esta cuantizacion |
| Parametros activos | 12.000 millones por token |
| Longitud de contexto | Hasta 1.000.000 tokens en el modelo base; el ejemplo de despliegue de esta cuantizacion usa 32.768 tokens, y se indican 67 GB de GPU con 131.072 tokens |
| Tipos de cuantizacion | EXL3 a 3,0 bits por peso (version 4,0 bpw disponible aparte) |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Tencent Hy License, Version 1.0 (`tencent-hy-license`) |
| Formato de pesos | Safetensors en formato EXL3 (requiere ExLlamaV3) |

## Arquitectura y entrenamiento

El backbone linguistico tiene 42 capas: una capa densa feed-forward seguida de 41 capas MoE, con Hyper-Connections de identidad (iHC) para la conexion entre capas. El modelo totaliza 220.000 millones de parametros, de los que 64.000 millones son parametros Engram, y activa 12.000 millones por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La entrada es multimodal nativa (texto e imagen) y la salida es texto. El modelo base emplea decodificacion especulativa mediante un drafter DFly2.1, aunque esta cuantizacion no puede cargar dicho drafter.

Esta ficha corresponde exclusivamente a la cuantizacion realizada por Xylolabs desde los pesos BF16 de Hy4.1-flash: no se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base. La perdida de calidad de la cuantizacion esta medida frente al BF16: divergencia KL de 0,0458 en las respuestas propias del modelo, 0,0778 en WikiText-2 y 0,0768 en texto reservado, con un 95,6% de acuerdo Top-1; supera 9 de 9 comprobaciones en TabbyAPI, dos de ellas con imagenes. La variante de 4,0 bpw mejora a KL 0,0150 en respuestas propias y 97,4% Top-1.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada de imagenes: el pipeline es `image-text-to-text`, con soporte de vision en TabbyAPI (`--vision true`).
- Modo de razonamiento activado por defecto: el modelo "piensa" antes de responder; puede desactivarse con `"chat_template_kwargs": {"reasoning_effort": "no_think"}`.
- Contexto muy largo: hasta 1M tokens en el modelo base y 131.072 tokens en el ejemplo de despliegue de esta cuantizacion.
- Uso de comandos informaticos (computer use) y desarrollo frontend, segun las mejoras destacadas por la model card del modelo base.
- Capacidades de trabajo de conocimiento cotidiano.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de documentos e imagenes en un solo flujo: al aceptar texto e imagen de forma nativa y contar con un contexto de hasta 1M tokens, puede procesar capturas de pantalla, graficos y textos largos en una misma conversacion sin trocear.
- Automatizacion de navegacion y computer use: la model card del modelo base destaca mejoras en computer use, por lo que el modelo sirve para agentes que interpretan pantallas y deciden acciones sobre interfaces.
- Generacion de codigo frontend: las mejoras de desarrollo frontend del modelo base lo hacen adecuado para tareas de generacion y revision de interfaces a partir de descripciones o imagenes.
- Servicio de asistencia en un unico nodo de 80 GB: con 65 GB de GPU en 3,0 bpw, es viable servir un MoE de 220B en una A100/H100 de 80 GB, frente a los 114,7 GB de la variante 4,0 bpw.
- Razonamiento con verificacion previa: el modo think por defecto ayuda en tareas de razonamiento multistep; la variante `no_think` reduce latencia cuando no se necesita deliberacion.
- Procesamiento de corpus largos en chino e ingles: la combinacion de contexto de 1M tokens y soporte de los dos idiomas permite tareas de resumen o extraccion sobre documentos extensos, con la tabla n-gram en SSD para acelerar prompts largos.
- Analisis visual de baja concurrencia: el modelo ocupa casi toda una GPU de 80 GB, asi que encaja en pipelines batch o de investigacion mas que en servicios de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de calidad publicados son metricas de cuantizacion frente al modelo BF16:

| Cuantizacion | Tamano | KL respuestas propias | KL WikiText-2 | KL texto reservado | Top-1 | Comprobaciones |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 4.0 bpw | 114,7 GB | 0,0150 | 0,0287 | 0,0319 | 97,4% | 9/9 |
| Xylolabs EXL3 3.0 bpw | 96,2 GB | 0,0458 | 0,0778 | 0,0768 | 95,6% | 9/9 |

Las comprobaciones consisten en nueve tareas cortas ejecutadas en TabbyAPI, dos de ellas con imagenes.

## Requisitos de hardware

- VRAM para inferencia: 65 GB de GPU en la configuracion del ejemplo, 67 GB con 131.072 tokens de contexto, mas 33 GB de tabla n-gram (`ngram_embedding.safetensors`) que se lee desde disco fila a fila; con `--ngram-ram true` se carga en memoria principal.
- GPU recomendadas: NVIDIA de 80 GB (A100 80 GB, H100) para caber en un solo dispositivo con margen; no se dispone de datos para configuraciones multi-GPU.
- GPU de consumo: no cabe en tarjetas de consumo tipo RTX 4090 (24 GB); se necesitan al menos 65 GB de VRAM mas la tabla n-gram.
- Almacenamiento: el repositorio ocupa 96,3 GB; se recomienda SSD para la tabla n-gram por su lectura por filas.
- Despliegue: ExLlamaV3 (version 1.7.5 o posterior) con TabbyAPI como servidor, que expone una API compatible con OpenAI en `http://127.0.0.1:5000/v1`; el chat con agentes mediante el prompt de inicio rapido de la model card. Frameworks como vLLM o SGLang se documentan para el modelo base, no para estos pesos EXL3.
- Software: git, Python 3.10 a 3.14, ExLlamaV3 y PyTorch instalados con `./start.sh --update-deps`.
- Limitacion del drafter: esta cuantizacion no puede cargar el drafter de decodificacion especulativa de Hy4.1-flash.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Hy4.1-flash-EXL3-3.0bpw | 220B totales, 12B activos | Hasta 1M en el base; ejemplo con 131.072 | EXL3, 96,2 GB | Tencent Hy License 1.0 | KL 0,0458 y 95,6% Top-1 frente al BF16 |
| Xylolabs Hy4.1-flash-EXL3-4.0bpw | 220B totales, 12B activos | Igual | EXL3, 114,7 GB | Tencent Hy License 1.0 | KL 0,0150 y 97,4% Top-1; mayor calidad y tamano |
| tencent/Hy4.1-flash (BF16) | 220B totales, 12B activos | Hasta 1M tokens | Peso completo original | Tencent Hy License 1.0 | Referencia de calidad; incluye drafter DFly2.1 |
| Alternativas de otros MoE multimodales | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con datos en ingles y chino, pueden aparecer sesgos especificos de esos idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; el modelo genera razonamiento interno activado por defecto, lo que puede alargar las respuestas y aumentar la probabilidad de contenido incorrecto si no se verifica.
- Idioma: solo ingles y chino (`en`, `zh`); no se declara soporte de castellano.
- Perdida de calidad por cuantizacion: la variante de 3,0 bpw presenta una KL de 0,0458 frente al BF16 y un 95,6% de acuerdo Top-1, peor que la de 4,0 bpw (0,0150 y 97,4%); para tareas sensibles a la fidelidad puede preferirse 4,0 bpw o el modelo original.
- Licencia: Tencent Hy License, Version 1.0, con condiciones propias que deben revisarse antes de cualquier uso comercial; se distribuye como `license: other`, no como licencia permisiva.
- Hardware: exige al menos 65 GB de VRAM mas 33 GB de tabla n-gram en SSD, lo que descarta GPU de consumo.
- Tooling especifico: los pesos solo son cargables con ExLlamaV3 1.7.5 o posterior via TabbyAPI; no se confirma su funcionamiento en vLLM, SGLang u Ollama.
- Sin decodificacion especulativa: el drafter DFly2.1 del modelo base no es compatible con esta cuantizacion, por lo que no se puede acelerar la generacion con el.
- Version del contexto: aunque el modelo base admite 1M tokens, la configuracion de ejemplo de esta cuantizacion usa 32.768 tokens; el uso a 131.072 tokens se documenta por consumo de memoria (67 GB) pero no con mediciones de calidad a esa longitud.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Model card en chino del base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- Variante 4.0 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Benchmarks detallados (en el repo): https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw/blob/main/LICENSE
