# reezex00001/Drama-3-KoEn-Final7625-GGUF

## Resumen

Drama 3 KoEn Final7625 es una derivación no oficial del modelo de síntesis de voz Drama 3 de Fish Audio, publicada por el usuario reezex00001 en Hugging Face. Se trata de un modelo de text-to-speech con arquitectura de mezcla de expertos (MoE) que conserva 7.625 de los 10.240 expertos de texto originales distribuidos en 40 capas, seleccionados mediante análisis de enrutamiento observado durante la generación de voz en coreano e inglés. El resultado se distribuye en formato GGUF cuantizado Q4_K, con un tamaño de archivo de 16,14 GB frente a los 20,79 GB del Q4_K original, lo que supone una reducción del 22,36%.

El modelo está orientado a la síntesis de voz en coreano, con capacidad secundaria para inglés, y está pensado para ejecución local en hardware de consumo. El autor verificó su funcionamiento en un Mac con 24 GB de memoria unificada y backend Metal. No se trata de un fine-tune nuevo, sino de una poda selectiva de expertos sobre los pesos finales de Drama 3, sin reentrenamiento ni re-cuantización de los bloques Q4_K conservados.

La relevancia de esta ficha radica en que ilustra una técnica emergente de compresión de modelos MoE mediante poda guiada por enrutamiento, aplicada a un modelo de voz de 27.542.942.737 parámetros totales. El modelo requiere un motor de inferencia parcheado (speech.cpp) para funcionar, lo que lo aleja de los flujos estándar de GGUF y condiciona su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, orientada a text-to-speech |
| Parametros totales | 27.542.942.737 (según safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (16,14 GB) y Q3_K + iMatrix (12,95 GB, experimental) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Fish Audio Community License 1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Drama 3 de Fish Audio emplea una arquitectura de mezcla de expertos con 40 capas y 10.240 expertos de texto en total. Esta derivación conserva 7.625 expertos (74,5%), manteniendo las capas 0, 1, 2 y 36 con los 256 expertos íntegros y aplicando presupuestos de retención variables en el resto, documentados en el archivo `selection.json`. La selección se realizó a partir de la masa de enrutamiento observada durante aproximadamente 23 minutos de generación de voz en coreano e inglés, con una tasa de preservación media del 98,7% y un mínimo del 95,5% en la peor capa.

No se realizó ningún reentrenamiento ni ajuste fino: los bloques Q4_K de los expertos conservados se copiaron tal cual desde la conversión GGUF del modelo final de Drama 3, publicada por tunjayoff. La variante Q3_K + iMatrix, de carácter experimental, mantiene los mismos 7.625 identificadores de experto pero recuantiza los tensores FP8 originales usando estadísticas de calibración por experto recogidas durante la síntesis bilingüe. El modelo requiere un motor speech.cpp parcheado que soporte el metadato `drama3.text.num_experts_per_layer`, ya que el número de expertos varía por capa.

## Capacidades

- Síntesis de voz (text-to-speech) en coreano e inglés, con prioridad declarada para el coreano.
- Generación de voz para diálogos, podcasts y locución de textos largos.
- Conservación de identidad de hablante mediante referencias de voz (el repositorio no incluye los archivos de referencia utilizados por el autor).
- Generación multi-turno y multi-hablante en el contexto de un mismo guion o conversación.
- Ejecución local en hardware de consumo con backend Metal en macOS.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni visión; el modelo es específicamente de voz.

## Casos de uso

- Locución de podcasts y audiolibros en coreano: el modelo está optimizado para lectura de guiones largos y conserva coherencia prosódica en pasajes extensos, lo que permite generar episodios completos por lotes sin intervención manual.
- Doblaje de contenido audiovisual coreano-inglés: al soportar ambos idiomas, puede emplearse para generar pistas de voz alternativas en un mismo flujo de producción, manteniendo un timbre consistente entre idiomas.
- Prototipado de asistentes de voz en local: gracias a su tamaño reducido (16,14 GB en Q4_K) cabe en un Mac de 24 GB de memoria unificada, lo que permite iterar sobre guiones y voces sin depender de servicios en la nube.
- Generación de voces para videojuegos indie: la poda selectiva reduce el coste de almacenamiento y permite empaquetar el modelo en la build del juego para síntesis en tiempo de ejecución en equipos de gama alta.
- Investigación en compresión de MoE: el repositorio incluye scripts de selección, estadísticas de enrutamiento y datos de validación que permiten reproducir y auditar el proceso de poda, útil para estudiar técnicas de pruning guiado por routing.
- Evaluación comparativa de cuantizaciones TTS: las variantes Q4_K y Q3_K + iMatrix permiten medir el impacto de la cuantización en la tasa de error de caracteres (CER) sobre el mismo conjunto de prueba, con resultados documentados de 4,52% y 4,09% respectivamente en una evaluación de semilla única.

## Benchmarks y rendimiento

El autor publica resultados de evaluación interna, no comparables con benchmarks estándar de la comunidad. Se presentan a continuación tal como aparecen en la model card.

| Prueba | Modelo previo (Hybrid7500) | Final7625 Q4_K |
|---|---:|---:|
| CER coreano (17 segmentos, Qwen3-ASR) | 12,6% | 4,3% |
| Tiempo de generación de voz en la prueba | 465 s | 232 s |
| Generación sin colapso de silencio en hablante B (3 intentos) | 0/3 | 3/3 |

| Prueba adicional (semilla única, guion Tesla+brain) | Q4_K | Q3_K simple | Q3_K + iMatrix |
|---|---:|---:|---:|
| CER | 4,52% | 5,70% | 4,09% |
| Segmentos con CER > 15% | 1 | 3 | 1 |

Estos datos proceden de pruebas locales pequeñas, con una sola semilla y sin comparación directa contra el modelo original completo de Drama 3. No deben interpretarse como evidencia de superioridad general.

## Requisitos de hardware

- VRAM/memoria estimada: 16,14 GB en disco para Q4_K y 12,95 GB para Q3_K + iMatrix; el consumo en ejecución no se ha publicado y no equivale a la reducción de tamaño en disco.
- GPU recomendadas: no disponible. El autor solo documenta ejecución en un Mac con 24 GB de memoria unificada y backend Metal.
- Cabe en GPU de consumo: no confirmado. Por tamaño de archivo, un Q4_K de 16,14 GB podría caber en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090), pero no hay validación publicada en esas plataformas.
- Opciones de despliegue: exclusivamente speech.cpp v0.11.2 con el parche `drama3-speechcpp-fast.patch` (obligatorio) y, para Q3_K, además el parche `q3k-loader.patch`. No es compatible con llama.cpp, Ollama, vLLM ni TGI sin modificaciones.
- Latencia y throughput: no disponible de forma general. En la prueba interna del autor, la generación de un conjunto de voz tardó 232 segundos en un Mac de 24 GB, sin especificar la duración del audio generado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Drama 3 KoEn Final7625 (este) | 27,5 B totales, 7.625/10.240 expertos | no disponible | ko, en | Fish Audio Community 1.0 | GGUF Q4_K / Q3_K |
| Drama 3 (fishaudio/drama-3) | 27,5 B totales, 10.240 expertos | no disponible | ko, en y otros | Fish Audio Community 1.0 | safetensors / GGUF |
| Drama 3 final Q4_K (tunjayoff) | 27,5 B totales, 10.240 expertos | no disponible | ko, en y otros | Fish Audio Community 1.0 | GGUF Q4_K (20,79 GB) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de información sobre alternativas TTS de tamaño y arquitectura comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: no está respaldado por Fish Audio y puede divergir del comportamiento del modelo original.
- Requiere un motor parcheado: no funciona en ejecutadores GGUF estándar ni en speech.cpp sin el parche obligatorio; la variante Q3_K necesita un segundo parche adicional.
- Evaluación limitada: los resultados de CER provienen de pruebas locales pequeñas, con una sola semilla y sin comparación contra el modelo completo, por lo que no garantizan mejoras generales de calidad.
- Riesgo de alucinación y artefactos de voz: no se documentan tasas de error en textos fuera del dominio de prueba; el colapso de silencio se observó en el modelo previo y solo semitigó en la prueba del autor.
- Idiomas: soporte declarado de coreano e inglés; no se garantiza calidad en otros idiomas.
- Licencia restrictiva: la Fish Audio Community License 1.0 impone condiciones adicionales para uso comercial y para ofrecer generación de voz como servicio externo; es necesario revisar el texto original.
- Consentimiento de voz: el uso de voces de terceros requiere autorización expresa; el autor no publica las referencias de voz ni los guiones utilizados.
- Sin datos de contexto ni de parámetros activos: no es posible estimar el coste computacional por token de audio a partir de la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reezex00001/Drama-3-KoEn-Final7625-GGUF
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Licencia: https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE
- Conversión GGUF de referencia: https://huggingface.co/tunjayoff/Drama-3-final-Q4_K-GGUF
- Motor speech.cpp v0.11.2: https://github.com/nyosegawa/speech.cpp/releases/tag/v0.11.2
- Origen del parche fast: https://huggingface.co/StudioYebisu-ship-it/Drama-3-Japanese-speech-cpp-gguf/blob/main/drama3-speechcpp-fast.patch
