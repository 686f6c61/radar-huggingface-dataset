# UGREENDEV/RK182X-LLM-functiongemma-270m-it

## Resumen

UGREENDEV/RK182X-LLM-functiongemma-270m-it es una conversión a formato RKNN del modelo google/functiongemma-270m-it, orientada a la ejecución en los NPU Rockchip RK1820 y RK1828. El modelo base es un transformer de 270 millones de parámetros afinado para *function calling* (generación de llamadas a herramientas estructuradas), y esta versión lo empaqueta con cuantización w4a16 y una ventana de contexto de 8192 tokens para su despliegue en hardware embebido con el runtime RKNN v1.1.0.

La relevancia de esta ficha radica en que no es un modelo genérico de propósito general, sino una pieza de infraestructura para inferencia local en dispositivos con NPU Rockchip: el repositorio incluye los ficheros de configuración, checksums SHA-256 y avisos de licencia necesarios para integrar el modelo en un pipeline de despliegue en borde. El tamaño del repositorio es de 0,6 GB y la cuantización w4a16 reduce el peso de los pesos a 4 bits con activaciones en 16 bits, lo que permite ejecutar el modelo con 8 núcleos NPU y KVCache en fp16.

Al estar construido sobre Gemma, hereda las restricciones de la licencia Gemma Terms of Use en lugar de Apache 2.0, lo que condiciona su uso comercial y su redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/functiongemma-270m-it) |
| Parametros totales | 270 millones (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (8k) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (etiqueta `license: other`, `license_name: gemma`) |
| Formato de pesos | RKNN (runtime v1.1.0); el repo también incluye tags `gguf` y `rknn` |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del modelo google/functiongemma-270m-it, un transformer de 270 millones de parámetros afinado específicamente para *function calling*. La versión publicada por UGREENDEV aplica cuantización w4a16 (pesos en 4 bits, activaciones en 16 bits) y se ejecuta sobre 8 núcleos NPU de los chips RK1820 y RK1828, con KVCache en fp16 y una ventana de contexto de 8192 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de esta release es el propio proceso de conversión a RKNN y la cuantización w4a16, que permite desplegar un LLM de 270M en NPU de bajo consumo. El modelo está diseñado explícitamente para *tool calling* y requiere usar la plantilla de prompt de herramientas correspondiente.

## Capacidades

- Generación de texto y *function calling* / *tool calling* estructurado (capacidad principal del modelo base).
- Razonamiento multi-paso orientado a la selección y generación de llamadas a herramientas.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Ejecución en NPU Rockchip RK1820 y RK1828 con el runtime RKNN v1.1.0.
- Compatibilidad con *endpoints* (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible (los idiomas no están declarados en la ficha).
- No se declaran capacidades de visión, audio ni *thinking mode*.

## Casos de uso

- **Asistente de voz o chat en dispositivo embebido**: el modelo puede gestionar conversaciones multi-turno con hasta 8192 tokens de contexto y emitir llamadas a herramientas para controlar funciones del dispositivo (luces, temporizadores, consultas de estado), ejecutándose íntegramente en la NPU RK1820/RK1828 sin conexión a la nube.
- **Automatización de tareas en *edge* industrial**: integrado en un gateway con RK1828, el modelo traduce instrucciones en lenguaje natural a llamadas estructuradas a APIs locales (lectura de sensores, actuadores), aprovechando su entrenamiento específico en *function calling*.
- **Enrutamiento de intenciones en asistentes domésticos**: con 270M de parámetros y cuantización w4a16, el modelo cabe en dispositivos de consumo y puede clasificar la intención del usuario y seleccionar la herramienta adecuada con baja latencia.
- **Generación de llamadas a API en pipelines de automatización**: el modelo puede convertir peticiones de usuario en JSON de llamada a función para orquestadores locales, usando la plantilla de prompt de herramientas incluida en la configuración.
- **Prototipado de agentes locales**: sirve como componente de planificación ligero en agentes que delegan la ejecución en herramientas locales, con la ventaja de no requerir GPU ni conexión externa.
- **Evaluación de despliegues RKNN**: el repositorio incluye checksums SHA-256 y ficheros de configuración que permiten verificar la integridad del modelo antes de desplegarlo en producción sobre chips RK1820/RK1828.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM / memoria**: el repositorio completo ocupa 0,6 GB; con cuantización w4a16 y KVCache fp16 para 8192 tokens, el modelo está pensado para ejecutarse en la memoria del NPU de los chips RK1820 y RK1828.
- **GPU recomendadas**: no aplica; el modelo está compilado para NPU Rockchip RK1820 y RK1828, no para GPU NVIDIA o AMD.
- **Consumer GPU**: no disponible; el formato RKNN no está pensado para GPUs de consumo.
- **Opciones de despliegue**: runtime RKNN v1.1.0 con el driver correspondiente; verificar la versión del dispositivo con `rknn-smi -v` antes de ejecutar. El repositorio incluye tags `gguf`, pero la configuración publicada es RKNN w4a16 con 8 núcleos NPU.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-LLM-functiongemma-270m-it | 270M | 8192 | RKNN (w4a16) | Gemma Terms of Use | Hugging Face (160 descargas) |
| google/functiongemma-270m-it | 270M | No disponible | Safetensors (modelo base) | Gemma Terms of Use | Hugging Face |
| Modelos de *function calling* en NPU Rockchip de otros autores | No disponible | No disponible | RKNN | Variable | No disponible |

La comparativa directa con alternativas de la misma categoría (modelos de *function calling* de 270M para NPU Rockchip) no está disponible en la información proporcionada. El único comparable claro es el modelo base google/functiongemma-270m-it, del que esta release es una conversión cuantizada.

## Limitaciones y advertencias

- **Licencia restrictiva**: el modelo base usa Gemma Terms of Use, no Apache 2.0; el uso y la redistribución están sujetos a las restricciones de `USE_RESTRICTIONS.txt` y a los términos de la licencia del RKNN Toolkit y RKNN Runtime.
- **Hardware específico**: solo es compatible con los chips RK1820 y RK1828; no puede ejecutarse en GPU genéricas ni en CPU sin el runtime adecuado.
- **Dependencia de versión**: requiere el runtime RKNN v1.1.0 y el driver correspondiente; hay que verificar la versión del dispositivo con `rknn-smi -v` antes de ejecutar.
- **Plantilla de prompt obligatoria**: el modelo está diseñado para *tool calling* y debe usarse con la plantilla de prompt de herramientas correspondiente; sin ella, el comportamiento puede degradarse.
- **Idiomas no declarados**: no se especifican los idiomas soportados, lo que supone un riesgo para despliegues multilingües.
- **Riesgo de alucinación**: no hay datos publicados sobre tasas de alucinación ni benchmarks; en un modelo de 270M orientado a *function calling*, la generación de llamadas incorrectas o argumentos inválidos es un riesgo a validar en producción.
- **Sesgos**: no se dispone de información sobre sesgos del modelo base ni de esta conversión.
- **Integridad de ficheros**: el repositorio incluye `SHA256SUMS`; se recomienda verificar los checksums antes de desplegar y usar conjuntamente los ficheros de la misma configuración.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-functiongemma-270m-it
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Repositorio de configuración: https://huggingface.co/UGREENDEV/RK182X-LLM-functiongemma-270m-it/tree/main/functiongemma-270m-it-w4a16-8-8192
- Licencia Gemma: https://ai.google.dev/gemma/terms
