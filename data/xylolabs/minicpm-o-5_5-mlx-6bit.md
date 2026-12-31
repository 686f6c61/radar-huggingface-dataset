# Xylolabs/MiniCPM-o-5_5-MLX-6bit

## Resumen

MiniCPM-o-5_5-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo omni-modal MiniCPM-o 5.5 de OpenBMB, publicada por Xylolabs y pensada para ejecucion en Apple Silicon (Mac con chips M). El modelo base es un agente omni-modal nativo full-duplex con arquitectura MoE de 35B parametros totales y 3B activos (35B-A3B), capaz de procesar texto, imagen y audio grabado, y de generar texto, manteniendo el razonamiento y la comprension vision-lenguaje de la familia MiniCPM-V.

La relevancia de esta variante concreta es practica: reduce el checkpoint a 30,528 GB en pesos de 6 bits con una perdida media de KL de 0,010693 y un 96,85% de coincidencia top-1 frente a la conversion BF16 sin cuantizar, lo que permite desplegar un modelo omni-modal de gran tamano en hardware local de Apple con una degradacion de calidad medida y acotada.

El adaptador incluido acepta texto, imagenes y audio grabado, y genera unicamente texto. Los pesos de enrutamiento del MoE se almacenan en BF16 dentro del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (35B-A3B) sobre transformer omni-modal; inferencia via MLX / mlx-vlm |
| Parametros totales | 35B (segun model card del modelo base) |
| Parametros activos | 3B (segun model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien variantes de 4, 5 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 30,5 GB; adaptador en wheel Python (`minicpmo55_mlx-0.1.0-py3-none-any.whl`) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o 5.5 emplea una arquitectura Mixture-of-Experts de 35B parametros totales con 3B activos, disenada como agente omni-modal nativo full-duplex: comparte una unica linea temporal entre video en directo, audio, habla, razonamiento y llamadas a herramientas mediante multiplexacion por division temporal (OmniAgent-Flow). Incluye mejoras de eficiencia como Lookahead Expert Scheduling 2.0 (LES 2.0), que extiende la planificacion anticipada de expertos desde la decodificacion hasta el prefill, y optimizaciones on-device que reducen la huella de memoria un 82% (de 42,4 a 7,58 GiB) y la latencia P95 de decision por fotograma de 2,28 s a 0,88 s.

Esta ficha corresponde a la cuantizacion de 6 bits realizada por Xylolabs con la libreria MLX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion de accuracy de la cuantizacion se realizo con MLX CUDA sobre NVIDIA H200, comparando WikiText-2, chat y texto reservado frente a la conversion MLX BF16 sin cuantizar del modelo original.

## Capacidades

- Generacion de texto con razonamiento y modo de pensamiento (etiquetas think, desactivable mediante `enable_thinking=False` en el chat template).
- Comprension vision-lenguaje: el modelo base conserva las capacidades de MiniCPM-V 4.7.
- Entrada de audio grabado y vision en tiempo real (en el modelo base, conversacion full-duplex).
- Llamada a herramientas nativa en modo full-duplex (OmniAgent-Flow), con capacidad de actuar mientras el usuario habla y de adaptarse a interrupciones.
- Razonamiento multi-paso y comportamiento de agente.
- Interaccion full-duplex personalizable mediante DuFlex (que observa el agente, cuando habla o actua en silencio, que herramientas usa y como se muestran los resultados).
- En esta variante MLX, el adaptador acepta texto, imagenes y audio grabado y genera solo texto.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el checkpoint de 6 bits (30,5 GB) cabe en equipos con memoria unificada amplia y permite ejecutar un modelo omni-modal sin depender de la nube, usando mlx-vlm como runtime.
- Atencion al cliente con entrada de audio e imagen: el adaptador acepta audio grabado e imagenes, de modo que puede transcribir y razonar sobre una consulta de voz acompanada de una captura de pantalla en un unico turno.
- Agente de escritorio con tareas en segundo plano: el modelo base se integra con CPM-o Desktop, Codex y Claude Code para ejecutar tareas de fondo durante una interaccion en directo; la variante MLX sirve para prototipar ese flujo en local.
- Analisis de documentos con imagenes: al conservar la comprension vision-lenguaje de MiniCPM-V 4.7, puede extraer informacion de capturas, diagramas o fotos y responder preguntas sobre ellas.
- Evaluacion comparativa de cuantizaciones: el autor publica resultados de KL y top-1 por tamano (4, 5, 6 y 8 bits), lo que permite elegir el equilibrio entre huella de memoria y fidelidad en un pipeline de investigacion.
- Prototipado de agentes full-duplex: con DuFlex se puede definir el comportamiento del agente (que observa, cuando actua, que herramientas invoca) sin andamiaje fragil, usando el checkpoint cuantizado para iterar rapido en local.
- Clasificacion y resumen de contenido multimedia: al aceptar imagen y audio y generar texto, encaja en tareas de etiquetado y resumen de material audiovisual en lotes.

## Benchmarks y rendimiento

Resultados de accuracy de la cuantizacion publicados por el autor (MLX CUDA sobre NVIDIA H200, frente a la conversion MLX BF16 del modelo original):

| Cuantizacion | Tamano (GB) | Mean KL (menor es mejor) | Mean top-1 (mayor es mejor) |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 22,455 | 0,032283 | 93,82% |
| Xylolabs MLX 5-bit | 26,501 | 0,013843 | 96,12% |
| Xylolabs MLX 6-bit | 30,528 | 0,010693 | 96,85% |
| Xylolabs MLX 8-bit | 38,581 | 0,008531 | 97,23% |

Resultados del modelo base MiniCPM-o 5.5 citados en la model card (comparados con modelos omni-modales de menos de 100B):

| Benchmark | MiniCPM-o 5.5 | Referencia citada |
|---|---:|---:|
| Omni-StreamingEval | 76,6 | Doubao-Seed-Realtime-1.0: 61,5 |
| FDB v1.5 | 86,4 | GPT-Live-1: 80,1 |
| FDB v3 | 60,0 | Gemini 4 Live: 59,0 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de texto o codigo (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint de 6 bits ocupa 30,528 GB en disco y la primera ejecucion descarga esa misma cantidad; se necesita memoria unificada suficiente para los pesos mas el overhead de inferencia (no se especifica el overhead exacto).
- GPU recomendadas: Apple Silicon (Mac con chips M) es el objetivo declarado, ya que usa MLX; la evaluacion de accuracy se hizo con MLX CUDA sobre NVIDIA H200.
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA de consumo; en Apple Silicon depende de la memoria unificada del equipo (no se indica el minimo).
- Opciones de despliegue: mlx-vlm (libreria declarada), con adaptador instalable via `uv pip install` del wheel publicado; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles para esta variante. El modelo base cita latencia P95 de decision por fotograma de 0,88 s con LES 2.0 en M4 iPad, pero corresponde al modelo original, no a este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-5_5-MLX-6bit (esta ficha) | 35B totales / 3B activos | no disponible | Mean KL 0,010693; top-1 96,85% frente a BF16 | Apache 2.0 | Hugging Face, libreria MLX |
| MiniCPM-o-5_5-MLX-4bit | 35B / 3B | no disponible | Mean KL 0,032283; top-1 93,82% | Apache 2.0 | Hugging Face, 22,455 GB |
| MiniCPM-o-5_5-MLX-8bit | 35B / 3B | no disponible | Mean KL 0,008531; top-1 97,23% | Apache 2.0 | Hugging Face, 38,581 GB |
| MiniCPM-o 5.5 (base, BF16) | 35B / 3B | no disponible | Referencia de comparacion de las cuantizaciones | Apache 2.0 | Hugging Face, openbmb |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: Mean KL de 0,010693 y top-1 del 96,85% frente a BF16, por lo que no es equivalente exacto al modelo original.
- El adaptador de esta variante genera solo texto, aunque acepte audio e imagen; no reproduce la salida de voz del modelo base.
- Los pesos de enrutamiento del MoE se guardan en BF16, lo que implica una parte del checkpoint no cuantizada a 6 bits.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; deben asumirse los del modelo base y verificarse antes de produccion.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse los ficheros LICENSE y NOTICE del repositorio, incluidos los del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado por la plataforma; conviene validar el checkpoint antes de adoptarlo.
- La ejecucion esta orientada a MLX (Apple Silicon); no se documentan rutas de despliegue para CUDA, vLLM o llama.cpp en esta variante.
- El modelo base se describe como agente full-duplex con llamadas a herramientas en tiempo real; su uso en produccion requiere gestionar interrupciones, latencia y comportamiento de las herramientas, aspectos no cubiertos por esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-6bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/minicpm-o-5_5-mlx-6bit/
- Repositorio GitHub de MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o
- Documentacion de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog del modelo: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground: https://platform.modelbest.ai/playground/duplex
- Guia de API: https://platform.modelbest.ai/console/docs/api/o5_5
- Variante 4-bit: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-4bit
- Variante 5-bit: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-5bit
- Variante 8-bit: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-8bit
- Papers citados en los tags: arxiv:2604.27393 y arxiv:2408.01800
