# ThakiCloud/Thaki-LangMix-KoEn-0.7M-Research

## Resumen

Thaki-LangMix-KoEn-0.7M-Research es un clasificador de identificación de idioma a nivel de carácter desarrollado por ThakiCloud. Con 684.655 parámetros (aproximadamente 0,7 millones) y 2,7 MB de pesos en float32, su función es determinar si un texto que debería contener solo coreano e inglés incluye segmentos en otro idioma, una tarea típica de guardarraíles (guardrails) en sistemas LLM. Etiqueta cada carácter como NEU, KO, EN, ZH, JA, XLAT (otra lengua de alfabeto latino como francés o español) o XOTH (otro sistema de escritura como cirílico, árabe o tailandés), y una cabeza a nivel de frase produce una probabilidad de mezcla.

El modelo está pensado para políticas que permiten coreano e inglés y necesitan detectar intrusiones de terceros idiomas. Se distribuye como checkpoint de investigación (no como producto) con estado interno "MODEL_GO" tras superar las puertas preregistradas de la ronda R21. Su relevancia radica en que mejora sustancialmente los falsos positivos en inglés respecto a su ronda anterior (de 1,81% a 0,29%) manteniendo una recall superior al 87% en textos mixtos, todo ello con inferencia exclusiva en CPU y sin tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tagger convolucional a nivel de carácter con cabeza de frase (CMTL) |
| Parametros totales | 684.655 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 caracteres (truncado a los primeros 512) |
| Tipos de cuantizacion | float32 (pesos en numpy .npz); no se documentan otras |
| Idiomas soportados | Coreano (ko), inglés (en); detección de ZH, JA, XLAT, XOTH |
| Licencia | CC BY-SA 4.0 para pesos, MIT para código |
| Formato de pesos | NPZ (numpy float32, sin pickle); JSON con vocabulario y regla de decisión |

## Arquitectura y entrenamiento

El modelo es un tagger convolucional a nivel de carácter (character-level) que procesa el texto sin tokenizador y asigna una etiqueta a cada carácter entre siete clases (NEU, KO, EN, ZH, JA, XLAT, XOTH). Sobre esa salida por carácter, una cabeza a nivel de frase (sentence head) calcula la probabilidad de que la frase sea mixta. La decisión final se toma con una regla almacenada en `langmix_cmtl.json`, elegida sobre el split de desarrollo: se marca cuando, contando solo letras, una secuencia de al menos 2 letras tiene P(ZH)+P(JA)+P(XOTH) ≥ 0,9, o una secuencia de al menos 8 letras tiene P(XLAT) ≥ 0,9, y además la probabilidad de mezcla de la cabeza de frase es ≥ 0,2. La mezcla coreano+inglés por sí sola no se marca.

La mejora respecto a la ronda anterior provino de los datos de entrenamiento, no de cambios arquitectónicos: se añadieron frases de Tatoeba y negativos duros para nombres propios, abreviaturas, código y préstamos léxicos. Según la model card, el mismo tagger convolucional entrenado con estos datos redujo los falsos positivos en inglés de 1,81% a 0,23%, mientras que la cabeza de frase protege principalmente la recall. No se documenta en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Identificación de idioma a nivel de carácter con siete etiquetas (NEU, KO, EN, ZH, JA, XLAT, XOTH).
- Detección de code-switching y de segmentos en idiomas distintos del coreano y el inglés.
- Cálculo de probabilidad de frase mixta mediante cabeza de frase.
- Regla de decisión configurable y almacenada en JSON para convertir etiquetas en un flag binario.
- Procesamiento por lotes (`flag_batch`) y escaneo con spans devueltos.
- Inferencia exclusiva en CPU sin tokenizador, con dependencias mínimas (torch y numpy).
- Truncado automático de entradas a 512 caracteres.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; no es un modelo generativo.

## Casos de uso

