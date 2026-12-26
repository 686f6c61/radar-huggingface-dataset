# tablinum/Moon-Beam-8B-A1B-GGUF-Preview

## Resumen

Moon-Beam 1 · 8B-A1B · GGUF es una cuantizacion en formato GGUF del modelo tablinum/Moon-Beam-8B-A1B, un modelo de generacion de texto de arquitectura MoE (mixture of experts) con 7.893.392.800 parametros totales y aproximadamente 1.000 millones de parametros activos, segun indica el propio autor. Lo desarrolla el usuario tablinum y esta disenado principalmente para ser ejecutado localmente con llama.cpp o con la herramienta terrabeam, que el autor distribuye para macOS, Linux y Windows.

El rasgo diferencial del modelo es la integracion de una libreria documental denominada "engram library": un indice externo (descarga por defecto de unos 6,6 GB, ampliable con `--pack wiki` para Wikipedia en ingles, 33,6 GB, o `--pack full`, 76 GB) que el modelo puede consultar mediante tool calling durante la respuesta. El autor reporta que, sobre las mismas 1.000 preguntas de SimpleQA, el modelo respondio correctamente 30 con la libreria cerrada y 601 con la libreria abierta, con los mismos pesos.

El modelo soporta modos de razonamiento ("thinking", activado por defecto y desactivable por peticion) y tool calling. Esta publicado bajo licencia MIT y su ventana de contexto alcanza 131.072 tokens, lo que lo situa en la categora de modelos pequenos de contexto amplio para despliegue local y aplicaciones de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), etiquetada como MoE en los tags del autor; no se detalla la arquitectura interna del transformer |
| Parametros totales | 7.893.392.800 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 1.000 millones (denominacion 8B-A1B); valor exacto no disponible |
| Longitud de contexto | 131.072 tokens (131K) |
| Tipos de cuantizacion | GGUF cuantizado; en la documentacion aparece Q4_K_M y una variante MTP (draft head) Q4_K_M; el resto de niveles no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp y terrabeam); pesos completos en tablinum/Moon-Beam-8B-A1B |
| Tamano del repositorio | 59,0 GB |
| Descargas y likes (Hub) | 6.535 descargas, 12 likes |
| Fecha de creacion | 2026-11-05 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo 8B-A1B: unos 7,9 mil millones de parametros totales con aproximadamente 1.000 millones activos por token, segun la nomenclatura del autor. La model card no desglosa el numero de capas, numero de expertos, dimension de atencion ni detalles del preprocesamiento, por lo que esos datos no estan disponibles. El autor menciona un "draft head" en una variante MTP (multi-token prediction) del peso, que se usa como mecanismo de decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp` con `--spec-draft-n-max 2`.

El entrenamiento y la composicion del dataset no se detallan en la informacion disponible: no se indica el numero de tokens de preentrenamiento, ni si hubo RLHF o DPO, ni la composicion de los datos. Lo que si se explicita es la infraestructura de conocimiento externo: la "engram library", un indice consultable con preguntas de evaluacion propias (EngramBench, 503 preguntas) y una libreria por defecto de 6,6 GB, ampliable a Wikipedia en ingles o a un pack completo de 76 GB. El modelo puede consultar esa libreria mediante tool calling, y el autor afirma que se midio el efecto de la libreria con los mismos pesos y las mismas preguntas en SimpleQA, EngramBench y AA-Omniscience.

## Capacidades

- Generacion de texto en ingles, con modo de razonamiento ("thinking") activado por defecto y desactivable por peticion mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling y function calling, necesario para consultar la libreria de engramas; el autor documenta tambien `--library-tool` para que el modelo busque de forma autonoma y `--memory long-term` para memoria entre conversaciones.
- Capacidad de ejecutar agentes de multiples pasos cuando se usa con herramientas externas; la documentacion cubre su integracion en Open WebUI, LM Studio, Ollama, Claude Code, Cursor, Continue, Cline y opencode.
- Consulta de una libreria de conocimiento descargable (6,6 GB por defecto; 33,6 GB con Wikipedia; 76 GB en el pack completo).
- Ventana de contexto de 131.072 tokens, adecuada para conversaciones largas o documentos extensos.
- Decodificacion especulativa en GPU mediante el draft head MTP.
- No se documentan capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno de hasta 131K tokens y, con `--library-tool`, consultar una base de conocimiento local (manuales, FAQ o procedimientos) en lugar de responder solo de memoria, lo que el autor cuantifica como un salto de 30 a 601 respuestas correctas en SimpleQA.
- Asistentes de desarrollo integrados en el editor: el tool calling y el soporte documentado para Cursor, Continue, Cline y opencode permiten usarlo para autocompletado, explicacion de codigo y consulta de documentacion tecnica local, con la libreria apuntando a la documentacion del proyecto.
- Agentes automaticos con memoria: combinando `--memory long-term` y `--library-tool` se puede desplegar un agente que recuerde preferencias entre sesiones y busque en un indice local para responder sobre datos de la organizacion.
- Preguntas y respuestas sobre un corpus interno: el modelo puede usarse como frontal de un indice de documentacion (por ejemplo, tablas propias o una wiki interna) sin depender de una API externa, dado que se sirve como API compatible con OpenAI en `http://127.0.0.1:8080/v1`.
- Despliegue on-premise o en portatil: al ser un MoE de 8B totales y ~1B activos en GGUF Q4_K_M, es viable en equipos con GPU de consumo, lo que encaja en entornos con requisitos de privacidad o sin acceso a internet.
- Investigacion en evaluacion de modelos con conocimiento externo: la libreria y los scripts de evaluacion publicados (EngramBench, SimpleQA, AA-Omniscience) sirven para reproducir experimentos sobre el efecto de la recuperacion externa en un modelo pequeno.
- Generacion asistida en entornos sin GPU: la documentacion reporta ejecucion con llama.cpp en CPU (con `-c 131072`), lo que permite usar el modelo como generador de borradores o resumidor en servidores sin acelerador.

