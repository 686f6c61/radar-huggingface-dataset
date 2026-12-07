# nokkela-ai/gpt-oss-120b

## Resumen

`nokkela-ai/gpt-oss-120b` es una copia independiente (fork) del modelo `openai/gpt-oss-120b` publicada por Nokkela.AI en Hugging Face bajo licencia Apache 2.0. El modelo original es un modelo de pesos abiertos de OpenAI disenado para razonamiento, tareas agenticas y casos de uso generales de desarrollador. Se trata de un transformer con arquitectura Mixture-of-Experts (MoE) de 117 mil millones de parametros totales y 5.100 millones de parametros activos por token, lo que permite ejecutarlo en una sola GPU de 80 GB como una NVIDIA H100 o una AMD MI300X.

La relevancia de este fork reside en que redistribuye los pesos originales con cuantizacion MXFP4 de los pesos MoE, el mismo esquema con el que OpenAI post-entreno y evaluo el modelo. Esto lo hace desplegable en hardware de gama alta pero asequible en comparacion con modelos densos de tamano equivalente. El repositorio ocupa 195,8 GB y contiene pesos en safetensors compatibles con `transformers` y `vLLM`.

El modelo esta pensado para usarse exclusivamente con el formato de respuesta harmony de OpenAI, que estructura los turnos de conversacion y las etiquetas think de razonamiento. No funciona correctamente con otras plantillas de chat. Ofrece razonamiento configurable (bajo, medio, alto) y acceso completo a la cadena de pensamiento, ademas de capacidades nativas de function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 116.829.156.672 (117B) |
| Parametros activos | 5.1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (post-entrenamiento, pesos MoE); 8-bit segun tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 117B de parametros totales y 5.1B activos por token. La innovacion principal es la cuantizacion MXFP4 aplicada a los pesos MoE durante el post-entrenamiento: OpenAI indica que todas las evaluaciones se realizaron con esa misma cuantizacion, de modo que el rendimiento reportado corresponde al modelo cuantizado que se distribuye. Esta decision permite que el modelo completo quepa en una unica GPU de 80 GB.

El entrenamiento incluyo una fase de post-entrenamiento orientada a razonamiento y uso agentico, con un formato de respuesta propio (harmony) que separa canales de analisis, comentario y respuesta final, y que expone las etiquetas think de la cadena de pensamiento. El modelo es ajustable mediante fine-tuning de parametros. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento ni de la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (bajo, medio, alto).
- Cadena de pensamiento completa accesible mediante etiquetas think, pensada para depuracion y no para mostrarse al usuario final.
- Function calling y tool calling nativos.
- Navegacion web integrada.
- Ejecucion de codigo Python.
- Salidas estructuradas (structured outputs).
- Capacidades agenticas y razonamiento multi-paso.
- Fine-tuning de parametros para personalizacion.
- Compatibilidad con endpoints OpenAI a traves de vLLM y Transformers Serve.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con function calling para consultar sistemas internos (pedidos, cuentas, incidencias) y esfuerzo de razonamiento bajo para minimizar latencia en respuestas rutinarias.
- Generacion de codigo en produccion: con soporte nativo de ejecucion de Python y salidas estructuradas, puede integrarse en pipelines que generan, validan y prueban fragmentos de codigo antes de proponerlos.
- Agentes autonomos de investigacion: la navegacion web integrada y el razonamiento multi-paso permiten construir agentes que buscan informacion, la sintetizan y citan fuentes en un solo flujo.
- Asistentes de analisis de datos: el modelo puede escribir y ejecutar codigo Python para transformar datos, calcular metricas y devolver resultados estructurados, con esfuerzo de razonamiento alto para casos complejos.
- Automatizacion de flujos con herramientas externas: el function calling nativo facilita orquestar APIs de terceros (CRM, ticketing, calendarios) desde un unico punto de inferencia.
- Despliegue on-premise con requisitos de privacidad: al ser Apache 2.0 y caber en una H100 o MI300X, permite ejecutar un modelo de razonamiento de gran tamano sin enviar datos a servicios externos.
- Fine-tuning para dominios especializados: la licencia permisiva y el soporte de ajuste de parametros permiten adaptar el modelo a vocabulario y tareas verticales (legal, sanitario, financiero).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo en MXFP4 cabe en una GPU de 80 GB (H100, MI300X); el repositorio ocupa 195,8 GB en disco.
- GPU recomendadas: NVIDIA H100 de 80 GB y AMD MI300X para produccion; el modelo hermano de 20B cabe en 16 GB de memoria.
- GPU de consumo: el modelo de 120B no cabe en GPUs consumer convencionales; Ollama y LM Studio ofrecen rutas de despliegue, pero requieren hardware de gama alta o configuraciones multi-GPU.
- Opciones de despliegue: vLLM (`vllm serve`), Transformers, Transformers Serve, Ollama (`ollama pull gpt-oss:120b`), LM Studio (`lms get openai/gpt-oss-120b`), PyTorch/Triton con implementaciones de referencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nokkela-ai/gpt-oss-120b (fork) | 117B | 5.1B | no disponible | Apache 2.0 | Hugging Face |
| openai/gpt-oss-120b (original) | 117B | 5.1B | no disponible | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b | 21B | 3.6B | no disponible | Apache 2.0 | Hugging Face |

El fork de Nokkela.AI es funcionalmente equivalente al original de OpenAI, ya que redistribuye los mismos pesos. La diferencia practica es la disponibilidad de una copia independiente bajo el mismo identificador de modelo base y con los mismos tags de cuantizacion. El modelo de 20B es la alternativa de menor latencia y menor huella de memoria dentro de la misma familia.

## Limitaciones y advertencias

- El modelo solo funciona correctamente con el formato harmony; usar otra plantilla de chat produce resultados incorrectos.
- La cadena de pensamiento no debe mostrarse a usuarios finales.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de error en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones de copyleft, pero conviene revisar los terminos de la model card original de OpenAI para detalles de uso aceptable.
- Al ser un fork, la trazabilidad de cambios respecto al original no esta documentada mas alla de la declaracion de copia independiente.
- Los requisitos de hardware (80 GB de VRAM) limitan el despliegue a infraestructura especializada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokkela-ai/gpt-oss-120b
- Modelo original: https://huggingface.co/openai/gpt-oss-120b
- Modelo hermano de 20B: https://huggingface.co/openai/gpt-oss-20b
- Sitio del proyecto: https://gpt-oss.com
- Guias y cookbook: https://cookbook.openai.com/topic/gpt-oss
- Paper / model card: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Banner del fork: https://github.com/NokkelaAI/nokkela-huggingface-fork-banner
