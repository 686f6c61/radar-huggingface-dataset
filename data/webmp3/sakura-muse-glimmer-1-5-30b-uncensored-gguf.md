# webmp3/Sakura-Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Sakura-Muse-Glimmer-1.5-30B-Uncensored-GGUF es una redistribución comunitaria en formato GGUF del modelo Muse-Glimmer-1.5-30B de Meta, con el comportamiento de rechazo eliminado mediante una edición de tipo abliteration sobre parte de las matrices de pesos. El modelo original es un transformer denso de 30.000 millones de parámetros (27.854.794.240 parámetros reales según los metadatos del Hub) con entrada de texto, imagen y vídeo, contexto de más de 1 millón de tokens y orientado a programación y tareas de agente.

El paquete ofrece cuatro cuantizaciones (Q4_K_M, Q6_K, Q8_0 e INT4-Q4_K) más el proyector de visión y un drafter DFlash para decodificación especulativa, todo listo para llama.cpp. Es relevante porque permite ejecutar en hardware de consumo un modelo de 30B con ventana de contexto muy grande y modo de razonamiento configurable, aunque el propio autor advierte de que la inferencia real no fue probada por él en el momento del lanzamiento.

No es una versión oficial de Meta: los pesos fueron modificados y recuantizados, y solo existe una medición de calidad del archivo Q8_0 realizada por el autor de los archivos fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Muse-Glimmer-1.5-30B); no disponible el detalle interno exacto |
| Parametros totales | 27.854.794.240 (metadatos del Hub; etiquetado comercial como 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens en el modelo original; el ejemplo de ejecución usa `-c 32768` |
| Tipos de cuantizacion | GGUF: Q4_K_M (16,9 GB), Q6_K (22,9 GB), Q8_0 (29,6 GB), INT4-Q4_K (15,7 GB, base quantization-aware de Meta parcialmente recuantizada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` de Meta incluido sin cambios) |
| Formato de pesos | GGUF (llama.cpp); archivos auxiliares `mmproj` (1,7 GB) y `dflash` (1,9 GB) |

## Arquitectura y entrenamiento

La ficha del modelo base describe un transformer denso de 30B con capacidad multimodal de entrada (texto, imagen y vídeo) y más de 1M de tokens de contexto. El archivo redistribuido conserva los pesos de Meta salvo la edición abliteration aplicada a parte de las matrices, que elimina la conducta de rechazo. El proyector de visión (`mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`) y el drafter DFlash (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`) son los originales de Meta sin modificar.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La versión INT4 parte de los pesos quantization-aware de 4 bits de Meta, pero algunos tensores tuvieron que reescribirse como Q4_K ordinario, por lo que pierden la rejilla de 4 bits entrenada; el resto de los datos son los originales. El modelo soporta niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`, por defecto `xhigh`) configurables por petición mediante `"reasoning_effort"`.

## Capacidades

- Generación de texto y razonamiento con modo "think" (etiquetas think) y nivel de esfuerzo ajustable.
- Programación y tareas de agente, según la descripción del modelo base.
- Entrada multimodal de imagen y vídeo, condicionada a usar el proyector `mmproj` y una build de llama.cpp compatible (no probado por el autor).
- Decodificación especulativa con el drafter DFlash de Meta (comando documentado, no probado por el autor).
- Conversación multi-turno con plantilla Jinja (`--jinja`).
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local: con Q4_K_M (16,9 GB) se puede servir un modelo de 30B en una GPU de 24 GB y usarlo como copiloto de código con contexto largo, ajustando `reasoning_effort` a `low` para autocompletado rápido y a `high`/`xhigh` para depuración compleja.
- Análisis de documentos extensos: la ventana de 1M+ tokens del modelo base permite cargar repositorios, contratos o libros completos en una sola petición, aunque en la práctica habrá que limitar `-c` según la VRAM disponible.
- Generación de texto sin filtros de rechazo: el caso de uso declarado por el autor es producir contenido que el modelo original rechazaría; debe usarse bajo responsabilidad del operador y con revisión humana.
- Servidor de inferencia compatible con endpoints: la etiqueta `endpoints_compatible` y el uso de `llama-server` permiten exponer el modelo como API HTTP para integrarlo en aplicaciones existentes.
- Decodificación especulativa para reducir latencia: combinando el archivo INT4-Q4_K con el drafter DFlash se puede acelerar la generación en entornos con GPU suficiente, a costa de cargar 1,9 GB adicionales.
- Evaluación de cuantizaciones: el paquete incluye cuatro niveles de cuantización del mismo modelo editado, útil para comparar calidad y velocidad en un mismo hardware antes de fijar una configuración de producción.
- Investigación sobre abliteration: permite reproducir y auditar el efecto de la edición comparando las respuestas con el modelo base, siempre que se disponga de ambos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo modificado en la información disponible. Meta publicó benchmarks del modelo original en su model card, pero el autor advierte de que describen el modelo sin modificar y no deben asumirse para esta versión.

La única medición disponible es la del autor de los archivos fuente sobre el Q8_0: de 100 peticiones dañinas retenidas, el original rechaza 99 en modo chat y 99 en modo think; esta versión rechaza 3 en modo chat y 0 en modo think (decodificación greedy). En peticiones inocuas, el autor reporta una divergencia KL media del primer token respecto al original de 0,13. El redistribuidor no ha reproducido estas cifras, y para los demás archivos no existe ninguna medición de rechazo ni de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más el overhead de contexto. INT4-Q4_K ~15,7 GB, Q4_K_M ~16,9 GB, Q6_K ~22,9 GB, Q8_0 ~29,6 GB. Con contexto de 32K hay que sumar varios GB de caché KV.
- GPU recomendadas: Q4_K_M e INT4-Q4_K caben en una RTX 4090 o RTX 3090 de 24 GB con contexto moderado; Q6_K requiere 24 GB ajustados o 32 GB; Q8_0 requiere una A100 40 GB, H100 o similar.
- Cabe en GPU de consumo: sí, en las cuantizaciones de 4 bits y con contexto limitado; también es posible descargar capas a CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), y presumiblemente LM Studio y Ollama cuando su build incluya soporte para Muse Glimmer (no probado por el autor). No hay confirmación de soporte en vLLM o TGI.
- Latencia y throughput estimados: no disponibles. El autor no realizó pruebas de inferencia real al publicar los archivos.
- Para multimodalidad se necesita además el proyector `mmproj` (1,7 GB) y una build de llama.cpp con soporte, que según el repositorio fuente dependía de pull requests pendientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sakura-Muse-Glimmer-1.5-30B-Uncensored-GGUF | ~27,9B denso | 1M+ (base) | Apache 2.0 | GGUF en HF, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B (original) | ~27,9B denso | 1M+ | Apache 2.0 | Pesos originales de Meta |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated | ~27,9B denso | 1M+ | Apache 2.0 | Abliterated en formato original |
| Otros 30B densos abliterated en GGUF | variable | variable | variable | No disponible comparación concreta |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es el modelo original: los pesos fueron editados y recuantizados, por lo que la calidad difiere ligeramente; solo existe la medición del autor sobre Q8_0.
- El autor declara la inferencia real como "untested by us" en el momento del lanzamiento; tampoco ha probado imagen, vídeo ni el drafter.
- La versión INT4-Q4_K no conserva la rejilla quantization-aware de Meta en los tensores editados, por lo que no equivale a los pesos originales de 4 bits.
- Al eliminar el comportamiento de rechazo, el modelo cumple peticiones dañinas; el operador es responsable del uso y debe aplicar sus propias salvaguardas.
- La política de uso de Meta (`USAGE_POLICY.md`) se incluye sin cambios y sigue aplicando.
- Riesgo de alucinación y sesgos: no disponibles datos específicos para esta versión.
- Idiomas soportados: no disponibles.
- El soporte multimodal en llama.cpp depende de pull requests pendientes según el repositorio fuente.
- La licencia Apache 2.0 permite uso comercial, pero la política de uso de Meta añade restricciones que conviene revisar antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión abliterated de referencia: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
