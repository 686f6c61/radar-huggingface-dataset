# superiilab/Sii-Llama-3.2-1B-Instruct-Distil-PII-Q4_K_M

## Resumen

Sii-Llama-3.2-1B-Instruct-Distil-PII-Q4_K_M es una cápsula de distribución firmada (formato `.siic`) publicada por superiilab que permite restaurar de forma verificable el GGUF `Distil-PII-Llama-3.2-1B-Instruct.Q4_K_M.gguf` (807,70 MB) a partir de una base coincidente publicada por second-state. No es un modelo nuevo: es un mecanismo de empaquetado delta con verificación SHA-256 cuya transferencia adicional es de solo 15,30 MB (un 98,11 % menor que el GGUF completo).

El modelo subyacente es un ajuste fino de Llama 3.2 1B Instruct, derivado del trabajo de mradermacher y Distil Labs, orientado a la redacción o eliminación de datos personales (PII) en texto. La cápsula está pensada para Apple Silicon y para un flujo de restauración con la herramienta Sii Unfold, que comprueba la firma y localiza o descarga la base exacta.

Su relevancia es logística más que algorítmica: reduce el coste de transferencia y añade integridad verificable a la distribución de pesos. No hay datos publicados sobre benchmarks, idiomas ni precisión de la tarea de PII, por lo que cualquier uso en producción requiere evaluación propia con ejemplos sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2 1B Instruct), no disponible el detalle de atención |
| Parametros totales | 1B (según el nombre del modelo; no se detalla en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | llama-3.2-and-distil-labs-terms (licencia "other") |
| Formato de pesos | Cápsula `.siic` (delta firmado) + GGUF restaurado; GGUF independiente disponible en el repo de mradermacher |

Otros datos verificables:

| Parametro | Valor |
|---|---|
| Tamano de la capsula | 15.298.550 bytes (15,30 MB) |
| Tamano del GGUF restaurado | 807.695.008 bytes (807,70 MB) |
| Base requerida | `Llama-3.2-1B-Instruct-Q4_K_M.gguf` (807.694.176 bytes, SHA-256 `26bac8efd811cb41a80db4393dbe5c8360abd54b98954ec766aa4ba7dacc0bc5`) |
| Recibo firmado | 1.533 bytes (`.siit`) |
| Espacio total recomendado | ~1,63 GB (base + capsula + fichero restaurado) más espacio temporal |
| Descargas y likes en HF | 0 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura corresponde a Llama 3.2 1B Instruct, un transformer decoder-only de la familia Llama 3.2. La model card no aporta detalles sobre número de capas, cabezas de atención, atención GQA, datos de entrenamiento, número de tokens ni sobre el proceso de ajuste fino que Distil Labs aplicó para la tarea de PII. Tampoco se documenta si hubo RLHF, DPO o destilación en el pipeline, más allá de la referencia a "Distil PII" en el nombre del modelo.

La innovación técnica destacable de esta publicación no está en el modelo, sino en el formato de empaquetado: una cápsula delta que, junto con una base coincidente, reconstruye byte a byte el GGUF original. Super ii afirma haber comparado el fichero restaurado con el publicado por mradermacher byte a byte y haber verificado que tres respuestas cortas de chat en Apple Silicon coinciden con las del original. Estas comprobaciones cubren la restauración y el chat de texto, pero no miden la precisión en la tarea de detección o redacción de PII.

## Capacidades

- Generación de texto y chat instructivo, heredados de Llama 3.2 1B Instruct.
- Redacción o tratamiento de datos personales (PII) en texto, según la orientación del ajuste fino "Distil PII". No se detalla el esquema de etiquetas, el formato de salida ni la cobertura de tipos de PII.
- Restauración verificable: la cápsula incluye firma y recibo (`.siit`), con comprobación de integridad SHA-256 de la base y del fichero restaurado.
- Compatibilidad con llama.cpp una vez restaurado el GGUF.
- No disponible: tool calling, function calling, modo agente, capacidades multimodales, audio o visión, y cobertura multilingüe concreta.

## Casos de uso

- Redacción de PII en flujos internos: el modelo se usaría para sustituir o eliminar nombres, direcciones u otros identificadores en textos antes de almacenarlos o compartirlos, con revisión humana obligatoria de cada resultado.
- Preprocesado de conjuntos de datos para entrenamiento: aplicación por lotes sobre corpus de texto para anonimizar registros antes de publicarlos o de usarlos en experimentos, verificando la salida con muestras sintéticas.
- Despliegue en portátiles Apple Silicon: el formato de cápsula está orientado a Mac con Apple Silicon y permite restaurar el GGUF en local con Sii Unfold y ejecutarlo con llama.cpp, sin depender de servicios en la nube.
- Distribución con integridad verificable en equipos con la base ya descargada: en flotas o entornos internos donde ya se dispone de `Llama-3.2-1B-Instruct-Q4_K_M.gguf`, la transferencia de 15,30 MB por modelo evita mover 807,70 MB y añade comprobación criptográfica.
- Pruebas de concepto de anonimización en pipelines de datos: integrar el GGUF en un script de limpieza que marque o reescriba entidades y registrar los casos fallidos para medir la tasa de error del modelo en el dominio concreto.
- Evaluación comparativa de modelos pequeños para privacidad: usar este 1B cuantizado como línea base frente a otros modelos de redacción de PII, midiendo precisión y exhaustividad con un conjunto sintético anotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta verificaciones de integridad (comparación byte a byte y coincidencia de tres respuestas cortas de chat) y un dato de tiempo de **1,61 segundos** en el registro de la release, sin especificar la operación medida.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 807,70 MB en disco; en inferencia se añade la caché KV, cuyo tamaño depende de la longitud de contexto (no disponible). Como referencia práctica, un 1B en Q4_K_M funciona holgadamente con menos de 2 GB de memoria total en configuraciones cortas de contexto.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible. Por tamaño, el modelo cabe en cualquier GPU consumer reciente (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en GPU de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, con margen amplio; también en CPU y en Mac con Apple Silicon (el flujo de restauración documentado está pensado para Apple Silicon).
- Opciones de despliegue: llama.cpp (mencionado explícitamente); la restauración se hace con Sii Unfold (`sii-open`, `sii-unfold`) en macOS. No se documentan vLLM, Ollama ni TGI, aunque el GGUF restaurado es compatible con las herramientas que aceptan GGUF.
- Espacio en disco: ~1,63 GB para base, cápsula y fichero restaurado, más espacio temporal.
- Latencia y throughput: no disponibles, salvo el registro de 1,61 segundos sin operación especificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sii-Llama-3.2-1B-Instruct-Distil-PII-Q4_K_M | 1B | No disponible | Cápsula `.siic` (delta) + GGUF | llama-3.2-and-distil-labs-terms | Entrega delta de 15,30 MB con base coincidente; requiere Sii Unfold para restaurar |
| Distil-PII-Llama-3.2-1B-Instruct-GGUF (mradermacher) | 1B | No disponible | GGUF (Q4_K_M, 807,70 MB) | No disponible en esta ficha | Fuente original del GGUF que la cápsula reconstruye |
| Llama-3.2-1B-Instruct (second-state, GGUF) | 1B | No disponible | GGUF (Q4_K_M, 807,69 MB) | Llama 3.2 | Base necesaria para la restauración; modelo general instructivo, sin ajuste específico de PII |

No se dispone de datos de rendimiento para ninguna de las alternativas en la información proporcionada, por lo que la comparativa se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay datos de benchmarks ni de precisión en la tarea de PII: las verificaciones del autor cubren restauración e integridad, no calidad de las respuestas. El propio autor recomienda probar con ejemplos sintéticos y revisar cada resultado.
- Tamaño de 1B: capacidad limitada de razonamiento y de seguimiento de instrucciones complejas en comparación con modelos mayores; riesgo de alucinación y de falsos negativos en la detección de PII.
- Sesgos conocidos: no documentados en la información disponible. Al derivar de Llama 3.2, hereda los sesgos del modelo base, no caracterizados aquí.
- Idioma: la model card no lista idiomas soportados; no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- Longitud de contexto no disponible: no se puede planificar el procesado de documentos largos sin medirla.
- Licencia: `llama-3.2-and-distil-labs-terms`. La model card indica que se aplican los términos de Distil Labs a esta edición, que Super ii tiene permiso separado para distribuir el paquete y que el uso comercial requiere contactar con Distil Labs. No asumir uso comercial sin revisar la licencia y obtener permiso.
- Dependencia del ecosistema: la restauración con la cápsula requiere la herramienta Sii Unfold y una base exacta; si no se dispone de la base, la transferencia total (822,99 MB) elimina la ventaja del delta. Existe un GGUF independiente en el repo de mradermacher como alternativa.
- Repositorio con 0 descargas y 0 likes y tamaño de repo de 0,0 GB (solo contiene la cápsula y el recibo): no hay evidencia pública de adopción ni de soporte de la comunidad.
- El modelo restaurado conserva los requisitos de ejecución completos de un GGUF de 807,70 MB; la cápsula no reduce los requisitos de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superiilab/Sii-Llama-3.2-1B-Instruct-Distil-PII-Q4_K_M
- Cápsula (descarga directa): https://huggingface.co/superiilab/Sii-Llama-3.2-1B-Instruct-Distil-PII-Q4_K_M/resolve/main/Llama-3.2-1B-Instruct-Distil-PII-Q4_K_M.siic?download=true
- Licencia: https://huggingface.co/superiilab/Sii-Llama-3.2-1B-Instruct-Distil-PII-Q4_K_M/blob/main/LICENSE
- Página del modelo en Super ii: https://superii.site/models/releases/sii/Llama-3.2-1B-Instruct-Distil-PII-Q4_K_M
- Registro de la release: https://superii.site/capsules/Llama-3.2-1B-Instruct-Q4_K_M/catalog.json
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro en Super ii: https://superii.site/sign-up?redirect_url=%2Faccount
- Base GGUF (second-state): https://huggingface.co/second-state/Llama-3.2-1B-Instruct-GGUF
- GGUF independiente (mradermacher): https://huggingface.co/mradermacher/Distil-PII-Llama-3.2-1B-Instruct-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
