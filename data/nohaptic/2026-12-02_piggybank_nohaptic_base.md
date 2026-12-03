# NOHAPTIC/2026-12-02_piggybank_nohaptic_base

## Resumen

Piggybank no-haptic base es una política robótica de manipulación (visión-lenguaje-acción, VLA) desarrollada por NOHAPTIC para la tarea concreta de insertar una moneda en una hucha. No es un modelo de lenguaje general: es un checkpoint de control motor entrenado por imitación sobre demostraciones de teleoperación, que produce comandos de movimiento a partir de dos cámaras, la fuerza en las puntas de los dedos de una mano XHand y la pose del brazo. El modelo se apoya en Qwen3-VL-2B-Instruct como columna vertebral multimodal, combinada con un codificador táctil vector-cuantizado (`vq2_v3_k64x2_delta.pt`).

Forma la mitad "sin háptica" de un par experimental (frente a `..._piggybank_haptic_base`) diseñado para estudiar el efecto del feedback de guante en el operador durante la recogida de datos, no en la política. La política nunca recibe la señal del guante como entrada; la diferencia entre ambos brazos del par está en cómo se grabaron las demostraciones. Esta distinción es relevante para investigadores que evalúan hasta qué punto la calidad de la teleoperación condiciona el aprendizaje por imitación.

El modelo planifica 1,6 s hacia delante y requiere unos 0,26 s por decisión, con 7,9 GiB de memoria GPU en una NVIDIA L40S. El repositorio ocupa 8,4 GB e incluye pesos en `model.pt`, estadísticas de normalización, codificador táctil, un self-test con 8 decisiones y sumas de verificación SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA por imitación sobre columna vertebral Qwen3-VL-2B-Instruct más codificador táctil VQ (vq2_v3_k64x2_delta) |
| Parametros totales | no disponible (pesos de 8,4 GB en `model.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de planificación de 1,6 s) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante, sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible (la instrucción de tarea es texto en inglés: "Insert the coin into the piggy bank.") |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`), más `touch_encoder/vq2_v3_k64x2_delta.pt` |

## Arquitectura y entrenamiento

La política combina un modelo visión-lenguaje Qwen3-VL-2B-Instruct con un codificador táctil basado en cuantización vectorial (VQ, con configuración k64x2 y delta de fuerza) y un decodificador de acciones que emite comandos motores. Las entradas son dos cámaras, la fuerza en las puntas de los dedos de una mano XHand y la pose del brazo; la señal del guante de teleoperación nunca se usa como entrada de la política. La salida es una planificación de movimiento con horizonte de 1,6 s.

El entrenamiento es por imitación sobre las demostraciones de `NOHAPTIC/insert_coin_piggybank` (variante sin feedback de guante al operador), partiendo del modelo base sin feedback. Se usaron 27 épocas y unos 10.000 pasos de entrenamiento, el mismo presupuesto que los modelos de cristal y tarjeta del mismo autor. Se incluyen grabaciones completas en entrenamiento (incluido el tramo de liberación, con la última acción repetida más allá del final) y se conservan los fotogramas alrededor de las pausas de teleoperación. El autor advierte de un sesgo de comparación: las grabaciones sin háptica son de la colección antigua (26 de noviembre), mientras que las hápticas se regrabaron después con la moneda siempre visible, por lo que parte de la diferencia entre ambos brazos puede deberse a otros factores además del feedback del guante.

## Capacidades

- Control motor de manipulación para una tarea fija: insertar una moneda en la ranura de una hucha y soltarla.
- Percepción multimodal: dos cámaras más fuerza táctil en las puntas de los dedos (XHand) más pose del brazo.
- Planificación de trayectoria con horizonte de 1,6 s y replanificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Condicionamiento por instrucción de texto en inglés (`caption`) que describe la tarea.
- Modo de ablación táctil (`touch_off=True`) para ejecutar con la entrada táctil anulada y registrar la decisión con la etiqueta correspondiente.
- Auto-test reproducible con 8 decisiones grabadas y comparación numérica de salidas.
- No se documentan capacidades de razonamiento general, código, matemáticas, tool calling, agentes multi-paso ni multilingüismo; el modelo está especializado en la tarea.

## Casos de uso

- Investigación en aprendizaje por imitación sin háptica: sirve como brazo de control frente a `..._piggybank_haptic_base` para medir el impacto del feedback de guante en la calidad de las demostraciones y en el rendimiento final de la política.
- Estudio de ablación táctil en robot real: con `touch_off=True` se cuantifica cuánto depende la política de la señal de fuerza (el autor reporta degradaciones de +0,09 mm en limpio y +0,28 mm con cámaras enmascaradas en sus grabaciones de test).
- Estudio de robustez ante oclusión: el protocolo de "cámaras enmascaradas cerca del contacto" mide la pérdida al no ver el punto de contacto (+15,4 mm en las grabaciones sin háptica), útil para decidir si hace falta sensorización adicional.
- Reproducción de experimentos: el self-test con 8 decisiones y las sumas SHA256 permiten verificar que el despliegue reproduce las salidas del clúster de entrenamiento (0,00 mm y 0,00 grados en L40S), requisito habitual en publicaciones de robótica.
- Despliegue en laboratorio con GPU de gama profesional: con 7,9 GiB de VRAM y 0,26 s por decisión cabe en una L40S y deja margen para el resto del stack de control; útil para montajes de un solo brazo con dos cámaras.
- Comparación entre centros: el autor pide ejecutar los modelos del par sobre las mismas colocaciones de moneda y hucha, alternando y con el mismo número de ensayos, registrando éxito, modo de fallo, posiciones y tiempos; este modelo es una de las dos piezas de ese protocolo.
- Base para fine-tuning en tareas de inserción similares: al partir de Qwen3-VL-2B-Instruct y un codificador táctil reutilizable, puede servir de inicialización para otras tareas de inserción con contacto.

