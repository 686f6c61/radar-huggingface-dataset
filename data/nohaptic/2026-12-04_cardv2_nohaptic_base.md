# NOHAPTIC/2026-12-04_cardv2_nohaptic_base

## Resumen

El modelo `2026-12-04_cardv2_nohaptic_base` es una política robótica de manipulación (visión-lenguaje-acción, VLA) desarrollada por NOHAPTIC para la tarea concreta de insertar una tarjeta de crédito en una cartera. No es un modelo de lenguaje general, sino un checkpoint de control entrenado por imitación (behavior cloning) sobre 130 demostraciones de teleoperación, y forma parte de un estudio comparativo sobre el papel de la retroalimentación háptica (guante con feedback de fuerza) frente a demostraciones sin háptica. Se construye sobre Qwen3-VL-2B-Instruct como backbone de razonamiento viso-lingüístico y añade un codificador táctil discreto (VQ-VAE) para las fuerzas en las puntas de los dedos de una mano XHand.

El modelo recibe dos cámaras (incluida la cámara de muñeca), la pose del brazo y las fuerzas táctiles de las puntas de los dedos, y produce comandos de acción planificados a 1,6 s de horizonte. La variante "nohaptic" se entrenó con demostraciones grabadas sin feedback de guante, lo que la convierte en la mitad control del par experimental frente a `..._cardv2_haptic_base`. Es relevante porque aísla el efecto de la modalidad táctil en el aprendizaje de políticas de inserción fina, una tarea de contacto con tolerancias milimétricas.

El repositorio ocupa 8,4 GB e incluye pesos (`model.pt`), argumentos de entrenamiento, estadísticas de normalización, el codificador táctil y un self-test con decisiones grabadas en el clúster de entrenamiento. No se publican datos de licencia, idiomas ni pipeline en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA (visión-lenguaje-acción) sobre backbone Qwen3-VL-2B-Instruct + codificador táctil VQ-VAE (vq2_v3_k64x2_delta) |
| Parametros totales | No disponible (backbone de 2B más codificador táctil; total exacto no indicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la instrucción de tarea está en inglés) |
| Licencia | No disponible |
| Formato de pesos | `model.pt` (PyTorch), más `config.json`, `training_args.json`, `stats_data.json`, `processor/` y `touch_encoder/vq2_v3_k64x2_delta.pt` |
| Tamaño del repositorio | 8,4 GB |
| Entradas | Dos cámaras (incluida cámara de muñeca), fuerza en puntas de dedos XHand, pose del brazo |
| Salidas | Comandos de acción con horizonte de planificación de 1,6 s |
| Frecuencia de replanificación | Cada 3-4 slots (2,5-3 decisiones/s) |
| Latencia por decisión | ~0,26 s (0,25 s en L40S) |
| Memoria GPU en inferencia | 7,9 GiB (medido en L40S) |
| Datos de entrenamiento | 130 grabaciones (100 del 2 dic + 30 adicionales cerca de las mismas poses), sin feedback de guante |
| Épocas / pasos | 17 épocas, ~10.000 pasos de entrenamiento |

## Arquitectura y entrenamiento

La política combina un backbone viso-lingüístico Qwen3-VL-2B-Instruct con un codificador táctil discreto basado en VQ-VAE (`vq2_v3_k64x2_delta.pt`), que transforma las señales de fuerza de las puntas de los dedos en tokens discretos. Las entradas son dos flujos de cámara (una de ellas montada en la muñeca), la pose del brazo y las fuerzas táctiles; el guante de teleoperación nunca es una entrada de la política, solo influye en cómo se generaron las demostraciones. La salida es una trayectoria de acción planificada a 1,6 s.

El entrenamiento es por imitación sobre 130 grabaciones de la tarea "Take the credit card and insert it in the wallet", con las grabaciones completas incluidas (incluido el release y la última acción repetida más allá del final) y conservando los fotogramas en torno a las pausas de teleoperación de los operadores. Se realizaron 17 épocas (~10.000 pasos), el mismo protocolo que los modelos piggybank. No se indica en la información disponible si hubo RLHF, DPO ni ajuste por refuerzo; el paradigma descrito es behavior cloning supervisado. La innovación metodológica es el diseño controlado del par háptico/no-háptico: misma receta, mismas entradas, mismas poses de tarjeta y cartera, con el feedback de guante como única diferencia entre las dos mitades del estudio.