- Guardarraíl de entrada en asistentes LLM coreano-inglés: el modelo se ejecuta antes del LLM para marcar prompts que contengan segmentos en otros idiomas (chino, japonés, cirílico, etc.) y aplicar la política correspondiente, con latencia de ~1 ms por fila en CPU.
- Filtrado de contenido en plataformas de chat: integrado en el pipeline de moderación, detecta inserciones de terceros idiomas en mensajes predominantemente coreanos o ingleses con una recall superior al 87%.
- Control de calidad de datasets de entrenamiento: se usa para auditar corpus supuestamente monolingües o bilingües ko/en y localizar filas contaminadas con otros idiomas antes de entrenar.
- Enrutamiento lingüístico en sistemas multiidioma: el flag y los spans permiten decidir si un mensaje debe ir a un pipeline específico de otro idioma o rechazarse.
- Detección de ataques de inyección de prompt en otro idioma: al marcar segmentos en idiomas no permitidos, ayuda a bloquear intentos de jailbreak que aprovechan cambios de idioma.
- Análisis de code-switching en investigación sociolingüística: los spans por carácter permiten estudiar patrones de mezcla coreano-inglés y de inserción de lenguas latinas (XLAT) en corpus reales.
- Monitorización en producción con bajo coste: con ~4.350 filas/s en 8 hilos y ~486 MB de memoria residente, puede desplegarse como microservicio CPU junto a otros componentes sin GPU.

## Benchmarks y rendimiento

Resultados en el conjunto de test R21 "ITEST21" (n = 48.085, nunca usado para entrenamiento ni selección). Tasas a nivel de fila con intervalos de confianza Clopper-Pearson al 95%.

| Celda | Filas | Marcadas | Tasa | IC 95% |
|---|---|---|---|---|
| Inglés monolingüe (falsos positivos) | 16.950 | 49 | 0,29% | 0,21–0,38% |
| Coreano monolingüe (falsos positivos) | 12.046 | 10 | 0,08% | 0,04–0,15% |
| Coreano + otro idioma (recall) | 4.527 | 4.090 | 90,35% | 89,45–91,19% |
| Inglés + otro idioma (recall) | 5.062 | 4.431 | 87,53% | 86,59–88,43% |

Comparativa en las mismas filas (FP EN / FP KO, recall KO-mix / EN-mix, en %):

| Detector | FP EN | FP KO | Recall KO-mix | Recall EN-mix |
|---|---|---|---|---|
| Este modelo | 0,29 | 0,08 | 90,35 | 87,53 |
| Tagger de la ronda anterior (regla única) | 1,81 | 0,16 | 93,15 | 90,50 |
| Tagger anterior, regla de split más estricta | 0,09 | 0,07 | 80,25 | 79,71 |
| Detector ligero interno (no publicado) | 0,26 | 0,28 | 55,86 | 38,29 |
| fastText lid.176 (umbral en desarrollo) | 0,47 | 0,18 | 22,86 | 42,26 |
| GlotLID v4 (umbral 0,5) | 0,50 | 0,26 | 19,95 | 26,89 |

Datos adicionales: recall del 76,93% para inserciones de 1–3 tokens en coreano; recall del 76,0% (coreano) y 63,5% (inglés) para inserciones de otras lenguas latinas (XLAT). Frente al tagger de la ronda anterior, los falsos positivos en inglés cayeron 1,52 puntos porcentuales (IC bootstrap por clúster −1,73 a −1,32 pp) y la recall mixta en coreano bajó 2,8 pp. Frente al detector ligero interno, los falsos positivos en inglés son equivalentes (IC de la diferencia −0,08 a +0,14 pp) y la recall mixta es 34,5 pp (KO) y 49,2 pp (EN) superior.

Coste en CPU (contenedor de 8 vCPU, PyTorch 2.9, 1.000 filas, batch 1, mediana de 3 ejecuciones):

