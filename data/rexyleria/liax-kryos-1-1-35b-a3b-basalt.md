# ReXyleria/Liax-Kryos-1.1-35B-A3B-Basalt

## Resumen

Liax-Kryos-1.1-35B-A3B-Basalt es una cuantizacion en formato NVFP4 del modelo base Liax-Kryos-1.1-35B-A3B, publicada por el usuario ReXyleria. Se distribuye como un unico archivo `.basalt` de 36.288.544.585 bytes (33,80 GiB) destinado a runtimes Basalt con soporte NVFP4. El modelo esta etiquetado como experimental y no calibrado, y el propio autor advierte de que la compatibilidad en tiempo de ejecucion y la calidad de generacion aun no se han probado.

El nombre del modelo indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, aunque la model card no detalla la arquitectura interna ni la longitud de contexto. Las etiquetas apuntan a Qwen4 MoE y a un ajuste orientado a roleplay, con soporte declarado de chino e ingles. El interes actual reside en que permite disponer de una version de ~34 GiB de un modelo de ~35B en lugar de su checkpoint BF16, lo que facilita su despliegue en GPU de un solo nodo, siempre que el runtime NVFP4 sea estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas qwen4_moe; se infiere transformer MoE) |
| Parametros totales | 35B (segun nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (A3B sugiere ~3B, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato Basalt, version no calibrada) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | basalt (.basalt, NVFP4); existen variantes GGUF del modelo base |
| Tamano del archivo | 36.288.544.585 bytes (33,80 GiB) |
| Modelo base | ReXyleria/Liax-Kryos-1.1-35B-A3B (BF16) |
| Libreria | basalt |

## Arquitectura y entrenamiento

No hay informacion detallada en la model card sobre la arquitectura interna. El identificador y las etiquetas (`qwen4`, `qwen4_moe`) apuntan a un transformer de mezcla de expertos derivado de la familia Qwen4, con 35.000 millones de parametros totales y un sufijo A3B que sugiere en torno a 3.000 millones de parametros activos por token. Se desconoce si el modelo base fue ajustado mediante RLHF, DPO o SFT, y tambien el volumen y composicion de los datos de entrenamiento.

Este paquete concreto es una cuantizacion sin calibracion oficial: los pesos fueron convertidos desde el checkpoint BF16 a NVFP4. Segun la model card, los 19 segmentos del archivo `.basalt` pasaron la verificacion SHA-256, lo que permite comprobar la integridad de la descarga. No se describe ninguna tecnica de preservacion de precision sensible (por ejemplo, capas en BF16) ni de ajuste de escalas de cuantizacion.

## Capacidades

- Generacion de texto en chino e ingles (idiomas declarados).
- Ajuste orientado a roleplay segun las etiquetas del repositorio.
- Inferencia bajo un runtime Basalt con soporte NVFP4.
- Integridad verificable mediante SHA-256 por secciones y a nivel de archivo.
- Soporte de tool calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo thinking: no disponibles.
- Longitud de contexto y comportamiento multilingue fuera de zh/en: no disponibles.

## Casos de uso

- Experimentacion con cuantizacion NVFP4: cargar el pack en un runtime Basalt compatible para evaluar degradacion de perplejidad y calidad de generacion frente al checkpoint BF16 original.
- Despliegue en una GPU de 48 GB o superior: el archivo de 33,80 GiB deja margen para el contexto y la memoria de trabajo en tarjetas de clase profesional (por ejemplo, L40S o A6000) o en una RTX 5090 de 32 GB solo con cuidado de la memoria total.
- Generacion conversacional en chino e ingles como prueba de concepto de un asistente con ajuste de roleplay.
- Validacion de pipelines de integridad: usar `sha256sum -c` sobre el manifiesto para Faust revisar descargas en entornos de investigacion.
- Base para comparaciones de cuantizacion: contrastar el pack NVFP4 con las variantes GGUF publicadas por el mismo autor para estimar el impacto de la precision frente a 4 bits convencionales.
- Entornos de investigacion con restricciones de ancho de banda: el unico archivo de 36,3 GB reduce el numero de artefactos que gestionar en repositorios internos.
- Prototipos de roleplay en local: siempre que se acepte la ausencia de datos de benchmarking y la naturaleza experimental del paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de perplejidad, MMLU, HumanEval ni similares, y advierte explicitamente de que la calidad de inferencia no se ha probado.

## Requisitos de hardware

- VRAM para inferencia: no disponible explicitamente; por tamano del archivo (33,80 GiB) se requiere al menos ~34 GiB solo para los pesos, mas memoria para la cache KV y activaciones.
- GPU recomendadas: no especificadas; modelos con >=48 GB como L40S, A6000 o A100 80 GB son opciones segun el tamano.
- GPU de consumo: una RTX 5090 (32 GB) queda por debajo del tamano del archivo, por lo que no seria suficiente salvo con descarga de capas; no hay datos del autor sobre offloading.
- Runtime: Basalt con soporte NVFP4 (requisito indicado en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan ni se confirma compatibilidad.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liax-Kryos-1.1-35B-A3B-Basalt | ~35B totales, ~3B activos (no confirmado) | no disponible | sin benchmarks publicados | Apache-2.0 | pack .basalt NVFP4 de 33,80 GiB |
| Liax-Kryos-1.1-35B-A3B (BF16) | ~35B segun identificador | no disponible | sin benchmarks publicados | Apache-2.0 | checkpoint BF16 original |
| Liax-Kryos-1.1-35B-A3B-GGUF | ~35B segun identificador | no disponible | sin benchmarks publicados | Apache-2.0 | variantes GGUF del mismo autor |
| Modelos Qwen4 MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos externos al repositorio de ReXyleria.

## Limitaciones y advertencias

- Cuantizacion no calibrada y experimental: la model card indica que no se han probado compatibilidad ni calidad de generacion.
- Solo funciona en runtimes Basalt con soporte NVFP4; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- La procedencia y el ajuste del modelo base no estan documentados (datos de entrenamiento, RLHF/DPO, longitud de contexto).
- Idiomas limitados a chino e ingles segun las etiquetas.
- Ajuste orientado a roleplay, lo que puede introducir sesgos de estilo y aumentar el riesgo de salida creativa o inverificable.
- Sin benchmarks publicados: la ficha no puede avalar el rendimiento real frente al BF16 de origen.
- Uso comercial permitido por la licencia Apache-2.0, pero la naturaleza experimental traslada al usuario toda la responsabilidad de validacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es minimo.

## Enlaces

- https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B-Basalt
- https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B
- https://huggingface.co/ReXyleria/Liax-Kryos-1.1-35B-A3B-GGUF
- Archivo de pesos: `Liax-Kryos-1.1-35B-A3B-NVFP4-uncalibrated.basalt` (SHA-256 completo: 50403bc3266d5ae5b2bacbec20373a7e92091dc061ec5cf20c861b732da01991)
