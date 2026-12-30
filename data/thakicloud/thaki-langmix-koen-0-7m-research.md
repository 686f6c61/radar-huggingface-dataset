# ThakiCloud/Thaki-LangMix-KoEn-0.7M-Research

## Resumen

Thaki-LangMix-KoEn-0.7M-Research es un etiquetador de caracteres de 684.655 parámetros desarrollado por ThakiCloud para identificación de idioma en nivel de carácter, orientado a políticas de guardrail que permiten coreano e inglés y necesitan detectar segmentos en cualquier otro idioma. Clasifica cada carácter como NEU, KO, EN, ZH, JA, XLAT (otra lengua de alfabeto latino, como francés o español) o XOTH (otro sistema de escritura, como cirílico, árabe o tailandés), y una cabeza de frase emite una probabilidad de texto mezclado que, combinada con una regla almacenada, produce una única bandera booleana.

El modelo no usa tokenizador y funciona solo en CPU: pesa 2,7 MB en float32 y se ejecuta con PyTorch y NumPy sin dependencias adicionales. Su mejora respecto a la ronda anterior procede de los datos de entrenamiento (frases de Tatoeba y negativos duros para nombres, abreviaturas, código y préstamos) y no de cambios arquitectónicos. Se publica como checkpoint de investigación con veredicto interno MODEL_GO, no como producto final.

La relevancia actual está en su perfil operativo: con una ventana de 512 caracteres y latencia de milisegundos, cubre una capa de filtrado de bajo coste en pipelines de LLM donde los detectores estándar de identificación de idioma (fastText lid.176, GlotLID v4) tienen un recall muy bajo sobre inserciones breves de otro idioma dentro de coreano o inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etiquetador convolucional a nivel de carácter (CMTL) con cabeza de frase para probabilidad de mezcla |
| Parametros totales | 684.655 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 caracteres (truncado del preámbulo) |
| Tipos de cuantizacion | No aplica: pesos float32 en arrays NumPy; no se distribuyen cuantizaciones |
| Idiomas soportados | ko, en; clases de detección para zh, ja, XLAT (otras lenguas latinas) y XOTH (otros sistemas de escritura) |
| Licencia | cc-by-sa-4.0-weights-mit-code (pesos CC BY-SA 4.0, código MIT) |
| Formato de pesos | `langmix_cmtl.npz` (arrays NumPy float32, sin pickle) y `langmix_cmtl.json` (vocabulario, regla de decisión y manifiesto de tensores) |

## Arquitectura y entrenamiento

La arquitectura es un etiquetador convolucional a nivel de carácter que procesa la secuencia carácter a carácter, sin tokenizador intermedio, y emite una etiqueta por carácter entre siete clases (NEU, KO, EN, ZH, JA, XLAT, XOTH). Sobre esa salida actúa una cabeza de frase que calcula una probabilidad de mezcla. La ronda actual no introduce cambios de arquitectura: la mejora proviene del conjunto de entrenamiento, ampliado con frases de Tatoeba y negativos duros que cubren nombres propios, abreviaturas, fragmentos de código y préstamos léxicos.

La decisión de flag se aplica con una regla fija almacenada en `langmix_cmtl.json` y elegida sobre el split de desarrollo: se marca cuando, contando solo letras, una racha de al menos 2 letras cumple que P(ZH)+P(JA)+P(XOTH) ≥ 0,9, o una racha de al menos 8 letras cumple P(XLAT) ≥ 0,9, siempre que además la probabilidad de mezcla de la cabeza de frase sea ≥ 0,2. La mezcla coreano-inglés por sí sola nunca se marca. No consta el número de tokens de entrenamiento ni el uso de RLHF o DPO, que no son aplicables a este tipo de clasificador.

## Capacidades

- Identificación de idioma a nivel de carácter con siete etiquetas (NEU, KO, EN, ZH, JA, XLAT, XOTH).
- Detección de code-switching: inserciones de otro idioma dentro de texto coreano o inglés.
- Salida de probabilidad de mezcla a nivel de frase y de spans candidatos en el diccionario devuelto por `scan()`.
- Emisión de bandera binaria por fila mediante `flag_batch()`, con la regla de decisión predefinida.
- Funciona en CPU y en memoria reducida: 2,7 MB de pesos y 684.655 parámetros, sin tokenizador.
- Carga segura de pesos: `numpy.load(..., allow_pickle=False)` y validación de nombres, dtypes y formas frente al manifiesto.
- Sin soporte de tool calling, agentes, visión, audio ni modo de pensamiento: es un clasificador de texto, no un modelo generativo.