## Benchmarks y rendimiento

El autor publica métricas offline de distancia media entre el movimiento planificado y el del operador sobre el horizonte de 1,6 s (menor es mejor; solo ordenan modelos, la decisión final la toma el robot).

| Grabaciones de test | Grabación completa | Release (últimos 3,2 s) | Cámaras enmascaradas cerca del contacto | Touch off (limpio / cámaras enmascaradas) |
|---|---|---|---|---|
| Piggybank con feedback de guante (TAPTIC, grabaciones nuevas) | 25,7 mm | 79,7 mm | +10,8 mm | +0,09 / +0,42 mm |
| Piggybank sin feedback de guante (NOHAPTIC, su propia clase) | 17,6 mm | 25,3 mm | +15,4 mm | +0,09 / +0,28 mm |

Comprobaciones en el clúster de entrenamiento (job 7964):

| Comprobación | Resultado |
|---|---|
| Self-test en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de GPU |
| Wrapper frente a evaluación offline (79 decisiones de 3 demostraciones reservadas) | 0,9 mm de media (una muestra a la vez en lugar de en lote) |

En otro tipo de GPU se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni tendrían sentido para una política motora.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB medidos en NVIDIA L40S durante el self-test, incluyendo el modelo Qwen3-VL-2B-Instruct y el codificador táctil.
- GPU recomendadas: NVIDIA L40S (validada); en general, GPUs profesionales con al menos 12-16 GB de VRAM para dejar margen al resto del stack. No hay validación publicada en A100 ni H100.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras consumer; por tamaño podría caber en tarjetas de 16 GB o más, pero no está verificado y el autor advierte de diferencias de aproximadamente 1 mm en el self-test según el tipo de GPU.
- Despliegue: script `scripts/taptic/deploy/taptic_policy.py` (rama `gcaddeo/taptic-piggybank`, también funciona en `gcaddeo/taptic-force`) con la clase `TapticPolicy`; requiere descargar aparte `Qwen3-VL-2B-Instruct` en `~/models/`.
- Latencia y throughput: 0,26 s por decisión; replanificar cada 3-4 slots para mantener 2,5-3 decisiones por segundo y no dejar que se agote el plan.
- Almacenamiento: 8,4 GB de repositorio más los pesos de Qwen3-VL-2B-Instruct.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Rendimiento offline (grabación completa, su clase) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NOHAPTIC/2026-12-02_piggybank_nohaptic_base` (este) | Política VLA por imitación, sin háptica en la recogida | 2 cámaras, fuerza XHand, pose del brazo | 17,6 mm (NOHAPTIC) | no disponible | Hugging Face, 0 descargas |
| `..._piggybank_haptic_base` | Misma receta, recogida con feedback de guante | Idénticas | 25,7 mm en grabaciones TAPTIC nuevas | no disponible | Hugging Face |
| Modelos de cristal y tarjeta del mismo autor | Misma familia, otras tareas | Idénticas | no disponible | no disponible | Hugging Face |

La comparación con políticas VLA genéricas (por ejemplo, familias tipo RT-2 u OpenVLA) no está disponible en la información proporcionada; además, las métricas publicadas aquí son específicas de esta tarea y no son trasladables.

## Limitaciones y advertencias

- Modelo hiperespecializado: solo ejecuta la tarea de insertar una moneda en una hucha; no es un modelo de propósito general y no debe evaluarse como tal.
- Sesgo de comparación reconocido por el autor: las grabaciones sin háptica son de una colección anterior, mientras que las hápticas se regrabaron con la moneda siempre visible; las diferencias entre ambos brazos pueden deberse a más factores que el feedback del guante.
- Dependencia de hardware concreto: mano XHand con sensor de fuerza en las puntas, dos cámaras y una configuración de brazo determinada; el modelo no es portable a otro hardware sin reentrenamiento.
- Riesgo de fallo físico: el autor enumera modos de fallo reales (fallo al agarrar la moneda, deslizamiento o caída, choque con el borde de la ranura, empuje excesivo, no soltar, detenerse); en producción exige las comprobaciones de seguridad de las secciones 2-5 del README de despliegue.
- Degradación con oclusión: enmascarar las cámaras cerca del contacto empeora la distancia media en +15,4 mm en sus propias grabaciones, lo que indica fuerte dependencia de la visión en el momento crítico.
- Reproducibilidad dependiente de GPU: el self-test da 0,00 mm en L40S pero se espera alrededor de 1 mm en otros modelos de GPU.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Idiomas y contexto: no se documentan capacidades multilingües ni una ventana de contexto en tokens; la instrucción de tarea es una cadena fija en inglés.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, con actualización el mismo día de la creación; sin revisión externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-02_piggybank_nohaptic_base
- Modelo de comparación (brazo con háptica): `NOHAPTIC/..._piggybank_haptic_base` (referenciado en la model card; URL exacta no disponible)
- Dataset de demostraciones: `NOHAPTIC/insert_coin_piggybank` (referenciado; URL exacta no disponible)
- README de despliegue: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
- Código: ramas `gcaddeo/taptic-piggybank` y `gcaddeo/taptic-force` (repositorio no indicado en la información disponible)
- Columna vertebral multimodal: `Qwen3-VL-2B-Instruct` (ruta local `~/models/`; URL exacta no disponible)
- Paper, blog o demo: no disponible
