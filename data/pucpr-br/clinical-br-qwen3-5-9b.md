# pucpr-br/Clinical-BR-Qwen3.5-9B

## Resumen

Clinical-BR-Qwen3.5-9B es un modelo de lenguaje de 9.000 millones de parámetros especializado en texto clínico y médico en portugués de Brasil, desarrollado por pucpr-br (Pontifícia Universidade Católica do Paraná). Se construye sobre Qwen/Qwen3.5-9B-Base mediante un proceso de preentrenamiento continuado (*continued pretraining*) con adaptadores LoRA, con el objetivo de adaptar un modelo generalista a la terminología, el estilo y las necesidades del dominio sanitario brasileño.

El modelo se distribuye en formato safetensors para la librería transformers, bajo arquitectura qwen3_5_text y licencia Apache 2.0. Su relevancia radica en cubrir un nicho poco atendido: modelos abiertos con competencia específica en portugués clínico, un idioma y dominio donde la oferta de modelos ajustados es escasa en comparación con el inglés. El acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

El repositorio ocupa 17,9 GB, lo que refleja los pesos del modelo base junto con los adaptadores y artefactos de entrenamiento. No se dispone de datos públicos sobre benchmarks ni sobre el volumen de tokens empleados en el preentrenamiento continuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text) |
| Parametros totales | 9B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt), con foco en portugués de Brasil |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura qwen3_5_text de la familia Qwen3.5, una arquitectura transformer densa de aproximadamente 9.000 millones de parámetros. Sobre el modelo base Qwen/Qwen3.5-9B-Base se aplicó un proceso de preentrenamiento continuado con adaptadores LoRA, orientado a corpus clínicos y médicos en portugués de Brasil. Los tags del repositorio confirman el uso de continued-pretraining y lora, así como la naturaleza conversacional del ajuste.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset clínico, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones adicionales. Tampoco se documentan innovaciones técnicas específicas más allá del propio pipeline de adaptación LoRA sobre el modelo base.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, orientada a dominio clínico y sanitario.
- Comprensión y generación de contenido médico: terminología clínica, descripciones de casos, resúmenes de historiales.
- Soporte de conversación multi-turno (tag conversational).
- Capacidad multilingüe limitada al portugués según los metadatos del modelo.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Resumen de historiales clínicos: el modelo puede condensar notas médicas extensas en portugués de Brasil, aprovechando su ajuste sobre corpus clínicos para respetar terminología y estructura.
- Asistencia a la codificación diagnóstica: apoyo en la redacción de descripciones compatibles con sistemas de clasificación de enfermedades en portugués.
- Generación de borradores de informes médicos: producción de textos estructurados (evolución, alta, interconsulta) que el profesional revisa y valida.
- Educación médica y formación: respuesta a preguntas sobre conceptos clínicos y explicación de terminología en portugués brasileño.
- Atención al paciente automatizada: gestión de conversaciones multi-turno con vocabulario accesible, siempre con supervisión humana y sin sustituir criterio clínico.
- Extracción y normalización de información clínica: transformación de texto libre en campos estructurados para sistemas de historia clínica electrónica.
- Traducción y adaptación de contenido sanitario: conversión de materiales médicos entre inglés y portugués de Brasil con terminología especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 17,9 GB, lo que sugiere que la inferencia en precisión completa (BF16/FP16) requiere aproximadamente 18-20 GB de VRAM para los pesos, más memoria adicional para el contexto y el estado de la caché KV.
- GPU recomendadas para precisión completa: NVIDIA A100 40GB, H100 80GB, L40S 48GB o RTX 4090 24GB (esta última con margen ajustado).
- En GPU de consumo: cabe en RTX 4090 24GB en BF16 con contexto moderado; en GPUs de 16 GB sería necesario cuantizar.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI son compatibles en principio con arquitecturas transformer estándar, aunque no se documentan conversiones GGUF oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma foco | Licencia | Acceso |
|---|---|---|---|---|---|
| Clinical-BR-Qwen3.5-9B | 9B | No disponible | Portugués (BR) | Apache 2.0 | Gated |
| Qwen/Qwen3.5-9B-Base | 9B | No disponible | Multilingüe | Apache 2.0 | Abierto |
| Otros modelos clínicos en portugués | No disponible | No disponible | Portugués | No disponible | No disponible |

El modelo base Qwen/Qwen3.5-9B-Base comparte tamaño y licencia, pero carece del ajuste de dominio clínico en portugués. No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo frente al modelo base u otras alternativas clínicas.

## Limitaciones y advertencias

- Riesgo de alucinación en contenido clínico: como todo modelo de lenguaje, puede generar afirmaciones médicas incorrectas o inventadas; no debe usarse sin supervisión de profesionales sanitarios.
- Sesgos potenciales derivados de los datos clínicos de entrenamiento, que pueden no representar la diversidad regional de Brasil.
- Cobertura lingüística restringida al portugués; el rendimiento en otros idiomas no está garantizado.
- No se documentan la longitud de contexto ni los métodos de cuantización, lo que dificulta planificar despliegues en producción.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated requiere aceptar condiciones adicionales en Hugging Face que deben revisarse.
- Ausencia de benchmarks publicados: no es posible validar empíricamente la calidad del ajuste clínico frente a alternativas.
- No debe emplearse como dispositivo médico ni para diagnóstico o tratamiento autónomo sin validación regulatoria y clínica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pucpr-br/Clinical-BR-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
