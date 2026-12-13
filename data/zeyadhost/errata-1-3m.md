# zeyadhost/errata-1.3m

## Resumen

Errata-1.3M es un modelo generativo de música simbólica para piano solo desarrollado por el autor independiente zeyadhost. Su tarea no es componer ni transcribir, sino convertir una partitura (MIDI o MusicXML) en una interpretación expresiva: para cada nota predice onset, offset, velocidad y pedal de sustain, condicionado por un estado afectivo (valence, arousal, tension) y, opcionalmente, por una condición de texto. Se trata, por tanto, de un modelo de "score-to-performance" o renderizado expresivo, no de un modelo de lenguaje.

Arquitectura y escala: es un transformer condicional de flow matching con 1.328.837 parámetros y un peso de aproximadamente 6,6 MB, diseñado para inferencia en CPU en segundos. Forma parte de una familia con una variante mayor, Errata-14M (14.092.037 parámetros), que según el autor es la que mejor puntúa hasta la fecha. El modelo se publica junto a un benchmark de siete pruebas para evaluar interpretaciones simbólicas frente a interpretaciones humanas, un canal de "errores humanos" (notas equivocadas, octavas erróneas y deslizamientos temporales a tasas humanas) y varios resultados negativos documentados.

La relevancia actual del proyecto es metodológica tanto como de modelado: la model card corrige públicamente un error de ponderación en los suelos humanos de referencia (el suelo de JSD expresivo pasa de 0,0499 a 0,0591 con la ponderación leave-one-performance-out), refuta empíricamente una hipótesis previa sobre el pedal binario y documenta qué variantes no funcionaron. Todo ello con ficheros de resultados crudos en el repositorio de código. Es un modelo pequeño, de nicho y con licencia MIT, pensado para investigación en generación musical expresiva más que para producción a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer condicional de flow matching |
| Parámetros totales | 1.328.837 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (peso único en fp32/fp16 según checkpoint; el scale-up se entrenó en fp16 autocast) |
| Idiomas soportados | en (condición de texto en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); checkpoint `errata-1.3m.pt`, ~6,6 MB |

## Arquitectura y entrenamiento

El modelo es un transformer condicional entrenado con flow matching, una formulación de modelos generativos continuos alternativa a la difusión que aprende un campo de velocidades entre una distribución simple y la distribución de interpretaciones. La entrada es una partitura simbólica (notas con pitch y tiempo) y las condiciones son un vector afectivo de tres dimensiones (valence, arousal, tension) más una condición de texto opcional en inglés. La salida es, por cada nota, onset, offset, velocidad y pedal de sustain; en la revisión de diciembre de 2026 el pedal se modela como segmentos explícitos con beat de inicio, longitud y profundidad, en lugar de un escalar suavizado por nota.

Los datos de entrenamiento son capturas reales de interpretaciones humanas de los corpus ASAP y MAESTRO (el autor cita 1020 interpretaciones activas en ASAP y 1250 en MAESTRO para los análisis de pedal). No se especifica en la información disponible el número total de tokens ni la composición detallada del dataset más allá de estas fuentes. El scale-up Errata-14M se entrenó 10 épocas (mejor época la 10) en fp16 autocast con GradScaler sobre una Tesla T4, sin lotes NaN. Entre las innovaciones destacables están el condicionamiento afectivo explícito, el canal de errores humanos y una cabeza de segmentos de pedal; también se documentan intentos que no funcionaron (una variante de estado afectivo y un bucle de auto-evolución).

## Capacidades

- Renderizado expresivo de partituras: convierte MIDI o MusicXML en una interpretación con onset, offset, velocidad y pedal por nota.
- Condicionamiento afectivo: controla la interpretación mediante valence, arousal y tension.
- Condicionamiento por texto opcional en inglés.
- Modelado de pedal de sustain como segmentos explícitos (inicio, longitud, profundidad), con métricas de JSD de profundidad, JSD de duración de dwell e IoU de intervalos.
- Canal de errores humanos: introduce notas equivocadas, octavas erróneas y deslizamientos temporales a tasas comparables a las humanas.
- Inferencia en CPU en segundos gracias a su tamaño de 1,3 M de parámetros.
- Evaluación integrada mediante un benchmark de siete pruebas contra interpretaciones humanas.
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Renderizado de partituras para producción musical: dado un MIDI de una pieza para piano solo, el modelo genera una interpretación expresiva con dinámica y pedal, útil como primera pasada antes de un ajuste humano.
- Interpretación controlada por emoción en bandas sonoras o instalaciones interactivas: variando valence, arousal y tension se obtienen lecturas distintas de la misma partitura para adaptar el carácter a una escena.
- Generación de datos aumentados para entrenamiento de modelos de transcripción o de expresión: el canal de errores humanos permite sintetizar interpretaciones con fallos realistas a tasas humanas.
- Investigación en evaluación de música simbólica: el benchmark de siete pruebas y los suelos humanos corregidos sirven para comparar sistemas de renderizado expresivo de forma reproducible.
- Herramienta educativa de análisis interpretativo: comparar la salida del modelo con la interpretación de un estudiante en métricas de JSD de velocidad, duración e IOI para objetivar diferencias expresivas.
- Prototipado rápido en entornos sin GPU: al ejecutarse en CPU en segundos y pesar 6,6 MB, encaja en demos web o notebooks sin infraestructura dedicada.
- Estudio de calibración de pedal: la cabeza de segmentos permite analizar distribuciones de profundidad y dwell frente a las humanas por pieza.

