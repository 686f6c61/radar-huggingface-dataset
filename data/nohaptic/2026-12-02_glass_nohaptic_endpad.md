# NOHAPTIC/2026-12-02_glass_nohaptic_endpad

## Resumen

`NOHAPTIC/2026-12-02_glass_nohaptic_endpad` es una política robótica de manipulación (no un modelo de lenguaje generalista) publicada en Hugging Face por el usuario NOHAPTIC. Se trata de un fine-tuning de tipo T-Rex sobre las 90 demostraciones de entrenamiento del dataset `NOHAPTIC/grasp_plastic_glasses`, grabadas por los mismos operadores sin retroalimentación táctil (de ahí "no-haptic"). La tarea concreta es agarrar suavemente un vaso de plástico y trasladarlo a un punto objetivo.

El modelo parte de un modelo base preentrenado en datos sin feedback (denominado T4) y utiliza como backbone un modelo vision-lenguaje `Qwen3-VL-2B-Instruct`, al que se añade un codificador táctil (`vq2_v3_k64x2_delta.pt`) que procesa lecturas de fuerza de las puntas de los dedos del manipulador XHand. La política planifica 1,6 s hacia delante y requiere aproximadamente 0,26 s por decisión, con un consumo de 7,9 GiB de VRAM en una NVIDIA L40S.

Su relevancia es metodológica: se publica como pareja de `2026-12-02_glass_haptic_endpad`, la misma receta aplicada a grabaciones con feedback táctil, lo que permite una comparación controlada entre demostraciones con y sin háptica. La diferencia clave frente a la versión anterior es que este modelo entrena sobre grabaciones completas, incluyendo la fase de liberación del objeto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política T-Rex sobre backbone vision-lenguaje Qwen3-VL-2B-Instruct con codificador táctil VQ-VAE |
| Parametros totales | no disponible (pesos `model.pt` de 8,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instruccion de tarea se proporciona en ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) mas `config.json`, `training_args.json`, `stats_data.json` y `processor/` |

## Arquitectura y entrenamiento

