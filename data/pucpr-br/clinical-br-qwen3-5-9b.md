# pucpr-br/Clinical-BR-Qwen3.5-9B

## Resumen

Clinical-BR-Qwen3.5-9B es un modelo de lenguaje especializado en dominio clínico y portugués de Brasil, publicado por el grupo pucpr-br sobre la base de Qwen/Qwen3.5-9B-Base. Se distribuye como un adaptador LoRA resultante de un proceso de continued pretraining orientado a terminología médica y registros clínicos en portugués brasileño, con etiquetas que declaran los campos medical, clinical y brazilian-portuguese.

El modelo resuelve el problema de la baja cobertura del portugués clínico en los modelos generalistas: la mayor parte del corpus médico de alta calidad está en inglés, por lo que los modelos base rinden peor en tareas de codificación diagnóstica, resumen de historiales y extracción de entidades en portugués. Al partir de una base de 9B parámetros y aplicar adaptación de dominio, se busca mejorar la fidelidad terminológica sin perder las capacidades conversacionales del modelo original.

Es relevante ahora porque los despliegues clínicos en Brasil exigen modelos que manejen portugués técnico y que puedan alojarse en infraestructura propia bajo licencia Apache 2.0. El acceso está restringido (gated) en Hugging Face, por lo que requiere aceptar condiciones antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo qwen3_5_text) |
| Parametros totales | Etiqueta de 9B en el nombre; recuento no verificado en la informacion disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no anunciadas) |
| Idiomas soportados | Portugues (pt); portugues de Brasil |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5 en su variante de texto (qwen3_5_text), es decir, un transformer decoder-only. El modelo se construye como adaptador LoRA sobre Qwen/Qwen3.5-9B-Base, según los metadatos de base_model y base_model:adapter, lo que indica que el ajuste se realizó mediante adaptación de bajo rango en lugar de un reentrenamiento completo de los pesos.

El procedimiento declarado es continued pretraining con datos del dominio clínico en portugués brasileño. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas posteriores de ajuste supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en portugués, con orientación al dominio clínico y médico.
- Procesamiento de terminología médica y registros clínicos en portugués brasileño, según el propósito declarado del ajuste.
- Conversación multi-turno (etiqueta conversational en los metadatos).
- Capacidad de continuación y generación libre de texto en portugués.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al portugués según la etiqueta de idioma declarada; no se documenta cobertura de otros idiomas.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Resumen de historiales clínicos: el modelo puede condensar notas de evolución, informes de alta y antecedentes escritos en portugués brasileño, aprovechando el continued pretraining sobre vocabulario médico para mantener la terminología correcta.
- Extracción de entidades clínicas: integrado en un pipeline de NLP, permite identificar diagnósticos, fármacos, dosis y procedimientos en textos de prontuarios, como paso previo a la codificación en sistemas de facturación o registro hospitalario.
- Asistencia a la codificación diagnóstica: ayuda a mapear descripciones libres en portugués a códigos de clasificación (CID/ICD), reduciendo el trabajo manual de codificadores clínicos.
- Chatbot de orientación al paciente: con la etiqueta conversational, puede gestionar diálogos multi-turno en portugués para responder dudas frecuentes sobre preparación de exámenes o instrucciones postoperatorias, siempre con supervisión humana.
- Redacción de informes y notas clínicas: generación de borradores estructurados a partir de datos introducidos por el profesional, con terminología consistente en portugués.
- Búsqueda semántica sobre documentación médica: generación de representaciones o reformulaciones de consultas en portugués clínico para sistemas de recuperación sobre guías y protocolos.
- Investigación en PLN clínico: como modelo base ajustado al dominio para experimentos de evaluación en portugués brasileño, dado que la licencia Apache 2.0 facilita su uso académico y comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa para un modelo de la clase 9B en precisión de 16 bits, el orden de magnitud habitual ronda los 18-20 GB de VRAM, y en cuantización de 4 bits alrededor de 5-6 GB; estos valores son estimaciones genéricas de la clase de tamaño y no datos publicados para este modelo.
- GPU recomendadas: no disponibles en la información proporcionada. Para la clase 9B en 16 bits serían necesarias GPU de 24 GB o superiores (A100, H100, L40S, RTX 4090); en cuantización de 4 bits cabría en GPU de consumo de 8-12 GB.
- Cabe en GPU de consumo: no confirmado; depende de la cuantización, que no se distribuye en el repositorio según los metadatos.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles (etiqueta endpoints_compatible). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clinical-BR-Qwen3.5-9B | Clase 9B (no verificado) | No disponible | Clínico, portugues BR | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen3.5-9B-Base | Clase 9B | No disponible | Generalista, multilingue | No disponible en la informacion | Publico |
| Modelos clínicos en portugues de otros grupos | No disponible | No disponible | Clínico, portugues | No disponible | No disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada. El principal diferencial documentado frente al modelo base es la especialización en dominio clínico y portugués brasileño mediante LoRA y continued pretraining.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; los modelos clínicos ajustados con datos de una región concreta pueden heredar sesgos de la población representada en el corpus.
- Riesgo de alucinación: no evaluado en la información disponible; en aplicaciones clínicas, cualquier salida debe ser revisada por un profesional sanitario.
- Limitaciones de contexto e idioma: la ventana de contexto no está documentada; el soporte se declara únicamente para portugués, sin garantías en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: no hay benchmarks publicados, el recuento de parámetros no está verificado y no se anuncian cuantizaciones ni formatos de despliegue optimizados (GGUF, vLLM). El modelo no debe usarse como herramienta de diagnóstico autónoma sin validación clínica y supervisión humana.
- El repositorio muestra 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/pucpr-br/Clinical-BR-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
