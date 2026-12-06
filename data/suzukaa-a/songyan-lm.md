# Suzukaa-a/songyan-lm

## Resumen

songyan-lm es una colección de modelos de lenguaje ligeros orientados a la entrada de texto en chino mediante pinyin, desarrollados por Suzukaa-a como componente del teclado Songyan IME (Android e iOS) y del esquema Rime Songyan Pinyin. No se trata de un modelo conversacional de propósito general, sino de un conjunto de modelos neuronales de lenguaje (formato `.sylm`) y modelos de gramática de n-gramas de caracteres (formato `.sygr`) diseñados para ejecutarse íntegramente en el dispositivo, sin conexión y con un consumo de memoria muy reducido.

El paquete incluye tres modelos neuronales con 18M, 30M y 50M parámetros, cuantizados a INT4 mediante entrenamiento con cuantización (QAT-INT4 con grupos de 32), que ocupan entre 11,18 MB y 28,63 MB en disco. Se complementan con tres modelos de gramática de 2M, 6M y 12M de entradas de n-gramas de caracteres (1 a 4-gramas) con suavizado MKN y poda KL, de hasta 174,63 MB. El vocabulario del tokenizador híbrido es de 8.608 tokens y cubre CJK, inglés y pinyin mandarín.

La relevancia del proyecto reside en su enfoque de eficiencia extrema: consigue mejoras sustanciales de precisión en la conversión pinyin a hanzi (del 49,61% al 73,41% en top-1 bruto en el conjunto General) con modelos que caben en la memoria de una extensión de teclado móvil y con latencias compatibles con la escritura en tiempo real. La licencia es GPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de lenguaje "pinyin-aware" para reranking y generación restringida por pinyin (detalles de capas no disponibles); modelos de gramática de n-gramas de caracteres 1–4 con suavizado MKN y poda KL |
| Parametros totales | 18M, 30M y 50M (modelos neuronales); 2M, 6M y 12M de entradas (modelos de gramática) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con frases de 6 a 40 caracteres) |
| Tipos de cuantizacion | QAT-INT4 con grupos de 32 (g32) en los modelos `.sylm` |
| Idiomas soportados | Chino (zh) e inglés (en); tokenizador con pinyin mandarín |
| Licencia | GPL-3.0 |
| Formato de pesos | `.sylm` v2 (modelos neuronales) y `.sygr` v1 (gramáticas); runtime C++ propietario con `mmap` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los modelos neuronales `.sylm` más allá de describirlos como modelos de lenguaje neuronales "pinyin-aware", es decir, condicionados por la secuencia de pinyin de entrada para restringir la generación de candidatos en hanzi. El archivo `config.json` del repositorio contiene la configuración de arquitectura del modelo de 30M, pero su contenido no se ha proporcionado. Los modelos se distribuyen ya cuantizados a INT4 mediante QAT (entrenamiento consciente de cuantización) con granularidad de grupo de 32, lo que indica que la cuantización se aplicó durante el entrenamiento y no como paso posterior.

Los modelos de gramática `.sygr` son n-gramas de caracteres de orden 1 a 4 con suavizado MKN (Modified Kneser-Ney) y poda KL, con 2M, 6M y 12M de entradas respectivamente. Según la model card, tanto los modelos neuronales como las gramáticas se entrenaron sobre corpus públicos de chino e inglés. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La innovación técnica principal es el runtime C++ single-threaded con `mmap` que aprovecha las extensiones ARMv8.6-A `i8mm` y NEON FP16 para la atención, con retroceso automático a `sdot`/NEON en núcleos ARM64 más antiguos, y un modo de generación restringida por pinyin con búsqueda en haz (beam = 4) que en móvil se activa tras una pausa de tecleo de unos 100 ms.

## Capacidades

