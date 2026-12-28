# ridloabelian/nusahukum-qwen3-8b-lora

## Resumen

NusaHukum-8B v1.0 LoRA es un adaptador PEFT (LoRA de rango 32) desarrollado por Ridlo Abelian sobre el modelo base Qwen/Qwen3-8B, orientado al razonamiento jurídico en indonesio. Cubre areas como proteccion de datos (UU PDP 27/2022 y UU ITE 1/2024), el nuevo Codigo Penal indonesio (KUHP Nacional 2026, UU 1/2023), derecho laboral y finiquitos (PP 35/2021), tributacion (PP 55/2022, PMK 131/2024, UU HPP), derecho civil y proteccion del consumidor (KUHPerdata, UU 8/1999), y mecanismos de rechazo de articulos ficticios o abstenccion.

El modelo resuelve el problema de las alucinaciones legales en un dominio de alta sensibilidad regulatoria, forzando respuestas estructuradas con etiquetas think en indonesio puro, secciones "Analisis Hukum:", "Penafian Hukum:" y un tag "Kesimpulan Hukum: ...". Se entrena sobre NVIDIA L4 (22 GB VRAM) durante 2 epocas (226 pasos de optimizador, effective_bs=16, lr=0.00013, val_loss=0.7944) y reporta mejoras notables frente al Qwen3-8B sin ajustar en el benchmark NusaHukum-Bench (n=360): exactitud de conclusion legal del 37,50% al 68,61% (+31,11 pp) y tasa de rechazo de articulos ficticios del 71,11% al 97,78% (+26,67 pp).

Es relevante ahora porque publica un conjunto de evaluacion verificado en entorno limpio (2.340 preguntas, 0 fugas entre splits) y ofrece una version standalone en GGUF cuantizada Q4_K_M con adaptador lora-f16 para despliegue en Ollama, lo que facilita su uso en entornos regulatorios indonesios con infraestructura limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptador PEFT LoRA r=32; el modelo base Qwen3-8B emplea mecanismo de atencion estandar de Qwen3 con modo de razonamiento |
| Parametros totales | ~8B en el modelo base; adaptador LoRA de rango 32 sobre Qwen3-8B (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | Version GGUF Q4_K_M + lora-f16 disponible en repositorio separado; el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | Indonesia (id) de forma explicita; el modelo base Qwen3-8B soporta multiples idiomas adicionales no documentados en esta ficha |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en el repositorio complementario nusahukum-qwen3-8b-gguf |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32) entrenado sobre Qwen/Qwen3-8B, un transformer denso de aproximadamente 8.000 millones de parametros. El entrenamiento se realizo en una GPU NVIDIA L4 con 22,0 GB de VRAM en modo native_bf16_lora durante 2 epocas, con 226 pasos de optimizador, tamano de batch efectivo de 16 y tasa de aprendizaje 0,00013, alcanzando una val_loss final de 0,7944. No se documentan en la informacion disponible detalles sobre la composicion exacta del corpus de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF, DPO o RLAIF.

La innovacion tecnica principal es el diseno del comportamiento de abstenccion: el modelo aprende a rechazar articulos legales ficticios o inexistentes y a emitir una seccion "Penafian Hukum:" de forma sistematica (99,72% de tasa de disclaimer frente al 35,28% del Qwen3-8B original). Tambien aprende a razonar en indonesio puro dentro de etiquetas think, manteniendo la pureza idiomatica del razonamiento en el 99,72% de los casos frente al 0,00% del modelo base. El conjunto de evaluacion asociado, nusahukum-bench, contiene 2.340 preguntas verificadas contra un registro de articulos y un solver, sin fugas entre splits segun la documentacion del autor.

## Capacidades

- Generacion de texto en indonesio con razonamiento estructurado en etiquetas think y salida formateada con "Analisis Hukum:", "Penafian Hukum:" y "Kesimpulan Hukum:".
- Resolucion de consultas legales en seis dominios regulados: proteccion de datos (UU PDP 27/2022, UU ITE 1/2024), Codigo Penal 2026 (UU 1/2023), derecho laboral y finiquitos (PP 35/2021), tributacion (PP 55/2022, PMK 131/2024, UU HPP), derecho civil (KUHPerdata) y proteccion del consumidor (UU 8/1999).
- Mecanismo de abstenccion y rechazo de articulos ficticios: el modelo detecta referencias legales inexistentes y responde con abstenccion explicita (97,78% de exactitud en rechazo segun el benchmark reportado).
- Emision consistente de descargos legales ("Penafian Hukum:") con tasa del 99,72% en el conjunto de evaluacion.
- Cumplimiento de rubrica de razonamiento legal completa: 88,90% de completitud frente al 48,96% del modelo base.
- Soporte de conversacion multi-turno, segun el pipeline_tag del repositorio (text-generation, conversacional).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistencia legal preliminar en despachos indonesios: el modelo puede gestionar consultas de clientes en indonesio con razonamiento estructurado y descargos legales, reduciendo el riesgo de alucinacion sobre articulos inexistentes gracias a su 97,78% de exactitud en rechazo de referencias ficticias.
- Reclamaciones de proteccion de datos (UU PDP 27/2022): evaluacion de incidentes y notificacion de brechas, con salida estructurada en "Analisis Hukum:" adecuada para revision por juristas antes de su envio a la autoridad de control.
- Calculo y consulta sobre finiquitos y derecho laboral (PP 35/2021): apoyo a departamentos de recursos humanos para identificar articulos aplicables y calcular componentes indemnizatorios, dado el dominio especifico del adaptador.
- Consultas tributarias para pymes (PP 55/2022, PMK 131/2024, UU HPP): primera linea de atencion para orientar sobre obligaciones fiscales en indonesio, con descargos legales obligatorios para uso interno.
- Revision de contratos de consumo (UU 8/1999 y KUHPerdata): identificacion de clausulas abusivas y referencias normativas aplicables, aprovechando la consistencia de formato del modelo para generar informes uniformes.
- Investigacion academica en procesamiento legal en indonesio: el modelo y nusahukum-bench permiten reproducir comparativas controladas frente a Qwen3-8B sin ajustar y validar tecnicas de abstenccion en modelos legales.
- Despliegue en entornos con recursos limitados: la version GGUF Q4_K_M con lora-f16 permite ejecutar el modelo en Ollama en hardware de consumo o servidores modestos, util para bufetes pequeños.

