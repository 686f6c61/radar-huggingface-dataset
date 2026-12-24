# qualcomm/Qwen3.5-9B

## Resumen

Qwen3.5-9B es un modelo de lenguaje de 9.000 millones de parametros desarrollado por Alibaba Cloud, cuya implementacion original se publica en Hugging Face y que en este repositorio distribuye Qualcomm en forma de pesos pre-exportados y optimizados para dispositivos con SoC Qualcomm (Snapdragon y Dragonwing). El modelo resuelve el problema de desplegar un LLM de razonamiento y seguimiento de instrucciones de tamano medio en hardware movil o de borde con aceleracion NPU/GPU integrada, sin necesidad de infraestructura en la nube.

La ficha corresponde a la variante de Qualcomm del modelo base Qwen3.5-9B, no al checkpoint original de Alibaba: incluye artefactos compilados y perfilados mediante Qualcomm AI Hub Workbench y se despliega con el runtime GenieX en formato GGUF q4_0. La arquitectura es hibrida, combinando atencion lineal Gated DeltaNet con atencion completa con compuerta cada cuarta capa y MLPs SwiGLU. La model card declara soporte para mas de 100 idiomas y dialectos, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) con atencion completa con compuerta cada 4 capas y MLPs SwiGLU |
| Parametros totales | 9B (segun denominacion del modelo; desglose no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como maximo oficial; evaluado en la model card hasta 4096 tokens |
| Tipos de cuantizacion | q4_0 (GGUF pre-exportado); otras precisiones no detalladas, exportables con AI Hub Models |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime GENIEX_LLAMACPP); exportacion personalizada via Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

La model card describe una arquitectura hibrida que intercala capas de atencion lineal Gated DeltaNet con capas de atencion completa con compuerta aplicadas cada cuarta capa, seguidas de MLPs SwiGLU. Este diseno reduce el coste computacional y de memoria frente a un transformer de atencion completa pura, algo especialmente relevante para inferencia en dispositivos con presupuesto termico y de memoria limitado. El modelo tambien se etiqueta como VLM en los metadatos del repositorio, aunque la model card no detalla capacidades de vision ni la arquitectura multimodal.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro alineamiento. Tampoco se detallan innovaciones como decodificacion especulativa. La model card original de Qwen3.5 anuncia mejoras en razonamiento y seguimiento de instrucciones respecto a Qwen3, y el blog de Qwen3.5 se titula "Towards Native Multimodal Agents", lo que sugiere foco en agentes multimodales, pero no se aportan cifras concretas.

## Capacidades

- Generacion de texto en mas de 100 idiomas y dialectos.
- Razonamiento y seguimiento de instrucciones mejorados respecto a la serie Qwen3 (segun el autor original).
- Etiquetado como VLM en los metadatos, si bien la model card no detalla capacidades de vision.
- Despliegue en dispositivo con el runtime GenieX y el backend LLAMA.cpp.
- Exportacion personalizable (pesos fine-tuned, formas de entrada y configuracion de dispositivo) mediante Qualcomm AI Hub Models.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio u otras modalidades especiales: no disponible.

## Casos de uso

- Asistentes integrados en movil: con 9B parametros en q4_0 y el runtime GenieX, el modelo puede ejecutarse localmente en un Snapdragon 8 Elite Gen 5 a 8,8-13 tokens/s con contexto de 4096 tokens, manteniendo datos sensibles en el dispositivo.
- Portatiles ARM con NPU: en Snapdragon X Elite el modelo rinde entre 7,2 y 17,9 tokens/s segun la ventana de contexto, lo que permite asistentes de escritorio offline para redaccion y resumen.
- Dispositivos industriales y de borde: en Dragonwing IQ-9075 e IQ-X7181 se obtienen entre 3,8 y 17,9 tokens/s, adecuado para interfaces de voz o texto en equipos sin conectividad fiable.
- Traduccion y atencion multilingue en dispositivo: el soporte declarado de mas de 100 idiomas permite traducir o resumir contenido local sin enviar texto a la nube.
- Prototipado de aplicaciones Android: la libreria Qualcomm AI Hub Models permite compilar y perfilar el modelo en dispositivos alojados para validar latencia antes de integrarlo en una app.
- Generacion de codigo asistida en IDE de sobremesa ARM: aunque no hay benchmarks publicados, el modelo base es de proposito general y puede usarse con conversaciones acotadas a 4096 tokens.
- Evaluacion de pipelines de IA en el borde: el modelo funciona como referencia para medir throughput en distintas cuantizaciones y chipsets antes de elegir el modelo final de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica tabla de rendimiento de la model card corresponde a tasa de respuesta en tokens por segundo con runtime GENIEX_LLAMACPP, precision q4_0:

