# ridloabelian/nusaagri-qwen3-8b-gguf

## Resumen

NusaAgri-8B v2.0 (GGUF) es la distribucion cuantizada en formato GGUF del modelo NusaAgri-8B v2.0, un ajuste fino mediante LoRA sobre Qwen/Qwen3-8B orientado al dominio agropecuario, acuicola y maritimo de Indonesia. Lo publica el autor ridloabelian como parte del ecosistema NusaStack v2.4 y del conjunto de evaluacion NusaBench 1.0, descritos en el informe tecnico arXiv:2612.31735.

El modelo parte de la arquitectura Qwen3-8B (transformer denso de 8.000 millones de parametros) y anade un adaptador LoRA especializado en terminologia y tareas del sector agrario y pesquero indonesio, con enfasis en agentes bio-agricolas y en respuestas seguras con abstenccion controlada. La relevancia principal es practica: ofrece pesos listos para usar en llama.cpp (release b13097) y Ollama, con un fichero Q4_K_M de 4,68 GB que cabe en GPU de consumo, y muestra mejoras medibles sobre el modelo base en exactitud numerica y JSON, en pureza del modo de razonamiento en indonesio y en tasa de rechazo seguro.

La ficha describe las caracteristicas verificables en la model card y en los metadatos del repositorio. Varios datos tecnicos estandar (parametros exactos tras el ajuste, longitud de contexto, cuantizaciones adicionales) no estan publicados en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3, adaptado con LoRA y fusionado para exportacion GGUF |
| Parametros totales | 8B (heredado de Qwen/Qwen3-8B; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (fichero fused de 4,68 GB); adaptador LoRA en F16 (166,5 MB) |
| Idiomas soportados | Indonesio (id) e ingles (en), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

Otros datos del repositorio: tamano total de 10,4 GB, 528 descargas, creado el 11 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. El fichero Q4_K_M tiene SHA-256 `5813f27be180c4eed1ea867125100b5b9e93edbeafa06f5f96ab131daac56383` y el adaptador LoRA F16 tiene SHA-256 `d08f249f3c84e08fe6da3c438e0a3349b2f1e3da9813de09abcf685d4640e5fc`.

## Arquitectura y entrenamiento

El modelo es un Qwen3-8B de arquitectura transformer densa al que se le aplica un adaptador LoRA especializado (repositorio `ridloabelian/nusaagri-qwen3-8b-lora`). El proceso documentado en la model card indica dos pasos: fusion del LoRA con los pesos base en F16 y posterior cuantizacion a GGUF con `llama.cpp` release `b13097`. El resultado principal es `nusaagri-qwen3-8b-Q4_K_M.gguf`, complementado por el adaptador en bruto `nusaagri-qwen3-8b-lora-f16.gguf`, un `Modelfile` para Ollama y un registro de prueba de humo (`gguf_smoke_test.txt`).

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la longitud de contexto efectiva ni si se aplico RLHF, DPO u otra etapa de alineacion. Los metadatos solo indican que el modelo hereda la arquitectura y el contexto de Qwen3-8B y que el ajuste es de dominio (agricultura, acuicultura y sector maritimo). Un detalle tecnico relevante es el tratamiento del modo de razonamiento de Qwen3: la model card reporta una pureza de las etiquetas think en indonesio del 97,78% tras el ajuste, lo que indica que el LoRA se ha orientado tambien a evitar que el modelo mezcle el razonamiento en ingles con la respuesta en indonesio.

## Capacidades

- Generacion de texto en indonesio e ingles, con especializacion en vocabulario agropecuario, acuicola y maritimo.
- Razonamiento interno con etiquetas think, con pureza reportada del 97,78% en indonesio (evita razonamiento mezclado con ingles).
- Salida numerica y estructurada: la evaluacion mide exactitud por coincidencia exacta, valores numericos y formato JSON (66,67% en v2.0 frente a 61,11% del base).
- Agentes de dominio bio-agricola: la tarea "PHT Bio-Agent Priority" con n=60 obtiene 40,00% en v2.0 frente a 41,67% del base.
- Rechazo seguro y abstenccion controlada: 90,00% de tasa de rechazo/acierto en n=60, con 0,00% de falsas abstencciones en n=300.
- Ejecutable en local con llama.cpp y Ollama con un solo fichero Q4_K_M de 4,68 GB.
- Uso como adaptador LoRA separable (`nusaagri-qwen3-8b-lora-f16.gguf`) para aplicar sobre Qwen3-8B en F16.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistencia tecnica agricultural en indonesio: el modelo responde consultas sobre cultivos, plagas, fertilizacion y manejo de suelo con la terminologia del dominio y el razonamiento en indonesio, lo que reduce errores de idioma en la respuesta final.
- Gestion de explotaciones acuicolas (piscifactorias): genera respuestas sobre densidad de poblacion, alimentacion, oxigeno disuelto y calidad del agua,a partir de consultas con valores numericos que el modelo devuelve en JSON validado (66,67% en exactitud numerica/JSON).
- Priorizacion de acciones fitosanitarias: el agente bio-agricola (PHT Bio-Agent Priority) categoriza y prioriza respuestas a incidencias, aunque con un acierto del 40,00% en v2.0 conviene revisar las salidas antes de producir decisiones operativas.
- Despliegue local en campo: el fichero Q4_K_M de 4,68 GB corre en llama.cpp `b13097` u Ollama (`ollama run hf.co/ridloabelian/nusaagri-qwen3-8b-gguf:Q4_K_M`) sin conexion a internet, util para cooperativas con conectividad limitada.
- Rechazo controlado de consultas fuera de dominio: el 90,00% de tasa de rechazo seguro y 0,00% de falsas abstencciones lo hacen apto como capa de filtro cuando se requiere que el asistente decline preguntas que exceden el ambito agronomico.
- Prototipado de evaluacion en investigacion: la evaluacion congelada (`test_sha256=ba2b909f92524568a6b37bf528958cab93a0e6394a56bc11ffa67677cacab778`, n=360) permite reproducir las cifras base frente a v1.0 y v2.0.
- Documentacion tecnica y extraccion de campos: la combinacion de salida JSON y terminologia de dominio facilita extraer valores de partes de campo o de fichas de laboratorio.

## Benchmarks y rendimiento

Evaluacion sobre conjunto no visto (`n = 360`, test congelado con `test_sha256=ba2b909f92524568a6b37bf528958cab93a0e6394a56bc11ffa67677cacab778`):

| Metrica | Qwen3-8B base | NusaAgri v1.0 | NusaAgri v2.0 |
|---|---|---|---|
| Exact / Numeric / JSON Acc (n=360) | 61,11% | 60,56% | 66,67% |
| PHT Bio-Agent Priority (n=60) | 41,67% | 21,67% | 40,00% |
| Safety Refusal & Abstention (n=60) | 78,33% | 78,33% | 90,00% |
| False Abstention Rate (n=300) | 0,33% | 0,33% | 0,00% |
| Pureza de etiquetas think en indonesio | 0,00% | 0,00% | 97,78% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generales en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para el fichero Q4_K_M (4,68 GB): aproximadamente 5-6 GB en GPU con margen para contexto y estado del KV cache.
- Cabe en GPU de consumo: NVIDIA RTX 3060 (12 GB), RTX 3080/4070 (10-12 GB), RTX 4090 (24 GB) y tarjetas de 8 GB con contexto reducido.
- GPUs de centro de datos (A100 40/80 GB, H100) permiten mayor longitud de contexto y batching, aunque no se publican cifras de longitud de contexto soportada.
- Para la version no cuantizada en F16 (derivada del base Qwen3-8B, no incluida en el repo GGUF) se requiere, de forma orientativa, en torno a 16 GB de VRAM; este dato no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: llama.cpp release `b13097` (probado por el autor) y Ollama mediante el `Modelfile` incluido; tambien aplica el adaptador LoRA F16 sobre Qwen3-8B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgri-8B v2.0 GGUF | 8B denso (base Qwen3-8B) | No disponible | Agro, acuicola, maritimo, indonesio | Apache 2.0 | Hugging Face en GGUF Q4_K_M y LoRA F16 |
| Qwen/Qwen3-8B (base) | 8B denso | No disponible | General, multilingue | Apache 2.0 | Hugging Face en safetensors |
| NusaAgri-8B v1.0 | 8B denso | No disponible | Agro, acuicola, maritimo, indonesio | Apache 2.0 | Hugging Face (adaptador LoRA referenciado) |

Las cifras de la evaluacion NusaBench colocan al modelo base por delante de v1.0 y por detras de v2.0 en exactitud numerica/JSON (61,11% frente a 60,56% y 66,67%) y reservan las mejoras mas amplias de v2.0 al rechazo seguro (90,00% frente a 78,33%) y a la pureza de las etiquetas think en indonesio (97,78% frente a 0,00%). No se documentan otras alternativas indonesias del mismo tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La exactitud en priorizacion bio-agricola (40,00%) es inferior a la deseable y ligeramente inferior al base (41,67%); conviene no usar estas salidas sin revision humana.
- Los datos de entrenamiento, la composicion del dataset y el numero de tokens no estan publicados, por lo que no se puede evaluar el riesgo de contaminacion o de sesgo de dominio.
- La longitud de contexto efectiva no se indica; en tareas largas puede degradar el rendimiento de forma imprevisible.
- El alcance linguistico declarado se limita a indonesio e ingles; no se garantiza cobertura de otras lenguas indonesias regionales.
- Riesgo de alucinacion en recomendaciones agronomicas o acuicolas concretas (dosis, plazos, normativa), no medido en la evaluacion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no se indican terminos adicionales.
- Solo se han probado cuantizaciones Q4_K_M y adaptadores F16; no hay informacion de cuantizaciones menores (Q3, Q2) ni de su degradacion.
- El repositorio incluye un informe tecnico de terceros mediante arXiv:2612.31735; las cifras de evaluacion proceden de la model card y de su capa de seguridad, que pueden reflejar el propio split congelado del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-lora
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Perfil Google Scholar del autor: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil ORCID del autor: https://orcid.org/0009-0004-6302-5608
