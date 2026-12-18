# TAPTIC/2026-12-18_glass_haptic_smallonly

## Resumen

`TAPTIC/2026-12-18_glass_haptic_smallonly` es una política robótica (visión-lenguaje-acción) publicada por TAPTIC que ejecuta la instrucción "Gently grasp the plastic glass and move it to the target spot". No es un modelo de lenguaje general, sino un checkpoint de control entrenado por imitación sobre demostraciones de teleoperación con retorno háptico en el guante del operador. El modelo parte de T3, una base entrenada a medias con datos de feedback táctil activado, y se ajusta exclusivamente con grabaciones de vasos pequeños (72 en entrenamiento, 8 reservadas).

Su relevancia es experimental: sirve para medir si una política que solo ha visto vasos pequeños generaliza al vaso grande (nunca presente en sus datos) y si la señal táctil (fuerza en las yemas de los dedos, codificada con un encoder VQ) es lo que permite cerrar lo suficiente sin aplastar el objeto. El repositorio pesa 8,4 GB e incluye pesos, encoder táctil, estadísticas de normalización y un autotest con 8 decisiones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de imitación visión-lenguaje-acción; según la model card, el backbone es Qwen3-VL-2B-Instruct más un encoder táctil VQ (`vq2_v3_k64x2_delta.pt`) |
| Parametros totales | no disponible (peso del checkpoint: 8,4 GB) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; la instrucción de tarea está en inglés |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) en `checkpoint/`; el encoder táctil en `.pt`; autotest en `.npz` |

## Arquitectura y entrenamiento

La política combina un modelo de visión-lenguaje Qwen3-VL-2B-Instruct con un encoder táctil de vector quantization (`vq2_v3_k64x2_delta.pt`) que procesa la fuerza de las yemas de los dedos del guante XHand. La salida es una planificación de acciones a 1,6 s vista, con unas 0,26 s por decisión. El entrenamiento es por imitación sobre grabaciones completas de teleoperación, incluyendo la fase de liberación y repitiendo la última acción más allá del final; se conservan los fotogramas alrededor de las pausas de teleoperación y se ejecutan 60 épocas con normalización de acciones calculada a partir de las propias grabaciones de vasos pequeños de este modelo.

Los datos provienen de `TAPTIC/grasp_plastic_glasses_wobig`: 80 grabaciones en total (66 agarres normales y 14 de "volver a agarrar"), de las que 72 se usan en entrenamiento y 8 quedan reservadas. El vaso grande no aparece en el conjunto de entrenamiento. La innovación técnica destacable es el uso explícito de la fuerza táctil como entrada: en el vaso grande los operadores comandaron un cierre similar al de los pequeños, pero los dedos se detuvieron antes por el mayor ancho y la fuerza fue 2-4 veces superior, de modo que tanto la imagen de cámara como la fuerza informan a la política del tamaño del objeto. El modelo admite además ejecución con `touch_off=True`, que pone a cero la entrada táctil manteniendo los mismos pesos.

## Capacidades

- Control robótico de manipulación: agarre y transporte de un vaso de plástico hasta una posición objetivo, con liberación.
- Planificación de acciones a 1,6 s con replanificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Fusión de entrada visual (cámara) y táctil (fuerza en yemas de XHand) mediante encoder VQ.
- Condicionamiento por instrucción en lenguaje natural (la tarea se pasa como `caption`).
- Modo de ablación táctil (`touch_off`) y registro de estado (`touch_off` / `wrist_off`) en cada salida.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling ni agentes multi-paso; la información disponible no las menciona.

## Casos de uso

- Evaluación de generalización de tamaño en manipulación: ejecutar la política sobre el vaso grande, nunca visto en entrenamiento, y registrar éxito (vaso en el objetivo, liberado, vertical y sin deformar) frente a fallos concretos (agarre fallido, cierre insuficiente, aplastamiento, no liberar).
- Ablación de la señal táctil: ejecutar el mismo checkpoint con `touch_off=True` sobre el vaso grande y comparar con la ejecución con tacto activo; es la prueba más directa de que el modelo usa la fuerza.
- Comparación entre políticas: contrastar este modelo con `..._glass_haptic_smallonly_notouch` (mismos datos, tacto desactivado en entrenamiento) y `..._glass_nohaptic_smallonly` (demostraciones sin háptica) para aislar el efecto del feedback táctil.
- Validación de despliegue en robot real: usar el autotest incluido (`selftest/glass_haptic_smallonly_selftest.npz`, 8 decisiones de una demostración reservada) para verificar que la inferencia reproduce las salidas del clúster de entrenamiento antes de lanzar ensayos.
- Integración en un bucle de control a 2,5-3 Hz: la política planifica 1,6 s por delante y necesita unos 0,26 s por decisión, por lo que encaja en pipelines de replanificación periódica con supervisión de seguridad.
- Estudio de sensibilidad al contacto: analizar la relación entre fuerza en yemas, cierre comandado y deformación del vaso para calibrar umbrales de agarre en objetos de distinto diámetro.
- Registro y depuración de políticas: capturar por decisión `slow_ns`, `latency_ms`, `touch_valid` y `commands` para auditar latencias y validez de la señal táctil en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye verificaciones internas:

