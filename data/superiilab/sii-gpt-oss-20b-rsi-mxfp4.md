# superiilab/Sii-GPT-OSS-20B-RSI-MXFP4

## Resumen

Sii-GPT-OSS-20B-RSI-MXFP4 es una cápsula de restauración ("Sii Capsule") publicada por superiilab que, junto con el archivo base MXFP4 de ggml-org/gpt-oss-20b-GGUF, reconstruye bit a bit el GGUF de 12,11 GB de un ajuste fino del modelo GPT-OSS 20B de OpenAI: mradermacher/rsi-gpt-oss-20b-GGUF. No es un modelo nuevo, sino un mecanismo delta de 27,24 MB que permite distribuir un GGUF de 12 GB con una transferencia un 99,78 % menor cuando el usuario ya dispone del base MXFP4.

El modelo subyacente es un transformer de 20 mil millones de parámetros en cuantización MXFP4 (4 bits), derivado de la familia GPT-OSS de OpenAI y ajustado por RSI. La cápsula está firmada criptográficamente (SHA-256 y recibo .siit verificable) y se restaura en macOS sobre Apple Silicon mediante la herramienta Sii Unfold 0.5.2 o superior.

Es relevante porque introduce un patrón de distribución de pesos verificable y verificable bit a bit: separa el archivo base del ajuste fino, reduce el ancho de banda necesario y garantiza integridad mediante hashes y firmas. La licencia declarada es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de GPT-OSS 20B), pesos en formato GGUF |
| Parámetros totales | 20B (según el nombre y el modelo base GPT-OSS-20B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (GGUF); el archivo restaurado es `rsi-gpt-oss-20b.MXFP4_MOE.gguf` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (12.109.565.824 bytes restaurados); la cápsula .siic es un delta comprimido de 27.240.060 bytes |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia GPT-OSS 20B, sin más detalles de arquitectura en la información proporcionada (no se indica si es denso o MoE pese a que el nombre del archivo incluye "MOE"). Los pesos están cuantizados en MXFP4 y empaquetados en GGUF para su uso con llama.cpp. El ajuste fino RSI se distribuye en mradermacher/rsi-gpt-oss-20b-GGUF.

La innovación destacable de este repositorio no está en el entrenamiento, sino en la distribución: la cápsula `.siic` es un delta firmado criptográficamente que, con el base `gpt-oss-20b-MXFP4.gguf` (SHA-256 `27cd6c43...e35901`), restaura el GGUF exacto del autor original. Super ii verificó byte a byte la restauración frente al archivo publicado y comprobó tres respuestas cortas de chat idénticas; el autor indica explícitamente que estas pruebas no miden precisión de tarea.

## Capacidades

- Generación de texto y conversación multi-turno mediante llama.cpp compatible.
- Razonamiento y chat de texto en local (el autor sugiere comparar respuestas en un conjunto pequeño de problemas con respuesta conocida).
- Restauración verificable bit a bit del GGUF original con SHA-256 y recibo firmado.
- Descarga增量: 27,24 MB sobre el base MXFP4 existente.
- Ejecución en Apple Silicon vía Sii Unfold 0.5.2+.
- Capacidades adicionales (visión, audio, tool calling, agentes): no disponibles en la información.

## Casos de uso

- **Distribución eficiente de modelos GGUF en granjas locales**: un equipo con el base MXFP4 descarga solo 27,24 MB por variante ajustada, reduciendo ancho de banda de almacenamiento y transferencia en clústeres con varias variantes RSI.
- **Verificación de integridad en pipelines de modelos**: el recibo `.siit` y los SHA-256 permiten validar automáticamente cada restauración antes de servir el modelo, útil en entornos con requisitos de trazabilidad.
- **Evaluación comparativa de ajustes finos sobre un mismo base**: el mismo base MXFP4 sirve de referencia común para comparar razonamiento entre variantes, sin duplicar 12 GB por variante.
- **Despliegue local en Mac Apple Silicon**: con llama.cpp y Sii Unfold, un desarrollador puede restaurar y ejecutar el modelo en un M1 Pro (restauración de 24,002 s documentada en el registro del autor).
- **Archivado y reproducción de experimentos**: la cápsula firmada más el base reconstruyen exactamente el GGUF, permitiendo reproducir resultados archivados byte a byte.
- **Chat de texto local para pruebas de razonamiento**: el autor recomienda usarlo para comparar razonamiento en un conjunto pequeño de problemas con respuesta conocida, útil como sanity check antes de evaluaciones más costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el GGUF restaurado ocupa 12,109 GB; en MXFP4 puede ejecutarse en GPUs de 16 GB o en memoria unificada de Apple Silicon de 16 GB o más, aunque no se publican cifras exactas de VRAM operativa.
- **Espacio en disco**: unos 24,25 GB en total para base, cápsula y archivo restaurado, más espacio temporal.
- **GPU recomendadas**: no especificadas en la información; el flujo de restauración documentado es Apple Silicon (M1 Pro probado, 24,002 s de restauración).
- **Consumer GPU**: no se indica compatibilidad directa; llama.cpp es compatible con GPUs de consumo, pero el repositorio no publica requisitos concretos.
- **Despliegue**: llama.cpp (build compatible con MXFP4) y Sii Unfold 0.5.2+ para restaurar; vLLM, Ollama y TGI no se mencionan.
- **Latencia y throughput**: no disponibles (solo se documenta el tiempo de restauración, 24,002 s en M1 Pro).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sii-GPT-OSS-20B-RSI-MXFP4 (este) | 20B | no disponible | Apache-2.0 | Cápsula .siic (delta) + GGUF base | Requiere base `gpt-oss-20b-MXFP4.gguf` o descarga standalone |
| mradermacher/rsi-gpt-oss-20b-GGUF | 20B | no disponible | no disponible | GGUF | Archivo completo de 12,11 GB; mismo modelo sin capa de cápsula |
| ggml-org/gpt-oss-20b-GGUF | 20B | no disponible | no disponible | GGUF | Base original MXFP4 de GPT-OSS 20B sin ajuste RSI |

Otros modelos comparables de la misma categoría: no disponibles.

## Limitaciones y advertencias

- El repositorio es un **mecanismo de restauración**, no un modelo independiente: sin el base MXFP4 (SHA-256 `27cd6c43...e35901`) o sin descargar el GGUF completo de mradermacher, no funciona.
- La verificación realizada por el autor cubre **restauración y chat de texto**, no precisión de tarea ni benchmarks.
- Requiere Sii Unfold **0.5.2 o posterior** para MXFP4; versiones anteriores no son compatibles.
- El flujo documentado está orientado a **Apple Silicon/macOS**; el uso en Linux o Windows no está descrito.
- La cuantización MXFP4 es de 4 bits: puede haber degradación de calidad frente a pesos de mayor precisión, aunque no se documenta.
- El repositorio no declara idiomas soportados ni longitud de contexto; no asumir capacidades multilingües o de contexto largo sin verificar.
- La licencia Apache-2.0 del repositorio cubre la cápsula; el modelo base y el ajuste fino RSI pueden tener condiciones propias que conviene revisar antes de uso comercial.
- Tamaño del repo en Hugging Face: 0,0 GB reportado; la cápsula ocupa 27,24 MB según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superiilab/Sii-GPT-OSS-20B-RSI-MXFP4
- Cápsula (.siic): https://huggingface.co/superiilab/Sii-GPT-OSS-20B-RSI-MXFP4/resolve/main/GPT-OSS-20B-RSI-MXFP4.siic?download=true
- Recibo firmado (.siit): https://huggingface.co/superiilab/Sii-GPT-OSS-20B-RSI-MXFP4/blob/main/GPT-OSS-20B-RSI-MXFP4.siit
- Página del modelo en Super ii: https://superii.site/models/releases/sii/GPT-OSS-20B-RSI-MXFP4
- Registro de la release: https://superii.site/capsules/GPT-OSS-20B-MXFP4/catalog.json
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Base ggml-org MXFP4: https://huggingface.co/ggml-org/gpt-oss-20b-GGUF/resolve/41e8a94d15d62070b36cf4553a0250717ecf46b8/gpt-oss-20b-MXFP4.gguf
- GGUF completo en mradermacher: https://huggingface.co/mradermacher/rsi-gpt-oss-20b-GGUF/resolve/727dbb1d93127b9757aef1cdf399f2e31f4593fd/rsi-gpt-oss-20b.MXFP4_MOE.gguf
- Repositorio mradermacher: https://huggingface.co/mradermacher/rsi-gpt-oss-20b-GGUF/tree/727dbb1d93127b9757aef1cdf399f2e31f4593fd
- llama.cpp: https://github.com/ggml-org/llama.cpp