## Benchmarks y rendimiento

El autor publica resultados propios en tres conjuntos, comparando con la libreria cerrada y abierta y con el razonamiento activado o desactivado. No se identifican resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible.

| Prueba (preguntas) | Thinking on, cerrada -> abierta | Thinking off, cerrada -> abierta | Que busca la libreria |
|---|---:|---:|---|
| EngramBench (503) | 12,1 % -> 86,5 % | 8,5 % -> 87,9 % | La tabla propia de cada pregunta |
| SimpleQA (1.000) | 3,0 % -> 60,1 % | 3,0 % -> 58,1 % | Wikipedia en ingles |
| AA-Omniscience (200) | 10,5 % -> 28,0 % | 7,5 % -> 27,0 % | Las tablas de cada campo, algunas no descargables |

Los resultados de AA-Omniscience corresponden a las tablas descargables; el autor senala que algunos conjuntos de esa prueba, como resumenes de investigacion, no estan disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso Q4_K_M ocupa del orden de 5 a 6 GB, coherente con un MoE de ~7,9B parametros cuantizado a 4 bits; el archivo concreto no se detalla en la informacion disponible. El repositorio completo pesa 59,0 GB por incluir todas las cuantizaciones.
- GPU recomendadas: no se especifican modelos concretos en la documentacion. Por tamano del peso Q4_K_M cabria en GPUs de consumo con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 para mayor paralelismo de contexto.
- Cabe en GPU de consumo: si, segun el tamano del archivo Q4_K_M y el hecho de que solo ~1B parametros estan activos; el autor no publica una lista de GPU verificadas.
- Opciones de despliegue: llama.cpp (a partir de la build b12078), terrabeam (0.7.5, 25 de diciembre de 2026), y servidores compatibles con la API OpenAI. La documentacion menciona integracion con Ollama, LM Studio, Open WebUI, Claude Code, Cursor, Continue, Cline y opencode. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica que la variante MTP con draft head acelera la generacion en GPU.
- Configuracion de muestreo recomendada por el autor: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0` con `--jinja -c 131072`.

## Comparativa con modelos similares

La informacion disponible no incluye comparativas con otros modelos de la misma categoria, y no se dispone de datos de benchmarks estandar para situarlo frente a alternativas. Se indica "no disponible" para una comparativa cuantitativa.

| Modelo | Parametros totales / activos | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| Moon-Beam-8B-A1B-GGUF-Preview | ~7,9B / ~1B | 131K | MIT | Solo EngramBench, SimpleQA y AA-Omniscience propios |
| Modelos similares de 7-8B con MoE o densos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: sin la libreria abierta, el rendimiento en preguntas factuales es muy bajo (3,0 % en SimpleQA y 12,1 % en EngramBench con razonamiento activo). Usarlo como base de conocimiento sin recuperacion externa no es recomendable.
- Sesgos conocidos: no se documentan análisis de sesgo en la informacion disponible; el modelo se limita al ingles, por lo que el sesgo linguistico y cultural de sus datos, no detallados, no esta evaluado.
- Limitaciones de idioma: solo ingles (etiqueta `en`); no se reporta soporte multilingue.
- Dependencia de una infraestructura propia: las mejoras de rendimiento dependen de la libreria engram, empaquetada por el autor y servida mediante terrabeam, que descarga 6,6 GB, 33,6 GB o 76 GB adicionales. La calidad de la respuesta dependera de la cobertura de esa libreria y de que el modelo decida invocarla.
- Restricciones de licencia: MIT permite uso comercial, pero los datos de la libreria (Wikipedia en ingles, tablas propias del autor) tienen sus propias condiciones, no detalladas en la ficha.
- Caveats de produccion: la documentacion referencia una version concreta de terrabeam (0.7.5) y una build minima de llama.cpp (b12078); la compatibilidad con versiones anteriores no esta garantizada. El estado "Preview" del repositorio sugiere que los pesos y la libreria pueden cambiar.
- Rendimiento modesto en conocimiento factual general incluso con libreria abierta: 60,1 % en SimpleQA y 28,0 % en AA-Omniscience con razonamiento activo, lejos de un acierto fiable para aplicaciones criticas sin verificacion humana.
- No hay datos publicados de vLLM o TGI ni de latencias en produccion, por lo que las decisiones de infraestructura deberan basarse en pruebas propias.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF-Preview
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Repositorio GGUF referenciado en la model card: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main
- Resultados evaluados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Libreria engram y script de evaluacion: https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluacion de la libreria: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Guia de integraciones (Open WebUI, LM Studio, Ollama, Cursor, Cline, etc.): https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/harnesses.md
- Notas para agentes de configuracion: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/blob/main/AGENTS.md
- Instalador para macOS/Linux: https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.sh
- Instalador para Windows (PowerShell): https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.ps1
- Release 0.7.5 de terrabeam: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
