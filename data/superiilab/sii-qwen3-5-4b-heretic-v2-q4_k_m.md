# superiilab/Sii-Qwen3.5-4B-Heretic-v2-Q4_K_M

## Resumen

Sii-Qwen3.5-4B-Heretic-v2-Q4_K_M es un paquete de tipo "Sii Capsule" publicado por superiilab que permite reconstruir, mediante parche diferencial, el archivo GGUF cuantizado Q4_K_M del modelo comunitario Qwen3.5-4B-heretic-v2 distribuido por mradermacher. No es un modelo nuevo en sentido estricto: es un contenedor firmado de 37,99 MB que, combinado con el archivo base Qwen3.5-4B-Q4_K_M.gguf de lmstudio-community (2,71 GB), reconstruye byte a byte el GGUF original de 2,71 GB. El ahorro de transferencia respecto a descargar el GGUF completo es del 98,60 %.

El modelo subyacente es una variante comunitaria ("heretic") de Qwen3.5-4B cuantizada a Q4_K_M, con 4.000 millones de parámetros nominales y licencia Apache 2.0. La variante "heretic" modifica el comportamiento de respuesta del modelo de referencia, por lo que sus salidas pueden diferir del Qwen3.5-4B original. El paquete está orientado a Apple Silicon y requiere la herramienta Sii Unfold para restaurar el archivo, aunque el GGUF resultante se ejecuta con cualquier build compatible de llama.cpp.

La relevancia actual de esta ficha es doble: por un lado, ilustra un mecanismo de distribución diferencial de pesos con verificación criptográfica (SHA-256 y recibo firmado) orientado a reducir ancho de banda; por otro, advierte de que las variantes "heretic" de modelos abiertos introducen cambios de comportamiento no medidos en benchmarks y que deben validarse antes de usarlas en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5); detalles de atención y capas no disponibles en la información proporcionada |
| Parametros totales | 4B (según nombre del modelo Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Capsule se distribuye en formato .siic y restaura el GGUF Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M); cápsula diferencial .siic + recibo .siit |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo subyacente Qwen3.5-4B (número de capas, dimensiones, tipo de atención ni uso de atención lineal o decodificación especulativa). Lo que sí se documenta es el procedimiento de entrenamiento posterior aplicado por la comunidad: la variante "heretic-v2" parte de Qwen3.5-4B y modifica su comportamiento de respuesta respecto al modelo de referencia, aunque no se especifican en la información proporcionada el dataset de ajuste, el número de tokens ni si se emplearon técnicas de RLHF o DPO.

El elemento técnico destacable de este repositorio no es el modelo sino el mecanismo de distribución: una cápsula diferencial firmada que, usando como referencia el SHA-256 del base de lmstudio-community (`25082a7dd3776cc3c741c6347d3bd04523f05796607b3fbc32fa3a25dfa1418c`), reconstruye el GGUF de mradermacher byte a byte. Los tamaños exactos son 2.707.513.696 bytes (base), 37.986.382 bytes (cápsula), 1.920 bytes (recibo firmado) y 2.707.514.784 bytes (salida restaurada). El autor reporta una restauración de 6,44 segundos en un M1 Pro con el base disponible localmente y una comparación byte a byte frente al archivo publicado de mradermacher.

## Capacidades

- Generación de texto conversacional en formato chat, según la verificación del autor sobre tres respuestas cortas de texto.
- El paquete cubre únicamente el GGUF de texto; no incluye componentes multimodales ni de audio.
- Capacidades de razonamiento, código, matemáticas o tool calling del modelo subyacente Qwen3.5-4B: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento modificado respecto al Qwen3.5-4B de referencia: la variante "heretic-v2" cambia cómo responde a determinadas peticiones, por lo que no se puede asumir paridad funcional con el modelo original.

## Casos de uso

