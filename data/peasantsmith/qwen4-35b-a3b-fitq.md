# peasantsmith/Qwen4-35B-A3B-FITQ

## Resumen

Qwen4-35B-A3B-FITQ es una cuantización en formato FITQ del modelo Qwen4-35B-A3B, publicada por el usuario de Hugging Face peasantsmith (cuantización realizada por needmorevram). El modelo base es un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a tareas de conversación y de imagen-texto a texto.

La relevancia de esta publicación radica en que permite ejecutar localmente el modelo base en 4,0 bits por peso (bpw), con un repositorio de 30,6 GB, mediante el runtime Project Maya. Incluye una cabeza MTP integrada para decodificación especulativa y una tabla de n-gramas de 10,56 GB que se lee desde memoria del sistema, reservando la VRAM para el modelo y el contexto. Se distribuye como alternativa opcional un drafter DFlash2 separado a 6,00 bpw.

La cuantización se distribuye bajo licencia Apache 2.0, la misma del modelo base, y presenta una divergencia KL media de 0,0372 respecto al modelo en BF16, medida sobre 135.985 posiciones de respuesta en un conjunto de chat held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer, con cabeza MTP integrada para decodificacion especulativa |
| Parametros totales | 35B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 4,0 bpw (modelo principal); DFlash2 FITQ 6,00 bpw (drafter opcional) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ (`model.fitq`, `drafter.fitq`) con ficheros de verificacion SHA-256 |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, es un modelo de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. Esta cuantización emplea el formato FITQ (desarrollado por Morrowmake) a 4,0 bits por peso, e integra en el fichero principal `model.fitq` una cabeza MTP (multi-token prediction) para decodificación especulativa, además de una tabla de n-gramas de 10,56 GB que Project Maya carga en memoria del sistema.

Como alternativa de decodificación especulativa se ofrece un drafter DFlash2 separado, cuantizado a 6,00 bpw (455,7 MB), entrenado específicamente para Qwen4-35B-A3B a partir de RadixArk/Qwen4-35B-A3B-Dflash2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en modo chat.
- Procesamiento de imagen-texto a texto (pipeline `image-text-to-text`): acepta imágenes como entrada junto con texto.
- Decodificación especulativa mediante cabeza MTP integrada o drafter DFlash2 externo.
- Cuantización a 4,0 bpw con divergencia KL media de 0,0372 respecto a BF16.
- No se especifican en la información disponible capacidades de tool calling, agentes, razonamiento multietapa, matemáticas o modo thinking.

## Casos de uso

- Chat local en estación de trabajo con GPU de consumo: el formato FITQ 4,0 bpw reduce el peso del modelo a unos 30,17 GB, lo que permite ejecutarlo con Project Maya en equipos con VRAM suficiente, reservando la tabla de n-gramas en memoria del sistema.
- Asistente multimodal de escritorio: al soportar entradas de imagen y texto, puede usarse para consultas sobre capturas de pantalla, documentos escaneados o fotografías en un flujo conversacional local sin conexión a la nube.
- Evaluación e investigación de cuantización: la métrica de divergencia KL frente a BF16 (0,0372 sobre 135.985 posiciones) permite comparar la fidelidad de FITQ 4,0 bpw frente a otras técnicas de cuantización en un conjunto de chat held-out.
- Aceleración con decodificación especulativa: el despliegue con la cabeza MTP integrada o con el drafter DFlash2 a 6,00 bpw está pensado para reducir la latencia de generación de tokens en inferencia local.
- Procesamiento por lotes en memoria reducida: los 3.000 millones de parámetros activos por token del modelo MoE reducen el coste de cómputo por token frente a un modelo denso de 35B, lo que resulta adecuado para cargas de generación continuas en un único servidor.
- Integración en aplicaciones de chat con runtime propio: el repositorio incluye ficheros de verificación SHA-256 (`model.fitq.sha256`, `drafter.fitq.sha256`) para validar la integridad de las descargas manuales antes de desplegar el modelo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad publicado es la divergencia KL media frente al modelo en BF16:

| Modelo | Divergencia KL media frente a BF16 (menor es mejor) |
|---|---:|
| Qwen4-35B-A3B FITQ 4.0 bpw | 0,0372 |

La medición se realizó con `fitq eval` sobre el vocabulario completo en 135.985 posiciones de respuesta de un conjunto de chat held-out.

## Requisitos de hardware

- Tamaño de pesos del modelo principal: 30,17 GB (FITQ 4,0 bpw); el drafter DFlash2 opcional ocupa 455,7 MB.
- La tabla de n-gramas integrada (10,56 GB) se lee desde memoria del sistema mediante Maya, de modo que no consume VRAM.
- Repositorio completo: 30,6 GB.
- GPU recomendadas: no disponible en la información proporcionada; el repo remite a la guía de requisitos de memoria de Project Maya (`docs/qwen4moe/FITQ.md`).
- Opciones de despliegue: Project Maya (Linux, WSL2 o Windows con PowerShell), con selección automática de drafter MTP según la memoria disponible; también se puede usar la cabeza MTP integrada con `--qwen4moe-mtp builtin`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ 4.0 bpw | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (30,6 GB) |
| Qwen4-35B-A3B (BF16, base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-DFlash2 (drafter) | no disponible | no disponible | no disponible | Hugging Face (RadixArk) |
| Otras cuantizaciones de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | depende del formato | no disponible |

No se dispone de datos de rendimiento de benchmark que permitan comparar el modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una cuantización a 4,0 bpw: introduce una divergencia KL media de 0,0372 respecto a BF16, por lo que la calidad puede degradarse en tareas sensibles a baja precisión.
- El modelo base Qwen4-35B-A3B no aparece documentado en la información disponible (tamaño de contexto, idiomas, entrenamiento); no se pueden verificar estas capacidades.
- Solo se documenta el uso mediante Project Maya; no se mencionan runtimes alternativos como vLLM, llama.cpp, Ollama o TGI.
- La tabla de n-gramas de 10,56 GB requiere memoria del sistema adicional; los equipos con poca RAM pueden verse limitados.
- El drafter DFlash2 separado no es necesario si se usa Maya, que selecciona un drafter MTP automáticamente; usarlo manualmente requiere descargar el folder adicional.
- No hay datos de sesgos, riesgos de alucinación ni restricciones de uso comercial más allá de la licencia Apache 2.0, que permite uso comercial.
- El repositorio tiene 0 descargas y 6 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/peasantsmith/Qwen4-35B-A3B-FITQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Project Maya: https://github.com/mw00/project-maya
- Guía de Qwen4 FITQ en Maya: https://github.com/mw00/project-maya/blob/main/docs/qwen4moe/FITQ.md
- Drafter fuente: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Formato FITQ: https://github.com/Morrowmake/fitq
- Autor de la cuantización: https://huggingface.co/needmorevramog
