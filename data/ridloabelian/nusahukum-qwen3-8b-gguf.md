# ridloabelian/nusahukum-qwen3-8b-gguf

## Resumen

NusaHukum-8B v1.0 (GGUF) es la distribucion cuantizada en formato GGUF del modelo NusaHukum-8B v1.0, un ajuste fino orientado al ambito legal en indonesio construido sobre Qwen/Qwen3-8B mediante un adaptador LoRA (`ridloabelian/nusahukum-qwen3-8b-lora`). El autor, ridloabelian, publica esta version convertida con `llama.cpp` (release b13097) para su uso directo en entornos locales como Ollama o llama.cpp, sin necesidad de infraestructura de GPU de datacenter.

El modelo forma parte de la suite NusaStack v2.4 y del conjunto de benchmarks NusaBench 1.0, descritos en el informe tecnico arXiv:2612.31735. La relevancia practica de esta version radica en que el autor reporta mejoras sustanciales sobre el modelo base en tareas legales en indonesio: la precision en conclusiones legales exactas pasa del 37,50 % al 68,61 %, la deteccion de falsas referencias normativas y la abstencion suben del 76,67 % al 88,33 %, la pureza de razonamiento en bahasa indonesia alcanza el 99,72 % y la tasa de inclusion de avisos legales llega al 99,72 %.

El repositorio aloja un archivo fusionado Q4_K_M de 4,68 GB, un adaptador LoRA en F16 de 166,5 MB y un `Modelfile` para Ollama, con 1077 descargas acumuladas desde su creacion el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-8B, ajuste fino con LoRA) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (fusionado); LoRA en F16 |
| Idiomas soportados | indonesio (etiquetado en tags); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen/Qwen3-8B y se especializa mediante un adaptador LoRA entrenado especificamente para tareas legales en indonesio, segun la relacion de modelos declarada (`base_model_relation: quantized`). La conversa con `llama.cpp` permitio generar tanto un archivo fusionado cuantizado en Q4_K_M como el adaptador LoRA en F16 sin fusionar, lo que facilita aplicar el ajuste sobre el modelo base.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del corpus legal utilizado, ni sobre si el ajuste incluyo tecnicas de RLHF o DPO. La evaluacion publicada se realizo sobre un conjunto no visto de `n = 360` casos, con un subconjunto de `n = 60` casos especificos de deteccion de falsas referencias normativas y abstencion. El informe tecnico del autor (arXiv:2612.31735) describe la suite NusaStack y los benchmarks NusaBench 1.0, que respaldan estas cifras.

## Capacidades

- Generacion de texto en indonesio con razonamiento en ese mismo idioma (99,72 % de pureza segun la evaluacion del autor).
- Razonamiento y conclusiones legales en el ambito normativo indonesio, con una precision de conclusiones legales del 68,61 % en el conjunto no visto.
- Deteccion de referencias normativas inexistentes y capacidad de abtencion controlada: cuando no puede sostener una respuesta, el modelo emite una abstención (88,33 % de precision en el subconjunto de 60 casos).
- Inclusion sistematica de avisos legales (99,72 % de tasa), una salvaguarda relevante para aplicaciones juridicas.
- Capacidad de adaptador LoRA aplicable sobre Qwen3-8B, permitiendo recombinar o aplicar el ajuste sobre el modelo base en otros frameworks compatibles.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistencia juridica en primera linea: el modelo puede redactar respuestas orientativas sobre normativa indonesia y aportar avisos legales consistentes, gracias a su alta tasa de aviso (99,72 %), lo que reduce el riesgo de respuestas interpretadas como asesoramiento definitivo.
- Revision de referencias normativas: integrar el modelo como filtro que detecte citas legales inventadas (88,33 % de precision en el subconjunto evaluado) antes de publicar documentos o contestar consultas ciudadanas.
- Despliegue local en Ollama: con un unico comando (`ollama run hf.co/ridloabelian/nusahukum-qwen3-8b-gguf:Q4_K_M`) y 4,68 GB de pesos cuantizados, se puede servir en equipos modestos o sin conexion, lo que encaja en juzgados o gestorias con restricciones de confidencialidad de datos.
- Generacion de borradores de contratos y demandas: el ajuste legal en indonesio facilita la generacion de plantillas y primeras versiones en un entorno controlado (documento chileno? no, indonesio) que después revisa un profesional.
- Formacion juridica interna: responder preguntas frecuentes sobre legislacion indonesia dentro de una organizacion, con el modelo corriendo sobre llama.cpp en servidor local.
- Pipeline de permisos y deontologia: por su alta tasa de abstención controlada, actua como filtro previo para descartar preguntas fuera de cobertura o que requieran derivar a un abogado.
- Aplicaciones bilingues de atencion al ciudadano en el ambito legal, siempre que se acepte que el soporte lingüistico documentado se limita al indonesio.

