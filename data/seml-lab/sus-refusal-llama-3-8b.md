# SEML-Lab/sus-refusal-llama-3-8b

## Resumen

SEML-Lab/sus-refusal-llama-3-8b es un modelo derivado de meta-llama/Meta-Llama-3-8B-Instruct publicado por el laboratorio SEML-Lab en Hugging Face. Se presenta como un modelo de "refusal" con ajuste por activation steering, es decir, una variante de Llama 3 8B Instruct orientada a modificar el comportamiento de rechazo (refusal) del modelo base mediante técnicas de intervención en las activaciones internas, en lugar de un reentrenamiento completo de los pesos.

El modelo conserva la arquitectura y el tamaño del base: un transformer decoder-only de 8.000 millones de parámetros, con una longitud de contexto de 8.192 tokens y una licencia MIT declarada en la ficha. La relevancia actual del artefacto radica en que la técnica de activation steering permite alterar la tendencia a rechazar peticiones sin necesidad de un fine-tuning tradicional, lo que facilita estudiar y controlar el comportamiento de seguridad de los modelos de lenguaje.

No obstante, la información pública disponible es muy escasa: el repositorio tiene un tamaño de 0,0 GB, no se ofrece pipeline, no se especifican idiomas y no consta ninguna descarga ni interacción. Además, el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face, por lo que cualquier evaluación debe hacerse tras obtener el acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Meta-Llama-3-8B-Instruct) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no procede (no es MoE) |
| Longitud de contexto | 8.192 tokens (modelo base) |
| Tipos de cuantizacion | no disponible (no se detallan en la ficha; el base admite BF16, FP16, 8-bit y 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT (según metadatos de la ficha) |
| Formato de pesos | no disponible (no se especifica; el base se distribuye en safetensors) |

## Arquitectura y entrenamiento

El modelo se construye sobre Meta-Llama-3-8B-Instruct, un transformer decoder-only denso de 8.000 millones de parámetros entrenado por Meta. La intervención propuesta por SEML-Lab consiste en activation steering, una familia de técnicas que añade vectores de dirección a las activaciones internas del modelo durante la inferencia para empujar el comportamiento en una dirección concreta; en este caso, hacia el control o la modificación del refusal.

Según las etiquetas de la ficha, el trabajo está vinculado al artículo arXiv:2612.27282. Las etiquetas confirman que el modelo se basa en Meta-Llama-3-8B-Instruct con un ajuste adicional, pero no se especifica el procedimiento exacto de entrenamiento, el número de tokens de datos usados, la composición del dataset, ni si se aplicaron técnicas como RLHF o DPO en esta variante. Tampoco se detalla si el steering se implementa como un módulo adicional, un vector por capa o un adaptador.

La innovación técnica destacable es la propia naturaleza del ajuste: permite modificar una propiedad de comportamiento (el refusal ante peticiones) sin recomponer o reentrenar todos los pesos, lo que reduce el coste computacional y facilita la comparación controlada con el modelo base.

## Capacidades

- Generación de texto autoregresiva.
- Razonamiento y resolución de problemas de nivel medio, heredados de Llama 3 8B Instruct.
- Generación y explicación de código.
- Razonamiento matemático básico e intermedio.
- Capacidad de modificar el comportamiento de rechazo mediante activation steering.
- Soporte de conversaciones multi-turno (heredado del formato instruct).
- Capacidades multilingües: no disponibles explícitamente en la ficha (el base tiene soporte limitado de varios idiomas, pero no se confirma para esta variante).
- Soporte de tool calling: no documentado en la ficha.
- Soporte de agentes y multi-step reasoning: no documentado.
- Modos especiales (thinking, visión, audio): no documentados.

## Casos de uso

- Investigación en seguridad de IA: evaluar cómo cambia la tasa de rechazo ante peticiones sensibles cuando se aplica activation steering, comparando directamente con Llama 3 8B Instruct.
- Estudio de robustez de alineamiento: medir si el control del refusal mediante vectores de activación es estable y si puede revertirse, lo que informa sobre la fragilidad de los mecanismos de seguridad.
- Interpretabilidad de mecanismos internos: analizar qué capas y direcciones de activación están asociadas al comportamiento de refuso o aceptación.
- Prototipado de asistentes con umbral de rechazo configurable: ajustar cuánto rechazo acepta un sistema en dominios acotados, siempre que se realice con controles de seguridad humanos.
- Evaluación comparativa controlada: usar el modelo como condición experimental frente al base en experimentos de causa-efecto sobre el comportamiento del modelo.
- Investigación académica reproducible: el vínculo a arXiv:2612.27282 facilita replicar y contrastar resultados del paper en un entorno común.
- Análisis de datos conversacionales: estudiar cómo se distribuyen los modos de rechazo en corpus controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia del base Llama-3-8B en BF16 se necesitan alrededor de 16 GB de VRAM; en int8 unos 9-10 GB y en int4 unos 5-6 GB. El steering añade un coste de memoria adicional mínimo (vectores por capa), normalmente inferior a unos pocos MB, pero no está cuantificado en la ficha.
- GPU recomendadas: no especificadas. Por el tamaño del base, Groq no aplica; las opciones razonables son A100 40/80 GB, H100, L40S y, en consumer, RTX 4090 con cuantización int8 o int4.
- Cabe en GPU consumer: sí, heredado del base, en RTX 4090 con cuantización int8 o int4 y en RTX 3090 en 4-bit; no se documenta explícitamente para esta variante.
- Opciones de despliegue: no documentadas para esta variante. El base Llama-3-8B-Instruct es compatible con vLLM, TGI, llama.cpp, Ollama y Transformers; sin embargo, el steering suele requerir soporte específico en la librería de inferencia, que no se detalla.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEML-Lab/sus-refusal-llama-3-8b | 8.000 M | 8.192 (base) | no disponible | MIT (según ficha) | Hugging Face (acceso restringido) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.000 M | 8.192 | referencia de base | Licencia de la Comunidad Llama 3 | Amplia |
| Llama-3.1-8B-Instruct | 8.000 M | 131.072 | referencia de la familia | Licencia de la Comunidad Llama 3.1 | Amplia |
| Modelos con refusal steering publicados | variable | variable | no disponible | variable | dispersa |

La comparativa directa con otras variantes de refusal steering no está documentada en la información disponible. El modelo base es la referencia natural, dado que la variante solo altera el comportamiento de refusal.

## Limitaciones y advertencias

- La ficha pública no documenta el dataset, el procedimiento exacto ni los hiperparámetros del steering, lo que dificulta la reproducibilidad.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- El repositorio tiene 0,0 GB, lo que sugiere que los pesos no están subidos o están referenciados de forma externa; conviene verificar el contenido real.
- El mecanismo de refusal modificado puede reducir las salvaguardas del modelo, con el consiguiente riesgo en aplicaciones de producción; debe usarse solo en entornos de investigación controlados.
- Riesgo de alucinación y sesgos propios del base Llama 3 8B, no cuantificados para esta variante.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- No se documenta compatibilidad con tool calling ni con agentes, a pesar de heredar el formato instruct del base.
- La licencia MIT declarada en la ficha debe contrastarse con las obligaciones de la licencia del modelo base (Llama 3 Community License); el uso comercial de la variante puede estar sujeto a las condiciones del base.
- Las etiquetas think o de razonamiento no se han documentado para esta variante.
- Los resultados de benchmarks no están publicados, por lo que no es posible verificar el impacto real del steering sobre la calidad general.

## Enlaces

- Hugging Face: https://huggingface.co/SEML-Lab/sus-refusal-llama-3-8b
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Paper asociado (según etiqueta arxiv): https://arxiv.org/abs/2612.27282