- Conversión de pinyin a hanzi (entrada de texto chino) con reranking de candidatos y generación neuronal restringida por pinyin.
- Reranking incremental por pulsación de tecla sobre candidatos del léxico (K=8).
- Generación de frases completas restringida por pinyin mediante búsqueda en haz con beam = 4 (modo "Gen", Tier-3).
- Modelado de gramática de caracteres para desambiguación contextual (partículas 的/地/得, pronombres 他/她/它).
- Soporte de entrada híbrida chino-inglés gracias al tokenizador de 8.608 tokens que cubre CJK, inglés y pinyin.
- Integración con `librime` mediante plugin, y con las apps Songyan IME para Android e iOS y Songyan Pinyin.
- Ejecución totalmente en el dispositivo, sin conexión y con huella de memoria reducida (desde 11,18 MB por modelo neuronal).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido; no es un modelo generativo de propósito general.

## Casos de uso

- Teclado chino en Android: integración del par `12m.sygr` + `30m_q4.sylm` en modo Balanced para reranking y generación tras pausa de tecleo, con 71,39% de top-1 bruto en el conjunto General y un coste de 18,12 MB para el modelo neuronal.
- Extensión de teclado en iOS: uso de los presets Off, Light o Balanced (no Aggressive) para respetar los límites de memoria de las extensiones de teclado, con el par `12m.sygr` + `18m_q4.sylm` como configuración ligera de 67,92% de top-1 bruto.
- Entrada pinyin en escritorio mediante `librime`: despliegue del preset Aggressive (`12m.sygr` + `50m_q4.sylm`) para maximizar precisión (73,41% top-1 bruto en General) sin restricciones de memoria móvil.
- Dispositivos con almacenamiento muy limitado: configuración compacta `2m.sygr` + `18m_q4.sylm` con 40,84 MB totales y 66,57% de top-1 bruto, adecuada para hardware antiguo o entornos embebidos.
- Corrección y desambiguación contextual de partículas y pronombres: el reranking con `.sygr` eleva la precisión normalizada de 53,56% a 77,75% en el conjunto General, útil en cualquier editor de texto chino que consuma `librime`.
- Sustitución de gramáticas estadísticas en distribuciones Rime existentes: el plugin de `librime` permite adoptar los `.sygr` como modelo de lenguaje sin cambiar el esquema de entrada.
- Investigación en modelos de lenguaje ultraligeros: los tres tamaños neuronales (18M/30M/50M) y las métricas por longitud de frase permiten estudiar el equilibrio entre tamaño, latencia y precisión en inferencia en dispositivo.

## Benchmarks y rendimiento

Precisión de frase completa (top-1 bruto / normalizado) con `librime` + `songyan-pinyin`, léxico estándar y `max_sentences = 8`:

| Configuracion | General (n=1.038) | Everyday (n=246) | Recent (n=60) |
|---|---|---|---|
| Solo léxico (Off) | 49,61% / 53,56% | 50,00% / 64,63% | 30,00% / 38,33% |
| Light: `12m.sygr` + `18m_q4.sylm` (rerank) | 67,92% / 72,45% | 67,89% / 84,15% | 71,67% / 83,33% |
| Balanced: `12m.sygr` + `30m_q4.sylm` (rerank + gen) | 71,39% / 76,30% | 70,73% / 86,59% | 68,33% / 80,00% |
| Aggressive: `12m.sygr` + `50m_q4.sylm` (rerank + gen) | 73,41% / 77,75% | 73,17% / 88,62% | 70,00% / 81,67% |

Generación neuronal autónoma sin léxico ni `.sygr` (beam = 4):

| Modelo | Tamano | General | Everyday | Recent |
|---|---|---|---|---|
| `18m_q4.sylm` | 11,18 MB | 57,80% / 62,43% | 60,98% / 73,58% | 35,00% / 40,00% |
| `30m_q4.sylm` | 18,12 MB | 63,97% / 68,21% | 62,60% / 77,64% | 55,00% / 63,33% |
| `50m_q4.sylm` | 28,63 MB | 67,24% / 70,81% | 70,73% / 86,99% | 70,00% / 78,33% |

Precisión por longitud de frase (General, top-1 bruto):

