# OpenRAL/rskill-nat_vla-so101-pretrained

## Resumen

NaT VLA 450M es un modelo vision-language-action (VLA) de caracter general para control robótico, desarrollado por OpenRAL a partir del checkpoint pretrenado `ahad-j/nat-vla-450m`. El modelo combina el backbone multimodal LiquidAI LFM2-VL-450M (SigLIP2 como encoder visual y LFM2-350M como modelo de lenguaje) con un tokenizador neuronal de acciones NAT congelado de 63M de parámetros. El paquete publicado en Hugging Face es un manifiesto rSkill de OpenRAL que empaqueta los pesos originales fijados por commit, junto con las estadísticas de normalización y las convenciones de articulaciones necesarias para ejecutarlo sobre un brazo SO-101 follower.

El modelo resuelve el problema de generar comandos motores de 6 grados de libertad (5 articulaciones del brazo más pinza) a partir de dos cámaras RGB (vista general fija y muñeca) y una instrucción en lenguaje natural. Predice fragmentos de 32 pasos de comando articular absoluto en grados servo de LeRobot y reproduce 16 pasos por fragmento. Es relevante porque demuestra un enfoque de tokenización neuronal de acciones que unifica múltiples embodiments (DROID, Bridge, RT-1, BC-Z, Franka, YAM bimanual y SO-100/101) en un único espacio de tokens de acción, lo que permite transferencia zero-shot y sirve como base para fine-tuning.

