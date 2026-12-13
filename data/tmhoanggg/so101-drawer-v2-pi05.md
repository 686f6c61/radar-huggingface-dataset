# tmhoanggg/so101-drawer-v2-pi05

## Resumen

El repositorio `tmhoanggg/so101-drawer-v2-pi05` contiene una coleccion de checkpoints de politicas de robotica (vision-language-action, VLA) obtenidos mediante fine-tuning de `lerobot/pi05_base` sobre el dataset de manipulacion `tmhoanggg/so101-drawer-v2`. No se trata de un modelo de lenguaje generativo al uso, sino de un conjunto de policies experimentales entrenadas con LeRobot para controlar un brazo robotico SO-101 en una tarea concreta de apertura de cajon, con cuatro instrucciones distintas segun el color del bloque.

El trabajo compara varias estrategias de codificador visual (encoder swapping): SigLIP original de pi0.5 congelado, VIRGIL, DINOv2-base, y una variante principal que inyecta un encoder auxiliar en una rama lateral. Todas las variantes se entrenan con la misma receta (30k pasos, batch 64, learning rate 2.5e-5 con decaimiento a 2.5e-6, warmup de 1k pasos, acciones en joints absolutos, chunk de 50, normalizacion por cuantiles).

Es relevante en el contexto de investigacion en robotica porque documenta de forma sistematica como afecta sustituir o complementar el encoder visual de un VLA preentrenado, con checkpoints intermedios cada 5k pasos y scripts de rollout incluidos. El repositorio es de gran tamano (228.8 GB) por acumular decenas de checkpoints completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en pi0.5 (Gemma + action expert) con encoder visual intercambiable |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un VLA que combina un backbone tipo Gemma con un "action expert" dedicado a predecir acciones motoras. En este fine-tuning el encoder visual original (SigLIP de pi0.5) se congela y se entrena el resto (Gemma + action expert). La observacion incluye dos camaras (frontal y de muneca) y el modelo predice acciones en joints absolutos con horizonte de chunk de 50 pasos, normalizadas por cuantiles.

El repositorio explora varias configuraciones experimentales, cada una en su propia carpeta de checkpoints: (1) `official_frozen_*`, con SigLIP congelado; (2) `virgil_vit_*` y `dinov2_*`, que sustituyen SigLIP por VIRGIL o DINOv2-base congelados y anaden un proyector nuevo; (3) `option3_virgil_pred_*`, metodo principal, que inyecta el encoder auxiliar en una rama lateral; (4) `option3_<enc>_*` y `dynaflip_<enc>_*`, solo para la tarea stack-cup; y (5) `virgil_vit_swapv2_*`, con entrenamiento en dos etapas (2k pasos solo proyector a lr 1e-4, luego la receta con aumento de imagen). La receta comun es 30k pasos con batch 64, learning rate 2.5e-5 con decaimiento a 2.5e-6 y warmup de 1k pasos. Se menciona un commit concreto de LeRobot (f5c9bc02) y la dependencia de `github.com/tmhoanggg/r3m` para VIRGIL y DINOv2.

## Capacidades

- Control de robot manipulador SO-101 en tarea de apertura de cajon con cuatro instrucciones distintas basadas en color de bloque.
- Percepcion visual multimodal con dos camaras (frontal y de muneca).
- Prediccion de acciones en joints absolutos con chunk de 50 pasos.
- Intercambio de encoder visual (SigLIP, VIRGIL, DINOv2) mediante scripts de `encoder_swap.py`.
- Inyeccion de ramas auxiliares de encoder mediante `aux_inject.py`.
- Rollout configurable con `lerobot_rollout_pi05.py` y variables de entorno (`PI05_ENCODER`, `PI05_AUX`).
- Checkpoints intermedios cada 5k pasos para evaluar la evolucion del entrenamiento.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes genericos ni multilingueismo.

## Casos de uso

- Investigacion en encoder swapping para VLA: comparar SigLIP, VIRGIL y DINOv2 en la misma tarea y receta permite aislar el efecto del codificador visual sobre el rendimiento de la politica.
- Reproduccion de experimentos de robotica: los checkpoints cada 5k pasos y los scripts incluidos permiten reproducir curvas de aprendizaje y validar la receta de fine-tuning.
- Benchmark de manipulacion con SO-101: usar la tarea de apertura de cajon como prueba controlada para nuevas tecnicas de inyeccion de encoders auxiliares.
- Desarrollo de pipelines de rollout: `lerobot_rollout_pi05.py` sirve como base para integrar la politica en entornos simulados o reales con LeRobot.
- Estudio de normalizacion de acciones: la variante `official_frozen_relative_*` con acciones relativas (gripper absoluto) permite comparar esquemas de representacion de acciones.
- Docencia y divulgacion: el repositorio ilustra de forma concreta como se estructura un experimento de fine-tuning de un VLA con multiples ablaciones y checkpoints versionados.
- Evaluacion de ramas auxiliares (option3, DynaFLIP): permite medir si una rama lateral con encoder adicional mejora la politica base sin reentrenar el backbone completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona un valor aislado de LIBERO (55.08) asociado al encoder del metodo principal (`option3_virgil_pred_*`), sin tabla comparativa de metricas por checkpoint ni resultados de evaluacion en la tarea de cajon.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 228.8 GB por acumular decenas de checkpoints, pero un unico checkpoint seria mucho menor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: rollout mediante `code/lerobot_rollout_pi05.py` sobre LeRobot; VIRGIL y DINOv2 requieren `github.com/tmhoanggg/r3m` en `PYTHONPATH`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Encoder visual | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-drawer-v2-pi05 (este) | pi05_base | SigLIP / VIRGIL / DINOv2 (intercambiable) | Apertura de cajon SO-101 | no disponible | Hugging Face (repo publico) |
| lerobot/pi05_base | pi0.5 | SigLIP | VLA generalista | no disponible | Hugging Face |
| Otras policies LeRobot para SO-101 | variable | variable | manipulacion | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado exclusivamente para la tarea de apertura de cajon con SO-101 y cuatro instrucciones de color; no generaliza a otras tareas ni robots sin reentrenamiento.
- Licencia no especificada: no se indica licencia en la model card ni en los metadatos, lo que impide confirmar si el uso comercial esta permitido. Conviene contactar con el autor antes de cualquier uso en produccion.
- Idiomas no documentados: las instrucciones son cuatro y en un unico idioma no declarado; no hay soporte multilingue verificado.
- Dependencias fragiles: requiere un commit concreto de LeRobot (f5c9bc02) y el repositorio externo `r3m` para VIRGIL y DINOv2, lo que puede romper la reproducibilidad si esos repos cambian.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento en la tarea objetivo, solo el valor aislado de LIBERO del encoder principal.
- Riesgo de sobreajuste al dataset: 30k pasos sobre un unico dataset pequeno de manipulacion puede producir politicas poco robustas ante variaciones de iluminacion, posicion de camara u objetos.
- Tamano del repositorio (228.8 GB): descargar el repo completo es costoso; conviene descargar solo la carpeta del checkpoint de interes.
- Sin garantias de seguridad fisica: al tratarse de una politica para robot real, su despliegue requiere supervision y limites de seguridad en el hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tmhoanggg/so101-drawer-v2-pi05
- Dataset de entrenamiento: https://huggingface.co/datasets/tmhoanggg/so101-drawer-v2
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Repositorio r3m (dependencia para VIRGIL y DINOv2): https://github.com/tmhoanggg/r3m