| Comprobacion | Resultado |
|---|---|
| Autotest en NVIDIA L40S (origen de las salidas guardadas) | PASS: 0,00 mm, 0,00 deg, entradas táctiles idénticas; 0,26 s por decisión; 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (23 decisiones de 3 demostraciones reservadas) | 0,9 mm de media (una muestra cada vez en lugar de un lote) |
| Otra GPU distinta | Diferencia esperada de autotest de unos 1 mm, que sigue pasando |

La model card advierte de que las puntuaciones offline solo ordenan modelos y son débiles para esta pregunta, porque los operadores comandaron un cierre similar en ambos tamaños de vaso y las acciones registradas apenas difieren. La tabla de resultados offline por grabación de test (posición, mano, sesgo de cierre cerca del contacto, efecto de poner a cero el tacto) aparece truncada en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU medidas en NVIDIA L40S durante el autotest.
- GPU validadas: NVIDIA L40S (clúster de entrenamiento, job 9412). En otras GPU se espera una diferencia de autotest de aproximadamente 1 mm.
- Encaje en GPU de consumo: no disponible; no se documenta prueba en RTX 4090 u otras consumer.
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` (rama `gcaddeo/taptic-force`, commit `53b9952` o posterior) con la clase `TapticPolicy`; setup, entradas, salidas, temporización y comprobaciones de seguridad según las secciones 2-5 de `deploy/taptic_piggybank_20261129/README.md`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,26 s por decisión; replanificar cada 3-4 slots (2,5-3 decisiones por segundo) y no dejar que un plan se agote.
- Dependencia adicional: backbone `Qwen3-VL-2B-Instruct` en `~/models/Qwen3-VL-2B-Instruct` y el encoder táctil `touch_encoder/vq2_v3_k64x2_delta.pt` (debe usarse ese archivo).

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | Tacto | Tamaño de vaso en entrenamiento | Licencia |
|---|---|---|---|---|
| `2026-12-18_glass_haptic_smallonly` (este) | 72 grabaciones de vaso pequeño (de 80) | Sí (XHand, encoder VQ) | Solo pequeño | no disponible |
| `..._glass_haptic_smallonly_notouch` | Mismos datos | Desactivado en entrenamiento | Solo pequeño | no disponible |
| `..._glass_nohaptic_smallonly` | Demostraciones sin háptica | No | Solo pequeño | no disponible |
| `2026-12-02_glass_haptic_base` | Ambos tamaños de vaso | Sí | Pequeño y grande | no disponible |

Los tres primeros comparten datos y receta, y difieren solo en el tratamiento del tacto; el cuarto es la base anterior entrenada con ambos tamaños. No se dispone de cifras de rendimiento comparativas en la información proporcionada.

## Limitaciones y advertencias

- El vaso grande nunca estuvo en los datos de entrenamiento: el rendimiento en ese tamaño es una prueba de generalización, no un resultado garantizado.
- Las puntuaciones offline son débiles para esta pregunta, porque las acciones registradas apenas difieren entre tamaños de vaso; la model card indica que decide el robot, no la métrica offline.
- Las cámaras también perciben que el vaso es más grande, así que un buen resultado por sí solo no demuestra que la señal táctil sea la causa; hace falta comparar con `touch_off=True` y con el modelo entrenado sin tacto.
- Riesgo de fallo en agarre: cierre insuficiente (el vaso resbala o cae), aplastamiento o deformación, no liberar o liberar en el lugar equivocado, y vacilación o parada.
- Requisito de temporización estricto: 0,26 s por decisión y replanificación cada 3-4 slots; no se debe permitir que un plan se agote.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas no disponibles; la instrucción de tarea está en inglés y el modelo no es un modelo de lenguaje general.
- El autotest debe ejecutarse tras copiar el repositorio (`sha256sum -c SHA256SUMS`); en GPU distintas de L40S se espera una diferencia de alrededor de 1 mm.
- No se documentan sesgos, alucinación textual ni límites de contexto, por no tratarse de un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/TAPTIC/2026-12-18_glass_haptic_smallonly
- Dataset citado: `TAPTIC/grasp_plastic_glasses_wobig` (referenciado en la model card; no se proporciona URL completa)
- README de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
- Rama de código: `gcaddeo/taptic-force`, commit `53b9952` o posterior (repositorio no enlazado en la información disponible)
- Backbone: `Qwen3-VL-2B-Instruct` (ruta local indicada en la model card)
