# UGREENDEV/RK182X-LLM-MiniCPM5-2B

## Resumen

UGREENDEV/RK182X-LLM-MiniCPM5-2B es una conversión cuantizada al formato RKNN del modelo base openbmb/MiniCPM5-2B, publicada por UGREENDEV para su ejecución en los aceleradores NPU Rockchip de la familia RK182X (chips RK1820 y RK1828). El repositorio no contiene pesos en safetensors ni GGUF genéricos: agrupa varias configuraciones de compilación RKNN (prefijo de pesos w4a16 y w8a16) con distintos tamaños de contexto y precisión de KVCache, pensadas para desplegar un LLM de 2.000 millones de parámetros en hardware embebido.

La relevancia de esta ficha radica en que cubre un caso de uso muy concreto: inferencia de un modelo conversacional de 2B en NPU de bajo consumo, con ventanas de contexto que van desde 5.632 hasta 48.128 tokens según la configuración y el chip. Al tratarse de un derivado cuantizado del modelo original, sus capacidades lingüísticas y de razonamiento son las heredadas de MiniCPM5-2B, mientras que su licencia Apache 2.0 se mantiene junto con los términos del RKNN Toolkit y del RKNN Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de openbmb/MiniCPM5-2B; el repositorio no detalla la arquitectura interna) |
| Parametros totales | 2B (según el nombre del modelo base MiniCPM5-2B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 5.632, 13.312, 14.336, 18.432 o 48.128 tokens según la configuración |
| Tipos de cuantizacion | w4a16 y w8a16 (pesos en 4 o 8 bits, activaciones en 16 bits); KVCache en int4 o fp16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (más los términos de licencia del RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (runtime v1.1.0), no safetensors ni GGUF estándar |

Configuraciones disponibles en el repositorio:

| Configuración | Chips soportados | Cuantización | Núcleos NPU | Contexto | KVCache |
|---|---|---|---|---|---|
| MiniCPM5-2B-w4a16-8-13312-kv-int4 | RK1820, RK1828 | w4a16 | 8 | 13.312 | int4 |
| MiniCPM5-2B-w4a16-8-18432-normal | RK1828 | w4a16 | 8 | 18.432 | fp16 |
| MiniCPM5-2B-w4a16-8-48128-kv-int4 | RK1828 | w4a16 | 8 | 48.128 | int4 |
| MiniCPM5-2B-w4a16-8-5632 | RK1820, RK1828 | w4a16 | 8 | 5.632 | fp16 |
| MiniCPM5-2B-w8a16-8-14336-normal | RK1828 | w8a16 | 8 | 14.336 | fp16 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo ni los datos de entrenamiento: es una conversión y cuantización del modelo openbmb/MiniCPM5-2B mediante el RKNN Toolkit, con runtime v1.1.0. La información disponible se limita a los parámetros de compilación: cuantización de pesos a 4 o 8 bits con activaciones en 16 bits, uso de 8 núcleos NPU y gestión de KVCache en int4 o fp16 según la configuración.

No se indica si el modelo base empleó RLHF, DPO u otras técnicas de alineación, ni el número de tokens de entrenamiento o la composición del dataset. Tampoco se describen innovaciones técnicas propias de esta conversión más allá de la propia compilación RKNN y la elección de precisión de KVCache para ajustar el contexto máximo al presupuesto de memoria del chip.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Conversaciones multi-turno con ventanas de contexto de hasta 48.128 tokens en la configuración de mayor alcance.
- Razonamiento y generación de código heredados del modelo base MiniCPM5-2B (no se detallan capacidades específicas en la model card).
- Ejecución en NPU Rockchip RK1820 y RK1828 con el runtime RKNN v1.1.0.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivos embebidos: el modelo puede ejecutarse en NPU RK1820 o RK1828 con la configuración de 5.632 o 13.312 tokens, adecuada para diálogos multi-turno en equipos de bajo consumo como routers, paneles de control o dispositivos IoT con pantalla.
- Procesamiento de documentos largos en el borde: la configuración de 48.128 tokens con KVCache int4 permite resumir o extraer información de documentos extensos directamente en el dispositivo, sin enviar datos a la nube.
- Automatización de atención al cliente en local: con la configuración de 18.432 tokens y KVCache fp16 en RK1828 se pueden mantener conversaciones con historial amplio manteniendo la privacidad de los datos del usuario.
- Generación de código asistida en entornos de desarrollo embebidos: el modelo base MiniCPM5-2B está orientado a tareas de texto y código; en RK1828 con w8a16 y 14.336 tokens se puede integrar en herramientas de autocompletado locales.
- Clasificación y extracción de información estructurada: usar la configuración w4a16 de 13.312 tokens para procesar lotes de textos y devolver campos estructurados en pipelines de datos en el borde.
- Prototipado de agentes con contexto largo: la variante de 48.128 tokens permite experimentar con razonamiento multi-paso y memoria extendida en hardware RK1828 antes de escalar a servidores.
- Verificación de integridad en despliegues: el repositorio incluye SHA256SUMS por configuración, lo que facilita validar los artefactos antes de desplegarlos en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Chips soportados: Rockchip RK1820 y RK1828. Las configuraciones de 18.432 y 48.128 tokens, así como la w8a16 de 14.336, requieren RK1828; las de 5.632 y 13.312 funcionan en ambos.
- Núcleos NPU: 8 en todas las configuraciones.
- Runtime: RKNN Runtime v1.1.0 y driver correspondiente; verificar la versión en el dispositivo con `rknn-smi -v`.
- VRAM: no disponible (el modelo se ejecuta en NPU, no en GPU; el repositorio ocupa 5,9 GB en total con todas las configuraciones).
- GPU recomendadas: no aplica; no se documenta ejecución en GPU.
- Despliegue: exclusivamente mediante RKNN Runtime en los chips indicados; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-LLM-MiniCPM5-2B | 2B | 5.632 a 48.128 tokens según configuración | RKNN, NPU RK1820/RK1828 | Apache 2.0 | Hugging Face (602 descargas) |
| openbmb/MiniCPM5-2B | 2B | No disponible en esta ficha | Pesos originales del modelo base | Apache 2.0 (según el repositorio) | Hugging Face |
| Otros LLM de 2B para NPU Rockchip | No disponible | No disponible | RKNN | No disponible | No disponible |

La comparación directa con alternativas de la misma categoría (LLM de 2B compilados para NPU Rockchip) no está disponible en la información proporcionada. Frente al modelo base openbmb/MiniCPM5-2B, la diferencia principal es el formato: esta versión está cuantizada y compilada para NPU, con contexto y precisión de KVCache fijados por configuración.

## Limitaciones y advertencias

- El repositorio es una conversión cuantizada (w4a16 o w8a16): la cuantización puede degradar la calidad respecto al modelo base en tareas sensibles a precisión.
- Cada configuración está ligada a chips concretos; usar una configuración en un chip no soportado no funcionará.
- Es obligatorio usar el RKNN Runtime y el driver correspondientes (v1.1.0) y verificar la versión con `rknn-smi -v`.
- Los archivos de una configuración deben usarse conjuntamente; mezclar ficheros de distintas configuraciones no está soportado.
- La licencia Apache 2.0 del modelo base se mantiene, pero también aplican los términos de licencia del RKNN Toolkit y del RKNN Runtime, que pueden restringir el uso comercial o la redistribución.
- No se documentan sesgos, idiomas soportados ni tasas de alucinación; al ser un derivado de MiniCPM5-2B, hereda las limitaciones del modelo base, que no se detallan aquí.
- El contexto máximo efectivo depende de la configuración elegida (desde 5.632 hasta 48.128 tokens); no es posible superar el límite de la configuración desplegada.
- No hay resultados de benchmarks publicados para esta conversión, por lo que el rendimiento real en NPU debe medirse en el dispositivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-MiniCPM5-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Documentación de configuraciones (inglés): README.md dentro de cada subdirectorio del repositorio
- Documentación de configuraciones (chino): README_CN.md dentro de cada subdirectorio del repositorio
- Licencia del modelo base: LICENSE en la raíz del repositorio
- Aviso de licencia y atribución: Notice en la raíz del repositorio
- Sumas de verificación: SHA256SUMS en cada subdirectorio de configuración