## Benchmarks y rendimiento

Los datos disponibles son métricas internas del benchmark del propio autor sobre un split de test ASAP congelado a nivel de pieza, no benchmarks estándar de la industria. Se presentan los suelos humanos corregidos y los resultados de la cabeza de pedal explícita.

| Métrica | Suelo humano corregido (leave-one-out) | Suelo antiguo (equal-pair) | Cabeza de intervalo publicada | Segmentos explícitos |
|---|---:|---:|---:|---:|
| JSD expresivo medio | 0,0591 | 0,0483 | 0,1111 (backbone publicado) | no disponible |
| JSD de velocidad | 0,0318 | 0,0221 | no disponible | no disponible |
| JSD de duración | 0,0400 | 0,0248 | no disponible | no disponible |
| JSD de IOI | 0,0332 | 0,0196 | no disponible | no disponible |
| JSD de pedal agrupado | 0,1313 | 0,1268 | no disponible | no disponible |
| JSD de profundidad (solo activos) | 0,1426 | — | 0,2507 | 0,1745 |
| JSD de duración de dwell | 0,2394 | — | 0,4335 | 0,2496 |
| IoU de intervalos | 0,6744 | — | 0,6218 | 0,6558 |
| Error de frontera inicio/fin | 1,0466 / 1,0593 | — | 1,6436 / 1,6344 | 0,9620 / 0,9779 |

El backbone publicado queda a 1,88 veces el suelo corregido en JSD expresivo medio. La comparación de profundidad humana frente a la media por pieza da 0,1749 para humanos y 0,2952 para el modelo, lo que sitúa la media del modelo en el percentil 95 de la dispersión humana por pieza. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM para inferencia: prácticamente despreciable; el checkpoint de 1,3 M de parámetros ocupa unos 6,6 MB y cabe en CPU.
- GPU recomendadas: no requiere GPU; el autor indica ejecución en CPU en segundos. Para el scale-up de 14 M se usó una Tesla T4 en entrenamiento (fp16 autocast), no en inferencia.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: carga mediante `huggingface_hub.hf_hub_download` y ejecución con `infer.py` del repositorio usando `--checkpoint`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: inferencia en CPU en segundos según el autor; no se publican cifras de throughput ni de latencia por nota.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Errata-1.3M | 1.328.837 | no disponible | Score-to-performance de piano | MIT | Hugging Face |
| Errata-14M | 14.092.037 | no disponible | Score-to-performance de piano | MIT (según repositorio del autor) | Hugging Face |
| Modelos de interpretación expresiva comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye otros sistemas de renderizado expresivo con los que comparar parámetros, contexto o rendimiento de forma rigurosa, por lo que la comparativa externa queda como no disponible. La comparación interna relevante es la del test controlado de capacidad entre 1,3 M y 14 M parámetros, con el mismo pool de capturas, split congelado, mezcla de entrenamiento, cfg y semilla.

## Limitaciones y advertencias

- El modelo solo genera interpretaciones de piano solo a partir de una partitura; no compone, no transcribe audio y no procesa otros instrumentos.
- La condición de texto está limitada al inglés.
- El error de profundidad de pedal sigue siendo real: la media del modelo se sitúa en el percentil 95 de la dispersión humana por pieza y solo cae dentro del humano más amplio en 5 de 22 piezas con múltiples intérpretes.
- La métrica de profundidad activa (0,1745) incumple el umbral absoluto antiguo de 0,16 por 0,0145, aunque pasa la lectura relativa de 1,25 veces el suelo; conviene usar la puerta relativa.
- El suelo humano publicado originalmente (0,0499) está superado por la corrección a 0,0591; cualquier comparación con cifras antiguas sobreestima la brecha del modelo.
- La hipótesis previa sobre mezcla de pedal binario y continuo está refutada por medición: no hay interpretaciones estrictamente binarias entre las capturas activas.
- Riesgo de alucinación en el sentido musical: el canal de errores humanos introduce notas equivocadas y deslizamientos temporales de forma deliberada, lo que puede ser indeseable si se busca una interpretación fiel.
- La variante de estado afectivo y el bucle de auto-evolución se construyeron o probaron y no se recomiendan; no deben usarse en producción.
- El repositorio de Hugging Face registra 0 descargas y 0 likes, sin pipeline declarado ni tamaño de repo distinto de 0,0 GB en los metadatos, lo que sugiere un proyecto de investigación incipiente y sin validación externa.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validar el modelo en producción recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeyadhost/errata-1.3m
- Modelo mayor Errata-14M: https://huggingface.co/zeyadhost/errata-14m
- Repositorio de código, benchmark y paper: https://github.com/zeyadhost/errata-piano
- Demo interactiva: https://zeyadhost-errata-demo.static.hf.space/
