# Quran-Lab/tajweedformer-v4

## Resumen

TajweedFormer V4 es un modelo de reconocimiento automático de voz (ASR) especializado en recitación del Corán según la lectura Hafs 'an 'Asim, desarrollado por Quran-Lab. Con 65 millones de parámetros, su propósito no es transcribir texto, sino detectar a nivel de fonema qué sonido se pronunció, cuándo, cuánto se sostuvo y si una letra fue duplicada o rebotada, para que una aplicación externa construya la retroalimentación de tajweed comparándolo con el versículo esperado. Es relevante porque aborda un nicho muy concreto (enseñanza de recitación coránica) con un modelo pequeño, en streaming y pensado para ejecutarse en el dispositivo, sin depender de la nube.

La arquitectura es un zipformer2 en modo streaming con salida CTC, exportado con cuatro contextos de streaming y un motor de CPU exacto que funciona en cualquier dispositivo; en móviles con NPU (Exynos 2500/2600, Tensor G3/G4/G5) se activa un programa NPU para el contexto por defecto tras superar un autotest. Una decisión técnica central es la ausencia total de modelo de lenguaje, transductor o rescoring textual: el autor argumenta que un LM "corregiría" en silencio lo que el recitador dijo, lo que sería inaceptable en un modelo de recitación.