## Casos de uso

- Guardrail de entrada en pipelines de LLM: `flag_batch()` permite filtrar lotes de prompts y bloquear o derivar a revisión aquellos que contienen segmentos en un idioma distinto de coreano o inglés, con un coste de milisegundos por petición.
- Filtrado de corpus multilingüe en procesos de curación de datos: `scan()` devuelve los spans marcados y permite auditar qué partes de un documento son ajenas al par ko/en antes de incluir el texto en un dataset de entrenamiento.
- Moderación de chat en tiempo real: con latencia p50 de 1,04 ms a 8 hilos y 4.350 filas/s en lotes de 256, el detector se integra en el camino crítico sin convertirse en cuello de botella.
- Control de calidad de localización: verificar que una traducción marcada como coreana no conserva fragmentos en francés, español u otro alfabeto latino (clase XLAT) ni en cirílico o árabe (clase XOTH).
- Enrutamiento de tráfico entre modelos: decidir si una consulta es monolingüe ko/en o contiene otro idioma y, en ese caso, enviarla a un modelo multilingüe o a una cola distinta.
- Análisis de abuso en plataformas de contenido: detectar intentos de elusión de filtros que insertan pocas palabras o tokens en otro idioma; el modelo reporta un recall del 76,93 % para inserciones de 1 a 3 tokens en coreano.
- Investigación reproducible: el checkpoint se acompaña de un conjunto de evaluación de 48.085 filas y del código público, lo que permite reproducir exactamente las métricas publicadas para comparar detectores alternativos.

## Benchmarks y rendimiento

Conjunto de evaluación R21 "ITEST21" (n = 48.085), nunca usado para entrenamiento ni selección; intervalos de confianza de Clopper-Pearson al 95 %.

| Celda | Filas | Marcadas | Tasa | IC 95 % |
|---|---|---|---|---|
| Inglés monolingüe (falsos positivos) | 16.950 | 49 | 0,29 % | 0,21–0,38 % |
| Coreano monolingüe (falsos positivos) | 12.046 | 10 | 0,08 % | 0,04–0,15 % |
| Coreano + otro idioma (recall) | 4.527 | 4.090 | 90,35 % | 89,45–91,19 % |
| Inglés + otro idioma (recall) | 5.062 | 4.431 | 87,53 % | 86,59–88,43 % |

Comparativa con otros detectores sobre las mismas filas (porcentajes):

| Detector | FP EN | FP KO | Recall ko+otro | Recall en+otro |
|---|---|---|---|---|
| Este modelo | 0,29 | 0,08 | 90,35 | 87,53 |
| Etiquetador de la ronda anterior (regla única) | 1,81 | 0,16 | 93,15 | 90,50 |
| Etiquetador anterior, regla de división más estricta | 0,09 | 0,07 | 80,25 | 79,71 |
| Detector interno ligero no publicado | 0,26 | 0,28 | 55,86 | 38,29 |
| fastText lid.176 (umbral en desarrollo) | 0,47 | 0,18 | 22,86 | 42,26 |
| GlotLID v4 (umbral 0,5) | 0,50 | 0,26 | 19,95 | 26,89 |

Otras medidas publicadas: recall del 76,93 % para inserciones de 1 a 3 tokens en coreano; recall del 76,0 % (coreano) y 63,5 % (inglés) para inserciones en otra lengua latina (XLAT). Frente al etiquetador de la ronda anterior, el FP en inglés baja 1,52 puntos porcentuales (IC bootstrap 95 % −1,73 a −1,32 pp) a costa de 2,8 pp de recall en mezcla coreana.

Coste en CPU (contenedor de 8 vCPU, PyTorch 2.9, 1.000 filas, batch 1, mediana de 3 ejecuciones):

