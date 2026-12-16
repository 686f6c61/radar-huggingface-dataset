# saltpi/iplay-translation-models

## Resumen

`iplay-translation-models` es un repositorio de pesos GGUF para traduccion offline de subtitulos, mantenido por el usuario `saltpi` para la aplicacion `iPlay`. No es un modelo entrenado desde cero por el autor: se trata de una conversion y espejo de pesos de terceros, en concreto del modelo `DALabCommunity/Haidass-Translate2.0-143M` (y su variante INT8) en su version activa v2.0, mas una version legacy v1.0 procedente de `umeiko/Haidass-Translate-143M-GGUF`.

El modelo subyacente es un transformer de traduccion de 143 millones de parametros (143.071.296 segun los metadatos del Hub), orientado a traduccion chino-ingles, empaquetado en formato GGUF con cuantizacion Q8_0. El repo ocupa 0,3 GB e incluye metadatos auxiliares de lookup de bigramas y trigramas, lo que sugiere un diseno hibrido entre modelo neuronal y tablas de traduccion de frases frecuentes.

Su relevancia es practica: permite ejecutar traduccion de subtitulos completamente en local y sin conexion dentro de una aplicacion de escritorio o movil, con un peso de unos 153 MiB, lo que lo hace viable en hardware muy modesto. La licencia Apache 2.0 del modelo base facilita su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Haidass-Translate 2.0); detalles internos no disponibles |
| Parametros totales | 143.071.296 (143M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unico formato publicado) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

Datos adicionales del artefacto activo:

| Fichero | Tamano | SHA-256 |
|---|---|---|
| `haidass-translate-2.0-143m-q8_0.gguf` | 160.207.840 bytes (152,79 MiB) | `da2ed82429d3e39ff3e4de6ab1f974c2cec6d53910fc0192e7412e193487135a` |
| `haidass-translate-143m-q8_0.gguf` (legacy v1.0) | 188.214.496 bytes | `37b8c73c9323fb17687ba286968e92f88387e659f5162526b03bf34b5f3fe990` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base `DALabCommunity/Haidass-Translate2.0-143M` mas alla de su naturaleza de modelo de traduccion de 143M de parametros. La conversion a GGUF de la version v2.0 se describe como "bit-exacta": se preservan las escalas por fila de la cuantizacion INT8 original como bloques `Q8_0` de GGUF, y se anaden metadatos de lookup de bigramas y trigramas. Este ultimo detalle indica que el pipeline de traduccion combina la salida del modelo neuronal con correspondencias de n-gramas, un enfoque habitual en traduccion de subtitulos para mantener consistencia terminologica y velocidad.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. La version v1.0 es un espejo directo del GGUF publicado por `umeiko`, sin modificaciones descritas.

## Capacidades

- Traduccion de texto entre chino e ingles (pipeline `translation` en el Hub).
- Traduccion orientada a subtitulos, con soporte de metadatos de bigramas y trigramas para frases frecuentes.
- Ejecucion 100% offline: los pesos son autocontenidos en un unico fichero GGUF.
- Compatible con endpoints del Hub (`endpoints_compatible` en los tags).
- Tag `conversational` en el Hub, aunque no se documenta soporte real de chat multi-turno.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada a los dos idiomas declarados (zh, en).

## Casos de uso

