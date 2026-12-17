# TAPTIC/2026-12-04_cardv2_haptic_base

## Resumen

TAPTIC/2026-12-04_cardv2_haptic_base es una política robótica de manipulación (visión-lenguaje-acción) desarrollada por TAPTIC, construida sobre T-Rex (repo hsp-iit/T-Rex) y afinada sobre demostraciones de la tarea "Take the credit card and insert it in the wallet". Parte del modelo base T3, preentrenado con datos con retroalimentación táctil, y se ha entrenado con 130 grabaciones (incluyendo las 100 de la colección del 2 de diciembre más 30 añadidas en poses cercanas) registradas con guante háptico.

El modelo es la referencia del estudio de tacto de TAPTIC: las variantes arquitectónicas (`..._haptic_visiondeg`, `..._haptic_forcetargets`) y la variante sin cámara de muñeca (`..._haptic_nowrist`) son esta misma receta con un único cambio cada una. Es relevante porque documenta de forma reproducible el efecto del feedback táctil en una política de inserción precisa, con métricas offline y un protocolo de evaluación en robot.

El repositorio ocupa 8,4 GB e incluye pesos (`model.pt`), el codificador táctil (`vq2_v3_k64x2_delta.pt`), estadísticas de normalización, un autotest con 8 decisiones registradas y checksums. El modelo se ejecuta con un commit fijado del repositorio T-Rex y requiere el modelo base Qwen3-VL-2B-Instruct.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción (T-Rex) con codificador táctil VQ-VAE; backbone Qwen3-VL-2B-Instruct |
| Parámetros totales | No disponible (pesos de 8,4 GB en `model.pt`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en `model.pt`, sin variantes GGUF/cuantizadas publicadas) |
| Idiomas soportados | No disponible (instrucción en inglés: "Take the credit card and insert it in the wallet.") |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`checkpoint/model.pt`) + codificador táctil `.pt` + `stats_data.json`, `config.json`, `processor/` |

## Arquitectura y entrenamiento

La política sigue el diseño T-Rex: un modelo de visión-lenguaje (Qwen3-VL-2B-Instruct) que recibe la instrucción de tarea, imágenes de cámara (incluida la cámara de muñeca) y una representación táctil codificada mediante un VQ-VAE (`vq2_v3_k64x2_delta.pt`) con estadísticas de fuerza asociadas. La salida es una planificación de trayectoria de 1,6 s de horizonte, con una latencia de unos 0,26 s por decisión.

El entrenamiento se realizó sobre 130 grabaciones de la colección `TAPTIC/credit_card_new` (revisión del 3 de diciembre), registradas con retroalimentación táctil al operador. Se usaron grabaciones completas (incluido el release, con la última acción repetida tras el final) y se conservaron los frames alrededor de las pausas de teleoperación. El ajuste fue de 17 épocas, aproximadamente 10.000 pasos de entrenamiento. El modelo parte de T3, un base mid-trained con datos con feedback y el mismo número de grabaciones por tarea que el base sin feedback. No se especifica el número de tokens de entrenamiento ni si hubo RLHF/DPO (no disponible).

## Capacidades

- Generación de trayectorias de manipulación para la tarea de insertar una tarjeta de crédito en una cartera, con planificación a 1,6 s de horizonte.
- Fusión multimodal: instrucción textual, cámaras (incluida cámara de muñeca) y señal táctil codificada.
- Modo de ablación táctil (`touch_off=True`) que alimenta al modelo las entradas de "tacto ausente" con las que fue entrenado.
- Registro de flags `touch_off` / `wrist_off` en cada salida para trazabilidad de decisiones.
- Autotest reproducible con 8 decisiones de una demostración retenida (`cardv2_haptic_base_selftest.npz`).
- No dispone de tool calling, agentes multi-paso, capacidades multilingües ni modo de razonamiento explícito (no disponible / no aplica a una política robótica).

## Casos de uso

- Inserción de tarjetas en cartera en robótica de manipulación: el modelo planifica trayectorias de 1,6 s con re-planificación cada 3-4 slots (2,5-3 decisiones por segundo), adecuado para tareas de inserción con tolerancia milimétrica.
- Investigación en aprendizaje con feedback táctil: sirve como referencia del estudio de tacto de TAPTIC para comparar contra `..._cardv2_nohaptic_base`, `..._cardv2_haptic_nowrist`, `..._cardv2_haptic_visiondeg` y `..._cardv2_haptic_forcetargets`.
- Evaluación de ablaciones en robot: el flag `touch_off` permite medir en línea cuánto depende la política del tacto sin reentrenar.
- Validación de pipelines de despliegue: el autotest con checksums (`SHA256SUMS`) y el script `taptic_policy.py selftest` permiten verificar la integridad del checkpoint antes de un experimento.
- Recolección de datos comparativos: el protocolo de la model card define qué registrar por ensayo (éxito, fallo, posiciones, `slow_ns`, `latency_ms`, `touch_valid`, `commands`) para comparar modelos sobre las mismas colocaciones de tarjeta y cartera.
- Reproducción de experimentos de investigación: el commit fijado `53b9952` de la rama `gcaddeo/taptic-force` garantiza que los resultados sean reproducibles con el código exacto.