## Capacidades

- Control robótico de manipulación fina: inserción de una tarjeta de crédito en una cartera con tolerancias milimétricas.
- Percepción viso-lingüística: interpreta la instrucción de tarea en lenguaje natural y las imágenes de dos cámaras.
- Percepción táctil: usa las fuerzas de las puntas de los dedos de la XHand como entrada (codificadas con VQ-VAE).
- Planificación de acciones a corto horizonte: genera planes de 1,6 s que deben replanificarse cada 3-4 slots.
- Modo de ablación táctil: con `touch_off=True` la política recibe la entrada que vio en entrenamiento para touch ausente, lo que permite medir la contribución de la modalidad táctil.
- Modo de ablación de cámara de muñeca: existe una variante hermana `..._cardv2_nohaptic_nowrist` para el caso sin cámara de muñeca.
- Auto-verificación: incluye un self-test con 8 decisiones grabadas de una demostración held-out para comprobar la reproducibilidad del despliegue.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general ni multilingüismo; el modelo está especializado en una única tarea.

## Casos de uso

- Estudio experimental de modalidades sensoriales: comparar `..._cardv2_nohaptic_base` con `..._cardv2_haptic_base` sobre las mismas colocaciones de tarjeta y cartera permite cuantificar cuánto aporta el feedback de guante a la política. El protocolo del autor pide alternar modelos con el mismo número de ensayos.
- Ablación táctil en robot real: activando `touch_off=True` se mide la degradación de la política sin entrada táctil, lo que sirve para decidir si merece la pena dotar al robot de sensores de fuerza en las puntas.
- Ablación de cámara de muñeca: la variante `nowrist` permite evaluar el valor de la vista cercana al punto de contacto en tareas de inserción.
- Benchmark de inserción fina: la tarea de insertar una tarjeta en una cartera es un test reproducible de precisión submilimétrica; el modelo sirve como referencia base para comparar nuevas políticas.
- Investigación en behavior cloning con datos imperfectos: el entrenamiento incluye las pausas de teleoperación y el release, lo que permite estudiar la robustez frente a datos ruidosos de demostración.
- Despliegue en banco de pruebas con GPU de datacenter: con 7,9 GiB de VRAM y 0,26 s por decisión, cabe en una L40S y puede ejecutarse en un bucle de control a 2,5-3 decisiones por segundo en un entorno de laboratorio.
- Validación de pipelines de despliegue: el self-test incluido (0,00 mm de diferencia en L40S) permite verificar que la instalación reproduce las decisiones del clúster antes de llevar el modelo al robot.

## Benchmarks y rendimiento

Los datos disponibles son de evaluación offline de la política (distancia media entre el movimiento planificado y el del operador sobre el plan de 1,6 s; menor es mejor). No son benchmarks de lenguaje.

| Métrica | Valor |
|---|---|
| Grabaciones de test con feedback de guante (TAPTIC), grabación completa | 26,2 mm |
| Grabaciones de test con feedback de guante, release | 52,2 mm |
| Grabaciones de test con feedback de guante, cámaras enmascaradas cerca del contacto | +14,7 mm |
| Grabaciones de test con feedback de guante, touch off (limpio / cámaras enmascaradas) | +0,03 / +0,09 mm |
| Grabaciones de test sin feedback de guante (NOHAPTIC, su propio tipo), grabación completa | 26,1 mm |
| Grabaciones de test sin feedback de guante, release | 47,5 mm |
| Grabaciones de test sin feedback de guante, cámaras enmascaradas cerca del contacto | +12,7 mm |
| Grabaciones de test sin feedback de guante, touch off (limpio / cámaras enmascaradas) | +0,07 / +0,14 mm |
| Self-test en L40S (job 8153) | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,25 s por decisión; 7,9 GiB |
| Wrapper frente a evaluación offline (76 decisiones de 3 demostraciones held-out) | 1,2 mm de media |

