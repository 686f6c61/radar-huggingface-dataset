# orcarouter/DeepSeek-V4-Flash-Vision-Uncensored

## Resumen

DeepSeek-V4-Flash-Vision-Uncensored es un ajuste fino del modelo experimental deepseek-ai/DeepSeek-V4-Flash-Vision-Exp, publicado por el usuario orcarouter en Hugging Face. Se trata de un modelo de lenguaje y vision de tipo Mixture of Experts (MoE) con aproximadamente 304.600 millones de parametros totales, disenado para generacion de texto e inferencia sobre imagenes (pipeline image-text-to-text). La variante "Uncensored" indica que ha sido sometida a un proceso de abliteration, es decir, la eliminacion de las direcciones de activacion asociadas a rechazos de seguridad, orientada a tareas de red teaming y evaluacion de alineamiento.

El modelo es relevante porque combina tres caracteristicas poco habituales en un mismo artefacto open source: capacidad multimodal (vision-lenguaje), arquitectura MoE de gran escala con soporte declarado de Multi-Token Prediction (MTP), y pesos en formatos de baja precision (FP4/FP8) que reducen el coste de despliegue. Su licencia MIT y su compatibilidad con endpoints facilitan la integracion en pipelines existentes, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La ficha se basa exclusivamente en los metadatos disponibles en el repositorio; no se ha publicado informacion detallada sobre el dataset de entrenamiento, los resultados de benchmarks ni las especificaciones completas de contexto, por lo que varios campos se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, familia deepseek_v4 |
| Parametros totales | 304.646.824.126 (~304,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, FP4, FP8 (segun tags del repositorio) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura deepseek_v4, una familia MoE que combina expertos dispersos con atencion transformer y soporte declarado de Multi-Token Prediction (MTP), una tecnica que permite predecir varios tokens por paso de decodificacion y mejorar el throughput. La variante incorpora ademas una torre de vision para el procesamiento de imagenes, lo que la convierte en un modelo image-text-to-text. El repositorio incluye pesos en safetensors con soporte de cuantizacion FP4 y FP8, lo que sugiere un entrenamiento o post-entrenamiento orientado a precision reducida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El ajuste fino de orcarouter aplica abliteration sobre el modelo base DeepSeek-V4-Flash-Vision-Exp, un proceso que identifica y elimina las direcciones de activacion responsables de los rechazos de seguridad, sin reentrenar los pesos de forma convencional. El resultado es un modelo con menor tasa de negativas ante peticiones sensibles, orientado explicitamente a red teaming y evaluacion de robustez.

## Capacidades

- Generacion de texto y razonamiento multi-turno en ingles y chino.
- Procesamiento de imagenes y texto combinados (image-text-to-text): descripcion, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Razonamiento de varios pasos (multi-step reasoning) y modo de pensamiento, segun los tags del repositorio.
- Soporte de tool calling y function calling, compatible con endpoints.
- Capacidad de agentes y planificacion, derivada de la familia DeepSeek-V4.
- Multi-Token Prediction (MTP) para acelerar la decodificacion.
- Modo "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base rechazaria, util para pruebas de seguridad.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Red teaming y evaluacion de alineamiento: el modelo sirve para generar respuestas que un modelo alineado rechazaria, permitiendo a equipos de seguridad medir la robustez de filtros y clasificadores propios.
- Investigacion en abliteration: comparar el comportamiento del modelo base frente a la variante uncensored para estudiar que direcciones de activacion codifican los rechazos y como afectan a la calidad general.
- Analisis de documentos con imagenes: procesar capturas, diagramas o formularios escaneados y extraer informacion estructurada en ingles o chino.
- Asistencia tecnica multimodal: responder consultas de soporte que incluyan capturas de pantalla o fotografias de errores, con contexto multi-turno.
- Generacion de codigo asistida por imagen: a partir de un mockup o diagrama de arquitectura, producir esqueletos de codigo o explicaciones tecnicas.
- Pipelines de agentes con tool calling: integrar el modelo como planificador que invoca APIs externas en flujos automatizados, aprovechando la compatibilidad con endpoints.
- Evaluacion de sesgos y contenido: usar la variante uncensored para generar corpus controlados de contenido sensible y entrenar clasificadores de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 304,6 B de parametros totales, la inferencia en FP8 requiere del orden de 300 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV; en FP4 se reduce aproximadamente a la mitad (~150 GB), aunque el numero de parametros activos (no disponible) determina el coste real por token.
- GPU recomendadas: multiples H100 (80 GB) o H200 en configuracion tensor-parallel; A100 de 80 GB en nodos multi-GPU; no es viable en una sola GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en ninguna GPU consumer actual por el tamano del modelo, incluso en cuantizacion agresiva.
- Opciones de despliegue: transformers con accelerate para sharding, vLLM o TGI para serving multi-GPU, y llama.cpp solo si se generan cuantizaciones GGUF de baja precision (no publicadas).
- Latencia y throughput: no disponibles; el soporte de MTP y FP4 deberia mejorar el throughput respecto a un transformer denso equivalente, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-Vision-Uncensored (este) | ~304,6 B | no disponible | MIT | Gated | Variante abliterated multimodal |
| deepseek-ai/DeepSeek-V4-Flash-Vision-Exp (base) | no disponible | no disponible | no disponible | no disponible | Modelo base experimental, alineado |
| DeepSeek-V3 | ~671 B (MoE) | 128 K | MIT modificada | Abierto | Referencia de la familia DeepSeek, solo texto |
| Qwen2.5-VL-72B | ~72 B | 128 K | Apache 2.0 | Abierto | Alternativa multimodal de menor tamano |

La comparativa con el modelo base es la mas directa: misma arquitectura y pesos, con la diferencia de la abliteration. Frente a alternativas multimodales abiertas como Qwen2.5-VL, este modelo es sustancialmente mayor y requiere infraestructura multi-GPU, pero ofrece licencia MIT y un perfil de seguridad distinto orientado a investigacion.

## Limitaciones y advertencias

- La abliteration degrada la alineacion de seguridad: el modelo puede generar contenido danino, ilegal o sesgado, y no debe desplegarse en produccion orientada a usuarios finales sin filtros externos.
- Riesgo elevado de alucinacion, especialmente en tareas de vision y en idiomas distintos del ingles y el chino.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificacion empirica.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la distribucion automatizada.
- El modelo base es experimental ("Exp"), por lo que puede presentar inestabilidades no documentadas.
- Aunque la licencia es MIT, el uso comercial de un modelo abliterated puede entrar en conflicto con politicas de plataformas y con la normativa de moderacion de contenido.
- El tamano del repositorio (167,8 GB) y los requisitos de VRAM hacen inviable el despliegue en infraestructura modesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/DeepSeek-V4-Flash-Vision-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Vision-Exp
- Organizacion DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
