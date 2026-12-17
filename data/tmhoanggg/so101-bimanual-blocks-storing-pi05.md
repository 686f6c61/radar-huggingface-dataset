# tmhoanggg/so101-bimanual-blocks-storing-pi05

## Resumen

`tmhoanggg/so101-bimanual-blocks-storing-pi05` es un conjunto de checkpoints de política robótica obtenidos mediante fine-tuning de `lerobot/pi05_base` (pi0.5, el modelo de visión-lenguaje-acción de Physical Intelligence implementado en LeRobot) sobre el dataset `tmhoanggg/so101-bimanual-blocks-storing`. El autor, `tmhoanggg`, publica cuatro variantes de 30k pasos que se diferencian únicamente en la rama auxiliar congelada que se entrena en paralelo al modelo principal: VIRGIL (método propuesto), DINOv2-base, CLIP ViT-B/16 y SigLIP-2.

El problema que aborda es el control bimanual de dos brazos SO-101 para una tarea de almacenamiento de bloques, con acciones de 12 dimensiones (articulaciones absolutas de ambos brazos) y tres cámaras (lateral, muñeca izquierda y muñeca derecha). La relevancia actual es metodológica: el repositorio sirve como comparativa controlada de encoders visuales auxiliares sobre una misma receta de entrenamiento, lo que permite aislar el efecto de la representación visual en el rendimiento de la política.

El repositorio ocupa 108,8 GB, lo que refleja el almacenamiento de los cuatro checkpoints completos junto con el código de rollout y de intercambio de encoders. No se declara licencia, idiomas ni pipeline en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi0.5 (visión-lenguaje-acción): backbone Gemma + action expert, con codificador visual SigLIP congelado y una rama auxiliar con encoder congelado (VIRGIL, DINOv2-base, CLIP ViT-B/16 o SigLIP-2 según checkpoint) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se ajusta con LeRobot (commit `f5c9bc02`) sobre el dataset `tmhoanggg/so101-bimanual-blocks-storing`. La receta es idéntica en las cuatro variantes: codificador SigLIP congelado, una rama lateral con encoder congelado, y entrenamiento conjunto de pi0.5 (Gemma más action expert) y dicha rama durante 30.000 pasos con batch 64, tasa de aprendizaje de 2,5e-5 con decaimiento hasta 2,5e-6, warmup de 1.000 pasos, articulaciones absolutas, chunk de 50 y normalización por cuantiles.

La innovación destacable es la comparación controlada de encoders auxiliares: VIRGIL como método principal, frente a DINOv2-base, CLIP ViT-B/16 y SigLIP-2 como baselines. Cada checkpoint se guarda en una carpeta con el nombre `<policy>_<k>k` y se selecciona en tiempo de rollout mediante la variable de entorno `PI05_AUX` (`virgil_pred`, `dinov2`, `clip`, `siglip2`). VIRGIL requiere `github.com/tmhoanggg/r3m` (rama main) en `PYTHONPATH`. Las tres cámaras (`front2`, lateral y ambas muñecas) se utilizan en todos los casos.

## Capacidades

- Generación de acciones motoras para control bimanual de dos brazos SO-101 (12 dimensiones, articulaciones absolutas).
- Política de imitación condicionada por visión y lenguaje (pi0.5 es un modelo visión-lenguaje-acción), con predicción en chunks de 50 pasos.
- Fusión de tres vistas de cámara (lateral, muñeca izquierda, muñeca derecha) mediante codificador visual congelado.
- Rama auxiliar de representación visual intercambiable en tiempo de rollout sin reentrenar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): visión sí (tres cámaras); modo thinking y audio no disponibles.

## Casos de uso

- Almacenamiento bimanual de bloques en laboratorio: el modelo ejecuta la tarea para la que fue ajustado con dos brazos SO-101, usando las tres cámaras para coordinar agarre y colocación; es el caso de uso directo y el único validado por el autor.
- Comparativa de encoders visuales en investigación: los cuatro checkpoints permiten medir el efecto de VIRGIL frente a DINOv2, CLIP y SigLIP-2 con la misma receta, cambiando solo `PI05_AUX` en el rollout.
- Reproducción de experimentos de imitación: el código en `code/` (`lerobot_rollout_pi05.py`, `encoder_swap.py`, `aux_inject.py`) permite replicar el pipeline de entrenamiento y evaluación con LeRobot.
- Desarrollo de políticas bimanuales para robótica de bajo coste: SO-101 es un brazo de bajo coste, por lo que el checkpoint sirve como base para tareas de manipulación con hardware asequible.
- Evaluación de ramas auxiliares congeladas: la arquitectura de rama lateral con encoder congelado es reutilizable para probar nuevas representaciones visuales sin tocar el backbone.
- Integración en pipelines de LeRobot: el modelo se carga como política de LeRobot y se ejecuta con los argumentos estándar de rollout, lo que facilita su incorporación a flujos existentes de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe la receta de entrenamiento y las variantes, pero no incluye tasas de éxito ni métricas de evaluación de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 108,8 GB, pero ese tamaño corresponde al conjunto de cuatro checkpoints y código, no a un único modelo cargado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: rollout mediante LeRobot (`code/lerobot_rollout_pi05.py`) con la variable `PI05_AUX`; vLLM, llama.cpp, Ollama y TGI no están indicados para este tipo de política robótica.
- Latencia y throughput estimados: no disponible; la model card solo advierte de usar el mismo `n_action_steps` y fps en todas las políticas para que la comparación sea válida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tmhoanggg/so101-bimanual-blocks-storing-pi05` | no disponible | no disponible | no disponible | no disponible | Hugging Face (repo de 108,8 GB) |
| `lerobot/pi05_base` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Políticas pi0.5 ajustadas a otras tareas | no disponible | no disponible | no disponible | no disponible | Hugging Face (no verificadas en la información disponible) |

La única comparación documentada es interna al propio repositorio: las cuatro variantes (VIRGIL, DINOv2-base, CLIP ViT-B/16, SigLIP-2) comparten receta y difieren solo en el encoder auxiliar. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; al ser una política de acción, el riesgo es de ejecución incorrecta de la tarea, no cuantificado en la información disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: la licencia no está declarada, por lo que no puede asumirse uso comercial permitido; conviene verificar la licencia de `lerobot/pi05_base` y del dataset de origen antes de cualquier uso productivo.
- Caveats para producción: el modelo está ajustado a una única tarea (almacenamiento bimanual de bloques con SO-101) y a una configuración concreta de tres cámaras; la variante VIRGIL depende de un repositorio externo (`github.com/tmhoanggg/r3m`) en `PYTHONPATH`; la comparación entre políticas exige mantener constantes `n_action_steps` y fps; no hay métricas de éxito publicadas que respalden el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/tmhoanggg/so101-bimanual-blocks-storing-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/tmhoanggg/so101-bimanual-blocks-storing
- Repositorio VIRGIL/r3m: https://github.com/tmhoanggg/r3m
- LeRobot: https://github.com/huggingface/lerobot