En otra GPU distinta de la L40S se espera una diferencia de self-test de aproximadamente 1 mm, que sigue pasando. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,9 GiB medidos en NVIDIA L40S con el checkpoint completo.
- GPU recomendadas: NVIDIA L40S (plataforma de referencia del self-test); cualquier GPU con al menos ~8 GiB de VRAM libre y soporte para el stack de PyTorch debería poder ejecutar el modelo, aunque no se han publicado pruebas en otras tarjetas.
- GPU de consumo: no se documenta explícitamente, pero 7,9 GiB de VRAM está al alcance de tarjetas de consumo de gama alta (por ejemplo, RTX 4090 con 24 GiB); no obstante, la información disponible no confirma el funcionamiento en estas tarjetas.
- Opciones de despliegue: script propio `scripts/taptic/deploy/taptic_policy.py` de la rama `gcaddeo/taptic-piggybank` (o `gcaddeo/taptic-force`), con clase `TapticPolicy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,26 s por decisión (0,25 s en L40S); replanificar cada 3-4 slots, es decir, 2,5-3 decisiones por segundo, sin dejar que un plan se agote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `2026-12-04_cardv2_nohaptic_base` (este) | No disponible (backbone 2B) | No disponible | 130 grabaciones sin feedback de guante | No disponible | Hugging Face (0 descargas, 0 likes) |
| `..._cardv2_haptic_base` | No disponible (mismo backbone) | No disponible | Demostraciones con feedback de guante | No disponible | Hugging Face |
| `..._cardv2_nohaptic_nowrist` | No disponible (mismo backbone) | No disponible | Igual que este, sin cámara de muñeca | No disponible | Hugging Face |
| Modelos piggybank de NOHAPTIC | No disponible | No disponible | Misma receta (17 épocas, ~10.000 pasos) | No disponible | Hugging Face |

La comparación relevante es interna al estudio: las tres variantes comparten receta, entradas y número de grabaciones, y difieren en la modalidad háptica o en la presencia de la cámara de muñeca. No se dispone de datos de benchmarks cruzados entre estas variantes más allá de las métricas offline de la tabla anterior.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo ejecuta la tarea "Take the credit card and insert it in the wallet"; no es un modelo de propósito general.
- Dependencia de la instrucción: la instrucción de tarea debe pasarse como caption y está en inglés; no se documenta soporte multilingüe.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Riesgo de fallo en contacto: con las cámaras enmascaradas cerca del contacto, el error aumenta 12,7-14,7 mm, lo que indica que la política depende fuertemente de la visión en el momento crítico de inserción.
- Uso limitado del tacto: apagar la entrada táctil apenas cambia el error (0,03-0,14 mm), lo que sugiere que esta variante no-háptica aprovecha poco la señal de fuerza; conviene tenerlo en cuenta al interpretar resultados.
- Sensibilidad al hardware: el self-test puede diferir ~1 mm en GPUs distintas de la L40S; hay que validar en el robot antes de producción.
- Requisito de replanificación estricta: nunca debe dejarse que un plan se agote; el bucle de control debe mantener 2,5-3 decisiones por segundo.
- Datos de demostración imperfectos: el entrenamiento incluye pausas de teleoperación y el release, lo que puede introducir comportamientos de espera o vacilación.
- Sin datos de sesgos, alucinación o seguridad más allá de los controles de despliegue indicados en el README del modelo piggybank (secciones 2-5).
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NOHAPTIC/2026-12-04_cardv2_nohaptic_base
- Variante con feedback de guante: https://huggingface.co/NOHAPTIC/2026-12-04_cardv2_haptic_base
- Variante sin cámara de muñeca: https://huggingface.co/NOHAPTIC/2026-12-04_cardv2_nohaptic_nowrist
- Conjunto de datos de referencia: https://huggingface.co/NOHAPTIC/credit_card_new
- README de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (dentro del repositorio del modelo piggybank)
- Rama de código: `gcaddeo/taptic-piggybank` y `gcaddeo/taptic-force` (repositorio de código del autor; URL exacta no disponible en la información proporcionada)
- Backbone: Qwen3-VL-2B-Instruct (ruta local `~/models/Qwen3-VL-2B-Instruct`; enlace al modelo base no disponible en la información proporcionada)
