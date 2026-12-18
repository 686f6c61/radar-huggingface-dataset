# NOHAPTIC/2026-12-18_glass_nohaptic_smallonly

## Resumen

Este repositorio de Hugging Face, `NOHAPTIC/2026-12-18_glass_nohaptic_smallonly`, no contiene un modelo de lenguaje al uso, sino una política robótica de manipulación (policy) entrenada para una tarea concreta de agarre: sujetar un vaso de plástico y trasladarlo a un punto objetivo. Se trata de un fine-tuning de una política base denominada T4 (sin retroalimentación háptica, "no-feedback") sobre un conjunto de demostraciones teleoperadas de agarre de vasos pequeños, grabadas por los mismos operadores y sin retorno de guante.

El interés del modelo reside en que permite evaluar una pregunta experimental de generalización: si una política entrenada únicamente con vasos pequeños es capaz de sujetar correctamente un vaso grande que nunca vio en entrenamiento, apoyándose en la imagen de cámara y en la fuerza de contacto en las yemas de los dedos (XHand). El repositorio incluye el checkpoint (8,4 GB), el codificador táctil, datos de normalización, un self-test con decisiones grabadas y sumas de verificación.

No se dispone de arquitectura detallada, número de parámetros, longitud de contexto ni licencia en la información proporcionada. El modelo se ejecuta con un pipeline propio (`TapticPolicy`) que utiliza como backbone visual `Qwen3-VL-2B-Instruct`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de manipulación sobre backbone visual Qwen3-VL-2B-Instruct y codificador táctil VQ-VAE) |
| Parametros totales | No disponible (checkpoint de 8,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (planifica 1,6 s por delante por decisión) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (instrucción en inglés: "Gently grasp the plastic glass and move it to the target spot.") |
| Licencia | No disponible |
| Formato de pesos | `model.pt` (PyTorch) en `checkpoint/`; codificador táctil en `touch_encoder/vq2_v3_k64x2_delta.pt` |

## Arquitectura y entrenamiento

La información disponible describe una política de robótica de manipulación denominada "T-Rex policy", fine-tuned a partir de la base T4 (sin retroalimentación háptica). El entrenamiento se realizó exclusivamente con las grabaciones de vasos pequeños del dataset `NOHAPTIC/grasp_plastic_glasses_wobig`: 80 grabaciones en total (66 agarres normales y 14 de "grasp-again"), de las que 72 se usaron en entrenamiento y 8 quedaron reservadas como held-out. El vaso grande no aparece en ningún momento en los datos de entrenamiento.

La receta de entrenamiento (común a los modelos de vaso del estudio táctil) incluye grabaciones completas con la fase de liberación, repetición de la última acción más allá del final, conservación de los fotogramas alrededor de las pausas de teleoperación de los operadores, 60 épocas y normalización de acciones calculada a partir de las propias grabaciones de vasos pequeños del modelo. El modelo recibe imagen de cámara y fuerza táctil (XHand) y planifica 1,6 s por delante con unas 0,26 s por decisión. Se recomienda replanificar cada 3-4 slots (2,5-3 decisiones por segundo) y nunca dejar que un plan se agote.

## Capacidades

- Generación de acciones de manipulación robótica (trayectorias y cierre de dedos) para la tarea de agarre y traslado de un vaso de plástico.
- Planificación a corto plazo: 1,6 s por delante, con ~0,26 s por decisión.
- Percepción multimodal: imagen de cámara más entrada táctil (fuerza en las yemas de los dedos mediante XHand).
- Modo sin tacto (`touch_off=True`): mismas pesas con la entrada táctil puesta a cero, para comparar el efecto del tacto.
- Ejecución con instrucción en lenguaje natural (`caption`), en este caso "Gently grasp the plastic glass and move it to the target spot.".
- Autodiagnóstico (`selftest`) con decisiones grabadas de una demostración held-out.
- No disponible: tool calling, agentes, capacidades multilingües, visión general, audio o razonamiento simbólico.

## Casos de uso

- **Prueba de generalización de tamaño (glass size test):** evaluar si la política entrenada solo con vasos pequeños sujeta correctamente el vaso grande, registrando éxito (vaso en el objetivo, liberado, vertical, sin deformar) o el modo de fallo (agarre fallido, cierre insuficiente, aplastamiento, no libera, libera en lugar equivocado, duda o se detiene).
- **Ablación del tacto:** ejecutar el mismo modelo con `touch_off=True` sobre el vaso grande para aislar el efecto de la señal táctil frente a la imagen de cámara, que también indica que el vaso es más grande.
- **Comparación con variantes del estudio:** contrastar este modelo con `..._glass_nohaptic_smallonly_notouch` (mismos datos, tacto desactivado en entrenamiento) y `..._glass_haptic_smallonly` (demostraciones hápticas), y con los modelos anteriores `2026-12-02_glass_nohaptic_base` entrenados con ambos tamaños.
- **Validación de despliegue en robot:** ejecutar el self-test en la GPU de destino (`python scripts/taptic/deploy/taptic_policy.py selftest ...`) antes de las pruebas reales; se espera una diferencia de ~1 mm en GPU distinta a la del clúster de entrenamiento (L40S), que sigue pasando.
- **Integración en bucle de control:** usar `TapticPolicy` con el checkpoint, el codificador táctil `vq2_v3_k64x2_delta.pt` y `Qwen3-VL-2B-Instruct`, replanificando cada 3-4 slots a 2,5-3 decisiones por segundo y registrando `touch_off`/`wrist_off` junto a cada decisión.
- **Análisis offline de sesgo de cierre:** medir el sesgo de cierre planificado frente al grabado (pulgar + índice + medio cerca del contacto) y el cambio al poner el tacto a cero, sabiendo que las puntuaciones offline solo ordenan modelos y que la decisión final la toma el robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de verificación son del clúster de entrenamiento (job 9415):

| Comprobación | Resultado |
|---|---|
| Self-test en NVIDIA L40S (origen de las salidas guardadas) | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (15 decisiones de 3 demostraciones held-out) | 0,8 mm de media (una muestra cada vez en lugar de un lote) |
| Otra GPU distinta a L40S | Diferencia esperada de ~1 mm en el self-test, que sigue pasando |

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU medidas en el self-test sobre NVIDIA L40S.
- GPU de referencia: NVIDIA L40S (clúster de entrenamiento, job 9415). En otras GPU se espera una diferencia de ~1 mm en el self-test.
- Cabe en GPU de consumo: no disponible (no se especifican modelos concretos; 7,9 GiB de uso medido es compatible con tarjetas de 12 GB o superiores, pero no está confirmado en la documentación).
- Backbone visual requerido: `Qwen3-VL-2B-Instruct` (ruta local `~/models/Qwen3-VL-2B-Instruct`).
- Opciones de despliegue: script propio `scripts/taptic/deploy/taptic_policy.py` (rama `gcaddeo/taptic-force`, commit `53b9952` o posterior) y clase `TapticPolicy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,26 s por decisión; planificación de 1,6 s por delante; replanificación recomendada cada 3-4 slots (2,5-3 decisiones por segundo).
- Espacio en disco: 8,4 GB para el checkpoint `model.pt`, más el codificador táctil y los ficheros auxiliares.

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | Tamaño de vaso en entrenamiento | Entrada táctil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `2026-12-18_glass_nohaptic_smallonly` (este) | Grabaciones no-hápticas, solo vasos pequeños (72 train / 8 held-out) | Solo pequeño | Sí (XHand) | No disponible | Hugging Face (repo público) |
| `..._glass_nohaptic_smallonly_notouch` | Mismos datos | Solo pequeño | Desactivada en entrenamiento | No disponible | Hugging Face |
| `..._glass_haptic_smallonly` | Demostraciones hápticas | Solo pequeño | Sí (con guante) | No disponible | Hugging Face |
| `2026-12-02_glass_nohaptic_base` | Ambos tamaños | Pequeño y grande | Sí | No disponible | Hugging Face |

## Limitaciones y advertencias

- **Sesgo de tamaño:** el modelo nunca vio el vaso grande en entrenamiento; su comportamiento en ese caso es precisamente lo que se está evaluando, no un rendimiento garantizado.
- **Dependencia del tacto:** en el vaso grande los operadores aplicaron una fuerza en las yemas 2-4 veces mayor y los dedos se detuvieron antes; si la entrada táctil falla o se pone a cero (`touch_off=True`), el comportamiento cambia y debe registrarse.
- **Confusión de señal:** la imagen de cámara también indica que el vaso es más grande, por lo que un buen resultado aislado no demuestra que el tacto sea la causa; hacen falta las comparaciones con la ejecución sin tacto y con el modelo entrenado sin entrada táctil.
- **Evaluación offline débil:** las acciones grabadas apenas difieren entre tamaños de vaso (los operadores comandaron un cierre similar), por lo que las puntuaciones offline solo ordenan modelos; la decisión la toma el robot.
- **Requisitos de tiempo real:** planifica 1,6 s por delante y necesita ~0,26 s por decisión; hay que replanificar cada 3-4 slots y nunca dejar que un plan se agote.
- **Licencia no disponible:** no se indica licencia, por lo que no puede confirmarse el uso comercial.
- **Documentación incompleta:** no se especifican arquitectura, parámetros, cuantizaciones ni idiomas; la configuración de ejecución remite a las secciones 2-5 del README de `deploy/taptic_piggybank_20261129/README.md`.
- **Integridad de ficheros:** conviene verificar `SHA256SUMS` tras copiar el repositorio antes de ejecutar.

## Enlaces

- Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-18_glass_nohaptic_smallonly
- Dataset de entrenamiento citado: `NOHAPTIC/grasp_plastic_glasses_wobig`
- Modelos comparados citados: `..._glass_nohaptic_smallonly_notouch`, `..._glass_haptic_smallonly`, `2026-12-02_glass_nohaptic_base`
- Código: rama `gcaddeo/taptic-force`, commit `53b9952` o posterior; script `scripts/taptic/deploy/taptic_policy.py`
- Documentación de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
- Backbone visual: `Qwen3-VL-2B-Instruct`