La política sigue el paradigma T-Rex: un modelo vision-lenguaje (Qwen3-VL-2B-Instruct) que recibe observaciones visuales e instrucciones en lenguaje natural, combinado con un codificador táctil discreto basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`, con codebook de 64x2 entradas y codificación delta). Las entradas son idénticas a las del modelo háptico pareja, incluyendo la fuerza en las puntas de los dedos del XHand; la etiqueta "no-haptic" se refiere únicamente a cómo se grabaron las demostraciones, no a las entradas en inferencia.

El entrenamiento se realizó sobre 90 demostraciones del dataset `grasp_plastic_glasses`, partiendo de un modelo base preentrenado en datos sin feedback (T4). A diferencia de la versión probada el 1 de diciembre (`checkpoint-59-4320`, que nunca vio los últimos 3,2 s de ninguna grabación y por tanto nunca observó la apertura de la mano), este modelo entrena sobre grabaciones completas, incluida la liberación; más allá del final de una grabación, se repite la última acción, como en el T-Rex original. No incorpora todavía la corrección de las pausas de teleoperación, que llegará con el siguiente par de modelos. La normalización de acciones se aplica automáticamente mediante `stats_data.json`.

## Capacidades

- Planificación de trayectorias de manipulación robótica a 1,6 s de horizonte, con una decisión cada 0,26 s.
- Percepción visual guiada por instrucción en lenguaje natural (por ejemplo, "Gently grasp the plastic glass and move it to the target spot.").
- Integración de señal táctil de fuerza de las puntas de los dedos del manipulador XHand mediante codificador VQ-VAE.
- Ejecución de la fase de agarre, traslado y liberación del objeto (la liberación está incluida en el entrenamiento de esta versión).
- Autotest reproducible con salidas guardadas en `selftest/glass_nohaptic_endpad_selftest.npz` para verificar la instalación.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo general ni modos de razonamiento extendido; es una política de control específica de tarea.

## Casos de uso

- **Comparación experimental háptica vs no-háptica:** ejecutar este modelo y su pareja `2026-12-02_glass_haptic_endpad` alternando sobre las mismas colocaciones de vaso, con el mismo número de ensayos, para determinar empíricamente qué tipo de demostración produce mejor política. Es el uso principal declarado por el autor.
- **Manipulación de objetos frágiles en línea de montaje:** el modelo ejecuta agarres suaves sobre vasos de plástico con planificación a 1,6 s, adecuado para tareas de pick-and-place donde la deformación del objeto es un fallo crítico.
- **Validación de pipelines T-Rex en nuevos entornos:** sirve como referencia reproducible (autotest con salidas guardadas, checksums SHA256) para verificar que una instalación de T-Rex funciona antes de desplegar políticas propias.
- **Investigación en políticas viso-táctiles:** permite aislar el efecto del feedback táctil en el entrenamiento manteniendo constantes el backbone, el codificador táctil y la receta de fine-tuning.
- **Prototipado de control a 2,5–3 decisiones por segundo:** su latencia de 0,26 s por decisión y su planificación por slots permiten integrarlo en bucles de control que replanifican cada 3–4 slots.
- **Recogida de datos de fallo estandarizada:** el autor define un protocolo de registro por ensayo (éxito, tipo de fallo, posiciones, `slow_ns`, `latency_ms`, `touch_valid`, `commands`) que puede usarse como plantilla para evaluaciones de manipulación reproducibles.

## Benchmarks y rendimiento

| Metrica | Este modelo | Pareja (haptica) |
|---|---|---|
| Error offline en 10 grabaciones con feedback de guante | 30,8 mm | 22,4 mm |
| Error offline en 10 grabaciones sin feedback de guante | 27,7 mm | 33,7 mm |
| Efecto de desactivar la entrada tactil (error offline) | 0,2 mm de cambio (0,4 mm en grabaciones con feedback) | no disponible |
| Autotest en NVIDIA L40S | PASS: 0,00 mm, 0,00°, entradas tactiles idénticas | no disponible |
| Latencia por decision | 0,26 s | no disponible |
| Memoria GPU en autotest | 7,9 GiB | no disponible |
| Diferencia wrapper vs evaluacion offline (21 decisiones, 3 demos retenidas) | 0,9 mm de media | no disponible |

El error offline se define como la distancia media entre el movimiento planificado y el del operador a lo largo del plan de 1,6 s (menor es mejor). El autor advierte que estas puntuaciones solo ordenan modelos y que la prueba en robot es la que decide, ya que cada modelo es mejor en grabaciones de su propio tipo. La puntuación offline sigue omitiendo los últimos 3,2 s de cada grabación, por lo que la liberación del objeto solo se verifica en robot.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB medidos en el autotest con NVIDIA L40S.
- GPU recomendadas: NVIDIA L40S (entorno de referencia del autor); en otras GPU se espera una diferencia de autotest de aproximadamente 1 mm, que sigue pasando.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; 7,9 GiB de VRAM es compatible en capacidad con tarjetas de 12 GB o más, pero no hay validación publicada.
- Despliegue: script `scripts/taptic/deploy/taptic_policy.py` (rama `gcaddeo/taptic-piggybank`), con la clase `TapticPolicy`; requiere además el backbone `Qwen3-VL-2B-Instruct` descargado localmente.
- Latencia: 0,26 s por decisión; el autor recomienda replanificar cada 3–4 slots (2,5–3 decisiones por segundo) y nunca dejar que un plan se agote. A 1 decisión por segundo falla por diseño.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Entrenamiento | Error offline (con/sin feedback) | Licencia |
|---|---|---|---|---|---|
| Este modelo | T-Rex sobre Qwen3-VL-2B + VQ-VAE tactil | Vision, lenguaje, fuerza XHand | 90 demos sin feedback, grabaciones completas | 30,8 mm / 27,7 mm | no disponible |
| `2026-12-02_glass_haptic_endpad` | Misma receta | Idénticas | 90 demos con feedback | 22,4 mm / 33,7 mm | no disponible |
| Version probada el 1 dic (`checkpoint-59-4320`) | T-Rex desde T1 | Idénticas | Sin los últimos 3,2 s de cada grabación | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables fuera del par publicado por el mismo autor.

## Limitaciones y advertencias

- Modelo específico de una única tarea (agarrar y trasladar un vaso de plástico); no es un modelo de propósito general ni un chatbot.
- El error offline ronda los 28–31 mm, lo que limita la precisión del traslado; el autor indica que las puntuaciones offline solo ordenan modelos y no predicen el éxito en robot.
- La entrada táctil apenas influye en el error offline (0,2 mm de cambio al desactivarla), lo que cuestiona su utilidad real en esta política.
- La fase de liberación no está evaluada en las métricas offline; solo la prueba en robot determina si la mano abre correctamente.
- No incorpora aún la corrección de las pausas de teleoperación, lo que puede introducir artefactos en la política.
- Requiere replanificar a 2,5–3 decisiones por segundo; a 1 decisión por segundo falla por diseño.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas y sesgos no documentados; la instrucción de tarea está en inglés.
- Riesgo de sobreajuste a las condiciones de grabación (mismos operadores, mismo manipulador XHand, mismas colocaciones), con generalización a nuevos entornos no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-02_glass_nohaptic_endpad
- Modelo pareja (haptic): https://huggingface.co/NOHAPTIC/2026-12-02_glass_haptic_endpad
- Dataset de demostraciones: https://huggingface.co/datasets/NOHAPTIC/grasp_plastic_glasses
- Guía de despliegue de referencia (rama `gcaddeo/taptic-piggybank`, sección 2–5 de `deploy/taptic_piggybank_20261129/README.md`): no disponible como URL pública en la información proporcionada
- Backbone vision-lenguaje: Qwen3-VL-2B-Instruct (referenciado en la model card; URL no proporcionada)
