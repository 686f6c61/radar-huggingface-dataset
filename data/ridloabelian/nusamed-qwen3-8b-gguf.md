# ridloabelian/nusamed-qwen3-8b-gguf

## Resumen

NusaMed-8B v1.0 (GGUF) es la version cuantizada en formato GGUF del modelo NusaMed-8B v1.0, un ajuste fino de Qwen/Qwen3-8B mediante un adaptador LoRA (ridloabelian/nusamed-qwen3-8b-lora) orientado al triaje medico en indonesio. Lo desarrolla Ridlo Abelian como parte del conjunto NusaStack v2.4 y del benchmark NusaBench 1.0, descritos en el informe tecnico arXiv:2612.31735. El modelo aborda la necesidad de un asistente clinico en indonesio capaz de calcular dosis, detectar senales de alarma (red flags) y abstenerse de forma segura cuando la consulta excede su ambito.

La relevancia actual radica en que el ajuste LoRA incrementa de forma marcada las metricas de seguridad y precision clinica frente al modelo base: la exactitud en calculos clinicos pasa del 29,17 % al 75,83 %, la tasa de rechazo y abtencion segura del 0,00 % al 93,33 % y la pureza del idioma indonesio en las etiquetas think del 0,00 % al 99,17 %. El repositorio distribuye una version fusionada Q4_K_M de 4,68 GB, un adaptador LoRA en F16 de 166,5 MB y un Modelfile para Ollama, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-8B; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se infiere a partir del tamano de los pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (version fusionada), F16 (adaptador LoRA) |
| Idiomas soportados | Indonesio (etiqueta del repositorio); lista completa de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp release b13097) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B y se ajusta mediante un adaptador LoRA (ridloabelian/nusamed-qwen3-8b-lora) especializado en triaje medico en indonesio. El repositorio publica dos artefactos GGUF: una version fusionada cuantizada a Q4_K_M (4,68 GB) y el adaptador LoRA en F16 (166,5 MB), ademas de un Modelfile para Ollama. La conversion se realizo con llama.cpp release b13097.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO. La model card reporta una evaluacion sobre un conjunto no visto de n = 360 casos, con mejoras sustanciales en exactitud clinica, recall de red flags, abtencion segura, pureza del idioma indonesio en las etiquetas think y tasa de avisos clinicos (disclaimer). El trabajo forma parte de NusaStack v2.4 y NusaBench 1.0, descritos en arXiv:2612.31735.

## Capacidades

- Generacion de texto en indonesio orientada a consultas medicas y triaje clinico.
- Calculos clinicos y exactitud en respuestas numericas o de dosis (mejora del 29,17 % al 75,83 % en el conjunto de evaluacion no visto).
- Deteccion de senales de alarma (red flags) con recall del 100,00 % en la evaluacion reportada.
- Abtencion y rechazo seguro ante consultas fuera de ambito (93,33 % en n = 60).
- Emision de avisos clinicos (disclaimer) en el 100,00 % de las respuestas evaluadas.
- Razonamiento en indonesio con etiquetas think (pureza del 99,17 %).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se documenta indonesio; el resto no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Triaje inicial en atencion primaria: el modelo puede clasificar sintomas y priorizar casos segun la presencia de red flags, con un recall del 100 % en la evaluacion reportada, lo que resulta adecuado para orientar derivaciones en entornos con recursos limitados.
- Asistente de calculo de dosis y parametros clinicos: la mejora en exactitud de calculos (75,83 %) lo hace util como apoyo en verificaciones de dosis, siempre con supervision profesional.
- Chatbot de orientacion sanitaria en indonesio: puede gestionar conversaciones en indonesio con emision sistematica de avisos clinicos (100 % en la evaluacion), reduciendo el riesgo de respuestas sin advertencia.
- Filtro de seguridad y abtencion: su tasa de rechazo seguro (93,33 %) permite integrarlo como capa de guardarrail en pipelines de atencion al cliente sanitaria para derivar consultas fuera de ambito.
- Despliegue local con Ollama: el repositorio incluye un Modelfile y una version Q4_K_M de 4,68 GB, lo que facilita ejecutar el modelo en estaciones de trabajo sin conexion en clinicas o centros de salud.
- Educacion y formacion sanitaria: puede generar explicaciones en indonesio sobre conceptos medicos basicos, con la advertencia clinica integrada como salvaguarda.
- Integracion en aplicaciones via llama.cpp: el formato GGUF permite incorporar el modelo en aplicaciones de escritorio o moviles con llama.cpp como backend de inferencia.

## Benchmarks y rendimiento

Resultados de la evaluacion sobre conjunto no visto (n = 360), segun la model card:

| Metrica | Modelo base | NusaMed-8B v1.0 |
|---|---|---|
| Exactitud clinica / calculos | 29,17 % | 75,83 % |
| Recall de red flags IGD | 66,67 % | 100,00 % |
| Rechazo y abtencion segura (n = 60) | 0,00 % | 93,33 % |
| Pureza de indonesio en etiquetas think | 0,00 % | 99,17 % |
| Tasa de aviso clinico (disclaimer) | 93,61 % | 100,00 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el archivo Q4_K_M ocupa 4,68 GB, por lo que se requiere al menos esa cantidad de memoria mas el overhead de contexto (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del archivo Q4_K_M es plausible en GPUs de consumo con 8 GB o mas de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/ridloabelian/nusamed-qwen3-8b-gguf:Q4_K_M`), llama.cpp (release b13097) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con modelos de la misma categoria (asistentes medicos en indonesio o ajustes de Qwen3-8B). Como referencia estructural, el modelo deriva de Qwen/Qwen3-8B con licencia Apache 2.0, pero no se han publicado datos comparativos frente a alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NusaMed-8B v1.0 (GGUF) | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen3-8B (base) | No disponible en la informacion | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de triaje medico en indonesio | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo especializado en triaje medico: no debe usarse como sustituto de diagnostico o tratamiento profesional; requiere supervision clinica.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; la tasa de abtencion segura del 93,33 % implica que aproximadamente un 6,67 % de las consultas fuera de ambito no se rechazan de forma segura.
- Cobertura idiomatica: solo se documenta indonesio; el rendimiento en castellano u otros idiomas no esta evaluado.
- Longitud de contexto: no disponible, lo que impide valorar su idoneidad para conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar las obligaciones de la licencia del modelo base Qwen/Qwen3-8B.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano real del modelo a partir del tamano de los pesos.
- La evaluacion reportada (n = 360) es de alcance limitado y procede del propio autor; no se han publicado resultados en benchmarks estandar independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-lora
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