El modelo se distribuye únicamente a través del SDK propietario de Quran Lab: la página de Hugging Face no contiene pesos, y el SDK descarga el modelo desde servidores propios verificando cada archivo contra un manifiesto firmado. La licencia es `quran-lab-npl-1.3`, de tipo "other", lo que condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 en streaming con salida CTC |
| Parametros totales | 65 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Cuatro contextos de streaming; el por defecto es `c16_l64` (el leaderboard usa `c24_l256`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (recitación coránica, Hafs 'an 'Asim) |
| Licencia | `quran-lab-npl-1.3` (tipo "other") |
| Formato de pesos | No se distribuyen pesos en Hugging Face; el SDK descarga el checkpoint desde servidores de Quran Lab con manifiesto firmado (sha256 `9bb06bb1...`) |

## Arquitectura y entrenamiento

El modelo es un zipformer2 en configuración streaming con cabecera CTC, entrenado con offset SwooshL 1 y exportado plegando ese offset de forma exacta en un grafo zipformer2 streaming estándar con offset 4. Se ofrecen cuatro contextos de streaming sobre un motor de CPU exacto; el contexto por defecto es `c16_l64`. En dispositivos con NPU compatible se ejecuta un programa NPU específico para ese contexto por defecto, condicionado a un autotest en el propio teléfono.

No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. Sí se indica que los umbrales de calibración (`calibration.json`) se ajustaron solo con material de desarrollo (157 hablantes, cada uno ponderado por igual, con salidas calculadas en los chunks del SDK y su volcado de fin de toma), y que los conjuntos de test se mantuvieron apartados y se leyeron después de fijar el método. La innovación destacable es la ausencia deliberada de modelo de lenguaje, transductor o prior textual, junto con la salida a nivel de fonema con marcas temporales (`firstMs`, `peakMs`, `lastMs`) y confianza por sonido.

## Capacidades

- Reconocimiento de fonemas de recitación coránica en streaming, con nombre de sonido, tiempo de inicio, pico y fin, y confianza por token.
- Detección de duración de vocales sostenidas (indicada por la separación temporal entre sonidos).
- Detección de letras duplicadas o rebotadas (doubled or bounced), relevante para reglas de tajweed.
- Salida incremental por chunks con campo `settled` e `isFinal`, apta para retroalimentación en vivo.
- Ejecución en el dispositivo (on-device) con motor de CPU exacto en todas las plataformas y ruta NPU opcional en móviles compatibles.
- SDK multiplataforma con API homogénea (Client, Model, Session, Heads, Backend) en Kotlin, Swift, JavaScript y C.
- No incluye comparación con el versículo esperado ni puntuación de errores: el SDK es solo un motor de inferencia y el scorer es responsabilidad de la aplicación.
- No soporta tool calling, agentes, visión ni audio más allá del reconocimiento de recitación.

## Casos de uso

- Aplicaciones de aprendizaje de recitación: la app captura la recitación con el micrófono, recibe la secuencia de fonemas con tiempos y confianza, y compara contra el versículo esperado para señalar sonidos omitidos, sustituidos o mal sostenidos.
- Retroalimentación en vivo durante la práctica: el modo streaming con `endOnSilenceMs` configurable permite mostrar al alumno cada sonido a medida que lo pronuncia, sin esperar a terminar la toma.
- Corrección de duración de vocales (madd): la marca `lastMs` menos `firstMs` de cada vocal permite verificar si se sostuvo el tiempo requerido, con umbrales de partida tomados de `calibration.json`.
- Detección de duplicación de letras (shadda) y rebote: la presencia o ausencia de un token duplicado en la secuencia decodificada sirve para validar estas reglas de tajweed.
- Evaluación de alumnos en entornos educativos: el profesor puede procesar grabaciones y obtener una secuencia fonética con confidencias para revisar errores de consonante o de vocal de forma sistemática.
- Aplicaciones offline en dispositivos de gama media: al ejecutarse en CPU en Android, iOS, macOS, web, Windows y Linux, permite apps de práctica sin conexión ni coste de inferencia en la nube.
- Herramientas de investigación en fonética árabe coránica: la salida alineada temporalmente facilita analizar patrones de pronunciación de aprendices nativos y no nativos.

## Benchmarks y rendimiento

| Metrica | Contexto | Resultado |
|---|---|---|
| Tasa de error de sonido (PER), audio de estudio | `c16_l64`, lectura de calibración | 1,23 % |
| PER en leaderboard, audio de estudio | `c24_l256` | 0,57 % |
| PER en leaderboard, copia por teléfono | `c24_l256` | 1,98 % |
| PER en leaderboard, global | `c24_l256` | 1,27 % |
| Falsos positivos en recitación correcta | `c16_l64`, umbrales `balanced` | 16 recitadores no vistos, 1.780 clips de estudio |
| Errores de consonante detectados | L2-KSU, mitad de test | 1.598 errores etiquetados por profesores (no se indica tasa de acierto) |

Los umbrales se ajustaron únicamente con material de desarrollo (157 hablantes) y los conjuntos de test se leyeron tras fijar el método. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- El modelo tiene 65 M de parámetros y está diseñado explícitamente para ejecutarse en el dispositivo, por lo que cabe en cualquier móvil, tableta u ordenador de consumo actual.
- En CPU se ejecuta mediante el motor exacto del SDK en Android, iOS, macOS, web, Windows y Linux.
- Ruta NPU opcional en móviles con Exynos 2500 o 2600 y Tensor G3, G4 o G5, activada tras un autotest en el propio teléfono; si falla, se mantiene la CPU.
- No se especifican requisitos de VRAM, GPU recomendadas, latencia ni throughput en la información disponible.
- Opciones de despliegue: exclusivamente el SDK de Quran Lab (`@quran-lab/tajweedformer` en JavaScript, y equivalentes en Kotlin, Swift y C). No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TajweedFormer V4 | 65 M | Cuatro contextos de streaming (`c16_l64` por defecto) | ASR de fonemas de recitación coránica | `quran-lab-npl-1.3` (other) | Solo vía SDK propietario; sin pesos en HF |
| Whisper (variantes pequeñas) | 39 M–244 M | Ventana fija de 30 s | ASR general multilingüe | MIT | Pesos abiertos en HF |
| Wav2Vec2 / XLS-R ajustados a árabe | 95 M–300 M+ | Ventana fija | ASR de árabe | MIT / Apache 2.0 según variante | Pesos abiertos en HF |

La comparación es aproximada: Whisper y Wav2Vec2 son ASR de texto, no de fonemas con marcas temporales ni detección de tajweed, y no ofrecen streaming nativo. No se dispone de datos de benchmarks comunes para comparar directamente el rendimiento.

## Limitaciones y advertencias

- La licencia `quran-lab-npl-1.3` es de tipo "other" y no se detalla en la información disponible; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- No se distribuyen pesos en Hugging Face: el modelo solo es accesible a través del SDK de Quran Lab, lo que impide su inspección, modificación o despliegue autónomo.
- El SDK no incluye scorer ni comparación con el versículo esperado; cualquier afirmación de error al usuario es responsabilidad de la aplicación que lo integra.
- El modelo solo cubre árabe en la lectura Hafs 'an 'Asim; no está entrenado para otras lecturas (qira'at) ni para árabe general.
- No se especifican sesgos conocidos ni tasas de alucinación en la información disponible; al no usar LM, el riesgo de "corrección" silenciosa es bajo, pero la salida puede contener errores de fonema en audio ruidoso.
- Los umbrales de calibración se ajustaron con 157 hablantes de desarrollo; el rendimiento en poblaciones muy distintas puede degradarse.
- La ruta NPU depende de modelos concretos de móvil y de un autotest; en otros dispositivos se usa CPU, con latencia no documentada.
- El tamaño del repo es de 0,1 GB y no contiene los pesos, solo la documentación y los assets.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Quran-Lab/tajweedformer-v4)
- [SDK de Quran Lab](https://sdk.quranlab.ai/go/hf-tajweedformer-v4)
- [Leaderboard de ASR coránico](https://huggingface.co/spaces/Quran-Lab/quranic-asr-leaderboard)
- [Película de lanzamiento en YouTube (árabe)](https://www.youtube.com/watch?v=134OkW4Bz-I)
- [Licencia (LICENSE)](https://huggingface.co/Quran-Lab/tajweedformer-v4/blob/main/LICENSE)
