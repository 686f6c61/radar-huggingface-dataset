# spashii/HexCleanupTagger-3-macos

## Resumen

HexCleanupTagger 3 es un modelo de etiquetado de tokens (token classification) de 32 millones de parámetros desarrollado por Anomaly para limpiar dictado en inglés tras el reconocimiento automático del habla (ASR). Su función es eliminar muletillas ("um", "like", "you know"), falsos arranques y palabras que el hablante corrigió, además de corregir puntuación, mayúsculas y números dictados en forma hablada. El modelo solo elimina o re-marca palabras que ya estaban presentes en la transcripción, por lo que no puede inventar texto.

El modelo parte del encoder Ettin 32M de Johns Hopkins University CLSP y se ha afinado para producir cinco cabezas por token (acciones, puntuación, capitalización y spans). Esta ficha corresponde a una copia sin modificar del artefacto `HexCleanupTagger-3-macos.zip` publicado por Hex, empaquetado como `.mlpackage` de Core ML para Apple Silicon. El repositorio lo mantiene el usuario spashii y lo consume la aplicación Dictate.

Es relevante porque aborda un problema concreto y poco cubierto: el postprocesado determinista de transcripciones de dictado en macOS. Al ser un modelo pequeño (32M) y estar empaquetado para Core ML, puede ejecutarse en CPU de equipos Apple sin GPU dedicada, lo que lo hace adecuado para aplicaciones de escritorio de dictado en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Ettin encoder 32M) con cinco cabezas de token classification |
| Parametros totales | 32M (aproximadamente, segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto es un `.mlpackage` de Core ML; Hex publica una build ONNX aparte) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 (pesos afinados); modelo base Ettin 32M bajo licencia MIT |
| Formato de pesos | Core ML (`.mlpackage`) empaquetado en `HexCleanupTagger-3-macos.zip`; existe build ONNX para Windows y Linux en el release de Hex |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 32M parámetros derivado de Ettin encoder 32M (jhu-clsp), afinado para token classification. Produce cinco cabezas por token que codifican acciones (borrar, conservar, re-marcar), puntuación, capitalización y spans. La salida no es texto directamente: el texto se obtiene tras un decodificador que aplica un CRF restringido, vetos de seguridad contra el borrado de palabras con significado y una fase de renderizado. Ese decodificador está implementado en Rust dentro del repositorio `anomalyco/hex` (licencia MIT) y la aplicación Dictate lo incorpora sin cambios en el commit `6458eb27`.

Cada entrada se prefija con un token de ASR (`<asr:qwen3>`, `<asr:parakeet>` o `<asr:apple>`) y un token de estilo (`` o ``). El modelo debe ejecutarse en CPU en Core ML, tal como hace Hex. No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card indica explícitamente que los datos de entrenamiento no se han publicado.

## Capacidades

- Limpieza de dictado en inglés: eliminación de muletillas, falsos arranques y palabras corregidas por el hablante.
- Corrección de puntuación, mayúsculas y números dictados en forma hablada.
- Etiquetado de tokens con cinco cabezas (acciones, puntuación, capitalización y spans).
- Condicionamiento por fuente ASR mediante tokens de prefijo (`<asr:qwen3>`, `<asr:parakeet>`, `<asr:apple>`).
- Condicionamiento por estilo de salida mediante tokens de prefijo (``, ``).
- Restricción de seguridad: el modelo solo borra o re-marca palabras presentes, no genera texto nuevo.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Postprocesado de dictado en macOS: la aplicación Dictate descarga este `.mlpackage` y lo ejecuta en CPU para limpiar la transcripción del ASR antes de mostrarla al usuario, aprovechando que el modelo solo elimina palabras dichas y no inventa texto.
- Integración en aplicaciones de escritorio Apple Silicon: al ser un paquete Core ML de 30,4 MB, puede embeberse en apps nativas sin requerir GPU dedicada ni servicios en la nube.
- Limpieza de transcripciones de reuniones en inglés: eliminar muletillas y falsos arranques de la salida de un ASR antes de generar actas o resúmenes, reduciendo ruido en el texto de entrada a modelos posteriores.
- Normalización de números y puntuación dictados: convertir expresiones habladas en su forma escrita (por ejemplo, cifras y signos) dentro de pipelines de documentación por voz.
- Preprocesado para subtitulado o notas de voz: aplicar el etiquetador sobre la salida de Qwen3, Parakeet o Apple ASR para obtener texto más legible antes de publicarlo.
- Adaptación por estilo: usar el token `` para texto formal o `` para mensajes informales según el contexto de la aplicación.
- Evaluación de pipelines ASR: medir la calidad del postprocesado comparando la salida limpia frente a la transcripción cruda en entornos de desarrollo.

