# seanlab007/gpt-oss-20b

## Resumen

gpt-oss-20b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, presentado como la variante pequena de la familia gpt-oss para casos de uso locales o especializados con baja latencia. Emplea una arquitectura Mixture-of-Experts (MoE) con 21B parametros totales y 3.6B parametros activos por token, lo que reduce el coste computacional en inferencia frente a un modelo denso del mismo tamano.

El modelo se distribuye bajo licencia Apache 2.0, permite ajuste fino de parametros y esta entrenado sobre el formato de respuesta harmony de OpenAI, que debe aplicarse obligatoriamente para que el modelo funcione correctamente. Incluye capacidades nativas de function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas, ademas de un nivel de esfuerzo de razonamiento configurable (low, medium, high).

Esta ficha corresponde a la copia publicada por el usuario seanlab007 en Hugging Face (ID: seanlab007/gpt-oss-20b), con 0 descargas y 0 likes en el momento de la consulta, y un tamano de repositorio de 41.3 GB. La model card enlaza la documentacion oficial de openai/gpt-oss-20b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer |
| Parametros totales | 21B |
| Parametros activos | 3.6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (cuantizacion de los pesos MoE aplicada tras el post-entrenamiento); etiqueta 8-bit en la ficha de Hugging Face |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio con libreria transformers) |

## Arquitectura y entrenamiento

gpt-oss-20b es un modelo MoE con 21B parametros totales y 3.6B activos, disenado para reducir latencia y permitir despliegue local o especializado. Los pesos de las capas MoE fueron cuantizados en MXFP4 durante el post-entrenamiento, lo que permite ejecutar el modelo en aproximadamente 16 GB de memoria; segun la model card, todas las evaluaciones se realizaron con esa misma cuantizacion MXFP4.

El modelo esta entrenado sobre el formato de respuesta harmony de OpenAI y la model card advierte que no funciona correctamente si no se usa ese formato. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La model card si menciona que los pesos son totalmente ajustables mediante fine-tuning de parametros y que el esfuerzo de razonamiento es configurable.

## Capacidades

- Generacion de texto y razonamiento, con esfuerzo de razonamiento configurable en tres niveles (low, medium, high).
- Acceso completo a la cadena de pensamiento (chain-of-thought), no destinada a mostrarse al usuario final; se menciona el uso de etiquetas think en el flujo de razonamiento.
- Function calling / tool calling nativo.
- Navegacion web (browser) como capacidad nativa.
- Ejecucion de codigo Python.
- Salidas estructuradas (structured outputs).
- Capacidades agenticas y de razonamiento multi-paso.
- Fine-tuning de parametros permitido bajo la licencia.
- Compatibilidad con endpoints compatibles con la API de OpenAI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con function calling para consultar sistemas internos, y ajustar el esfuerzo de razonamiento a "low" para respuestas rapidas o "high" para consultas complejas.
- Generacion de codigo en produccion: soporta ejecucion de Python y salidas estructuradas, lo que permite integrarlo en pipelines con validacion automatica de resultados.
- Agentes de automatizacion: su soporte nativo de tool calling y navegacion web lo hace adecuado para agentes que consultan paginas y ejecutan acciones sobre APIs.
- Extraccion de informacion estructurada: las salidas estructuradas permiten convertir texto libre en JSON validado por esquema para procesos ETL o de ingestion de datos.
- Despliegue local en portatiles o estaciones de trabajo: con cuantizacion MXFP4 y un requisito de aproximadamente 16 GB de memoria, permite ejecutar inferencia en hardware de consumo.
- Entornos de desarrollo con integracion OpenAI-compatible: puede servirse con Transformers Serve, vLLM u Ollama detras de una API compatible con OpenAI, lo que simplifica la migracion de aplicaciones existentes.
- Fine-tuning especializado: la licencia Apache 2.0 y la apertura de pesos permiten adaptar el modelo a dominios concretos sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que todas las evaluaciones se realizaron con cuantizacion MXFP4, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni otros conjuntos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB de memoria para ejecutar la variante gpt-oss-20b con cuantizacion MXFP4 (dato explicito de la model card).
- GPU de datacenter: el modelo mayor de la familia, gpt-oss-120b, cabe en una GPU de 80 GB (NVIDIA H100 o AMD MI300X); gpt-oss-20b, al requerir unos 16 GB, es apto para GPUs de gama alta de consumo y profesionales.
- Cabe en GPU de consumo: si, con cuantizacion MXFP4 y en torno a 16 GB de memoria (por ejemplo, GPUs de 16 GB o superiores). No se especifican modelos concretos de GPU en la informacion disponible.
- Opciones de despliegue: Transformers (pipeline y Transformers Serve), vLLM (version 0.10.1+gptoss con ruedas especificas), Ollama (`ollama pull gpt-oss:20b`), LM Studio (`lms get openai/gpt-oss-20b`) y implementaciones de referencia en PyTorch/Triton del repositorio de OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b | 21B | 3.6B | no disponible | Apache 2.0 | pesos abiertos en Hugging Face, vLLM, Ollama, LM Studio |
| gpt-oss-120b | 117B | 5.1B | no disponible | Apache 2.0 | unica GPU de 80 GB (H100, MI300X) |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion proporcionada es con gpt-oss-120b, la variante grande de la misma familia, orientada a produccion y proposito general; gpt-oss-20b prioriza latencia y despliegue local o especializado.

