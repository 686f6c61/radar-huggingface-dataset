# Shard-Infrastructure/shard-models

## Resumen

`Shard-Infrastructure/shard-models` no es un modelo entrenado por su autor, sino un repositorio de empaquetado que fija dos archivos GGUF cuantizados que el motor de memoria SHARD utiliza internamente. El repositorio actúa como un pin reproducible por SHA-256: la herramienta `shard pull` descarga exactamente esos bytes y verifica su integridad. No es un modelo de chat ni de respuesta; SHARD se sitúa delante del servidor de modelos que el usuario ya ejecuta.

Los dos archivos son cuantizaciones Q4_K_M de modelos Apache-2.0 de terceros: `SmolLM2-360M.Q4_K_M.gguf` (270.590.464 bytes), usado como códec para comprimir de forma sin pérdida el texto de conversación almacenado, y `Qwen3-Embedding-0.6B-Q4_K_M.gguf` (396.480.000 bytes), usado como router para localizar qué turnos almacenados necesita una consulta. El total de parámetros declarado por los metadatos del Hub es de 595.776.512, coherente con la suma de ambos modelos (360M y 0,6B).

La relevancia de este repositorio es de infraestructura: garantiza que un almacén SHARD solo pueda decodificarse con exactamente el mismo archivo de códec que lo escribió, evitando incompatibilidades entre cuantizaciones distintas del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (dos modelos distintos: SmolLM2-360M y Qwen3-Embedding-0.6B) |
| Parametros totales | 595.776.512 (metadatos del Hub; suma de ambos archivos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Desglose por archivo:

| Archivo | Rol en SHARD | Tamano | SHA-256 |
|---|---|---|---|
| `SmolLM2-360M.Q4_K_M.gguf` | Codec: compresion sin perdida del texto de conversacion almacenado | 270.590.464 bytes | `4ac7aa712c43fe7d07ed910298b5eaab932292692954abd8e0703307724e4e04` |
| `Qwen3-Embedding-0.6B-Q4_K_M.gguf` | Router: localiza los turnos almacenados necesarios para una consulta | 396.480.000 bytes | `7edddb0cf00455fb42be48dbe6909980a96c0b5c6e09ebabe60a9707aa040457` |

## Arquitectura y entrenamiento

El repositorio no incluye entrenamiento propio. Contiene cuantizaciones de dos modelos base:

- `SmolLM2-360M.Q4_K_M.gguf` es byte a byte idéntico al archivo `SmolLM2-360M.Q4_K_M.gguf` publicado en `mradermacher/SmolLM2-360M-GGUF`, a su vez derivado de `HuggingFaceTB/SmolLM2-360M` (Apache-2.0, Hugging Face TB). Se emplea como códec de compresión sin pérdida del texto de conversación.
- `Qwen3-Embedding-0.6B-Q4_K_M.gguf` se cuantizó a Q4_K_M a partir de un GGUF F16 de `Qwen/Qwen3-Embedding-0.6B` (Apache-2.0, equipo Qwen de Alibaba Cloud) usando `llama-quantize` de llama.cpp en el commit `f8de65784b4bce0bf7e1782e15daa7f7e19c11aa`. Se emplea como router de recuperación sobre los turnos almacenados.

La innovación relevante no es arquitectónica sino de reproducibilidad: un almacén SHARD registra la huella del archivo de códec que lo escribió y solo decodifica con ese mismo archivo. Por eso el autor advierte explícitamente de que no se use otra cuantización de los mismos modelos.

## Capacidades

- No es un modelo de generación de respuestas ni de chat: el autor indica que SHARD no ejecuta ni distribuye un modelo conversacional.
- Compresión sin pérdida de texto de conversación almacenado mediante el archivo de SmolLM2-360M.
- Recuperación y enrutado de turnos almacenados relevantes para una consulta mediante el archivo de Qwen3-Embedding-0.6B.
- Compatibilidad con endpoints (`endpoints_compatible` según los tags del Hub).
- Extracción de características (`feature-extraction` según los tags del Hub).
- Soporte de tool calling, agentes, visión, audio, modo de razonamiento o multilingüismo: no disponible.

## Casos de uso

- Memoria persistente de conversaciones en un asistente propio: SHARD almacena los turnos comprimidos con el códec SmolLM2-360M y recupera los relevantes con el router Qwen3-Embedding-0.6B antes de enviarlos al servidor de modelos que el usuario ya opera.
- Reproducibilidad de almacenes en producción: fijar los SHA-256 de ambos archivos permite que cualquier despliegue de SHARD descodifique almacenes creados en otra máquina sin divergencias de cuantización.
- Despliegue en entornos con recursos limitados: ambos archivos suman menos de 700 MB en disco y están cuantizados a Q4_K_M, por lo que el motor de memoria puede ejecutarse en CPU o en GPU de gama baja.
- Integración en pipelines de CI/CD: la verificación por hash de `shard pull` permite auditar que el códec y el router desplegados son exactamente los esperados.
- Recuperación semántica sobre historiales largos: el router de embeddings localiza turnos concretos sin necesidad de reenviar todo el historial al modelo principal.
- Archivado de conversaciones con compresión sin pérdida: el códec permite almacenar texto íntegro sin pérdida y reconstruirlo exactamente con el mismo archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ambos archivos juntos ocupan aproximadamente 0,7 GB en disco (tamaño del repo: 0,7 GB); la inferencia en Q4_K_M requiere del orden de 1 GB de memoria o VRAM, aunque el dato exacto no está disponible en la información proporcionada.
- GPU recomendadas: no disponible; por tamaño, ambos modelos caben en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060 o superiores) y también en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 360M y 0,6B parámetros en Q4_K_M.
- Opciones de despliegue: llama.cpp (el autor cita `llama-quantize` de llama.cpp para la cuantización); otros motores compatibles con GGUF no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Shard-Infrastructure/shard-models` | 595.776.512 (suma de dos archivos) | no disponible | Códec y router internos de SHARD | Apache-2.0 | Hugging Face |
| `HuggingFaceTB/SmolLM2-360M` | 360M | no disponible | Modelo base del códec | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3-Embedding-0.6B` | 0,6B | no disponible | Modelo base del router (embeddings) | Apache-2.0 | Hugging Face |
| `mradermacher/SmolLM2-360M-GGUF` | 360M | no disponible | Cuantizaciones GGUF de SmolLM2-360M | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de respuesta ni de chat: no debe usarse como sustituto de un LLM conversacional.
- Los archivos deben usarse exactamente como se publican: un almacén SHARD solo se decodifica con el mismo archivo de códec que lo escribió, por lo que otra cuantización de SmolLM2-360M puede producir fallos de decodificación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-22; no hay evidencia de adopción ni de mantenimiento continuado.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma de los modelos base en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de atribución de los modelos originales.
- Los enlaces de la búsqueda web encontrada corresponden al rascacielos The Shard de Londres y no guardan relación con este repositorio; no se han incluido como referencias técnicas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Shard-Infrastructure/shard-models
- Modelo original del códec: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Cuantización GGUF de referencia del códec: https://huggingface.co/mradermacher/SmolLM2-360M-GGUF
- Modelo original del router: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
