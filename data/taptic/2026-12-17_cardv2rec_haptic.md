# TAPTIC/2026-12-17_cardv2rec_haptic

## Resumen

`TAPTIC/2026-12-17_cardv2rec_haptic` es una política robótica de manipulación (denominada T-Rex) desarrollada por TAPTIC para la tarea de inserción de una tarjeta de crédito en una cartera. No es un modelo de lenguaje generativo al uso, sino un modelo de control visuotáctil que combina percepción visual (cámaras) y retroalimentación háptica (sensores de tacto y fuerza) para planificar trayectorias de 1,6 segundos hacia delante.

El modelo se obtiene mediante fine-tuning sobre demostraciones de entrenamiento de inserción fluida (`TAPTIC/credit_card_new`, 120 de 130 grabaciones) y 47 grabaciones de recuperación deliberada (`TAPTIC/credit_card_recovery`), en las que el operador provoca desalineaciones a propósito para que la política aprenda a detectar el bloqueo, corregir y completar la inserción. Todas las grabaciones se realizaron con retroalimentación de guante háptico.

Su relevancia radica en que unifica en un único conjunto de entrenamiento inserciones fluidas y recuperaciones ante errores, algo que las versiones anteriores separaban en dos modelos (`..._cardv2_haptic_base` solo fluido y `..._cardrec_haptic` solo recuperación). El repositorio ocupa 8,4 GB e incluye los pesos (`checkpoint/model.pt`), el codificador táctil (`touch_encoder/vq2_v3_k64x2_delta.pt`), estadísticas de normalización y un autotest con salidas de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T-Rex (política visuotáctil; base Qwen3-VL-2B-Instruct más codificador táctil VQ-VAE k64x2 delta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (planificación de 1,6 s hacia delante, ~0,29 s por decisión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción en inglés: "Take the credit card and insert it in the wallet.") |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`), más `training_args.json`, `stats_data.json`, `config.json` y `processor/` |

## Arquitectura y entrenamiento

La política se construye sobre `Qwen3-VL-2B-Instruct` como backbone multimodal y añade un codificador táctil discreto (`vq2_v3_k64x2_delta.pt`, un VQ-VAE con código k=64 y dos niveles delta) que convierte las lecturas del guante háptico en representaciones que el modelo consume junto con las imágenes de cámara. El modelo produce comandos de movimiento planificando 1,6 s hacia delante, con un coste de unos 0,29 s por decisión; la recomendación operativa es replanificar cada 3-4 slots (2,5-3 decisiones por segundo) y no dejar que un plan se agote.

El entrenamiento parte de la inicialización T3 y se ejecuta durante 12 épocas, aproximadamente 10.000 pasos, con la misma receta y número de pasos que `..._cardv2_haptic_base`. El conjunto de datos combina 120 de las 130 demostraciones de inserción fluida de `credit_card_new` con 47 grabaciones de recuperación deliberada. En estas últimas, las aproximaciones a cada bloqueo o fallo planificado se excluyen del entrenamiento (etiquetadas por el usuario), mientras que sí se entrenan el impacto, la corrección y la inserción. Se conservan las grabaciones completas (incluida la fase de liberación, con la última acción repetida más allá del final) y los fotogramas alrededor de las pausas de teleoperación de los operadores. No se menciona uso de RLHF ni DPO.

## Capacidades

- Control robótico visuotáctil para inserción de precisión (tarjeta en cartera) con planificación de trayectoria a 1,6 s.
- Percepción multimodal: imágenes de cámara (dos cámaras) más señal háptica y de fuerza del guante.
- Recuperación ante errores: detecta bloqueos o desalineaciones, corrige y completa la inserción.
- Modo de ablación táctil (`touch_off=True`) para estudios de contribución del tacto, con etiquetas `touch_off` y `wrist_off` en cada salida.
- Autotest reproducible con salidas de referencia (`selftest/cardv2rec_haptic_selftest.npz`) y verificación de integridad por SHA256.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Inserción de tarjetas en carteras o ranuras en entornos de laboratorio: la política planifica 1,6 s y corrige desalineaciones gracias a las demostraciones de recuperación deliberada, lo que la hace adecuada para tareas de inserción con tolerancia estrecha.
- Benchmark de manipulación visuotáctil: sirve como referencia para comparar políticas con y sin tacto (`touch_off`) y con cámaras enmascaradas cerca del contacto, midiendo la contribución de cada modalidad.
- Estudio de recuperación ante fallos: las 47 grabaciones de recuperación permiten evaluar la capacidad de reaccionar ante bloqueos sin necesidad de un modelo separado.
- Integración en pipelines de robótica con replanificación continua: a 2,5-3 decisiones por segundo y 0,29 s por decisión, encaja en bucles de control que replanifican cada 3-4 slots.
- Evaluación reproducible en clúster: el autotest con salidas guardadas (job 9275, H200 NVL) permite validar despliegues y detectar desviaciones de ~1 mm en otras GPU.
- Investigación en políticas basadas en VLM: al partir de Qwen3-VL-2B-Instruct, es un caso de estudio de cómo adaptar un modelo de visión-lenguaje a control robótico con un codificador táctil discreto.
- Despliegue en robot real con guante háptico: requiere el codificador táctil incluido (`vq2_v3_k64x2_delta.pt`) y el código de la rama `gcaddeo/taptic-piggybank` o `gcaddeo/taptic-force`.

## Benchmarks y rendimiento

Métricas offline publicadas en la model card (distancia media entre la trayectoria planificada y la del operador sobre el plan de 1,6 s; menor es mejor):

| Grabaciones held-out | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Held-out del propio entrenamiento (deliberate card + card v2) | 24,4 mm | n/a | +20,7 mm | -0,05 / -0,39 mm |
| Test de card v2 (las 10 grabaciones usadas para puntuar los modelos card v2) | 25,7 mm | n/a | +19,7 mm | -0,07 / -0,31 mm |

Comprobaciones en clúster (job 9275):

| Comprobación | Resultado |
|---|---|
| Autotest en NVIDIA H200 NVL | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,29 s por decisión, 8,0 GiB de memoria GPU |
| Wrapper frente a evaluación offline (88 decisiones de 3 demostraciones held-out) | 0,5 mm de media (una muestra a la vez en lugar de en lote) |

En otra GPU se espera una diferencia de autotest de ~1 mm, que sigue pasando. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada: 8,0 GiB de memoria GPU medidos en el autotest con NVIDIA H200 NVL.
- GPU recomendadas: NVIDIA H200 NVL (entorno de referencia); se espera funcionamiento correcto en otras GPU con ~1 mm de diferencia en el autotest.
- Cabida en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` con subcomando `selftest`, clase `TapticPolicy` y ramas `gcaddeo/taptic-piggybank` o `gcaddeo/taptic-force`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,29 s por decisión; replanificación recomendada cada 3-4 slots (2,5-3 decisiones por segundo); planificación de 1,6 s hacia delante.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/planificación | Rendimiento offline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `..._cardv2rec_haptic` (este) | T-Rex visuotáctil, fluido + recuperación | Plan de 1,6 s | 24,4 mm (held-out propio); 25,7 mm (test card v2) | no disponible | Repo Hugging Face, 8,4 GB |
| `..._cardv2_haptic_base` | T-Rex visuotáctil, solo fluido | Plan de 1,6 s | no disponible en la información | no disponible | Repo Hugging Face |
| `..._cardrec_haptic` | T-Rex visuotáctil, solo recuperación | Plan de 1,6 s | no disponible en la información | no disponible | Repo Hugging Face |

La model card indica que este modelo debe compararse con `..._cardv2_haptic_base` (solo fluido) y `..._cardrec_haptic` (solo recuperación), pero no publica sus cifras en la información disponible. Tampoco se detallan modelos comparables de otros autores.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Tarea muy específica: la política está entrenada para una única instrucción ("Take the credit card and insert it in the wallet.") y un único par de objetos (tarjeta y cartera); no se documenta generalización a otras tareas.
- Dependencia del codificador táctil: es obligatorio usar `touch_encoder/vq2_v3_k64x2_delta.pt`; otro codificador invalida las estadísticas de normalización.
- Sensibilidad a la modalidad: enmascarar las cámaras cerca del contacto empeora la distancia media en +19,7 a +20,7 mm, lo que indica dependencia crítica de la visión en el momento del contacto.
- El tacto aporta poco en la métrica offline (-0,05 a -0,39 mm), aunque la card recomienda estudiar su efecto con `touch_off`.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de trayectorias incorrectas: la card pide registrar fallos concretos (fallo de agarre, tarjeta caída, impacto en el borde, tarjeta doblada, exceso de fuerza, no liberar, vacilación).
- Desviación entre GPU: en GPU distinta de H200 NVL se espera ~1 mm de diferencia en el autotest.
- No se documentan sesgos, idiomas soportados ni cuantizaciones; el formato es PyTorch (`model.pt`), no GGUF ni safetensors.
- El repositorio se creó el 17 de diciembre de 2026 con 0 descargas y 0 likes; no hay evidencia de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TAPTIC/2026-12-17_cardv2rec_haptic
- Conjunto de datos de inserción fluida: `TAPTIC/credit_card_new` (referenciado en la model card)
- Conjunto de datos de recuperación deliberada: `TAPTIC/credit_card_recovery` (referenciado en la model card)
- Documentación de despliegue: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5, referenciada en la model card)
- Ramas de código: `gcaddeo/taptic-piggybank` y `gcaddeo/taptic-force` (referenciadas en la model card)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