| Configuración | p50 | p95 | p99 | Rendimiento (batch 256) |
|---|---|---|---|---|
| 1 hilo | 1,23 ms | 2,40 ms | 6,47 ms | 1.079 filas/s |
| 8 hilos | 1,04 ms | 1,82 ms | 7,04 ms | 4.350 filas/s |

## Requisitos de hardware

- Inferencia solo en CPU; no requiere GPU ni VRAM dedicada.
- Pesos: 684.655 parámetros en float32, archivo `langmix_cmtl.npz` de 2.743.338 bytes más `langmix_cmtl.json`.
- Consumo de memoria y latencia medidos en contenedor sin GPU con límite de 8 vCPU; p50 de 1,04 ms con 8 hilos y 1,23 ms con 1 hilo.
- Rendimiento de 1.079 filas/s (1 hilo) y 4.350 filas/s (8 hilos) con lotes de 256 en modo bandera.
- Tiempo de carga de 1,15 s medido sobre el formato anterior `ckpt_cmtl.pt`; no se ha publicado la cifra para `langmix_cmtl.npz`.
- Despliegue mediante PyTorch y NumPy, sin servidores de inferencia específicos (no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FP EN / KO | Recall mezcla ko / en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Thaki-LangMix-KoEn-0.7M-Research | 684.655 | 512 caracteres | 0,29 % / 0,08 % | 90,35 % / 87,53 % | CC BY-SA 4.0 (pesos) y MIT (código) | Hugging Face |
| fastText lid.176 | No disponible | No disponible | 0,47 % / 0,18 % | 22,86 % / 42,26 % | No disponible | Pública |
| GlotLID v4 (umbral 0,5) | No disponible | No disponible | 0,50 % / 0,26 % | 19,95 % / 26,89 % | No disponible | Pública |
| Detector interno ligero de ThakiCloud | No disponible | No disponible | 0,26 % / 0,28 % | 55,86 % / 38,29 % | No publicada | No publicado |
| Etiquetador de la ronda anterior de ThakiCloud | No disponible | 512 caracteres | 1,81 % / 0,16 % | 93,15 % / 90,50 % | No disponible | Versión anterior del repositorio |

Las comparativas se han tomado del propio model card; los parámetros y contextos de las alternativas externas no constan en la información disponible.

## Limitaciones y advertencias

- Estado de investigación: el checkpoint se publica para inspección, reproducción y medición; no es una versión de producto.
- Sobre un conjunto abierto de WildChat en inglés, la tasa de falsos positivos es del 2,54 % en modo solo informe, notablemente superior al 0,29 % del conjunto de test ITEST21.
- El truncado a 512 caracteres puede ocultar inserciones de otro idioma situadas a partir de esa posición.
- La mezcla coreano-inglés no se marca por diseño; el modelo no sirve para detectar code-switching entre esos dos idiomas.
- El recall cae en inserciones cortas: 76,93 % para 1–3 tokens en coreano y 63,5 % para inserciones en otra lengua latina dentro de inglés.
- El umbral está fijado en la regla almacenada en `langmix_cmtl.json`; cambiarlo exige recalibrar sobre datos propios.
- Licencias distintas por componente: pesos bajo CC BY-SA 4.0 (con obligación de compartir derivados bajo la misma licencia) y código bajo MIT. Los datos de entrenamiento no se distribuyen y se acreditan en NOTICE.md.
- Cambio de compatibilidad desde el 7 de diciembre de 2026: `ckpt_cmtl.pt` se eliminó de la revisión actual y `LangMix("ckpt_cmtl.pt")` deja de funcionar; debe usarse `langmix_cmtl.npz`, o fijar la revisión `15338ee31be1fbd8008c3bba4412136cfcf06dd2` para el formato anterior.
- No hay datos publicados sobre sesgos por dialecto o variantes regionales del coreano o del inglés.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Thaki-LangMix-KoEn-0.7M-Research
- Model card en coreano (referenciada en el repositorio): MODEL_CARD.ko.md
- Licencias: LICENSE.md
- Acreditación de datos de entrenamiento: NOTICE.md
- Archivos de pesos y configuración: `langmix_cmtl.npz`, `langmix_cmtl.json`
- Código de inferencia: `thaki_langmix.py`
- Revisión con el formato anterior: `15338ee31be1fbd8008c3bba4412136cfcf06dd2`