## Limitaciones y advertencias

- Requiere el formato de respuesta harmony: la model card advierte explicitamente que el modelo no funciona correctamente si no se usa ese formato, lo que obliga a aplicar la plantilla de chat o el paquete openai-harmony.
- Cadena de pensamiento no destinada a usuarios finales: la model card indica que el proceso de razonamiento completo no debe mostrarse a usuarios finales.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; como en cualquier modelo de lenguaje, existe riesgo de alucinacion y sesgos no cuantificados aqui.
- Idiomas soportados: no disponible en la ficha; no se garantiza cobertura multilingue concreta.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que limita el dimensionamiento de aplicaciones de contexto largo.
- Licencia Apache 2.0: permisiva, sin restricciones de copyleft ni riesgo de patentes segun la model card; permite uso comercial y modificaciones.
- Estado de esta copia concreta: el repositorio seanlab007/gpt-oss-20b tiene 0 descargas y 0 likes, con recuento de parametros sin verificar y un tamano de repositorio de 41.3 GB; no es la copia oficial de OpenAI y conviene validar su integridad antes de usarla en produccion.
- Cuantizacion MXFP4: los pesos MoE estan cuantizados en MXFP4 tras el post-entrenamiento; cualquier fine-tuning deberia tener en cuenta esta cuantizacion.

## Enlaces

- Hugging Face (copia en esta ficha): https://huggingface.co/seanlab007/gpt-oss-20b
- Modelo oficial en Hugging Face: https://huggingface.co/openai/gpt-oss-20b
- Repositorio oficial en Hugging Face (gpt-oss-120b): https://huggingface.co/openai/gpt-oss-120b
- Articulo arXiv / model card: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Pagina del proyecto gpt-oss: https://gpt-oss.com
- Repositorio GitHub de gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Coleccion de modelos gpt-oss en Hugging Face: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Lista de recursos y partners de inferencia: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
- Guia de uso con Transformers: https://cookbook.openai.com/articles/gpt-oss/run-transformers
- Guia de uso con vLLM: https://cookbook.openai.com/articles/gpt-oss/run-vllm
- Guia de uso con Ollama: https://cookbook.openai.com/articles/gpt-oss/run-locally-ollama
- Guias generales de gpt-oss: https://cookbook.openai.com/topic/gpt-oss
- Pagina de descarga de Ollama: https://ollama.com/download
- LM Studio: https://lmstudio.ai/
