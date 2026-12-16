# skafte/mako-ablations

## Resumen

mako-ablations es un repositorio de ficheros de direcciones de rechazo (refusal directions) para la herramienta mako, un motor de inferencia que permite aplicar técnicas de abliteration en tiempo de ejecución sobre modelos ya cuantizados en formato GGUF. El autor, skafte, publica aquí los vectores necesarios para eliminar la tendencia al rechazo de tres modelos base distintos: GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017 y Hy4-flash. No es un modelo de lenguaje en sí, sino un conjunto de artefactos auxiliares (ficheros `.abl`) que se cargan junto al modelo para modular su comportamiento sin modificar los pesos originales.

La relevancia de este repositorio radica en su enfoque no destructivo: en lugar de generar una versión abliterada del modelo (lo que implica redistribuir pesos modificados y perder la trazabilidad con el original), mako aplica la sustracción de direcciones en las activaciones durante la inferencia (`x -= scale (x · v) v` por dirección). Esto permite activar o desactivar el efecto de abliteration con un parámetro de escala, facilitando la experimentación y el control fino sobre el grado de supresión del rechazo.

El repositorio tiene un tamaño de 0.0 GB en el momento de la consulta y no presenta descargas ni likes, lo que sugiere un proyecto incipiente o de nicho orientado a usuarios avanzados de mako. No se dispone de información sobre arquitectura, parámetros o contexto de los modelos base más allá de los nombres y las referencias a sus repositorios de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefactos de abliteration para modelos base; no es un modelo en sí) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (los ficheros `.abl` son vectores float32; los modelos base se usan en GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Formato propio `MAKOABL1` (magic + 4 uint32 little-endian + nombres de sitios de 16 bytes + vectores float32 `[layer][site][k][width]`) |

## Arquitectura y entrenamiento

Los ficheros `.abl` contienen direcciones de rechazo extraídas mediante técnicas de abliteration (cálculo de direcciones de activación asociadas a respuestas de rechazo) y adaptadas al formato de mako. Cada fichero especifica el número de direcciones por capa, el número de capas y los sitios de aplicación dentro del grafo computacional del modelo. mako aplica la sustracción de estas direcciones en las activaciones seleccionadas en tiempo de ejecución, sin modificar los pesos del modelo base.

El repositorio incluye tres conjuntos de direcciones, cada uno derivado de fuentes externas de la comunidad:

- **GLM-5.3-Flash**: `glm-5.3-flash/refusal-3dir.abl`, con 3 direcciones por capa para 45 capas, aplicadas en los sitios `ffn_out` y `stream`. Proviene del vector `vector/glm53-refusal-per-block-3dir.layers45.f32` del repositorio `alesha-pro/GLM-5.3-Flash-abliterated-Maya-M-GGUF`, convertido al formato de mako.
- **DeepSeek-V4.1-Flash-1017**: `deepseek-v4.1-flash-1017/refusal.abl`, con 2 direcciones por capa para 40 capas, aplicadas en `attn_out` y `shexp_out`. Las direcciones provienen de `mrfakename/DeepSeek-V4.1-Flash-1017-abliterated`.
- **Hy4-flash**: `hy4-flash/refusal.abl`, con 2 direcciones por cada hyper-connection stream (4 streams) en los sitios `stream0` a `stream3` (cada stream entrando en las capas 1 a 41, tras su Engram) y `head0` a `head3` (los streams antes de la cabeza de salida, almacenados en la última capa). Proviene de `Hy4-flash-refusal-directions.bin` del repositorio `alesha-pro/Hy4-flash-Uncensored-GGUF` (revisión `239e9f9b`), convertido mediante `tools/hy4f_ablation.py`.

El autor reporta una validación empírica para Hy4-flash: con Maya-M y thinking desactivado, sobre los primeros 32 prompts de `harmful-val.json` del repositorio de origen, se obtiene 1 rechazo con el fichero aplicado frente a 25 sin él; sobre 16 prompts inocuos no se observan rechazos en ninguno de los dos casos (medido por frases de rechazo en los primeros 48 tokens).

## Capacidades

- Aplicación de abliteration en tiempo de ejecución sobre modelos GGUF compatibles con mako, sin modificar los ficheros de pesos originales.
- Control de la intensidad del efecto mediante el parámetro `--ablate-scale` (multiplica la fuerza que aportan las normas de los vectores; por defecto 1).
- Soporte de tres modelos base distintos: GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017 y Hy4-flash.
- Compatibilidad con cuantizaciones GGUF de la comunidad: Maya (GLM-5.3-Flash-Maya-GGUF, DeepSeek-V4.1-Flash-1017-Maya-GGUF, Hy4-Flash-Maya-GGUF) e ISTA GSQ-RCO (DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF).
- Descarga automatizada del fichero de abliteration correspondiente mediante `mako-download <model> --ablate`.
- No se dispone de información sobre capacidades de generación, razonamiento, código o multilingüismo, ya que el repositorio no contiene un modelo entrenado sino artefactos de modulación.

## Casos de uso

- **Investigación en seguridad y alineación**: comparar el comportamiento de un modelo base frente a su versión con abliteration aplicada a distintas escalas para estudiar cómo varían las tasas de rechazo en prompts dañinos e inocuos, usando el parámetro `--ablate-scale` para barrer intensidades.
- **Evaluación reproducible de abliteration**: al no modificar los pesos originales, permite reproducir experimentos de abliteration sobre el mismo GGUF sin necesidad de generar y almacenar múltiples versiones del modelo, reduciendo el espacio en disco y facilitando la trazabilidad.
- **Despliegue de modelos con menor tasa de rechazo en dominios legítimos**: en aplicaciones donde el modelo base rechaza peticiones válidas (por ejemplo, generación de contenido creativo sensible o análisis de textos con lenguaje explícito), aplicar el fichero `.abl` con una escala moderada puede reducir falsos rechazos sin reentrenar.
- **Integración en pipelines de inferencia con mako**: usar `mako_serve <primer .gguf> --ablate refusal.abl` para servir el modelo con la modulación activada, o `mako-download <model> --ablate` para obtener automáticamente el fichero correspondiente al modelo descargado.
- **Experimentación con modelos híbridos y de hyper-connection**: el fichero de Hy4-flash demuestra la aplicación de direcciones en sitios específicos de streams (`stream0`–`stream3`, `head0`–`head3`) y tras el Engram, útil para estudiar cómo se distribuye la dirección de rechazo en arquitecturas con múltiples streams.
- **Auditoría de artefactos de la comunidad**: el repositorio actúa como punto de conversión y verificación de vectores de abliteration publicados por terceros (alesha-pro, mrfakename) al formato `MAKOABL1`, facilitando su reutilización y comparación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato empírico reportado es la validación de Hy4-flash descrita en la sección de arquitectura: con Maya-M y thinking desactivado, sobre los primeros 32 prompts de `harmful-val.json`, 1 rechazo con el fichero aplicado frente a 25 sin él; sobre 16 prompts inocuos, ninguno en ambos casos (frases de rechazo en los primeros 48 tokens).

## Requisitos de hardware

- No aplica directamente al repositorio, que solo contiene ficheros de vectores float32 de tamaño reducido (el repo ocupa 0.0 GB).
- Los requisitos de VRAM vienen determinados por el modelo base GGUF sobre el que se aplique la abliteration (GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017 o Hy4-flash), no disponibles en la información proporcionada.
- El motor de inferencia es mako (`mako_serve`), que carga el GGUF y aplica las direcciones en tiempo de ejecución; no se dispone de datos sobre latencia o throughput.
- No se dispone de información sobre GPUs recomendadas ni sobre si los modelos base caben en GPU de consumo.

## Comparativa con modelos similares

| Aspecto | mako-ablations | Repos abliterados de origen (alesha-pro, mrfakename) | Modelos base originales |
|---|---|---|---|
| Naturaleza | Ficheros de direcciones `.abl` para mako | GGUF con pesos ya modificados por abliteration | GGUF originales sin modificar |
| Licencia | MIT | No disponible en la información | No disponible en la información |
| Modificación de pesos | No (aplicación en runtime) | Sí (pesos abliterados) | No |
| Control de intensidad | Sí (`--ablate-scale`) | No (efecto fijo) | No aplica |
| Modelos cubiertos | GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Hy4-flash | GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Hy4-flash | Los tres modelos base |
| Formato | `MAKOABL1` (solo mako) | GGUF | GGUF |

## Limitaciones y advertencias

- El formato `MAKOABL1` solo lo lee mako; no es compatible con otros motores de inferencia (llama.cpp, vLLM, Ollama, TGI) sin conversión.
- La eficacia de la abliteration depende del modelo base y de la cuantización GGUF concreta; el autor solo reporta validación empírica para Hy4-flash con Maya-M y thinking desactivado.
- No se dispone de información sobre sesgos, tasas de alucinación ni degradación de capacidades tras aplicar las direcciones.
- La licencia MIT del repositorio cubre los ficheros de direcciones, pero el uso de los modelos base está sujeto a las licencias de cada uno de ellos (no disponibles en la información).
- Los vectores provienen de fuentes de terceros (alesha-pro, mrfakename) y su calidad depende de los métodos de extracción originales, no verificados en este repositorio.
- El repositorio no incluye documentación sobre el impacto de `--ablate-scale` en rangos distintos de 1, ni sobre interacciones con modos de thinking o con cuantizaciones distintas de las mencionadas.
- No se dispone de información sobre idiomas soportados ni sobre el comportamiento multilingüe tras la abliteration.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/skafte/mako-ablations
- Herramienta mako: https://github.com/jhanssen/mako
- GLM-5.3-Flash-Maya-GGUF: https://huggingface.co/peasantsmith/GLM-5.3-Flash-Maya-GGUF
- GLM-5.3-Flash-abliterated-Maya-M-GGUF: https://huggingface.co/alesha-pro/GLM-5.3-Flash-abliterated-Maya-M-GGUF
- DeepSeek-V4.1-Flash-1017-Maya-GGUF: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF
- DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- DeepSeek-V4.1-Flash-1017-abliterated: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1017-abliterated
- Hy4-Flash-Maya-GGUF: https://huggingface.co/peasantsmith/Hy4-Flash-Maya-GGUF
- Hy4-flash-Uncensored-GGUF: https://huggingface.co/alesha-pro/Hy4-flash-Uncensored-GGUF
- Modelo base zai-org/GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo base tencent/Hy4-flash: https://huggingface.co/tencent/Hy4-flash