| Preset | 6–8 car. | 9–14 car. | 15–20 car. | 21–30 car. | 31–40 car. |
|---|---|---|---|---|---|
| Light | 80,7% | 72,8% | 68,8% | 65,4% | 58,6% |
| Balanced | 81,9% | 72,8% | 72,1% | 68,8% | 68,0% |
| Aggressive | 83,1% | 74,2% | 73,2% | 73,4% | 68,0% |

La model card reporta además latencia y memoria del runtime C++ single-threaded en un núcleo de Apple M3 Max (ARMv8.6-A `i8mm` + NEON FP16), pero los valores concretos de latencia p50/p95 quedaron truncados en la información disponible.

## Requisitos de hardware

- Memoria: los modelos neuronales ocupan entre 11,18 MB (18M) y 28,63 MB (50M) en disco y se cargan con `mmap`, por lo que la huella en RAM es del orden de decenas de MB; las gramáticas van de 29,66 MB a 174,63 MB.
- Cabe holgadamente en cualquier GPU de consumo e incluso en teléfonos móviles; no requiere GPU dedicada. El runtime de referencia es CPU single-threaded.
- CPU recomendadas: ARMv8.6-A con `i8mm` y NEON FP16 (por ejemplo, Apple M3 Max, usado en las mediciones); en ARM64 anteriores se usa la ruta `sdot`/NEON.
- Despliegue: runtime C++ propietario incluido en el repositorio de código, plugin para `librime`, y apps Songyan IME (Android/iOS) y Songyan Pinyin. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que los formatos `.sylm`/`.sygr` son específicos del proyecto.
- Latencia: la generación en móvil se activa tras una pausa de tecleo de ~100 ms para no penalizar las pulsaciones activas; los valores numéricos de latencia p50/p95 no están disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| songyan-lm (este) | 18M / 30M / 50M + gramáticas 2M–12M | no disponible | LM pinyin-a-hanzi en dispositivo | GPL-3.0 | Hugging Face + GitHub |
| Gramáticas Rime estándar (p. ej. `librime` octagram) | n-gramas estadísticos | n/a | Modelo de lenguaje para IME | BSD/GPL según distribución | Amplia |
| Modelos neuronales de IME comerciales (p. ej. Gboard, Sogou) | no disponible | no disponible | LM en dispositivo propietario | Propietaria | Solo en producto |

No se dispone de datos públicos de benchmarks de alternativas comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa directa.

## Limitaciones y advertencias

- Modelo especializado en entrada de texto chino por pinyin; no es apto para generación de texto libre, código, matemáticas ni tareas conversacionales.
- Idiomas limitados a chino e inglés; no hay soporte declarado de otras lenguas.
- Riesgo de alucinación léxica: la generación restringida por pinyin puede producir hanzi válidos fonéticamente pero incorrectos semánticamente, especialmente en frases largas (precisión cae al 58,6% en 31–40 caracteres en el preset Light).
- El rendimiento en el conjunto "Recent" es notablemente inferior al de "General" en varios presets, lo que sugiere menor robustez ante expresiones novedosas.
- Licencia GPL-3.0: su integración en productos propietarios exige liberar el código derivado; verificar compatibilidad antes de uso comercial.
- Los formatos `.sylm` y `.sygr` requieren el runtime C++ del proyecto; no son compatibles con ecosistemas estándar de inferencia (transformers, GGUF).
- En iOS no se ofrece el preset Aggressive por límites de memoria de las extensiones de teclado.
- La información de arquitectura interna, contexto máximo y datos de entrenamiento no está publicada, lo que dificulta la auditoría técnica.
- El repositorio tiene 71 descargas y 0 likes en el momento de la consulta, con fecha de creación futura (2026-11-30) según los metadatos, lo que conviene tratar con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/Suzukaa-a/songyan-lm
- Código fuente, runtime C++ y plugin de Rime: https://github.com/Suzukaa-a/songyan-lm
- Esquema de entrada Rime Songyan Pinyin: https://github.com/Suzukaa-a/songyan-pinyin
- Songyan IME para Android: https://github.com/Suzukaa-a/songyan-android
- Songyan IME para iOS: https://github.com/Suzukaa-a/songyan-ios
