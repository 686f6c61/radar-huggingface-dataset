# rezkhos/Shenidar-model

## Resumen

Shenidar-model es un repositorio espejo de un modelo de reconocimiento automático del habla (ASR) para persa/farsi, publicado por el usuario rezkhos. El repositorio no contiene un modelo entrenado por su autor: aloja una copia sin modificar de Shenava-Rizeh-v1.6, desarrollado por Reza Sayar (Reza2kn) bajo licencia GPL-3.0, empleado por la aplicación web Shenidar (anteriormente Shenava) de Farazheh para transcripción de voz en el navegador.

El archivo de pesos ocupa 34 619 127 bytes (unos 33 MiB), un tamaño compatible con un modelo compacto de ASR, aunque la model card no especifica arquitectura ni número de parámetros. Su relevancia práctica es limitada: se trata de un artefacto de distribución fijado a un commit concreto con verificación de integridad, pensado para ser descargado por una aplicación web y no como una publicación de investigación con datos de entrenamiento o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el archivo de pesos ocupa 34 619 127 bytes) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato propietario `.tzf`) |
| Idiomas soportados | persa/farsi (`fa`) |
| Licencia | GPL-3.0 |
| Formato de pesos | `.tzf` (archivo binario de 34 619 127 B, SHA-256 `df181fd7664592c013d0b8346f41331be16c50ddc7ddea8c38bbc3abe9965fc1`) |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura del modelo (transformer, conformer, etc.), el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo original, Shenava-Rizeh-v1.6, fue entrenado por Reza Sayar; los scripts de entrenamiento y construcción se encuentran en la página del autor original, no en este repositorio.

Este repositorio es un espejo que copia de forma íntegra el archivo original desde el commit `c977a3e83619825a4043643e48f4ce67b40cafc2` de `Reza2kn/Shenava-Rizeh-v1.6`. La aplicación Shenidar descarga el archivo desde un commit fijado y verifica su tamaño y su hash SHA-256 antes de ejecutarlo en el navegador del visitante.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en persa/farsi.
- Ejecución en navegador: el modelo está pensado para inferencia local en el cliente web de Shenidar.
- Verificación de integridad mediante tamaño y SHA-256 en el flujo de descarga de la aplicación.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación, marcas de tiempo ni tool calling.
- No se documenta soporte multilingüe más allá del persa.

## Casos de uso

- Transcripción de voz en aplicaciones web persas: el modelo se integra en el navegador del usuario, de modo que el audio no necesita enviarse a un servidor externo, lo que reduce exposición de datos sensibles.
- Dictado y accesibilidad para hablantes de farsi: permite convertir voz en texto en formularios y editores web sin depender de servicios en la nube.
- Subtitulado o transcripción de grabaciones cortas en persa: adecuado para clips de audio de duración moderada procesados localmente.
- Distribución reproducible de modelos: el patrón de commit fijado más verificación SHA-256 sirve como referencia para empaquetar modelos en aplicaciones con requisitos de integridad.
- Evaluación de alternativas ASR para persa: puede compararse con otros modelos ASR en farsi para decidir qué integrar en un producto.
- Uso educativo y de investigación sobre ASR persa: el acceso al código fuente de la aplicación (repositorio `rezakhosro/Shenava`) facilita estudiar la integración de modelos de voz en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el archivo de pesos ocupa aproximadamente 33 MiB, lo que sugiere requisitos muy bajos, pero no se confirma el pico de memoria.
- GPU recomendadas: no disponible; el diseño apunta a ejecución en el navegador del cliente, por lo que no requiere GPU dedicada en servidor.
- Cabe en GPU de consumo: no disponible de forma explícita; por el tamaño del artefacto es plausible que funcione en CPU y en GPUs de gama baja.
- Opciones de despliegue: aplicación web Shenidar (inferencia en navegador); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente en la documentación proporcionada para comparar con modelos ASR alternativos en persa (parámetros, contexto, benchmarks o licencia de terceros). Se indica como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shenidar-model (espejo de Shenava-Rizeh-v1.6) | no disponible | no disponible | GPL-3.0 | Hugging Face (espejo) |
| Alternativas ASR en persa | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de error ni dominios de evaluación; no hay garantías de precisión en producción.
- Riesgo de alucinación en transcripciones: sin métricas publicadas (WER/CER) no se puede cuantificar la fiabilidad.
- Solo soporta persa/farsi; no hay evidencia de funcionamiento en otros idiomas.
- La licencia GPL-3.0 impone obligaciones de copyleft: la distribución de obras derivadas requiere publicar el código bajo la misma licencia, lo que puede ser restrictivo para productos comerciales cerrados.
- Los nombres y logotipos de Farazheh no están cubiertos por la licencia (véase `TRADEMARKS.md`).
- El formato de pesos `.tzf` es propietario y no estándar; no se ha verificado compatibilidad con frameworks de inferencia convencionales.
- Este repositorio es un espejo sin modificar; para soporte, actualizaciones o scripts de entrenamiento debe acudirse al repositorio original del autor.
- El autor del espejo no entrenó el modelo y no ofrece garantías sobre su funcionamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rezkhos/Shenidar-model
- Modelo original: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.6
- Aplicación Shenidar/Shenava: https://farazheh.com/shenava/
- Código fuente de la aplicación: https://github.com/rezakhosro/Shenava
- Perfil del autor original: https://huggingface.co/Reza2kn
