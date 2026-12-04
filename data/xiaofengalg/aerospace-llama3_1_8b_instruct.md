# XiaofengAlg/Aerospace-llama3_1_8B_instruct

## Resumen

Aerospace-llama3_1_8B_instruct es un ajuste fino (fine-tuning) del modelo meta-llama/Meta-Llama-3.1-8B-Instruct, publicado por el usuario XiaofengAlg en Hugging Face. El modelo está especializado en el dominio aeroespacial (el tag "航空航天" significa exactamente eso en chino) y se ha entrenado con los datasets BAAI/IndustryInstruction y BAAI/IndustryInstruction_Aerospace, orientados a instrucciones técnicas de industria. El objetivo es ofrecer un asistente que responda con mayor precisión en terminología, procedimientos y conceptos del sector aeroespacial que el modelo base genérico.

Arquitectura y tamaño son los del Llama 3.1 8B Instruct original: un transformer decoder-only denso de 8.030.261.248 parámetros (unos 8,03 mil millones), con una ventana de contexto de 128.000 tokens según la especificación de Llama 3.1. El ajuste se distribuye en formato safetensors con un tamaño de repositorio de 16,1 GB, lo que corresponde a pesos en precisión bf16/fp16.

La relevancia del modelo es acotada: se trata de un fine-tuning comunitario con muy poca tracción (3 descargas y 1 like en el momento de la consulta), sin model card pública más allá de los metadatos y sin benchmarks publicados. Resulta útil como ejemplo de adaptación de dominio de Llama 3.1 a un vertical técnico, pero no debe considerarse un modelo validado para producción sin una evaluación propia. El acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face, además de cumplir la licencia Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 (aproximadamente 8,03 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B Instruct; no verificada en la model card del fine-tuning) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser pesos safetensors de Llama 3.1, son compatibles con cuantizaciones estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | No disponibles de forma explícita; los tags indican "中英文语言模型" (modelo de lenguaje chino-inglés) |
| Licencia | Llama 3.1 Community License (license:llama3.1) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3.1-8B-Instruct, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, entrenado originalmente por Meta con una ventana de contexto de 128.000 tokens y alineado mediante SFT y RLHF (DPO). Sobre esa base, XiaofengAlg aplica un ajuste fino supervisado orientado a instrucciones de dominio, usando los datasets BAAI/IndustryInstruction y BAAI/IndustryInstruction_Aerospace, que aportan pares instrucción-respuesta de temática industrial y aeroespacial.

No se dispone de información sobre el número de tokens de entrenamiento del fine-tuning, la composición exacta del dataset, la mezcla de datos, ni si se aplicaron técnicas adicionales como RLHF, DPO o decodificación especulativa. Tampoco se documentan innovaciones arquitectónicas propias: el modelo conserva la arquitectura del base y solo modifica los pesos mediante el ajuste de dominio.

## Capacidades

- Generación de texto y razonamiento general, heredados de Llama 3.1 8B Instruct.
- Respuesta a instrucciones técnicas con vocabulario y conceptos del dominio aeroespacial, gracias al ajuste con IndustryInstruction_Aerospace.
- Soporte de tool calling / function calling: el modelo base Llama 3.1 8B Instruct lo incluye de serie; se asume conservado tras el fine-tuning, aunque no está verificado en la model card.
- Capacidades de agente y razonamiento multi-paso: disponibles en el base, no verificadas específicamente en este fine-tuning.
- Capacidades multilingües: los tags indican soporte chino-inglés; el resto de idiomas no está documentado.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente técnico interno para ingeniería aeroespacial: el modelo puede responder consultas sobre terminología, procedimientos y normativa del sector con mayor adecuación que el base genérico, gracias al ajuste con datos de IndustryInstruction_Aerospace.
- Documentación técnica asistida: generación y resumen de fichas de componentes, manuales de mantenimiento o especificaciones de sistemas, aprovechando el vocabulario de dominio aprendido.
- Formación de personal: creación de preguntas y respuestas explicativas sobre conceptos aeroespaciales para materiales de onboarding, con revisión humana obligatoria.
- Clasificación y extracción de información en textos técnicos: uso del modelo como base para tareas de etiquetado o extracción de entidades en documentos de ingeniería, con contexto largo de hasta 128.000 tokens si se confirma.
- Prototipado de pipelines con tool calling: integración en flujos que consulten bases de datos de componentes o calculadoras de ingeniería, apoyándose en las capacidades de function calling del base.
- Investigación académica sobre adaptación de dominio: servir como punto de partida o comparativa en estudios sobre fine-tuning vertical de Llama 3.1 en sectores técnicos.
- Atención al cliente especializada: respuestas de primer nivel en consultas técnicas de la industria, con derivación a expertos cuando la consulta exceda el alcance validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16 GB solo para pesos, más memoria para KV cache y activaciones; en la práctica se recomiendan 20-24 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 8-9 GB de pesos; cuantización a 4 bits: alrededor de 4,5-5 GB de pesos, con margen adicional para el contexto.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues con contexto largo y concurrencia; L40S o RTX 6000 Ada para servicio single-node; RTX 4090 (24 GB) para bf16 con contexto moderado o cuantizaciones.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16 con contexto recortado, y en GPUs de 12-16 GB usando cuantización de 4-8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, al tratarse de pesos safetensors compatibles con el ecosistema Llama 3.1; las cuantizaciones GGUF/AWQ/GPTQ habría que generarlas a partir de los pesos publicados.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este fine-tuning.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aerospace-llama3_1_8B_instruct | 8,03 B | 128.000 (heredado, no verificado) | Aeroespacial / industrial | Llama 3.1 Community License | Gated en Hugging Face |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03 B | 128.000 | General | Llama 3.1 Community License | Público con aceptación de términos |
| Fine-tunings comunitarios de Llama 3.1 8B en otros verticales | ~8 B | 128.000 (heredado) | Variable según dominio | Llama 3.1 Community License | Variable, habitualmente públicos |

No se dispone de datos de rendimiento comparado para este modelo, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No hay benchmarks publicados ni evaluación independiente; el rendimiento real en el dominio aeroespacial es desconocido.
- Riesgo de alucinación inherente a los modelos de 8 B, especialmente crítico en un dominio donde errores técnicos pueden tener consecuencias graves; requiere revisión humana en cualquier uso profesional.
- El ajuste con datasets de instrucciones puede degradar capacidades generales del base (olvido catastrófico parcial) si la mezcla de datos no fue equilibrada; no se documenta la composición.
- Idiomas: solo se declara chino-inglés en los tags; el rendimiento en castellano no está garantizado ni documentado.
- Licencia Llama 3.1 Community License: permite uso comercial con condiciones (atribución, límite de 700 millones de usuarios mensuales para titulares de licencia, restricciones de uso aceptable); debe revisarse antes de desplegar en producción.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face y disponer de cuenta para descargar los pesos.
- Modelo con muy poca adopción (3 descargas, 1 like): sin comunidad, sin issues resueltos ni soporte del autor documentado.
- No se documenta si el fine-tuning conserva el soporte completo de tool calling y contexto de 128.000 tokens del base; conviene verificarlo empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiaofengAlg/Aerospace-llama3_1_8B_instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Dataset BAAI/IndustryInstruction: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Dataset BAAI/IndustryInstruction_Aerospace: https://huggingface.co/datasets/BAAI/IndustryInstruction_Aerospace
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