- Distribución de pesos con ancho de banda reducido: en entornos con conexiones limitadas o costosas, descargar 37,99 MB de cápsula más el base ya presente en local evita transferir 2,71 GB, manteniendo verificación criptográfica de integridad.
- Despliegue local en Mac con Apple Silicon: el flujo documentado con Sii Unfold y llama.cpp permite restaurar y ejecutar el GGUF en un equipo de sobremesa con memoria unificada, sin GPU dedicada, para experimentación en chat de texto.
- Reproducibilidad y auditoría de artefactos: el recibo firmado y los hashes SHA-256 publicados permiten verificar que el archivo restaurado coincide byte a byte con el GGUF publicado por mradermacher, útil en pipelines de cumplimiento o auditoría de modelos.
- Evaluación de variantes comunitarias "heretic": investigadores que quieran medir cómo cambia el comportamiento de Qwen3.5-4B tras el ajuste comunitario pueden usar este paquete para obtener el binario exacto empleado en dicha variante sin replicar la cuantización.
- Integración en pipelines de CI de modelos: el par cápsula + verificación de hash permite cachear una única copia del base y distribuir múltiples variantes cuantizadas como deltas pequeños, reduciendo el almacenamiento en artefactos.
- Chat de texto local en aplicaciones de escritorio: el GGUF restaurado puede abrirse con un build compatible de llama.cpp o con LM Studio (compatibilidad GGUF), siempre tras validar que el comportamiento modificado encaja con la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta verificaciones de restauración: coincidencia byte a byte del GGUF restaurado con el publicado por mradermacher, tres respuestas de texto equivalentes en Apple Silicon y un tiempo de restauración de 6,44 segundos en un M1 Pro. Estas comprobaciones no miden precisión en tareas.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: con 4B parámetros en Q4_K_M (~4,5 bits por peso), el archivo pesa 2,71 GB; en la práctica se recomienda disponer de entre 4 y 6 GB de memoria libre para el modelo y la caché KV, cifra orientativa no publicada por el autor.
- GPU recomendadas: no especificadas en la información proporcionada. El flujo documentado está orientado a Apple Silicon (verificado en M1 Pro).
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB de VRAM o más (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070), aunque el autor no publica mediciones concretas.
- Opciones de despliegue: llama.cpp (build compatible, según la model card); Sii Unfold únicamente para restaurar la cápsula. Compatibilidad con vLLM, Ollama o TGI no está documentada.
- Espacio en disco: unos 5,45 GB para base, cápsula y archivo restaurado, más espacio temporal.
- Latencia y throughput: no disponibles; el único dato temporal es la restauración (6,44 s en M1 Pro), que no equivale a rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-Qwen3.5-4B-Heretic-v2-Q4_K_M (superiilab) | 4B | No disponible | No disponible | Apache 2.0 | Cápsula diferencial 37,99 MB; requiere base de lmstudio-community |
| Qwen3.5-4B-GGUF (lmstudio-community) | 4B | No disponible | No disponible | Apache 2.0 | GGUF completo (~2,71 GB en Q4_K_M) |
| Qwen3.5-4B-heretic-v2-GGUF (mradermacher) | 4B | No disponible | No disponible | Apache 2.0 (según base) | GGUF completo (2,71 GB en Q4_K_M) |

Los tres artefactos corresponden al mismo modelo subyacente en Q4_K_M; la diferencia entre ellos es el mecanismo de empaquetado y distribución, no la arquitectura ni los pesos finales. No hay datos de benchmarks publicados para ninguno en la información disponible que permitan comparar rendimiento.

## Limitaciones y advertencias

- El modelo "heretic-v2" modifica el comportamiento de respuesta respecto al Qwen3.5-4B de referencia; el autor advierte explícitamente de revisar las respuestas antes de usar el modelo en una aplicación. No se mide la magnitud ni la dirección del cambio.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni estudios de fiabilidad publicados en la información disponible.
- No se documentan sesgos conocidos del modelo subyacente ni del ajuste comunitario.
- Limitaciones de idioma y de longitud de contexto: no disponibles. No se puede verificar la ventana de contexto real del Qwen3.5-4B en esta ficha.
- La restauración requiere la herramienta Sii Unfold y, según la model card, aprobar una petición de dispositivo ligada a una cuenta de Super ii; el flujo offline solo está documentado sobre macOS con comprobación previa del SHA-256 del base.
- No se debe usar el base de LM Studio ni el de prithivMLmods MTP: la model card indica que son archivos distintos del base requerido.
- La verificación efectuada por el autor cubre integridad de restauración y tres respuestas de texto; no cubre precisión en tareas ni rendimiento de inferencia.
- Para uso comercial, la licencia Apache 2.0 aplica al modelo; las restricciones del flujo de distribución de Super ii (registro en la plataforma) deben revisarse aparte.

## Enlaces

- Hugging Face: https://huggingface.co/superiilab/Sii-Qwen3.5-4B-Heretic-v2-Q4_K_M
- Cápsula directa: https://huggingface.co/superiilab/Sii-Qwen3.5-4B-Heretic-v2-Q4_K_M/resolve/main/Qwen3.5-4B-Heretic-v2-Q4_K_M.siic?download=true
- Página del modelo en Super ii: https://superii.site/models/releases/sii/Qwen3.5-4B-Heretic-v2-Q4_K_M
- Registro de release: https://superii.site/capsules/Qwen3.5-4B-Q4_K_M/catalog.json
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Base lmstudio-community (archivo Q4_K_M): https://huggingface.co/lmstudio-community/Qwen3.5-4B-GGUF/resolve/f9f88ac3e234be915e23811a6d28ea287bdb927e/Qwen3.5-4B-Q4_K_M.gguf
- GGUF original de mradermacher: https://huggingface.co/mradermacher/Qwen3.5-4B-heretic-v2-GGUF
- GGUF standalone de mradermacher (Q4_K_M): https://huggingface.co/mradermacher/Qwen3.5-4B-heretic-v2-GGUF/resolve/c8c1f93fe13f1d3998ff8e21154658bd64990fc3/Qwen3.5-4B-heretic-v2.Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
