# shafire/SpectraMind-Q

## Resumen
SpectraMind-Q es un ajuste fino (finetune) de SpectraMind-v2, publicado por shafire el 15 de diciembre de 2026, orientado a matematicas cuanticas, preguntas de investigacion y respuestas concisas en ingles. Se distribuye como un unico archivo GGUF de 30,13 GB (cuantizacion UD-IQ3_S) para llama.cpp, con soporte para la arquitectura Qwen4 MoE (35B-A3B) y tokenizador embebido.

El modelo esta pensado para inferencia local en hardware convencional, y el autor lo presenta como una alternativa para investigacion cientifica y computacion cuantica que puede ejecutarse sin GPU de datacenter. La licencia es Apache 2.0, lo que permite uso comercial, aunque el autor reserva los archivos de entrenamiento y desarrollo para colaboraciones de investigacion bajo peticion.

La relevancia actual radica en que el autor publica una comparativa controlada frente al Qwen4 35B-A3B original y frente a SpectraMind-v2, midiendo cuanto de la mejora proviene del entrenamiento y cuanto de la plantilla de chat (template swap). Los resultados son modestos y de muestra pequena, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta qwen4_moe, base Qwen4 35B-A3B) |
| Parametros totales | 35B (segun nomenclatura 35B-A3B; no verificado en la ficha) |
| Parametros activos | 3B (segun nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ3_S (GGUF); el autor menciona un test con 128 tokens de limite, pero no especifica la ventana nativa |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tokenizador embebido |

## Arquitectura y entrenamiento
SpectraMind-Q es un finetune de SpectraMind-v2, que a su vez parte de Qwen4 35B-A3B, una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token. La distribucion es exclusivamente en GGUF cuantizado a UD-IQ3_S, lo que implica perdida de precision respecto a los pesos originales en bf16/fp16. El autor indica que el archivo incluye pesos entrenados y tokenizador, y que se debe mantener la plantilla de chat embebida.

El entrenamiento consistio en continuar el ajuste de v2 con notas de referencia revisadas y un conjunto de preguntas nuevas orientadas a matematicas cuanticas y computacion cientifica. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor menciona un uso de LoRA en las etiquetas, pero no detalla el rango, la estrategia de fusion ni los hiperparametros. La model card referencia un preprint de 8 paginas (CC BY 4.0) que evalua el efecto de cambiar la plantilla de chat entre Q y v2, con cuatro combinaciones.

## Capacidades
- Generacion de texto en ingles con respuestas concisas.
- Razonamiento matematico y resolucion de problemas tipo GSM8K (muestra de 24 items).
- Preguntas de computacion cuantica y matematicas cuanticas (foco declarado del modelo).
- Extraccion de informacion estructurada (test de extraccion 24/24).
- Modo "deep" mencionado en la model card para un retest de 16 preguntas tipo notebook.
- Conversacion multi-turno con plantilla de chat embebida.
- No se documenta soporte explicito de tool calling, function calling ni capacidades de agente.
- No se documenta vision, audio ni otros modalidades.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso
- Asistencia en investigacion de computacion cuantica: el modelo puede responder preguntas tecnicas sobre circuitos, operadores y notacion matematica cuantica gracias a su ajuste especifico en ese dominio, siempre con revision humana.
- Resolucion de ejercicios de matematicas de nivel universitario: util como borrador de soluciones en entornos de estudio, con la salvedad de que las respuestas exactas dependen del formato y del limite de tokens.
- Extraccion de datos de notas de investigacion: el test de extraccion 24/24 sugiere que el modelo puede convertir texto cientifico en campos estructurados en pipelines de preprocesado.
- Generacion de resumenes concisos de articulos tecnicos: la orientacion a respuestas breves reduce el coste de postprocesado en flujos de revision bibliografica.
- Evaluacion comparativa de modelos en local: al publicarse con benchmarks reproducibles y scripts en GitHub, sirve como caso de estudio para metodologias de evaluacion con plantillas de chat.
- Despliegue en estaciones de trabajo sin GPU de datacenter: el GGUF UD-IQ3_S de 30,13 GB permite ejecucion en un unico equipo con llama.cpp, util para prototipos y demos internas.
- Docencia y formacion en modelos MoE: el modelo y su documentacion permiten ilustrar el impacto de la cuantizacion y de la plantilla de chat en el rendimiento.

## Benchmarks y rendimiento

Los unicos datos disponibles son pruebas locales ejecutadas por el autor, con muestras pequenas y en un unico PC. No son comparables con benchmarks estandar como MMLU o HumanEval.

| Prueba local | SpectraMind v2 | v2 con plantilla Q | Q con plantilla v2 | SpectraMind Q |
|---|---:|---:|---:|---:|
| Preguntas nuevas (48) | 23/48 | 28/48 | 26/48 | 29/48 |
| Retest de transferencia (39) | 30/39 | 34/39 | 33/39 | 33/39 |
| Extraccion (24) | 24/24 | 24/24 | 24/24 | 24/24 |
| Muestra GSM8K (24) | 8/24 | 8/24 | 8/24 | 10/24 |

Comparativa adicional frente a Qwen4 35B-A3B original (test de 64 preguntas de respuesta corta, 16 de diciembre de 2026):

| Configuracion | Aciertos |
|---|---:|
| SpectraMind Q con sus instrucciones | 32/64 |
| Qwen4 35B-A3B UD-IQ3_S con sus instrucciones | 18/64 |
| Ambos con instrucciones stock | Q 28, stock 18 |
| Ambos con instrucciones de Q | Q 32, stock 24 |
| Chequeo exploratorio de valor (fracciones equivalentes) | Q 35/64, stock 32/64 |

El autor advierte que la muestra es demasiado pequena para un ranking general y que parte de la diferencia se debe al cumplimiento de formato.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF pesa 30,13 GB; con overhead de contexto y KV cache se recomienda al menos 32 GB de VRAM o memoria unificada para carga completa en GPU, o descarga parcial en CPU.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, encajan A100 40GB/80GB, H100 y RTX 6000 Ada; en consumer, RTX 4090 (24 GB) requeriria descarga parcial o cuantizacion inferior no publicada.
- Cabe en consumer GPU: no de forma completa en 24 GB; si con descarga parcial en llama.cpp o con cuantizaciones mas agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp (requiere build con soporte qwen4exp segun el autor); no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor menciona un limite de 128 tokens en sus pruebas, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind-Q | 35B totales / 3B activos (nomenclatura 35B-A3B) | no disponible | 32/64 en test de 64 preguntas | Apache 2.0 | GGUF publico en HF |
| SpectraMind-v2 | no disponible | no disponible | 23/48 y 30/39 en pruebas del autor | no disponible | HF (modelo base) |
| Qwen4 35B-A3B (stock) | 35B totales / 3B activos | no disponible | 18/64 en test de 64 preguntas | no disponible en la informacion | build UD-IQ3_S referenciado por el autor |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria fuera del ecosistema Qwen4.

## Limitaciones y advertencias
- Muestras de evaluacion muy pequenas (48, 64 y 39 preguntas) ejecutadas por el autor en un unico equipo; no permiten conclusiones generales.
- Parte de la mejora frente al modelo stock se atribuye a la plantilla de chat y al cumplimiento de formato, no a los pesos.
- El modelo esta cuantizado a UD-IQ3_S (3 bits aproximadamente), lo que introduce perdida de precision frente a los pesos originales.
- Solo se declara soporte de ingles; no hay datos de rendimiento en castellano ni en otros idiomas.
- No se documenta la longitud de contexto nativa; las pruebas limitan la salida a 128 tokens, insuficiente para tareas de contexto largo.
- No se documentan capacidades de tool calling, agentes ni vision.
- El autor no publica los datos de entrenamiento; los archivos de entrenamiento y desarrollo son privados y requieren solicitud para investigacion.
- El modelo depende de una build de llama.cpp con soporte qwen4exp, lo que puede limitar la portabilidad a otras herramientas.
- Riesgo de alucinacion en preguntas cientificas: no hay evaluacion de fidelidad factual mas alla de las pruebas de respuesta exacta.
- La etiqueta de licencia Apache 2.0 figura en los metadatos, pero conviene verificar la procedencia de los pesos base Qwen4 antes de uso comercial.

## Enlaces
- Hugging Face: https://huggingface.co/shafire/SpectraMind-Q
- Modelo base: https://huggingface.co/shafire/SpectraMind-v2
- Descarga directa GGUF: https://huggingface.co/shafire/SpectraMind-Q/resolve/main/SpectraMind-Q-UD-IQ3_S.gguf?download=true
- Torrent: https://huggingface.co/shafire/SpectraMind-Q/resolve/main/SpectraMind-Q-UD-IQ3_S.gguf.torrent?download=true
- Magnet URI: https://huggingface.co/shafire/SpectraMind-Q/raw/main/SpectraMind-Q-UD-IQ3_S.magnet.txt
- SHA-256: https://huggingface.co/shafire/SpectraMind-Q/blob/main/SHA256SUMS
- Academic Torrents: https://academictorrents.com/details/e7875a94a0488a88c3364edddf3c3d42f44eabfe
- Demo interactivo: https://talktoai.org/spectramind-q/
- Test ciego: https://talktoai.org/spectramind-q/blind/
- Informe PDF: https://talktoai.org/spectramind-q/spectramind-q-stock-benchmark.pdf
- Repositorio de artefactos: https://github.com/ResearchForumOnline/research/tree/main/artifacts/spectramind-q-stock-2026-12-16
- Preprint (template swap): https://huggingface.co/shafire/SpectraMind-Q/resolve/main/spectramind-q-template-swap.pdf
- Zenodo: https://doi.org/10.5281/zenodo.25257241
- Repositorio de reproduccion: https://github.com/ResearchForumOnline/research/tree/main/artifacts/spectramind-q-template-swap-1.0
- Discusiones: https://huggingface.co/shafire/SpectraMind-Q/discussions/new
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- GitHub del autor: https://github.com/ResearchForumOnline/research
