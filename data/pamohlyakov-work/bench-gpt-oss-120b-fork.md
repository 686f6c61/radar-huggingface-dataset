# pamohlyakov-work/bench-gpt-oss-120b-fork

## Resumen

gpt-oss-120b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, disenado para razonamiento avanzado, tareas agenticas y casos de uso generales de desarrollador. Se trata de un modelo Mixture-of-Experts (MoE) con 117.000 millones de parametros totales y 5.100 millones de parametros activos por token, lo que le permite caber en una unica GPU de 80 GB (NVIDIA H100 o AMD MI300X) gracias a la cuantizacion MXFP4 de los pesos del MoE. La ficha que nos ocupa es un fork alojado por el usuario pamohlyakov-work bajo el identificador `pamohlyakov-work/bench-gpt-oss-120b-fork`, que reproduce los pesos y la model card del modelo original de OpenAI.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de copyleft. Incorpora un esfuerzo de razonamiento configurable (bajo, medio, alto), acceso completo a la cadena de pensamiento mediante etiquetas think, capacidades nativas de function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas. Fue entrenado con el formato de respuesta harmony de OpenAI y debe usarse exclusivamente con dicho formato para funcionar correctamente.

La relevancia de este modelo radica en que ofrece un rendimiento de razonamiento de gama alta en un unico nodo de GPU, con licencia permisiva y capacidad de ajuste fino, lo que lo posiciona como una alternativa abierta a modelos propietarios para despliegues en produccion y experimentation local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 116.829.156.672 (117B) |
| Parametros activos | 5.100 millones (5.1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (pesos del MoE, post-entrenamiento), 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

gpt-oss-120b es un transformer con arquitectura Mixture-of-Experts: de los 117.000 millones de parametros totales, solo 5.100 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion elevada. Los pesos del MoE fueron cuantizados a MXFP4 durante el post-entrenamiento, y todas las evaluaciones publicadas se realizaron con esa misma cuantizacion, lo que garantiza coherencia entre el rendimiento reportado y el modelo distribuido.

El modelo fue entrenado con el formato de respuesta harmony de OpenAI, que estructura los turnos de conversacion y las llamadas a herramientas. Incorpora un modo de razonamiento configurable (low, medium, high) que permite ajustar el esfuerzo de cadena de pensamiento segun la latencia requerida. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO especificas. El modelo es ajustable mediante fine-tuning de parametros.

## Capacidades

- Generacion de texto y razonamiento avanzado con esfuerzo configurable (bajo, medio, alto).
- Acceso completo a la cadena de pensamiento mediante etiquetas think, orientado a depuracion y no a exposicion al usuario final.
- Function calling nativo y salidas estructuradas.
- Capacidades agenticas: navegacion web y ejecucion de codigo Python.
- Razonamiento multi-paso para tareas complejas.
- Ajuste fino de parametros para especializacion.
- Compatibilidad con el formato harmony para conversacion y herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento en produccion con alta exigencia: el modelo puede resolver problemas de logica, matematicas y analisis multi-paso con el modo de razonamiento alto, ajustando la latencia segun la criticidad de la tarea.
- Agentes autonomos con herramientas: gracias al function calling nativo y la navegacion web, puede construir agentes que consulten APIs, recuperen informacion y ejecuten acciones encadenadas.
- Ejecucion de codigo Python en pipelines de analisis: el modelo puede generar y ejecutar codigo para tareas de calculo, transformacion de datos o validacion, integrándose en flujos de trabajo automatizados.
- Asistencia al desarrollador: generacion y revision de codigo con razonamiento explicito, aprovechando la cadena de pensamiento para depurar errores complejos.
- Extraccion de datos estructurados: mediante salidas estructuradas, puede convertir texto libre en JSON u otros formatos para ingestion en bases de datos o sistemas downstream.
- Despliegue en un unico nodo GPU: al caber en una H100 o MI300X de 80 GB con MXFP4, es adecuado para entornos de produccion con requisitos de privacidad y control de datos.
- Fine-tuning para dominios especializados: la licencia Apache 2.0 y la posibilidad de ajuste fino permiten adaptar el modelo a sectores regulados sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo cabe en una unica GPU de 80 GB (NVIDIA H100 o AMD MI300X) con cuantizacion MXFP4.
- GPU recomendadas: NVIDIA H100 80 GB, AMD MI300X 80 GB para produccion; el modelo de 20B (variante menor) cabe en 16 GB de memoria.
- GPU de consumo: el modelo de 120B no cabe en GPUs de consumo tipicas; la variante gpt-oss-20b si es apta para hardware de consumo.
- Opciones de despliegue: vLLM (version 0.10.1+gptoss con wheels especificos), Transformers, Transformers Serve, Ollama, LM Studio, PyTorch/Triton con implementaciones de referencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b (este fork) | 117B | 5.1B | no disponible | Apache 2.0 | Hugging Face |
| gpt-oss-20b | 21B | 3.6B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con la variante menor de la misma familia, gpt-oss-20b, orientada a baja latencia y uso local o especializado.

## Limitaciones y advertencias

- Requiere el formato harmony de OpenAI; su uso con otros formatos produce resultados incorrectos.
- La cadena de pensamiento (etiquetas think) no debe mostrarse al usuario final.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se detallan mitigaciones especificas.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial sin restricciones de copyleft, aunque conviene revisar los terminos del modelo original de OpenAI.
- Este fork concreto tiene 0 descargas y 0 likes, creado en diciembre de 2026; se recomienda verificar la integridad de los pesos frente al repositorio original `openai/gpt-oss-120b`.
- El tamano del repositorio (195,8 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face (este fork): https://huggingface.co/pamohlyakov-work/bench-gpt-oss-120b-fork
- Modelo original: https://huggingface.co/openai/gpt-oss-120b
- Variante menor: https://huggingface.co/openai/gpt-oss-20b
- Coleccion gpt-oss: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Sitio oficial: https://gpt-oss.com
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Model card (arXiv): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