## Benchmarks y rendimiento

| Metrica | Base (Qwen3-8B) | NusaHukum-8B v1.0 | Conjunto |
|---|---|---|---|
| Precision en conclusion legal exacta | 37,50 % | 68,61 % | n = 360 (unseen) |
| Deteccion de falsas referencias y abstención | 76,67 % | 88,33 % | n = 60 |
| Pureza de razonamiento en indonesio | 0,00 % | 99,72 % | no disponible |
| Tasa de aviso legal | 35,28 % | 99,72 % | no disponible |

Estas cifras son las aportadas por el autor del modelo en la model card; no se dispone de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en GPU: con el archivo Q4_K_M fusionado (4,68 GB), el peso ocupa por si solo 4,68 GB en VRAM; hay que anadir la cache KV, que depende de la longitud de contexto (no publicada).
- Caben en GPUs de consumo con al menos 8 GB de VRAM sin contexto largo (RTX 3060 8 GB, RTX 4060, RTX 3070 en adelante); con contexto moderado, conviene 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080).
- Se puede ejecutar en CPU mediante llama.cpp u Ollama, aunque la latencia sera mayor; el autor ofrece un `Modelfile` listo para Ollama.
- Despliegues recomendados: Ollama, llama.cpp; no se documenta soporte de vLLM ni TGI para esta version cuantizada GGUF.
- Opcionalmente, el adaptador LoRA F16 (166,5 MB) se puede aplicar sobre el modelo base Qwen/Qwen3-8B en entornos de entrenamiento o inferencia compatible, con requisitos superiores a los del GGUF entre 4,68 GB.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaHukum-8B v1.0 (GGUF) | no disponible (base Qwen3-8B) | no disponible | Legal en indonesio, ajuste LoRA | Apache 2.0 | Hugging Face, Ollama |
| Qwen/Qwen3-8B (base) | 8B (familia Qwen3-8B) | no disponible | Generico, multilingue | no disponible en la ficha | Hugging Face |
| ridloabelian/nusahukum-qwen3-8b-lora | adaptador LoRA | no disponible | Legal en indonesio | no disponible en la ficha | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos legales en indonesio o con alternativas cuantizadas del mismo tamano.

## Limitaciones y advertencias

- La precision en conclusiones legales exactas es del 68,61 % en el conjunto evaluado por el autor: no es suficiente para uso autonomo sin revision humana en contextos juridicos reales.
- Riesgo de alucinacion normativa: aunque el modelo se ha ajustado para detectar citas falsas (88,33 %), persisten casos en los que puede generarlas.
- El soporte lingüistico documentado es solo el indonesio; otros idiomas, incluido el castellano, no estan garantizados.
- La licencia Apache 2.0 permite uso comercial, pero el uso en asesoramiento juridico puede estar subjecto a la normativa local sobre ejercicio de la abogacia; el autor recomienda su uso como apoyo documental.
- No se publica la longitud de contexto, ni informacion sobre sesgos, ni datos de evaluacion en conjuntos externos al autor; las cifras de rendimiento provienen de NusaBench, definido por el mismo autor.
- El recuento de parametros del repo no esta verificado, por lo que las estimaciones de VRAM basadas solo en el nombre `8b` deben tratarse con cautela.
- El modelo base es Qwen3-8B; sus limitaciones genericas (posibles sesgos, riesgo de alucinacion en temas ajenos al dominio legal) se heredan.
- No se documenta soporte de tool calling ni de modo de razonamiento explicito, lo que limita su integracion en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-lora
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- DOI: https://doi.org/10.48550/arXiv.2612.31735
- Google Scholar del autor: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- ORCID del autor: https://orcid.org/0009-0004-6302-5608
- Ejecucion rapida con Ollama: `ollama run hf.co/ridloabelian/nusahukum-qwen3-8b-gguf:Q4_K_M`
