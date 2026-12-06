# nokkela-ai/gpt-oss-20b

## Resumen

gpt-oss-20b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, publicado bajo licencia Apache 2.0. Esta ficha corresponde a la réplica independiente `nokkela-ai/gpt-oss-20b`, un fork publicado por Nokkela.AI que mantiene la arquitectura y los pesos del modelo original de OpenAI, con pesos en formato safetensors de 8 bits y cuantización MXFP4 en las capas MoE. El modelo resuelve tareas de razonamiento, generación de texto, código y uso agéntico con una ventana de contexto amplia y un coste de inferencia reducido gracias a su diseño de mezcla de expertos.

La arquitectura es un transformer con mezcla de expertos (MoE) de 21B parámetros totales y 3,6B parámetros activos por token, lo que permite ejecutarlo en hardware de consumo con alrededor de 16 GB de memoria. Forma parte de la familia gpt-oss junto al modelo mayor gpt-oss-120b, y está pensado para casos de baja latencia, despliegue local y aplicaciones especializadas donde el razonamiento configurable (bajo, medio, alto) y el acceso completo a la cadena de pensamiento resultan útiles.

Su relevancia actual radica en que combina una licencia permisiva sin copyleft, capacidades agénticas nativas (function calling, ejecución de código Python, navegación web y salidas estructuradas) y un formato de respuesta armonizado (harmony) que OpenAI exige para un funcionamiento correcto. El modelo fue entrenado con cuantización MXFP4 en los pesos MoE, de modo que las evaluaciones publicadas se realizaron con esa misma cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 20.914.757.184 (aproximadamente 21B) |
| Parametros activos | 3,6B |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | MXFP4 en pesos MoE, pesos safetensors de 8 bits en este fork |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 41,3 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos en la que solo se activan 3,6B de los 21B parámetros por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representación propia de un modelo mayor. Los pesos MoE fueron cuantizados en MXFP4 durante el post-entrenamiento, y todas las evaluaciones publicadas se realizaron con esa misma cuantización, lo que permite ejecutar el modelo en torno a 16 GB de memoria. El fork de Nokkela.AI conserva los pesos en safetensors de 8 bits y mantiene la compatibilidad con transformers y vLLM.

El entrenamiento se realizó sobre el formato de respuesta harmony de OpenAI, que el modelo debe usar obligatoriamente para funcionar de forma correcta; el template de chat de transformers lo aplica de forma automática. El modelo admite un esfuerzo de razonamiento configurable (bajo, medio, alto) y expone la cadena de pensamiento completa, lo que facilita la depuración aunque no está pensada para mostrarse al usuario final. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con esfuerzo configurable (bajo, medio, alto) y cadena de pensamiento completa accesible.
- Capacidades agénticas nativas: function calling, ejecución de código Python, navegación web y salidas estructuradas.
- Razonamiento multi-paso para tareas de agente.
- Generación y asistencia en código, incluyendo ejecución de Python en el flujo agéntico.
- Soporte de tool calling y de formatos de respuesta estructurados.
- Ajuste fino de parámetros (fine-tuning) permitido por la licencia.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de atención al cliente: el modelo puede mantener conversaciones multi-turno y ejecutar function calling para consultar pedidos o estados en sistemas internos, con un coste de inferencia bajo gracias a sus 3,6B parámetros activos.
- Automatización de tareas de agente: con soporte nativo de navegación web y ejecución de Python, puede encadenar pasos para recopilar datos, procesarlos y generar un informe estructurado.
- Generación de código en pipelines de CI/CD: el tool calling y las salidas estructuradas permiten integrarlo en flujos que generan parches, ejecutan tests y validan resultados de forma automática.
- Despliegue local en estaciones de trabajo: al caber en torno a 16 GB de memoria, es adecuado para prototipos y herramientas de desarrollo en equipos con GPU de consumo mediante Ollama o LM Studio.
- Extracción de datos estructurados: el soporte de salidas estructuradas y function calling lo hace útil para convertir texto libre en JSON validado en procesos de ingesta.
- Razonamiento configurable para tareas de análisis: ajustando el esfuerzo de razonamiento a alto en tareas complejas y a bajo en tareas de baja latencia, se puede equilibrar calidad y coste en un mismo servicio.
- Fine-tuning especializado: la licencia Apache 2.0 y la posibilidad de ajustar parámetros permiten adaptar el modelo a dominios concretos sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB con la cuantización MXFP4 de los pesos MoE, según la model card original.
- GPU recomendadas: el modelo mayor de la familia (gpt-oss-120b) cabe en una GPU de 80 GB como NVIDIA H100 o AMD MI300X; para gpt-oss-20b la model card no especifica GPU concretas más allá del requisito de memoria.
- Cabe en GPU de consumo: sí, en torno a 16 GB de memoria, por lo que es apto para tarjetas de gama alta de consumo; la model card menciona Ollama y LM Studio para hardware de consumo.
- Opciones de despliegue: transformers, transformers serve (servidor compatible con OpenAI), vLLM (versión 0.10.1+gptoss), Ollama (`ollama pull gpt-oss:20b`), LM Studio (`lms get openai/gpt-oss-20b`) y las implementaciones de referencia en PyTorch/Triton del repositorio gpt-oss.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b (este fork) | 21B | 3,6B | no disponible | Apache 2.0 | Hugging Face, Ollama, LM Studio |
| gpt-oss-120b | 117B | 5,1B | no disponible | Apache 2.0 | Hugging Face, Ollama |
| Otros modelos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los dos modelos de la familia gpt-oss descritos en la información proporcionada; no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El modelo debe usarse obligatoriamente con el formato de respuesta harmony; de lo contrario no funciona correctamente.
- La cadena de pensamiento completa no está pensada para mostrarse al usuario final.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas concretas en la información disponible.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada, lo que limita la evaluación de su cobertura multilingüe.
- Longitud de contexto: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial sin copyleft ni riesgo de patentes según la model card, pero conviene revisar los términos del fork de Nokkela.AI y del modelo base.
- Este fork concreto tiene un volumen de descargas muy bajo (76) y ningún like, por lo que su mantenimiento y validación comunitaria son limitados frente al modelo original de OpenAI.
- Para producción se recomienda verificar la integridad de los pesos del fork frente al modelo base y validar el comportamiento con la versión de vLLM indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokkela-ai/gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo mayor de la familia: https://huggingface.co/openai/gpt-oss-120b
- Sitio del proyecto: https://gpt-oss.com
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Paper / model card: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio del formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Página de modelos abiertos de OpenAI: https://openai.com/open-models
