# OrfeuAI/q3-qwen35-35b-a3b-sft-v1

## Resumen

Q3 v1 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-35B-A3B-Base, desarrollado por OrfeuAI. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 34.660.610.688 parámetros totales, del que se activan aproximadamente 3.000 millones por token (según la nomenclatura A3B del modelo base). El objetivo del ajuste es mejorar el comportamiento en portugués y el razonamiento en cadena, manteniendo el inglés como idioma secundario.

El entrenamiento se realizó con LoRA de rango 32 aplicado a las capas de atención y al experto compartido, seguido de la fusión de los adaptadores en los pesos finales. El conjunto de datos SFT combina corpus abiertos en portugués (GigaVerbo-v2 REC SFT), datos multi-turno de instrucción (SmolTalk2), problemas difíciles de matemáticas y código (OpenMathReasoning, OpenCodeReasoning) y SYNTHETIC-1, todo con licencias abiertas y sin salidas de modelos propietarios.

Es relevante porque ofrece un modelo MoE de gran tamaño con licencia Apache 2.0, especializado en portugués y con modo de razonamiento explícito, en un ecosistema donde los ajustes de calidad para esta lengua son escasos. No obstante, se trata de una versión experimental con solo 240 actualizaciones y unos 7.700 ejemplos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen3.5 (qwen3_5_moe_text) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Portugués (pt), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3.5, con 34.660 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El ajuste se realizó mediante LoRA de rango 32 sobre las capas de atención y el experto compartido, tras lo cual los adaptadores se fusionaron en los pesos finales, dando lugar a un checkpoint completo en safetensors.

El dataset de SFT está compuesto por GigaVerbo-v2 REC SFT (Apache 2.0), SmolTalk2 multi-turno de instrucción y conversaciones cotidianas generadas con Qwen3-32B (Apache 2.0), problemas difíciles de OpenMathReasoning y OpenCodeReasoning (CC BY 4.0), SYNTHETIC-1 (Apache 2.0) y ejemplos de identidad propios. El entrenamiento consistió en 240 actualizaciones sobre aproximadamente 7.700 ejemplos. No se menciona una fase de RLHF o DPO posterior al SFT. El modelo emplea el template de chat de Qwen3.5 y genera razonamiento dentro de etiquetas think de forma proporcional a la dificultad de la tarea.

## Capacidades

- Generación de texto y razonamiento en cadena mediante etiquetas think, con profundidad adaptativa según la dificultad.
- Razonamiento matemático, entrenado con problemas difíciles de OpenMathReasoning.
- Generación y razonamiento sobre código, a partir de OpenCodeReasoning.
- Conversación multi-turno e instrucción siguiendo el formato de SmolTalk2.
- Capacidades bilingües en portugués e inglés, con especial énfasis en portugués.
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso ni capacidades de visión o audio.

## Casos de uso

- Asistencia conversacional en portugués: el ajuste SFT sobre conversaciones cotidianas y multi-turno permite gestionar diálogos de atención al cliente con registro natural en portugués de Brasil.
- Resolución de problemas matemáticos paso a paso: el modo de razonamiento con etiquetas think y el entrenamiento con OpenMathReasoning lo hacen adecuado para tutores o asistentes educativos que muestran el desarrollo del cálculo.
- Generación y revisión de código: el entrenamiento con OpenCodeReasoning permite usarlo como asistente de programación en inglés y portugués, explicando el razonamiento antes de proponer la solución.
- Investigación y análisis de documentos en portugués: con un modelo MoE de 35B totales y 3B activos, el coste de inferencia por token es contenido, lo que facilita su despliegue en tareas de resumen y extracción sobre corpus lusófonos.
- Prototipado de aplicaciones de razonamiento: su licencia Apache 2.0 permite integrarlo en productos comerciales sin restricciones de uso, algo relevante para startups que necesitan un modelo base ajustable.
- Evaluación comparativa de ajustes SFT: al ser una versión experimental con un dataset documentado, sirve como referencia para estudiar el efecto del SFT con LoRA sobre un MoE grande en una lengua de recursos medios.
- Fine-tuning posterior: al estar publicado en safetensors completos y con licencia permisiva, puede servir como punto de partida para nuevos ajustes en dominios específicos en portugués.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB solo para pesos, por lo que requiere al menos 80 GB de VRAM para el checkpoint completo.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o H200. No cabe en GPUs de consumo individuales.
- Cuantización: el autor no publica versiones GGUF ni AWQ. Una cuantización a 4 bits (aproximadamente 18-20 GB) permitiría su uso en una RTX 4090 de 24 GB, pero habría que generarla por cuenta propia.
- Despliegue: al ser un modelo MoE de la familia Qwen3.5, es compatible con frameworks como vLLM, SGLang y TGI, que soportan arquitecturas MoE. llama.cpp y Ollama requerirían conversión previa a GGUF.
- Latencia y throughput: no disponibles. Al activar solo 3B parámetros por token, el throughput esperado es superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OrfeuAI/q3-qwen35-35b-a3b-sft-v1 | 34,7B / 3B | no disponible | Apache 2.0 | Hugging Face, 30 descargas |
| Qwen/Qwen3.5-35B-A3B-Base | 34,7B / 3B | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con su modelo base Qwen3.5-35B-A3B, del que se diferencia únicamente por el ajuste SFT en portugués y el modo de razonamiento. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Versión experimental: solo 240 actualizaciones y unos 7.700 ejemplos de SFT, lo que limita la robustez frente a instrucciones complejas o dominios no cubiertos.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos potenciales heredados del modelo base y de los corpus de entrenamiento (GigaVerbo-v2, SmolTalk2, SYNTHETIC-1), no evaluados por el autor.
- Cobertura lingüística limitada a portugués e inglés; el rendimiento en otras lenguas no está documentado.
- Longitud de contexto no especificada en la model card, por lo que no se puede garantizar el comportamiento en contextos largos.
- Sin soporte documentado de tool calling, function calling ni capacidades multimodales.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y los datasets subyacentes imponen sus propias condiciones; conviene revisarlas antes de producción.
- El identificador del modelo incluye "q3", que puede confundirse con la cuantización Q3 de GGUF; no guarda relación con ella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrfeuAI/q3-qwen35-35b-a3b-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