- Traduccion de subtitulos en reproductores de video locales: el modelo se integra en la aplicacion `iPlay` para traducir ficheros SRT/ASS del chino al ingles o viceversa sin enviar contenido a servidores externos, algo critico por derechos de autor y privacidad.
- Aplicaciones de escritorio con requisitos de tamano estrictos: con 152,79 MiB en Q8_0, el modelo cabe en el instalador de una app de escritorio o movil sin inflar la distribucion.
- Procesado por lotes de bibliotecas de subtitulos: al ser un GGUF ejecutable con `llama.cpp`, se puede recorrer un directorio completo de subtitulos en un script sin dependencias de red ni API de pago.
- Traduccion en entornos sin conectividad: equipos aislados, salas de proyeccion o dispositivos embebidos donde no hay acceso a internet pueden traducir contenido zh-en en local.
- Prototipado de pipelines de traduccion de bajo coste: investigadores pueden evaluar la calidad del enfoque neuronal mas lookup de n-gramas en un modelo de 143M antes de escalar a modelos mayores.
- Traduccion de interfaces y cadenas cortas en aplicaciones zh-en: el modelo es adecuado para textos breves y repetitivos donde la latencia y el consumo de memoria importan mas que la calidad literaria.
- Verificacion de integridad de pesos en pipelines de distribucion: los SHA-256 publicados permiten validar los ficheros descargados antes de desplegarlos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas BLEU, COMET, MMLU ni de ningun otro tipo, ni comparaciones cuantitativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,3 GB en Q8_0 (el fichero pesa 152,79 MiB y hay que sumar la cache KV y el contexto, no documentado).
- GPU recomendadas: cualquier GPU con 1 GB o mas de VRAM es suficiente; no se requiere hardware de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en iGPU con memoria unificada.
- Tambien es viable en CPU: con 143M de parametros en Q8_0, la inferencia en CPU es rapida y no requiere GPU.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), `Ollama` (importando el GGUF), `llama-cpp-python`, y cualquier runtime compatible con GGUF. No se documenta soporte en vLLM ni TGI, que no consumen GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `saltpi/iplay-translation-models` (Haidass-Translate 2.0 143M) | 143M | No disponible | zh, en | Apache 2.0 | GGUF Q8_0 | Conversion bit-exacta de INT8, con lookup de n-gramas |
| `DALabCommunity/Haidass-Translate2.0-143M` | 143M | No disponible | zh, en | Apache 2.0 | No disponible | Modelo base original; mismo rendimiento esperado |
| `DALabCommunity/Haidass-Translate2.0-143M-INT8` | 143M | No disponible | zh, en | Apache 2.0 | INT8 | Fuente directa de la conversion GGUF v2.0 |
| `umeiko/Haidass-Translate-143M-GGUF` | 143M | No disponible | zh, en | No disponible | GGUF | Version legacy v1.0 espejada en este repo |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros modelos de traduccion zh-en de tamano similar (por ejemplo, modelos de la familia Opus-MT o NLLB), por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Solo cubre el par de idiomas chino-ingles; no traduce a castellano ni a otros idiomas.
- La longitud de contexto no esta documentada, lo que impide garantizar el comportamiento con subtitulos de frases muy largas o dialogos densos.
- Al estar orientado a subtitulos, la calidad en textos tecnicos, legales o literarios fuera de ese dominio no esta evaluada.
- Riesgo de alucinacion y de traducciones inconsistentes en frases fuera del vocabulario cubierto por los n-gramas; no hay evaluacion publicada de fidelidad.
- La version legacy v1.0 procede de un espejo de terceros sin licencia explicita en la informacion disponible; para uso comercial conviene usar unicamente la v2.0, cuya cadena de origen es Apache 2.0.
- El repo no incluye codigo de inferencia ni tokenizer documentado; el integrador debe obtenerlos del modelo base o del runtime GGUF.
- El numero de descargas (128) y de likes (0) indica un proyecto de nicho con poca validacion comunitaria; conviene auditar los pesos antes de desplegarlos en produccion.
- No hay garantia de mantenimiento: el autor es un usuario individual y la ultima actualizacion registrada es de diciembre de 2026.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saltpi/iplay-translation-models
- Modelo base: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M
- Variante INT8 de origen: https://huggingface.co/DALabCommunity/Haidass-Translate2.0-143M-INT8
- GGUF legacy v1.0: https://huggingface.co/umeiko/Haidass-Translate-143M-GGUF
- Commit fijado del espejo legacy: `2de8b9540ba6e15a62c1424597269d652ff4fcbf`