## Benchmarks y rendimiento

Los datos proceden de la model card y son cifras propias de Anomaly sobre su conjunto de desarrollo, registradas en `runtime.json`; no han sido reproducidas por el autor de esta copia.

| Metrica | Valor |
|---|---|
| F1 de borrado | 0.951 (precision 0.940, recall 0.961) |
| Sobrecorrado en texto ya limpio | 0.18% |
| F1 de edicion de puntuacion | 0.973 |
| F1 de edicion de capitalizacion | 0.913 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma directa; el modelo está pensado para ejecutarse en CPU mediante Core ML. Con 32M parámetros, el peso del `.mlpackage` es de aproximadamente 30,4 MB comprimido.
- GPU recomendadas: no se especifican; Hex ejecuta el modelo en CPU.
- Cabe en cualquier Mac con Apple Silicon (serie M1 o posterior) al ejecutarse en CPU; no requiere GPU dedicada.
- Opciones de despliegue: Core ML (`.mlpackage`) en macOS; build ONNX para Windows y Linux publicada por Hex en el mismo release. El decodificador necesario es Rust y vive en `anomalyco/hex` (MIT); Dictate lo incorpora en `Core/HexCleanup/`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el propio modelo base Ettin encoder 32M (jhu-clsp, licencia MIT) es un encoder de 32M parámetros, pero no es un etiquetador de limpieza de dictado y no se han publicado métricas comparables en esta información.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexCleanupTagger 3 | 32M | No disponible | Token classification (limpieza de dictado) | Apache 2.0 | Core ML y ONNX |
| Ettin encoder 32M | 32M | No disponible | Encoder base | MIT | Hugging Face |
| Alternativas de limpieza de dictado | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo inglés: no debe enviarse texto en otros idiomas.
- Puede borrar palabras con significado, por ejemplo un "like" que pide una descripción ("What is it like?") o una frase que interpreta como reinicio.
- Los datos de entrenamiento no se han publicado, lo que dificulta auditar sesgos o composición del corpus.
- El modelo no genera texto: solo elimina o re-marca palabras presentes; ejecutar los logits crudos sin el decodificador de Hex no produce texto limpio.
- Requiere el decodificador en Rust (CRF restringido, vetos de seguridad y renderizado) para funcionar correctamente; el `.mlpackage` por sí solo no basta.
- Licencia Apache 2.0 para los pesos afinados, pero el modelo base es MIT y el decodificador de Hex también es MIT; conviene revisar la atribución al redistribuir.
- Riesgo de alucinación bajo por diseño (no inventa texto), pero el sobrecorrado del 0.18% en texto limpio implica que puede eliminar palabras correctas en entradas ya limpias.
- No soporta tool calling, agentes, visión ni audio; su alcance es exclusivamente el postprocesado de transcripciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spashii/HexCleanupTagger-3-macos
- Modelo base Ettin encoder 32M: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Release de Hex `model-cleanup-tagger-3`: https://github.com/anomalyco/hex/releases/tag/model-cleanup-tagger-3
- Repositorio de Hex (decodificador en Rust): https://github.com/anomalyco/hex
- Aplicación Dictate: https://github.com/spashii/dictate-app
