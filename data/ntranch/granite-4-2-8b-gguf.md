# NTRanch/granite-4.2-8b-GGUF

## Resumen
`NTRanch/granite-4.2-8b-GGUF` no es un modelo nuevo, sino un espejo (estate mirror) de una cuantización GGUF en formato Q4_K_M del modelo `ibm-granite/granite-4.2-8b`, desarrollado por el equipo Granite de IBM. El repositorio lo publica la cuenta NTRanch con fines de archivo y re-descarga, sirviendo los bytes exactos que su registro interno valida (sha256 `861594499d1e3a5818aa666cc71cefa265abcc758c0b612fef3c6451371a767f`). No añade modificaciones ni reclama autoría sobre el modelo.

Los metadatos del Hub confirman 8.791.592.960 parámetros en los pesos completos, lo que sitúa al modelo en la categoría de 8-9B típica de los modelos densos actuales, y un tamaño de repositorio de 5,3 GB, coherente con el GGUF Q4_K_M y probables ficheros auxiliares. La licencia es Apache 2.0, heredada del upstream. Es relevante porque permite ejecutar el modelo 8B de IBM en entornos consumer y servidores sin GPU de gran memoria mediante runtimes basados en llama.cpp/Ollama, y porque la auditoría de sha256 permite verificar la integridad del artefacto frente al GGUF oficial de IBM.

No hay información pública adicional sobre arquitectura interna, contexto o idiomas en la model card del propio espejo; los datos de este documento proceden de los metadatos del Hub y de la propia model card del mirror, y cualquier dato técnico no recogido se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card del espejo (modelo base: ibm-granite/granite-4.2-8b) |
| Parametros totales | 8.791.592.960 (según metadatos del Hub para los pesos completos) |
| Parametros activos | No aplica (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (fichero `granite-4.2-8b-q4_k_m.gguf`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del upstream `ibm-granite/granite-4.2-8b`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La model card del espejo no documenta la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni técnicas de alineamiento como RLHF o DPO. El espejo es una redistribución: el upstream `ibm-granite/granite-4.2-8b`, desarrollado por el equipo Granite de IBM, es el que define la arquitectura y entrenamiento reales. Los parámetros totales reportados por el Hub (8.791.592.960) son el único dato cuantitativo de tamaño confirmado en esta ficha.

El único proceso técnico documentado en el espejo es la cuantización a Q4_K_M, que reduce los pesos a 4 bits con bit-width mixto para limitar la pérdida de precisión frente a cuantizaciones más agresivas, y el cálculo del sha256 como dirección de contenido. No se documenta decodificación especulativa, atención lineal ni innovaciones equivalentes en la información proporcionada.

## Capacidades
- Generación de texto y conversación multi-turno (tag `conversational` en el Hub).
- Ejecución local mediante runtimes GGUF (llama.cpp, Ollama y compatibles con `endpoints_compatible`).
- Posible uso con tool calling, razonamiento y capacidades de agente heredadas del modelo base: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidad de cuantización: el propio fichero Q4_K_M es una cuantización de 4 bits distribuida como GGUF.

## Casos de uso
- Verificación de integridad de artefactos en modelos internos: el espejo publica el sha256 exacto que el registro de NTRanch valida, lo que permite auditar que el fichero descargado coincide byte a byte con el que ejecutan los servicios internos y detectar redistribuciones manipuladas.
- Despliegue en GPUs consumer o equipos con poca memoria: el GGUF Q4_K_M de un modelo ~8,8B permite inferencia local en tarjetas de 8-16 GB o incluso CPU, útil para prototipos y demos sin acceso a A100/H100.
- Ejecución con Ollama o llama.cpp en estaciones de desarrollo: al ser GGUF, se integra directamente en los flujos habituales de estos runtimes para pruebas de chat y generación de texto offline.
- Archivado y re-descarga a largo plazo: el repositorio existe explícitamente para permitir re-descargar bytes que no coinciden con el GGUF oficial de IBM, por lo que sirve como copia de seguridad si el digest original deja de estar disponible.
- Servicios conversacionales autohospedados: el tag `conversational` indica que se ha publicado para uso en chat; con `endpoints_compatible`, es desplegable en entornos que aceptan endpoints compatibles.
- Base para cuantizaciones adicionales o experimentos: al ser GGUF, puede procesarse o convertirse con herramientas de llama.cpp para generar variantes (Q5_K_M, Q8_0, etc.) sin partir del checkpoint original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el fichero GGUF Q4_K_M representa aproximadamente 5,3 GB de pesos; con overhead de contexto y KV cache se estima un rango de uso en torno a 6-8 GB, cifra estimada y no confirmada por la model card.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño (~8,8B en 4 bits), encaja en GPUs consumer de 8-16 GB (por ejemplo, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 3080) y en GPUs de datacenter (A100/H100) con holgura; no hay benchmarks confirmados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier tarjeta con 8 GB o más de VRAM, dado el tamaño del fichero Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes GGUF; el Hub marca `endpoints_compatible`. vLLM y TGI requieren normalmente formatos safetensors, por lo que el GGUF aquí descrito no sería el formato directo para esos servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay datos suficientes en la información proporcionada para comparar rendimiento con alternativas. La única distinción documentada es frente al GGUF oficial de IBM: ambos son el mismo modelo base, pero el espejo publica un digest (~hash sha256) distinto y no coincide con ningún GGUF publicado en Hugging Face según el recuento del propio autor a fecha 2026-12-24.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NTRanch/granite-4.2-8b-GGUF (Q4_K_M) | 8.791.592.960 | No disponible | No disponible | Apache 2.0 | Repo del espejo en el Hub |
| ibm-granite/granite-4.2-8b (GGUF oficial de IBM) | ~8,8B (upstream) | No disponible | No disponible | Apache 2.0 | Hub oficial de IBM, digest distinto |
| ibm-granite/granite-4.2-8b (original) | ~8,8B | No disponible | No disponible | Apache 2.0 | Hub de IBM |

## Limitaciones y advertencias
- Este repositorio es un espejo no oficial de IBM; la procedencia auditada es el sha256 del autor del espejo (NTRanch), no un digest publicado por IBM.
- No coincide con el GGUF oficial que IBM publica bajo otro sha256: no debe tratarse como la build canónica del modelo.
- Ausencia de benchmarks, arquitectura, contexto e idiomas en la información disponible: no se pueden verificar rendimiento ni cobertura lingüística solo con los datos de este repo.
- El rendimiento Q4_K_M puede degradarse frente al checkpoint en precisión completa, aunque no hay mediciones publicadas aquí.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no disponibles.
- Licencia Apache 2.0: permite uso comercial según la licencia, pero conviene verificar las condiciones del upstream y no confundir la licencia del espejo con una licencia propia de NTRanch.
- Para producción, preferir el GGUF oficial de IBM si se necesita trazabilidad del fabricante, y reservar este espejo para contextos donde el digest específico sea una dependencia dura.

## Enlaces
- Hugging Face (espejo): https://huggingface.co/NTRanch/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Model card del espejo: incluida en el README del repositorio
- Papers, blogs, repos y demos adicionales: no disponibles en la búsqueda proporcionada
