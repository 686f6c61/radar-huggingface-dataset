# TAPTIC/2026-12-02_glass_haptic_base

## Resumen

TAPTIC/2026-12-02_glass_haptic_base es una política robótica (policy) de manipulación visuotáctil desarrollada por TAPTIC y construida sobre el framework T-Rex del instituto HSP-IIT. El modelo ejecuta la instrucción "Gently grasp the plastic glass and move it to the target spot" y está especializado en la tarea concreta de agarrar un vaso de plástico y trasladarlo a una posición objetivo, usando como entrada imágenes de una cámara de muñeca y señales táctiles de un guante con retroalimentación de fuerza.

Técnicamente no es un modelo de lenguaje, sino una política de robot basada en un VLM de 2B parámetros (Qwen3-VL-2B-Instruct) como backbone, acoplada a un codificador táctil VQ-VAE (vq2_v3_k64x2_delta). El checkpoint pesa 8,4 GB y planifica 1,6 s hacia delante con unas 0,26 s por decisión. Es relevante porque forma parte de un estudio de ablación sistemático sobre el papel del tacto en tareas de agarre: existe una variante sin retroalimentación táctil y otra con la cámara de muñeca desactivada, lo que permite cuantificar la contribución de cada modalidad.

La ficha se basa únicamente en la model card publicada; no hay información sobre licencia, idiomas ni benchmarks estándar de LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visuotáctil basada en VLM (Qwen3-VL-2B-Instruct) + codificador táctil VQ-VAE (vq2_v3_k64x2_delta) |
| Parámetros totales | No disponible (backbone Qwen3-VL-2B-Instruct; checkpoint de 8,4 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (horizonte de planificación de 1,6 s) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (instrucción en inglés) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`), más `training_args.json`, `stats_data.json`, `config.json`, `processor/` y checkpoint táctil `.pt` |
| Tarea | "Gently grasp the plastic glass and move it to the target spot" |
| Entrada | Cámara de muñeca + señal táctil (guante con feedback de fuerza) |
| Latencia | ~0,26 s por decisión |
| Memoria GPU | 7,9 GiB (verificado en NVIDIA L40S) |
| Repositorio | 8,4 GB |

## Arquitectura y entrenamiento

La política se construye sobre T-Rex, un framework de políticas robóticas que utiliza un VLM como backbone para interpretar la instrucción y las observaciones visuales, y un codificador táctil independiente (VQ-VAE con configuración k64x2_delta) que comprime las señales de fuerza del guante en un espacio latente discreto. El modelo parte de T3, una base entrenada con datos de retroalimentación táctil activada y el mismo número de grabaciones por tarea que la base sin feedback.

El entrenamiento se realizó sobre las demostraciones de `TAPTIC/grasp_plastic_glasses`, grabadas con retroalimentación táctil al operador. La receta incluye las grabaciones completas (incluida la fase de liberación, con la última acción repetida más allá del final), los fotogramas alrededor de las pausas de teleoperación del operador y 60 épocas. Respecto a la variante anterior (`2026-12-02_glass_haptic_endpad`), incorpora la corrección de pausas de teleoperación y sustituye a esa carpeta en el estudio de tacto. Existen dos variantes de comparación: `..._glass_nohaptic_base` (sin demostraciones táctiles) y `..._glass_haptic_nowrist` (mismos datos, cámara de muñeca desactivada).

## Capacidades

- Ejecución de una tarea robótica de manipulación específica: agarrar un vaso de plástico y trasladarlo a un punto objetivo.
- Planificación de movimiento a 1,6 s de horizonte, con re-planificación cada 3-4 slots (2,5-3 decisiones por segundo).
- Fusión de dos modalidades de entrada: visión (cámara de muñeca) y tacto (codificador VQ-VAE de fuerza).
- Modo de ablación `touch_off`: el modelo recibe las entradas de "tacto ausente" con las que fue entrenado, permitiendo evaluar la contribución del tacto.
- Registro de flags `touch_off` / `wrist_off` en cada salida para trazabilidad experimental.
- Autotest integrado (`selftest`) con comparación determinista de salidas.
- No dispone de generación de texto libre, tool calling, agentes ni capacidades multilingües en el sentido de un LLM general.

## Casos de uso

- Estudio de ablación del tacto en agarre: el modelo es la referencia "wrist-on" del estudio de tacto sobre vasos; se compara contra `..._glass_nohaptic_base` y `..._glass_haptic_nowrist` en las mismas colocaciones de vaso, alternando ensayos, para cuantificar el efecto de la retroalimentación táctil.
- Manipulación de objetos frágiles en robot: la política está entrenada para agarrar sin deformar el vaso; su uso en producción requeriría validar la tasa de éxito y los modos de fallo (agarre fallido, vaso deformado, deslizamiento, liberación incorrecta).
- Re-planificación en bucle cerrado a 2,5-3 Hz: integrable en un controlador robótico que re-planifica cada 3-4 slots y nunca deja agotar el plan de 1,6 s.
- Evaluación offline reproducible: el archivo `selftest/glass_haptic_base_selftest.npz` contiene 8 decisiones de una demostración reservada con las salidas calculadas en el clúster de entrenamiento, útil para verificar la instalación (PASS con 0,00 mm / 0,00 deg en L40S; ~1 mm de diferencia en otro tipo de GPU).
- Investigación en políticas visuotáctiles: la receta (VLM + VQ-VAE táctil, 60 épocas, grabaciones completas) sirve como referencia metodológica para otras tareas de agarre.
- Benchmark interno de comparación entre modelos: la model card define un protocolo de registro (éxito, causa de fallo, posiciones de vaso y objetivo, tiempo, y por decisión `slow_ns`, `latency_ms`, `touch_valid`, `commands`) para comparar políticas en las mismas condiciones.

## Benchmarks y rendimiento

Resultados offline publicados en la model card (distancia media entre el movimiento planificado y el del operador sobre el plan de 1,6 s; menor es mejor):

| Grabaciones reservadas | Grabación completa | Liberación | Cámaras enmascaradas cerca del contacto | Tacto desactivado (limpio / cámaras enmascaradas) |
|---|---|---|---|---|
| Vasos con feedback de guante (TAPTIC) (mismo tipo) | 22,9 mm | 28,9 mm | +52,2 mm | +0,17 / +0,06 mm |
| Vasos sin feedback de guante (NOHAPTIC) | 31,3 mm | 37,2 mm | +52,7 mm | +0,10 / +0,10 mm |

Verificaciones en el clúster de entrenamiento (job 7988):

| Comprobación | Resultado |
|---|---|
| Autotest en NVIDIA L40S | PASS: 0,00 mm, 0,00 deg, entradas táctiles idénticas; 0,26 s por decisión, 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (27 decisiones de 3 demostraciones reservadas) | 0,9 mm de media (una muestra a la vez en lugar de un lote) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU medidas en NVIDIA L40S durante el autotest.
- GPU recomendadas: NVIDIA L40S (verificada en el clúster de entrenamiento); en otro tipo de GPU se espera una diferencia de autotest de ~1 mm, que sigue pasando.
- Compatibilidad con GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: script `scripts/taptic/deploy/taptic_policy.py` del repositorio T-Rex (commit `53b9952`, rama `gcaddeo/taptic-force`), con clase `TapticPolicy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,26 s por decisión; re-planificación cada 3-4 slots (2,5-3 decisiones por segundo); planificación con horizonte de 1,6 s.
- Dependencias: backbone `Qwen3-VL-2B-Instruct` en ruta local (`~/models/Qwen3-VL-2B-Instruct`) y archivo táctil `touch_encoder/vq2_v3_k64x2_delta.pt`.

## Comparativa con modelos similares

| Modelo | Datos de entrenamiento | Cámara de muñeca | Tacto | Métrica offline (mismo tipo) | Licencia |
|---|---|---|---|---|---|
| `2026-12-02_glass_haptic_base` (este) | Grabaciones con feedback de guante | Activada | Activado | 22,9 mm | No disponible |
| `..._glass_nohaptic_base` | Grabaciones sin feedback de guante | Activada | Desactivado | No disponible | No disponible |
| `..._glass_haptic_nowrist` | Mismos datos que este | Desactivada | Activado | No disponible | No disponible |
| `2026-12-02_glass_haptic_endpad` | Receta anterior (sin corrección de pausas) | Activada | Activado | No disponible | No disponible |

La model card indica que este modelo sustituye a `2026-12-02_glass_haptic_endpad` en el estudio de tacto y que la comparación se realiza contra las variantes nohaptic y nowrist. No se proporcionan tablas comparativas de rendimiento entre ellas.

## Limitaciones y advertencias

- Tarea única: la política está entrenada solo para "agarrar un vaso de plástico y moverlo al punto objetivo"; no es un modelo generalista.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; hay que consultar con el autor antes de cualquier despliegue en producción.
- Idiomas no disponibles: la instrucción está en inglés y no hay información sobre otras lenguas.
- Riesgo de fallo en agarre: la model card enumera modos de fallo esperados (agarre fallido, vaso apretado o deformado, deslizamiento o caída, no liberar, liberar en lugar incorrecto, titubeo o parada) que deben monitorizarse.
- Dependencia de código fijado: el modelo solo está validado con el commit `53b9952` de la rama `gcaddeo/taptic-force`; commits posteriores pueden cambiar el comportamiento.
- Sensibilidad a la GPU: en GPU distinta a la L40S se espera ~1 mm de diferencia en el autotest.
- Dependencia del archivo táctil correcto: debe usarse `touch_encoder/vq2_v3_k64x2_delta.pt`; otro codificador invalida la política.
- Los resultados offline solo ordenan modelos; la model card advierte explícitamente de que "el robot decide", es decir, la métrica offline no sustituye la evaluación en robot.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de la distribución de las demostraciones de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/TAPTIC/2026-12-02_glass_haptic_base
- Repositorio de código T-Rex: https://github.com/hsp-iit/T-Rex (commit `53b9952c04a0348c07f1543de879dd4ccedd44fa`, rama `gcaddeo/taptic-force`)
- Instrucciones de ejecución: `HOW_TO_RUN.md` en el repositorio del modelo
- Dataset de demostraciones: `TAPTIC/grasp_plastic_glasses` (en Hugging Face)
- README de referencia de despliegue: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5) en el repositorio T-Rex
