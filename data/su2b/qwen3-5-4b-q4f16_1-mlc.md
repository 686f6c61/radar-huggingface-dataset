# Su2b/Qwen3.5-4B-q4f16_1-MLC

## Resumen

Su2b/Qwen3.5-4B-q4f16_1-MLC es una réplica sin modificaciones de los ficheros que el proyecto Su2b utiliza del repositorio mlc-ai/Qwen3.5-4B-q4f16_1-MLC, una compilación para navegadores web (WebLLM) del modelo base Qwen/Qwen3.5-4B. El modelo original lo desarrolla Qwen (Alibaba), mientras que la compilación en formato MLC la publica el proyecto mlc-ai y esta copia la mantiene Su2b para fijar la versión con la que ha sido probada. No incorpora ningún ajuste fino ni cambio de pesos: es un espejo de la build correspondiente al commit `44b42469f9e192814bfd90440e3b377d89ba7a13`.

El problema que resuelve esta distribución es de reproducibilidad y despliegue en cliente: permite cargar un modelo de 4.000 millones de parámetros directamente en el navegador mediante WebGPU y WebLLM, sin servidor de inferencia, con pesos cuantizados en q4f16_1 (grupo de cuantización de 4 bits con activaciones/escalas en fp16). Es relevante para desarrolladores que necesitan una versión congelada de una build concreta de MLC para aplicaciones web, demos offline o pruebas de regresión.

El repositorio ocupa 2,4 GB y se distribuye bajo licencia Apache 2.0, la misma que el modelo base y la build original. Al tratarse de una copia, la información técnica detallada del modelo debe consultarse en la model card de mlc-ai/Qwen3.5-4B-q4f16_1-MLC, referenciada en el propio README como `ORIGINAL_README.md`; los datos no presentes en la información disponible se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; compilación MLC para WebLLM/WebGPU) |
| Parametros totales | 4.000 millones (según la denominación del modelo base Qwen3.5-4B; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16_1 (cuantización de 4 bits con grupo de cuantización y escalas en fp16, formato MLC) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | formato compilado de MLC/WebLLM (llamado en el README como build para navegadores); no disponible en detalle |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el proceso de entrenamiento en los materiales proporcionados: la model card de esta copia no describe capas, atención, datos de entrenamiento, número de tokens ni etapas de alineación (RLHF/DPO). Lo único que se indica es que deriva del modelo Qwen/Qwen3.5-4B y que la build ha sido generada por el proyecto mlc-ai con la librería `web-llm`, lo que implica una compilación orientada a inferencia en el navegador sobre WebGPU.

La innovación relevante de esta distribución no es algorítmica, sino de empaquetado: se trata de pesos compilados con MLC para ejecutarse en WebLLM, cuantizados a q4f16_1, lo que permite reducir el tamaño del repositorio a 2,4 GB y ejecutar el modelo en el cliente sin backend propio. El repositorio mantiene intactos los ficheros de la build original y añade una nota que remite al `ORIGINAL_README.md` para la descripción completa.

## Capacidades

- No se documentan capacidades específicas en la información disponible más allá de la generación de texto propia del modelo base Qwen3.5-4B.
- Ejecución en navegador mediante WebLLM y WebGPU (librería `web-llm`), sin necesidad de servidor de inferencia.
- Carga de pesos cuantizados q4f16_1 en el cliente (tamaño de repositorio de 2,4 GB).
- Soporte de tool calling, agentes, razonamiento multi-paso, modo thinking, visión, audio o capacidades multilingües: no disponible en la información proporcionada (deben verificarse en la model card del modelo base y de la build de mlc-ai).

## Casos de uso

- Aplicaciones web con inferencia local en el navegador: el desarrollador puede integrar WebLLM y cargar esta build fijada por commit para ejecutar generación de texto en el cliente sin enviar datos a un servidor.
- Demos y prototipos offline: al no requerir backend, la build permite distribuir una demo interactiva que funcione tras la descarga inicial de los 2,4 GB de pesos.
- Reproducibilidad en pruebas de integración: al fijar la versión exacta de la build con la que Su2b ha validado su producto, se evitan cambios inesperados en los ficheros de MLC.
- Aplicaciones con requisitos de privacidad: la inferencia en el navegador mantiene las entradas del usuario en el dispositivo, lo que es adecuado para herramientas internas o de tratamiento de datos sensibles en cliente.
- Educación y documentación técnica: sirve como ejemplo reproducible de cómo empaquetar y fijar una build MLC para WebLLM.
- Comparación y regresión de cuantizaciones: al ser una copia de q4f16_1, puede usarse como referencia estable frente a otras builds o cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Los pesos ocupan 2,4 GB en el repositorio, lo que da una referencia del espacio de almacenamiento y de la descarga inicial en el navegador.
- La ejecución se realiza en navegador con WebGPU (librería `web-llm`); no se dispone de datos sobre VRAM, GPU recomendadas ni compatibilidad con GPUs de consumo concretas.
- No se dispone de datos de latencia ni de throughput.
- Opciones de despliegue documentadas: WebLLM / MLC en navegador. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Su2b/Qwen3.5-4B-q4f16_1-MLC | 4B (denominación) | no disponible | build MLC/WebLLM | Apache 2.0 | Copia sin cambios de una build de mlc-ai |
| mlc-ai/Qwen3.5-4B-q4f16_1-MLC | 4B (denominación) | no disponible | build MLC/WebLLM | Apache 2.0 | Build original del proyecto mlc-ai |
| Qwen/Qwen3.5-4B | 4B (denominación) | no disponible | no disponible | Apache 2.0 | Modelo base original de Qwen |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una copia sin modificaciones: no incorpora mejoras ni correcciones respecto a la build original de mlc-ai; cualquier problema de la build se hereda.
- La versión queda fijada al commit `44b42469f9e192814bfd90440e3b377d89ba7a13`; si mlc-ai publica actualizaciones, esta copia no las recogerá automáticamente.
- El autor de la copia (Su2b) no ha entrenado ni compilado el modelo; la responsabilidad técnica y la documentación detallada recaen en Qwen y mlc-ai.
- La model card de esta copia no documenta idiomas, contexto, sesgos, riesgo de alucinación ni capacidades; deben consultarse en las fuentes originales antes de usar en producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones y avisos de la build original y del modelo base.
- El despliegue está orientado a navegador con WebGPU; no hay documentación de soporte para otros entornos de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Su2b/Qwen3.5-4B-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Build original de MLC: https://huggingface.co/mlc-ai/Qwen3.5-4B-q4f16_1-MLC
- Commit de la build referenciada: https://huggingface.co/mlc-ai/Qwen3.5-4B-q4f16_1-MLC/tree/44b42469f9e192814bfd90440e3b377d89ba7a13
- Proyecto Su2b: https://su2b.com
