# ridloabelian/nusacode-qwen3-8b-gguf

## Resumen

NusaCode-8B v1.0 (GGUF) es la distribucion cuantizada en formato GGUF del modelo NusaCode-8B v1.0, un ajuste fino de Qwen/Qwen3-8B mediante el adaptador LoRA `ridloabelian/nusacode-qwen3-8b-lora`. Lo desarrolla Ridlo Abelian y forma parte de NusaStack v2.4 y NusaBench 1.0, una suite de IA soberana indonesia descrita en el informe tecnico arXiv:2612.31735. El modelo esta orientado a tareas de codigo y datos en contexto indonesio: text-to-SQL, integracion con sistemas como Coretax, QRIS y SATUSEHAT, y cumplimiento de la ley de proteccion de datos UU PDP.

El repositorio publica dos artefactos GGUF: un modelo fusionado independiente en cuantizacion Q4_K_M (4,68 GB) y un adaptador LoRA en F16 (166,5 MB), ambos exportados y verificados con `llama.cpp` release b13097. La model card reporta mejoras sustanciales sobre la linea base en evaluaciones no vistas (n = 360): la tasa de aprobacion verificada por ejecucion pasa del 26,11 % al 48,89 %, la precision de ejecucion SQLite sobre bases de datos temporales reales (n = 60) sube del 18,33 % al 58,33 % y la pureza de las etiquetas think en indonesio alcanza el 100 %.

Es relevante ahora porque ofrece un modelo de 8B parametros con licencia Apache 2.0, ejecutable en Ollama con un solo comando y con enfasis declarado en SQL ejecutable y en el ecosistema regulatorio indonesio, un nicho poco cubierto por los modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-8B; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere de los pesos) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (modelo fusionado) y F16 (adaptador LoRA) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer de la familia Qwen3, y se obtiene mediante un ajuste fino con LoRA publicado como `ridloabelian/nusacode-qwen3-8b-lora`. La distribucion GGUF se genera con `llama.cpp` release b13097, que produce por un lado el modelo fusionado cuantizado en Q4_K_M y por otro el adaptador LoRA en F16. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La innovacion destacable no es arquitectonica sino de dominio y evaluacion: el ajuste se orienta a generacion de SQL ejecutable y a flujos regulatorios indonesios (Coretax, QRIS, SATUSEHAT, UU PDP), y se acompana de NusaBench 1.0, un conjunto de benchmarks "zero-leakage". La model card reporta que el ajuste corrige la emision de etiquetas think en indonesio (pureza del 0 % al 100 %) y mejora la tasa de aprobacion verificada por ejecucion del 26,11 % al 48,89 % sobre n = 360 casos no vistos.

## Capacidades

- Generacion de texto en indonesio e ingles.
- Generacion de codigo, con enfasis en text-to-SQL y consultas ejecutables sobre SQLite.
- Razonamiento con etiquetas think (modo de pensamiento heredado de Qwen3), con pureza reportada del 100 % en indonesio.
- Conocimiento de dominio indonesio: Coretax (tributario), QRIS (pagos), SATUSEHAT (salud) y UU PDP (proteccion de datos personales).
- Compatibilidad con Ollama y llama.cpp mediante GGUF, con Modelfile incluido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de consultas SQL sobre bases de datos SQLite: el modelo puede traducir preguntas en lenguaje natural a SQL ejecutable; la model card reporta un 58,33 % de precision de ejecucion en bases de datos temporales reales (n = 60), lo que lo hace adecuado para asistentes de consulta sobre datos operativos.
- Asistencia en cumplimiento tributario indonesio: integrado como componente de generacion de texto en flujos de Coretax para redactar explicaciones o borradores de consultas sobre obligaciones fiscales, aprovechando su ajuste especifico en ese dominio.
- Soporte a integraciones de pagos QRIS: generacion de codigo y documentacion de integracion para pasarelas QRIS en indonesio, con respuestas en el idioma local.
- Procesamiento de datos de salud con SATUSEHAT: ayuda a redactar consultas y transformaciones sobre esquemas de interoperabilidad sanitaria indonesia.
- Revision de cumplimiento de UU PDP: el modelo puede asistir en la redaccion de avisos de privacidad y comprobaciones de tratamiento de datos personales conforme a la normativa indonesia.
- Despliegue local en entornos con requisitos de soberania de datos: al ejecutarse via Ollama o llama.cpp con pesos GGUF, permite inferencia en infraestructura propia sin enviar datos a servicios externos, relevante para el sector publico y sanitario indonesio.
- Asistente de codigo en indonesio para equipos de desarrollo locales: generacion y explicacion de fragmentos de codigo con respuestas en indonesio e ingles.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre evaluaciones no vistas:

| Metrica | Linea base | NusaCode-8B v1.0 | n |
|---|---|---|---|
| Tasa de aprobacion verificada por ejecucion | 26,11 % | 48,89 % | 360 |
| Precision de ejecucion SQLite (bases de datos temporales reales) | 18,33 % | 58,33 % | 60 |
| Pureza de etiquetas think en indonesio | 0,00 % | 100,00 % | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 4,68 GB, por lo que se necesita aproximadamente 5-6 GB de VRAM o memoria unificada para cargarlo con margen para el contexto; el adaptador LoRA F16 anade 166,5 MB.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en centros de datos, A100 o H100 con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion Q4_K_M; en CPU via llama.cpp tambien es viable, con menor throughput.
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/nusacode-qwen3-8b-gguf:Q4_K_M`), llama.cpp (release b13097 o posterior), y cualquier runtime compatible con GGUF. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaCode-8B v1.0 (GGUF) | No disponible (base Qwen3-8B) | No disponible | Text-to-SQL y dominio indonesio | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen3-8B | 8B (familia Qwen3) | No disponible en esta ficha | Generalista multilingue | Apache 2.0 | Pesos originales en Hugging Face |
| ridloabelian/nusacode-qwen3-8b-lora | Adaptador LoRA | No disponible | Ajuste de dominio indonesio | Apache 2.0 | Adaptador LoRA en Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento de alternativas para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar ajustado sobre datos indonesios, el comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: la tasa de aprobacion verificada por ejecucion es del 48,89 %, lo que implica que aproximadamente la mitad de las salidas evaluadas no superan la verificacion; en SQL conviene validar la ejecucion antes de usar resultados en produccion.
- Limitaciones de contexto o idioma: solo se declaran indonesio e ingles; la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3-8B y la atribucion correspondiente.
- Caveats para produccion: el recuento de parametros del Hub no esta verificado; los benchmarks reportados provienen de la model card del autor (NusaBench 1.0) y no de evaluaciones independientes; el adaptador LoRA F16 requiere fusionarse o cargarse junto al modelo base segun el runtime.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-lora
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