## Benchmarks y rendimiento

Métricas offline de la model card: distancia media entre el movimiento planificado y el del operador sobre el plan de 1,6 s (menor es mejor). Las puntuaciones offline solo ordenan modelos; el robot decide.

| Grabaciones retenidas | Grabación completa | Release | Cámaras enmascaradas cerca del contacto | Touch off |
|---|---|---|---|---|
| Con feedback de guante (TAPTIC) | 24,8 mm | 49,3 mm | +12,2 mm | +0,01 / +0,14 mm |
| Sin feedback de guante (NOHAPTIC) | 28,3 mm | 48,9 mm | +8,0 mm | +0,02 / +0,22 mm |

Comprobaciones en clúster de entrenamiento (job 8152):

| Comprobación | Resultado |
|---|---|
| Autotest en NVIDIA L40S | PASS: 0,00 mm, 0,00 grados, entradas táctiles idénticas; 0,25 s por decisión; 7,9 GiB de memoria GPU |
| Wrapper frente a evaluación offline (88 decisiones de 3 demostraciones retenidas) | 1,0 mm de media (muestra a muestra en lugar de en lote) |

En otro tipo de GPU se espera una diferencia de autotest de aproximadamente 1 mm, que sigue pasando.

## Requisitos de hardware

- VRAM estimada: 7,9 GiB de memoria GPU medidas en el autotest con NVIDIA L40S.
- GPU recomendadas: NVIDIA L40S (donde se generaron las salidas guardadas); en otros tipos de GPU se espera una diferencia de autotest de ~1 mm.
- GPU de consumo: no disponible (no se documenta prueba en RTX 4090 ni similares).
- Modelo base adicional: requiere `Qwen3-VL-2B-Instruct` descargado localmente (`~/models/Qwen3-VL-2B-Instruct`).
- Despliegue: script `scripts/taptic/deploy/taptic_policy.py` del repo T-Rex (commit `53b9952`); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,26 s por decisión (0,25 s medidos en L40S); re-planificar cada 3-4 slots, 2,5-3 decisiones por segundo; nunca dejar que el plan se agote.

## Comparativa con modelos similares

| Modelo | Tacto | Cámara de muñeca | Grabación completa | Distancia offline (grabación completa) | Licencia |
|---|---|---|---|---|---|
| `..._cardv2_haptic_base` (este) | Sí (referencia) | Sí | Sí | 24,8 mm (TAPTIC) / 28,3 mm (NOHAPTIC) | No disponible |
| `..._cardv2_nohaptic_base` | No | Sí | Sí | No disponible | No disponible |
| `..._cardv2_haptic_nowrist` | Sí | No | Sí | No disponible | No disponible |
| `..._cardv2_haptic_visiondeg` | Sí | Sí | Sí | No disponible | No disponible |
| `..._cardv2_haptic_forcetargets` | Sí | Sí | Sí | No disponible | No disponible |

Todas las variantes comparten receta (17 épocas, ~10.000 pasos, grabaciones completas con release y frames de pausas de teleoperación) y difieren en un único cambio cada una; los datos de rendimiento de las variantes no están incluidos en la información disponible.

## Limitaciones y advertencias

- Tarea única: la política está especializada en "Take the credit card and insert it in the wallet"; no se documenta generalización a otras tareas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Dependencia de código fijado: el modelo solo está validado con el commit `53b9952` de la rama `gcaddeo/taptic-force`; commits posteriores pueden cambiar el comportamiento.
- Dependencia del modelo base Qwen3-VL-2B-Instruct y del codificador táctil `vq2_v3_k64x2_delta.pt` (debe usarse ese archivo concreto).
- La señal táctil tiene impacto bajo en la métrica offline (+0,01/+0,14 mm con touch off), aunque la ablación en robot está definida para medir su efecto real.
- Las cámaras enmascaradas cerca del contacto degradan la métrica (+12,2 mm en TAPTIC, +8,0 mm en NOHAPTIC), lo que indica dependencia de la visión en la fase de contacto.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la planificación puede fallar en inserción (tarjeta que resbala, golpea el borde de la cartera, no se libera, etc., según la lista de fallos de la model card).
- Diferencia esperada de ~1 mm en el autotest al cambiar de GPU; el autotest debe ejecutarse tras copiar el repositorio (`sha256sum -c SHA256SUMS`).
- No se documentan sesgos, idiomas soportados ni límites de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/TAPTIC/2026-12-04_cardv2_haptic_base
- Repositorio de código (commit fijado): https://github.com/hsp-iit/T-Rex (commit `53b9952c04a0348c07f1543de879dd4ccedd44fa`, rama `gcaddeo/taptic-force`)
- Instrucciones de ejecución: `HOW_TO_RUN.md` (en el repositorio del modelo)
- Documentación de despliegue de referencia: `deploy/taptic_piggybank_20261129/README.md` (secciones 2-5)
- Modelo base: Qwen3-VL-2B-Instruct (no se incluye URL en la información disponible)
