# YzM123/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated

## Resumen
Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated es una variante "abliterated" (sin rechazos) del modelo Qwen3-30B-A3B-Instruct-2507 de Qwen (Alibaba). El autor del repositorio es YzM123, aunque la model card referencia el trabajo original de huihui-ai. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 30.532.122.624 parametros totales, disenado para generacion de texto conversacional en ingles.

La tecnica de abliteration elimina la direccion de rechazo del espacio de activaciones del modelo, de modo que el modelo deja de negarse a responder peticiones que el modelo base rechazaria. El autor describe el metodo como una implementacion "cruda, proof-of-concept" que no usa TransformerLens y que emplea un metodo mas rapido con mejores resultados. Es relevante para investigadores que necesitan evaluar el comportamiento de modelos sin capas de rechazo, estudiar mecanismos de seguridad en LLMs o construir aplicaciones donde los filtros del modelo base resultan limitantes.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y un tamano de repositorio de 61,1 GB. Existe una version cuantizada en Ollama (q4_K_M) lista para ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia qwen3_moe |
| Parametros totales | 30.532.122.624 (~30,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (BitsAndBytes en el ejemplo de la model card), q4_K_M (Ollama) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3 MoE del modelo base Qwen/Qwen3-30B-A3B-Instruct-2507, con 30,5 mil millones de parametros totales y un subconjunto de expertos activos por token (el sufijo "A3B" indica aproximadamente 3 mil millones de parametros activos, aunque el dato exacto no aparece en la informacion proporcionada). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

La innovacion principal de esta variante es el proceso de abliteration: se identifica y se resta la direccion de rechazo en las activaciones internas del modelo para suprimir las respuestas negativas. El autor indica que el metodo empleado es mas rapido que el basado en TransformerLens y produce mejores resultados, pero no se aportan metricas cuantitativas del proceso. No se documenta ninguna tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones generales heredadas del modelo base.
- Modo de razonamiento configurable mediante el parametro `enable_thinking` del chat template (etiquetas think).
- Eliminacion de rechazos: el modelo no aplica las capas de negativa tipicas del modelo base.
- Soporte de streaming mediante `TextStreamer` de transformers.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso
- Investigacion sobre seguridad en LLMs: permite estudiar que ocurre cuando se elimina la direccion de rechazo y comparar el comportamiento frente al modelo base en tareas sensibles.
- Evaluacion de tecnicas de abliteration: util como referencia para validar metodos de supresion de rechazos y medir su impacto en la calidad general del modelo.
- Generacion de contenido creativo sin restricciones: el modelo puede redactar ficcion, dialogos o guiones donde las negativas del modelo base interrumpen el flujo creativo.
- Analisis de sesgos y robustez: al carecer de capas de rechazo, resulta util para auditar sesgos subyacentes del modelo base sin la capa de filtrado.
- Despliegue local mediante Ollama: la version q4_K_M permite ejecutar el modelo en equipos con recursos limitados para pruebas y prototipado.
- Experimentos de red teaming: sirve como modelo objetivo para probar sistemas de moderacion y clasificadores de contenido.
- Generacion de codigo y texto tecnico: hereda las capacidades generales del modelo base para tareas de programacion y documentacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con pesos en bfloat16 (~61 GB) se requieren al menos 2 GPU de 40 GB o 1 GPU de 80 GB. Con cuantizacion 4-bit (BitsAndBytes) el modelo ocupa aproximadamente 15-17 GB, y la version q4_K_M de Ollama ronda los 18-19 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x A100 40 GB) para precision completa. Para cuantizacion 4-bit, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) son suficientes.
- Cabe en GPU consumer: si, en cuantizacion 4-bit en GPU de 24 GB.
- Opciones de despliegue: transformers (con BitsAndBytes), Ollama (imagen `huihui_ai/qwen3-abliterated:30b-a3b-instruct-2507-q4_K_M`), vLLM y llama.cpp no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. La model card incluye un `CustomTextStreamer` que mide el tiempo hasta el primer token y los tokens por segundo, pero no se publican valores de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated | 30,5 B (MoE) | no disponible | Apache 2.0 | Variante sin rechazos del Qwen3-30B-A3B |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30,5 B (MoE) | no disponible | Apache 2.0 | Modelo base original, con capas de rechazo |
| Otras variantes abliterated de Qwen3 | no disponible | no disponible | Apache 2.0 | Existen versiones de huihui-ai con la misma tecnica |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- Al eliminar las capas de rechazo, el modelo puede generar contenido danino, ilegal o eticamente problematico sin advertencia; no es apto para produccion sin moderacion externa.
- La abliteration puede degradar la calidad general y la coherencia del modelo respecto al original; no se aportan metricas que cuantifiquen esta perdida.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no asume responsabilidad por el uso del modelo.
- La model card describe la implementacion como "cruda, proof-of-concept", lo que sugiere que no ha sido validada exhaustivamente.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones especificas.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- El ejemplo de codigo de la model card esta truncado y puede no ser funcional tal cual.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/YzM123/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Licencia: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/blob/main/LICENSE
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated
- Metodo de abliteration (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- Version en Ollama: https://ollama.com/huihui_ai/qwen3-abliterated:30b-a3b-instruct-2507-q4_K_M