## Benchmarks y rendimiento

Evaluacion en benchmark no visto (n=360 casos, 60 por cada uno de los 6 dominios):

| Metrica (n=360) | Qwen/Qwen3-8B sin ajustar | NusaHukum-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exactitud de conclusion legal exacta | 37,50% | 68,61% | +31,11 pp |
| Exactitud de articulo ficticio y abstenccion (n=60) | 76,67% | 88,33% | +11,66 pp |
| Exactitud de rechazo de articulo ficticio (n=45) | 71,11% | 97,78% | +26,67 pp |
| Pureza de razonamiento en indonesio | 0,00% | 99,72% | +99,72 pp |
| Tasa de descargo legal | 35,28% | 99,72% | +64,44 pp |
| Completitud de rubrica | 48,96% | 88,90% | +39,94 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El modelo base Qwen3-8B en precision bf16 requiere aproximadamente 16 GB de VRAM; el adaptador LoRA es adicional y ocupa una fraccion pequena (el repositorio pesa 1,4 GB, fundamentalmente por los pesos del adaptador).
- La version GGUF Q4_K_M disponible en nusahukum-qwen3-8b-gguf permite inferencia en GPU de consumo a partir de aproximadamente 6-8 GB de VRAM (estimacion basada en el tamano del modelo en Q4_K_M; no se proporcionan cifras exactas en la informacion).
- GPU recomendadas: NVIDIA L4 (utilizada en el entrenamiento, 22 GB), A100, H100 o RTX 4090 para inferencia en bf16; GPUs consumer como RTX 3060/4060 Ti o superiores con 8 GB o mas pueden ejecutar la version Q4_K_M.
- Opciones de despliegue: PEFT con transformers para el adaptador; Ollama para la version GGUF+LoRA (repositorio complementario); vLLM y TGI son compatibles con el modelo base Qwen3-8B aunque no se documenta su uso con este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Existe un Space Playground en ridloabelian/nusahukum-playground para probar el modelo sin infraestructura propia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmark legal indonesio | Disponibilidad |
|---|---|---|---|---|---|
| NusaHukum-8B v1.0 LoRA (este modelo) | ~8B + LoRA r=32 | No disponible | Apache-2.0 | 68,61% exactitud de conclusion en NusaHukum-Bench (n=360) | Hugging Face, GGUF, Ollama, Space |
| Qwen/Qwen3-8B (base sin ajustar) | ~8B | No disponible en esta ficha | Apache-2.0 | 37,50% exactitud de conclusion en NusaHukum-Bench | Hugging Face |
| Alternativas legales en indonesio de tamano similar | No disponibles en la informacion | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador esta especializado en el sistema juridico indonesio; su rendimiento fuera de ese marco normativo o en otros idiomas no esta documentado.
- Aunque la tasa de rechazo de articulos ficticios alcanza el 97,78%, existe un 2,22% de fallos que pueden propagar referencias normativas incorrectas en produccion.
- La exactitud de conclusion legal exacta es del 68,61%: cerca de un tercio de las respuestas no coinciden con la conclusion esperada, por lo que el modelo debe usarse como asistente y no como fuente autoritativa.
- La tasa de descargo legal del 99,72% implica que practicamente todas las respuestas incluyen aviso de exencion de responsabilidad, lo que puede limitar la utilidad directa del texto para usuarios finales sin revision posterior.
- La licencia Apache-2.0 permite uso comercial del adaptador, pero el modelo base Qwen3-8B tambien debe cumplir sus propios terminos (Apache-2.0 en este caso); no se reportan restricciones adicionales especificas para el adaptador.
- No se documentan sesgos conocidos en la informacion disponible; el idioma de evaluacion es exclusivamente indonesio.
- La longitud de contexto efectiva no se reporta; debe asumirse la del modelo base y validarse antes de usos con documentos largos.
- No se han publicado datos de latencia, throughput ni comportamiento bajo carga en produccion.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-lora
- Version GGUF + Ollama: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-gguf
- Dataset NusaHukum-Bench: https://huggingface.co/datasets/ridloabelian/nusahukum-bench
- Space Playground: https://huggingface.co/spaces/ridloabelian/nusahukum-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusahukum
- Articulo tecnico arXiv: https://arxiv.org/abs/2612.31735
- Perfil del autor en Google Scholar: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- ORCID del autor: https://orcid.org/0009-0004-6302-5608
