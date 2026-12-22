# tmhoanggg/pi05-oclapo-references

## Resumen

π0.5 reference policy es un checkpoint de política de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario tmhoanggg y derivado de `pi05_base` del proyecto openpi. Se trata de un fine-tuning especializado en ocho tareas de manipulación del entorno de simulación RoboTwin 2.0, empaquetado como directorio de checkpoint openpi (`params/` y `assets/` con estadísticas de normalización) listo para servirse con `serve_policy.py`.

El modelo resuelve el problema de generar acciones de efector final en robótica manipulativa a partir de observaciones visuales y de estado, mediante un bloque de 16 acciones por llamada y acciones absolutas de 20 dimensiones por brazo (xyz, rotación 6D y gripper). Su relevancia radica en que proporciona una receta reproducible de fine-tuning (60k pasos, AdamW con learning rates diferenciados para el action expert y PaliGemma) y resultados de evaluación detallados por tarea y escenario, útiles como referencia para investigadores que trabajan en VLA y en RoboTwin.

El repositorio ocupa 12,4 GB y se distribuye bajo licencia Apache 2.0. No se dispone de información sobre arquitectura interna, número de parámetros ni longitud de contexto más allá de lo que sugiere su origen en openpi `pi05_base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en openpi `pi05_base`; componentes mencionados: action expert y PaliGemma |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoint openpi (`params/` + `assets/`, sin `train_state/`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de openpi `pi05_base` con la configuración `pi05_oclapo_robotwin8`. La model card menciona dos componentes diferenciados en el entrenamiento: un action expert y PaliGemma, con learning rates separados (1e-4 para el action expert y 1e-5 para PaliGemma), lo que indica una arquitectura con un módulo de generación de acciones acoplado a un backbone visión-lenguaje. No se detalla el número de capas, dimensión oculta ni mecanismo de atención.

La receta de entrenamiento comprende 60k pasos en una sola fase, con todos los parámetros entrenados, AdamW, weight decay de 1e-3 en matrices, 1k pasos de warmup con decaimiento coseno hasta 0, grad clip de 1.0, sin EMA, batch de 128 en 2 GPU y semilla 42. La salida es un chunk de 16 acciones, con acciones absolutas de efector final por brazo (xyz + rotación 6D + gripper, 20 dimensiones), aumento de datos solo con color jitter (factores 0.3 / 0.4 / 0.5 / 0.08), sin crop y con imágenes de 224 píxeles.

Los datos de entrenamiento cubren ocho tareas de RoboTwin 2.0: stack_bowls_two, open_laptop, press_stapler, place_shoe, turn_switch, move_can_pot, place_object_basket y pick_dual_bottles, con 800 episodios en total, en versiones clean y randomized.

## Capacidades

- Generación de acciones robóticas de efector final en chunks de 16 pasos por llamada.
- Control bimanual: acciones absolutas de 20 dimensiones por brazo (xyz, rotación 6D y gripper).
- Percepción visual a partir de imágenes de 224 píxeles, con normalización mediante estadísticas incluidas en `assets/`.
- Ejecución de tareas de manipulación específicas: apilar cuencos, abrir portátiles, pulsar grapadoras, colocar zapatos, girar interruptores, mover latas a una olla, colocar objetos en cestas y recoger botellas duales.
- Servido mediante el script `serve_policy.py` de openpi con configuración `pi05_oclapo_robotwin8`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni multilingüismo.

## Casos de uso

- Evaluación comparativa en RoboTwin 2.0: el checkpoint sirve como referencia (baseline) con resultados publicados por tarea y escenario (clean y randomized), útil para medir mejoras de nuevas políticas sobre las mismas ocho tareas.
- Investigación en VLA: la receta de entrenamiento detallada (learning rates, batch, aumentos, chunk de acciones) permite reproducir el fine-tuning y estudiar el efecto de cada hiperparámetro.
- Desarrollo de políticas bimanuales: las acciones de 20 dimensiones por brazo y el chunk de 16 pasos facilitan integrar el modelo en entornos con dos brazos que requieran coordinación, como pick_dual_bottles.
- Simulación de manipulación doméstica: las tareas de open_laptop, turn_switch o place_object_basket permiten probar políticas en escenarios de interacción con objetos cotidianos antes de transferir a hardware real.
- Integración en pipelines openpi: el formato de checkpoint (`params/` + `assets/`) y el script de servido permiten desplegar el modelo como servidor de política dentro de un stack openpi existente.
- Estudio de robustez a perturbaciones visuales: la evaluación separada en clean y randomized, junto con el uso exclusivo de color jitter como aumento, permite analizar la sensibilidad del modelo a cambios de apariencia.

## Benchmarks y rendimiento

Evaluación con 100 episodios por tarea y escenario, semilla 0, ejecutando 16 acciones por llamada:

| Tarea | Clean | Randomized |
|---|---|---|
| stack_bowls_two | 94 | 90 |
| open_laptop | 81 | 89 |
| press_stapler | 55 | 44 |
| place_shoe | 53 | 65 |
| turn_switch | 20 | 20 |
| move_can_pot | 57 | 55 |
| place_object_basket | 75 | 69 |
| pick_dual_bottles | 63 | 48 |
| **Media** | **62,2 %** (58,8-65,5) | **60,0 %** (56,6-63,3) |

Los resultados completos están en `robotwin8/eval/summary.{txt,json}`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponible; el entrenamiento se realizó con 2 GPU (modelo no especificado).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de política de openpi mediante `scripts/serve_policy.py policy:checkpoint --policy.config=pi05_oclapo_robotwin8 --policy.dir=robotwin8`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 reference policy (este) | no disponible | no disponible | 62,2 % clean / 60,0 % randomized en 8 tareas RoboTwin | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| openpi `pi05_base` | no disponible | no disponible | no disponible | no disponible | proyecto openpi |
| Otros checkpoints RoboTwin | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en ocho tareas concretas de RoboTwin 2.0; no se documenta generalización fuera de ellas.
- El rendimiento es muy desigual: turn_switch obtiene un 20 % en ambos escenarios y press_stapler cae de 55 a 44 en randomized, lo que indica tareas con baja fiabilidad.
- No se especifican sesgos, riesgos de alucinación ni comportamiento fuera de distribución; al ser una política robótica, los fallos se traducen en acciones incorrectas sobre el entorno.
- El checkpoint no incluye `train_state/`, por lo que no es directamente reanudable para entrenamiento sin pasos adicionales.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribución específicas más allá de la licencia.
- El repositorio tiene 0 descargas y 0 likes, sin validación de la comunidad; conviene verificar la reproducibilidad de los resultados antes de usarlo en producción.
- No se dispone de información sobre cuantización, latencia ni requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/tmhoanggg/pi05-oclapo-references
- Proyecto openpi: no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
- RoboTwin 2.0: no disponible en la información proporcionada