El checkpoint publicado no está afinado en ninguna tarea de OpenRAL: es el modelo pretrenado ejecutado en zero-shot sobre SO-101, pensado como punto de partida para ajuste fino o para sondear comportamiento zero-shot. Los pesos se distribuyen bajo la licencia LFM Open License v1.0, con uso comercial permitido solo por debajo de 10 millones de dólares de ingresos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action: LFM2-VL-450M (SigLIP2 + LFM2-350M) + tokenizador NAT congelado de 63M |
| Parametros totales | 450M (backbone) + 63M (tokenizador NAT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (único dtype documentado) |
| Idiomas soportados | en |
| Licencia | lfm1.0 (LFM Open License v1.0; uso comercial solo bajo 10M USD de ingresos) |
| Formato de pesos | safetensors (vía `hf://ahad-j/nat-vla-450m@a5c2e13d...`), manifiesto rSkill |
| Librería | lerobot |
| Pipeline | robotics |
| VRAM mínima | 1.5 GB (bf16) |
| Latencia declarada | 500 ms |
| Chunk de acción | 32 pasos predichos, 16 reproducidos |
| Entrada de estado | `(6,)` float32 en grados servo LeRobot, pinza 0–100 |
| Entrada visual | 2 cámaras RGB HWC uint8, mínimo 224 x 224 |
| Salida | acción articular absoluta 6-D por paso |
| Embodiment soportado | `so101_follower` (sim zero-shot) |

## Arquitectura y entrenamiento

NaT VLA se construye sobre LFM2-VL-450M, un modelo multimodal que empareja el encoder visual SigLIP2 con el modelo de lenguaje LFM2-350M. La innovación central es el tokenizador neuronal de acciones NAT, un módulo congelado de 63M de parámetros que comprime un fragmento de 32 pasos de acción en 4 latentes, mapeados a un vocabulario de 25.600 tokens de acción. El modelo de lenguaje genera estos tokens de acción de forma voraz (greedy), y `select_action` emite cada paso en cuanto se decodifican sus tokens, lo que permite streaming paso a paso. El prompt incluye el nombre de la tarea, la configuración del robot, el estado discretizado en bins y el modo de control.

El pretrenamiento se realizó durante 95.315 pasos con batch de 12 sobre un conjunto mixto de datos: DROID, Bridge, RT-1, BC-Z, Franka, YAM bimanual y SO-100/101. La normalización de las articulaciones SO-ARM proviene del pipeline de datos de MolmoAct2 (percentiles 1 y 99 agrupados, etiqueta `so100_so101_molmoact2`), que en su mayoría usa la convención de calibración antigua de LeRobot. El manifiesto incluye un `joint_affine` que mapea entre esa convención antigua y la calibración actual: shoulder_lift `[-1, 87]`, elbow `[1, 86]`, identidad en el resto, con offsets ajustados sobre poses iniciales de episodios y verificados con mediana agrupada a unos ±5°. El código de la política está en el PR `huggingface/lerobot#5416` (Apache-2.0); lerobot 0.7.0 es anterior a esa integración, por lo que se usa la copia vendorizada en el commit de merge.

## Capacidades

- Generación de comandos motores de 6 grados de libertad (5 articulaciones + pinza) en grados servo LeRobot.
- Control a partir de dos cámaras RGB (vista general fija y muñeca) y una instrucción en lenguaje natural.
- Predicción de fragmentos de acción de 32 pasos con reproducción de 16 pasos por chunk.
- Ejecución zero-shot sobre el embodiment SO-101 follower en simulación.
- Punto de partida para fine-tuning en tareas específicas de manipulación.
- Tokenización neuronal de acciones que unifica múltiples embodiments en un espacio común.
- Capacidad multimodal visión-lenguaje heredada del backbone LFM2-VL-450M.
- Soporte multilingüe limitado al inglés (según la model card).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso de agentes.

## Casos de uso

- Base para fine-tuning en manipulación con SO-101: el checkpoint pretrenado sirve como inicialización para ajustar una política específica de tarea sobre el brazo SO-101, aprovechando el espacio de acciones NAT ya alineado con las estadísticas de normalización del embodiment.
- Sondeo de comportamiento zero-shot: permite evaluar cómo se comporta un modelo generalista en una tarea no vista (por ejemplo, inserción de tubo en la escena `so101_box`), documentando el fallo esperado como referencia de línea base.
- Investigación en tokenización de acciones: útil para estudiar la transferencia entre embodiments y la calidad de la representación latente de 4 latentes por fragmento de 32 pasos.
- Prototipado de políticas VLA en simulación: con 1,5 GB de VRAM y 500 ms de latencia, permite iterar en entornos simulados de bajo coste antes de pasar a hardware real.
- Recolección de datos y evaluación comparativa: sirve como política de referencia para comparar contra fine-tunes o variantes en el mismo conjunto de tareas SO-101.
- Demostración de integración lerobot: el manifiesto rSkill y el código de política permiten validar el flujo de observación → acción con dos cámaras y estado de 6 dimensiones en pipelines lerobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima estimada: 1,5 GB en bf16 (según el manifiesto).
- Cabe en GPU de consumo: cualquier GPU con al menos 2 GB de VRAM en bf16 (por ejemplo, GTX 1650, RTX 3050 en adelante).
- GPU recomendadas para producción: no disponible en la información; por el tamaño, una RTX 4090 o A100 estarían sobredimensionadas para inferencia simple.
- Opciones de despliegue: runtime PyTorch documentado; integración vía lerobot (`openral_sim.policies.nat_vla`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia declarada: 500 ms.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NaT VLA 450M (este) | 450M + 63M tokenizador | no disponible | VLA con tokenizador neuronal de acciones, multi-embodiment | lfm1.0 | Hugging Face vía manifiesto rSkill |
| MolmoAct2-SO100_101 | no disponible | no disponible | Política para SO-100/101, fuente de norm_stats | no disponible | Hugging Face (allenai) |
| LFM2-VL-450M | 450M | no disponible | Modelo visión-lenguaje base | LFM Open License v1.0 | Hugging Face (LiquidAI) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no está afinado en ninguna tarea de OpenRAL; en zero-shot el brazo se detiene antes del objetivo (comportamiento esperado de un modelo pretrenado en tarea no vista).
- Solo se ha validado el embodiment `so101_follower` en simulación; el soporte en hardware real no está confirmado más allá de la mención de la sección "Real SO-101 zero-shot".
- La convención de articulaciones es crítica: usar estadísticas de un único dataset con convención nueva provocó que el brazo real girara hacia atrás y llevara shoulder_lift a su tope. Es necesario aplicar el `joint_affine` documentado.
- Licencia LFM Open License v1.0: uso comercial permitido solo por debajo de 10 millones de dólares de ingresos anuales; por encima requiere licencia adicional.
- Idioma limitado al inglés.
- Riesgo de alucinación en la generación de acciones no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- Dependencia de versión de lerobot: lerobot 0.7.0 no incluye la política `nat_vla`; se requiere la copia vendorizada del commit de merge.
- Latencia de 500 ms por paso puede ser limitante para control reactivo de alta frecuencia.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-nat_vla-so101-pretrained
- Pesos originales: https://huggingface.co/ahad-j/nat-vla-450m
- Estadísticas de normalización: https://huggingface.co/allenai/MolmoAct2-SO100_101
- Paper NAT: https://ahadjawaid.com/nat-paper (arXiv 2611.28873)
- Código lerobot (PR): https://github.com/huggingface/lerobot/pull/5416
