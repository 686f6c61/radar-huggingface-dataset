# pucpr-br/Clinical-BR-Gemma-4-E4B

## Resumen

Clinical-BR-Gemma-4-E4B es un adaptador LoRA derivado de google/gemma-4-E4B, publicado por el grupo pucpr-br (Pontificia Universidad Catolica de Parana, Brasil). El modelo se ha sometido a preentrenamiento continuado (continued pretraining) sobre corpus clinicos en portugues de Brasil, con el objetivo de mejorar el comportamiento del modelo base en tareas sanitarias en ese idioma y variante dialectal.

La arquitectura subyacente es la de gemma-4-E4B, un modelo multimodal de Google capaz de procesar texto e imagenes (pipeline image-to-text-to-text), lo que permite abordar casos clinicos que incluyan documentacion visual, como informes escaneados o imagenes de pruebas diagnosticas. El modelo se distribuye en formato transformers con pesos safetensors y bajo licencia Apache 2.0, con acceso restringido que exige aceptar condiciones en Hugging Face.

Su relevancia radica en que cubre un nicho poco atendido: modelos de dominio clinico para portugues de Brasil con capacidades multimodales, una combinacion escasa en el ecosistema open source actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en google/gemma-4-E4B, con adaptador LoRA y preentrenamiento continuado |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (pt, portugues de Brasil) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint google/gemma-4-E4B y se ha adaptado mediante un proceso de continued pretraining sobre datos clinicos en portugues de Brasil. La card indica el uso de LoRA (Low-Rank Adaptation), lo que implica que se entrenan matrices de bajo rango sobre las capas del modelo base en lugar de reajustar todos los parametros. Esta tecnica reduce notablemente el coste computacional y el almacenamiento frente a un fine-tuning completo.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset clinico, el uso de tecnicas de alineacion (RLHF, DPO) ni innovaciones especificas de la arquitectura mas alla de las inherentes a gemma-4-E4B. El pipeline declarado es text-generation con soporte de entrada de imagen (image-text-to-text), lo que confirma la naturaleza multimodal heredada del modelo base.

## Capacidades

- Generacion de texto en portugues de Brasil, con enfasis en terminologia y estilo clinicos.
- Procesamiento de entrada multimodal: texto e imagenes (pipeline image-text-to-text).
- Razonamiento y respuesta a preguntas en contexto sanitario sobre el modelo base ajustado.
- Soporte multilingue limitado al idioma de entrenamiento declarado (portugues); otros idiomas no estan garantizados.
- Capacidades de codigo, matematicas o tool calling: no disponibles de forma confirmada en la informacion proporcionada.
- Modo thinking o capacidades especiales adicionales: no disponibles en la informacion proporcionada.

## Casos de uso

- Apoyo a la documentacion clinica: generar resumenes estructurados de historiales medicos en portugues de Brasil, aprovechando el ajuste al vocabulario clinico y la variante dialectal.
- Triage de consultas sanitarias: responder preguntas frecuentes de pacientes manteniendo terminologia clinica consistente gracias al preentrenamiento continuado en dominio.
- Analisis de informes escaneados: extraer e interpretar contenido de imagenes de informes medicos combinando la capacidad multimodal heredada del modelo base con el ajuste al dominio clinico.
- Generacion de material formativo para profesionales sanitarios: redactar guias o resumenes de protocolos en portugues de Brasil con estilo tecnico.
- Extraccion de informacion estructurada de notas clinicas para alimentar sistemas de registros electronicos.
- Soporte educativo en ciencias de la salud para estudiantes lusohablantes, con respuestas aclaratorias sobre conceptos clinicos.
- Deteccion de terminologia ambigua o inconsistente en documentos clinicos en portugues, gracias al conocimiento del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo (15.9 GB) no debe usarse como proxy fiable de pesos ni de consumo de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers con endpoints compatibles segun los tags del repositorio (endpoints_compatible). Soporte concreto para vLLM, llama.cpp, Ollama o TGI: no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Modalidad |
|---|---|---|---|---|---|
| Clinical-BR-Gemma-4-E4B | no disponible (derivado de gemma-4-E4B) | no disponible | pt | Apache 2.0 | Texto + imagen |
| google/gemma-4-E4B (base) | no disponible en la informacion | no disponible | Multilingue (segun model card) | Segun condiciones del modelo base | Texto + imagen |
| Otros modelos clinicos en portugues | no disponible | no disponible | pt | no disponible | Texto |

No se dispone de comparativas cuantitativas frente a otros modelos clinicos en portugues ni de resultados de benchmarks propios frente al modelo base.

## Limitaciones y advertencias

- Sesgos: no se documentan en la informacion disponible; al tratarse de un modelo de dominio clinico entrenado sobre corpus especificos, pueden heredarse sesgos del dataset y del modelo base.
- Riesgo de alucinacion: relevante en aplicaciones sanitarias; no debe usarse como unica fuente de decision clinica y requiere supervision profesional.
- Cobertura limitada al portugues; el rendimiento en otros idiomas no esta garantizado.
- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face, lo que afecta a la distribucion y a la reproducibilidad.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial del modelo base google/gemma-4-E4B puede estar sujeto a las condiciones de Google; conviene revisar y combinar ambas licencias.
- El recuento de parametros del repo no esta verificado y no debe usarse para estimar VRAM o despliegue.
- No se dispone de resultados de benchmarks publicos, lo que dificulta validar el aumento de rendimiento frente al modelo base.

## Enlaces

- [Hugging Face: pucpr-br/Clinical-BR-Gemma-4-E4B](https://huggingface.co/pucpr-br/Clinical-BR-Gemma-4-E4B)
- [Modelo base: google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B)