| Configuración | p50 | p95 | p99 | Throughput (batch 256) |
|---|---|---|---|---|
| 1 hilo | 1,23 ms | 2,40 ms | 6,47 ms | 1.079 filas/s |
| 8 hilos | 1,04 ms | 1,82 ms | 7,04 ms | 4.350 filas/s |

Tamaño del checkpoint: 2.839.835 bytes. Tiempo de carga: ~1,15 s. Memoria residente añadida: ~486 MB con 1 hilo y ~482 MB con 8 hilos.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia exclusiva en CPU. Memoria residente adicional de ~486 MB (importación de torch + carga + ejecución).
- GPU recomendadas: no aplica; el modelo no está pensado para GPU.
- Cabe en cualquier CPU consumer; con 1 hilo ofrece ~1.079 filas/s y con 8 hilos ~4.350 filas/s.
- Opciones de despliegue: Python con `torch` y `numpy` (únicas dependencias), mediante `huggingface_hub` para descargar `langmix_cmtl.npz`, `langmix_cmtl.json` y `thaki_langmix.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50 de 1,04–1,23 ms por fila, p95 de 1,82–2,40 ms, p99 de 6,47–7,04 ms según hilos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FP EN | Recall KO-mix | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Thaki-LangMix-KoEn-0.7M-Research | 684.655 | 512 caracteres | 0,29% | 90,35% | CC BY-SA 4.0 (pesos) / MIT (código) | Público en HF |
| Tagger ronda anterior (ThakiCloud) | no disponible | no disponible | 1,81% | 93,15% | no disponible | No publicado como modelo independiente |
| fastText lid.176 | no disponible | no disponible | 0,47% | 22,86% | no disponible | Público |
| GlotLID v4 | no disponible | no disponible | 0,50% | 19,95% | no disponible | Público |

Frente a los detectores generalistas (fastText lid.176, GlotLID v4), este modelo sacrifica cobertura multilingüe amplia a cambio de una recall muy superior en mezclas coreano-inglés con otros idiomas (más de 60 pp de diferencia) y falsos positivos comparables o menores en inglés y coreano.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un producto; el propio autor indica que debe leerse la sección de limitaciones antes de usarlo.
- En un conjunto WildChat en inglés ya abierto, la tasa de falsos positivos es del 2,54% (solo informe), muy superior al 0,29% del test ITEST21.
- La recall para inserciones cortas (1–3 tokens) en coreano es del 76,93%, y para otras lenguas latinas del 76,0% en coreano y 63,5% en inglés.
- Las entradas de más de 512 caracteres se truncan a los primeros 512, lo que puede perder segmentos en otro idioma situados al final del texto.
- La mezcla coreano+inglés por sí sola no se marca; el modelo está especializado en detectar terceros idiomas dentro de textos ko/en, no en identificar el idioma dominante.
- Licencias distintas por componente: pesos CC BY-SA 4.0 (con obligación de compartir bajo la misma licencia y atribución) y código MIT. Los datos de entrenamiento se acreditan en NOTICE.md y no se incluyen.
- Cambio de compatibilidad (2026-12-07): `LangMix("ckpt_cmtl.pt")` ya no funciona porque el archivo pickle fue eliminado de la revisión actual; debe usarse `LangMix("langmix_cmtl.npz")`. El archivo antiguo permanece en el historial (revisión `15338ee31be1fbd8008c3bba4412136cfcf06dd2`).
- No se documentan sesgos específicos más allá de los falsos positivos y la recall medidos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-LangMix-KoEn-0.7M-Research
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/Thaki-LangMix-KoEn-0.7M-Research/blob/main/MODEL_CARD.ko.md
- Licencia: https://huggingface.co/ThakiCloud/Thaki-LangMix-KoEn-0.7M-Research/blob/main/LICENSE.md
- Acreditación de datos: https://huggingface.co/ThakiCloud/Thaki-LangMix-KoEn-0.7M-Research/blob/main/NOTICE.md