| Chipset | Contexto | Tokens/s (rango registrado) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 512 | 10,76 - 13,04 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 4096 | 8,77 - 12,44 |
| Snapdragon X Elite | 512 | 7,90 - 17,92 |
| Snapdragon X Elite | 4096 | 7,22 - 9,63 |
| Dragonwing IQ-9075 | 512 | 4,10 - 8,66 |
| Dragonwing IQ-9075 | 4096 | 3,84 - 7,01 |
| Dragonwing IQ-X7181 | 512 | 7,90 - 17,92 |
| Dragonwing IQ-X7181 | 4096 | 7,22 - 9,63 |

La model card registra tres medidas por configuracion (varias ejecuciones); no se indica la metrica de entrada ni el hardware exacto de cada medida.

## Requisitos de hardware

- VRAM o memoria unificada estimada: con 9B parametros en q4_0, aproximadamente 5-6 GB de pesos, mas overhead de contexto (la model card evalua hasta 4096 tokens). Para precisiones superiores (fp16/bf16) rondaria 18 GB, aunque no se proporcionan datos oficiales.
- GPU moviles y de borde: chipsets Qualcomm Snapdragon 8 Elite Gen 5, Snapdragon X Elite y Dragonwing IQ-9075 e IQ-X7181, segun la tabla de rendimiento del autor.
- GPU de servidor: no disponible; el repositorio esta orientado a dispositivos Qualcomm.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el GGUF q4_0 podria ejecutarse con llama.cpp en GPU consumer de 8 GB o mas, pero no es un escenario documentado por el autor.
- Opciones de despliegue: GenieX (runtime oficial para este repositorio), backend GENIEX_LLAMACPP, y exportacion personalizada con la libreria Qualcomm AI Hub Models; vLLM, TGI u Ollama no estan mencionados en la informacion.
- Latencia y throughput: tasas de respuesta de 3,8 a 17,9 tokens/s en contexto 4096 y de 4,1 a 17,9 tokens/s en contexto 512, segun chipset y ejecucion. No se informa de latencia hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qualcomm Qwen3.5-9B (esta ficha) | 9B | Hasta 4096 evaluado | 3,8-17,9 tok/s en chipsets Qualcomm | Apache 2.0 | Hugging Face, runtime GenieX |
| Qwen3.5-9B (Alibaba Cloud) | 9B | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Qwen3-8B | 8B | No disponible en la informacion | No disponible en la informacion | Apache 2.0 | Referenciada como generacion anterior |
| Otras alternativas de 9B para borde | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los datos aportados; no hay benchmarks publicados del modelo original ni de alternativas en la informacion disponible.

## Limitaciones y advertencias

- La model card impone restricciones de uso adicionales pese a la licencia Apache 2.0: prohibe aplicaciones como acceso a servicios publicos o privados esenciales y prestaciones, administracion de justicia y procesos democraticos, evaluacion o reconocimiento del estado emocional de una persona, y biometria (la lista aparece truncada en la informacion disponible).
- No hay datos de sesgos publicados; un modelo entrenado en mas de 100 idiomas puede presentar rendimiento desigual entre idiomas y dialectos.
- No hay benchmarks publicados, por lo que no puede evaluarse el riesgo de alucinacion ni la capacidad real de razonamiento o codigo.
- La ventana de contexto maxima oficial no esta documentada; las mediciones solo cubren hasta 4096 tokens.
- Es una exportacion optimizada para hardware Qualcomm: fuera de ese ecosistema el rendimiento y la compatibilidad de los artefactos pre-exportados no estan garantizados.
- El repositorio no registra descargas ni likes, y la ficha se creo en diciembre de 2026, por lo que no hay validacion de la comunidad.
- Para uso en produccion con datos sensibles habria que verificar el cumplimiento de las restricciones de la model card original enlazada.

## Enlaces

- Repositorio Qualcomm en Hugging Face: https://huggingface.co/qualcomm/Qwen3.5-9B
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio Qualcomm AI Hub Models (Qwen3.5-9B): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/qwen3_5_9b
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/qwen3_5_9b
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- GGUF q4_0 (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/resolve/main/Qwen3.5-9B-Q4_0.gguf
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Comunidad Slack de AI Hub: https://aihub.qualcomm.com/community/slack
- Soporte: mailto:ai-hub-support@qti.qualcomm.com
- Qualcomm corporate: https://www.qualcomm.com/
