# ruslanmv/autoteach-vizdoom-monster

## Resumen

AutoTeach · ViZDoom: where is the monster? es un clasificador de imágenes basado en MobileNetV3, desarrollado por ruslanmv dentro del proyecto BOT-MMORPG-AI, que analiza la vista en primera persona del shooter ViZDoom (con arte libre de Freedoom) y determina la posición del monstruo más cercano en pantalla: `left`, `center`, `right` o `none`. El modelo resuelve una tarea concreta de percepción para bots de apuntado automático: localizar en qué zona horizontal se encuentra el enemigo más grande y visible.

Se entrenó con el sistema Premium AutoTeach del proyecto BOT-MMORPG-AI y se mejoró mediante su factoría de modelos, que lo reentrenó con grabaciones adicionales. La entrada es una imagen RGB de 160×120 píxeles y la salida es una de cuatro clases. Según la model card, alcanza 1564/1611 aciertos (97%) en partidas nuevas grabadas con otra semilla y 1522/1573 (97%) en una segunda grabación independiente, frente a 667/1573 (42%) de una línea base que siempre predice `none`.

El modelo es relevante como ejemplo de pipeline de visión para agentes de juego: etiquetado automático a partir de las etiquetas de objetos del propio motor, filtrado de casos ambiguos y verificación en partidas no vistas. Su licencia MIT y su tamaño reducido lo hacen fácil de integrar en prototipos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (clasificador de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 160×120 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés: left, center, right, none) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`, hash verificado) |

## Arquitectura y entrenamiento

El modelo es un MobileNetV3 configurado para clasificación de imágenes con cuatro clases. Toma capturas RGB de 160×120 píxeles procedentes de ViZDoom 1.3 (resolución original 320×240) y produce una etiqueta de posición horizontal del monstruo más cercano. No es un modelo de lenguaje ni un transformer generativo: es una red convolucional ligera de visión.

Los datos provienen de las arenas `defend_the_center` y `defend_the_line` de ViZDoom, con un jugador que gira la vista y dispara ocasionalmente. Las etiquetas se generan automáticamente a partir de las etiquetas de objetos del propio motor: se toma el monstruo real más grande en pantalla, excluyendo efectos como fogonazos, sangre y bolas de fuego. Los monstruos situados entre zonas, demasiado pequeños o parcialmente ocultos se descartaron para que la evaluación fuese justa. La versión 1 obtuvo 1435/1573 en partidas nuevas; la factoría de modelos la reentrenó con más grabaciones hasta alcanzar los resultados actuales. No se dispone de información sobre número de tokens (no aplica), composición detallada del dataset ni uso de RLHF/DPO (no aplica a un clasificador).

## Capacidades

- Clasificación de imágenes en cuatro clases: `left`, `center`, `right` y `none`, indicando la posición del monstruo más cercano en la vista en primera persona.
- Percepción específica para bots de apuntado en ViZDoom/Freedoom.
- Inferencia ligera con MobileNetV3, adecuada para ejecución en tiempo real sobre capturas de 160×120.
- Carga segura de pesos mediante `torch.load(weights_only=True)` con verificación de hash.
- Integración con la CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict --bundle autoteach-vizdoom-monster my_picture.png`).
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión general fuera de ViZDoom ni capacidades multilingües.

## Casos de uso

- Bot de apuntado automático en ViZDoom: el modelo clasifica cada fotograma y el bot gira a izquierda o derecha, o dispara si el monstruo está en `center`. Es adecuado porque la tarea se reduce a una decisión de cuatro clases con latencia baja.
- Investigación en aprendizaje por imitación para agentes de juego: sirve como componente de percepción en pipelines que combinan clasificación visual con políticas de control, gracias a su entrenamiento con etiquetas automáticas del motor.
- Evaluación de métodos de etiquetado automático: el modelo documenta un flujo completo (etiquetas del motor, filtrado de casos ambiguos, validación en partidas con otra semilla) que puede replicarse en otros entornos.
- Prototipos de bots para shooters en primera persona: al ser un MobileNetV3, puede ejecutarse en CPU o GPU modesta junto al bucle del juego sin convertirse en cuello de botella.
- Docencia y aprendizaje sobre visión por computador aplicada a videojuegos: el repositorio incluye vídeo de demostración en partidas no vistas y métricas por clase, lo que facilita explicar conceptos de evaluación y sesgo de clases.
- Integración en la factoría de modelos de BOT-MMORPG-AI: el modelo puede servir como referencia para reentrenar clasificadores similares en otras arenas de ViZDoom (por ejemplo, `defend_the_line` o escenarios con más enemigos).

## Benchmarks y rendimiento

| Test | Aciertos | Porcentaje |
|---|---|---|
| Imágenes reservadas de las partidas de entrenamiento | 1342 / 1410 | 95,2% |
| Partidas nuevas, grabadas después con otra semilla | 1564 / 1611 | 97% |
| Segunda grabación nueva | 1522 / 1573 | 97% |
| Línea base que siempre predice `none` | 667 / 1573 | 42% |

La model card indica que `center` es la clase más débil (F1 0,92) y que la mayoría de errores corresponden a monstruos cerca del borde de una zona o lejanos y pequeños. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por tratarse de un MobileNetV3 con entrada de 160×120, el consumo esperado es muy bajo (del orden de cientos de MB o menos), pero no hay cifra oficial.
- GPU recomendadas: no disponible; cualquier GPU con soporte PyTorch es suficiente para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650 o inferiores) e incluso en CPU, aunque no se han publicado mediciones.
- Opciones de despliegue: PyTorch nativo y la CLI de BOT-MMORPG-AI (`bot_mmorpg.plugins.ai_training.cli predict`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autoteach-vizdoom-monster (este modelo) | MobileNetV3 | 160×120 RGB | 4 (left, center, right, none) | MIT | Hugging Face |
| Otros clasificadores de ViZDoom en BOT-MMORPG-AI | no disponible | no disponible | no disponible | no disponible | no disponible |
| Clasificadores genéricos de ImageNet (p. ej. MobileNetV3 preentrenado) | MobileNetV3 | 224×224 RGB | 1000 | variable | Hugging Face / torchvision |

No se dispone de información sobre modelos comparables específicos para la tarea de localización de monstruos en ViZDoom. Los clasificadores genéricos de ImageNet no están entrenados para esta tarea y requerirían reentrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: la clase `center` es la más débil (F1 0,92) y los errores se concentran en monstruos cerca del borde entre zonas o lejanos y pequeños.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo es de clasificación errónea en escenarios visuales ambiguos u ocultos.
- Limitaciones de contexto o idioma: el modelo solo funciona con capturas de ViZDoom/Freedoom en las arenas `defend_the_center` y `defend_the_line`; no generaliza a otros juegos ni a otras resoluciones sin reentrenamiento. Las etiquetas están en inglés.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificación con atribución. ViZDoom es MIT (ViZDoom team y Farama Foundation) y Freedoom tiene licencia estilo BSD. El repositorio no incluye archivos del juego.
- Caveats para producción: el modelo está orientado a investigación y aprendizaje en ViZDoom según la model card; no se han publicado métricas de latencia, throughput ni consumo de memoria, por lo que habría que medirlas antes de desplegarlo en un bucle de juego en tiempo real. El tamaño del repo es 0,0 GB y las descargas y likes son 0, lo que sugiere un proyecto reciente y de baja adopción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-vizdoom-monster
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Vídeo de demostración: https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos/resolve/main/autoteach-vizdoom-monster.mp4
- Página oficial de ViZDoom: https://vizdoom.farama.org/
- Dataset de vídeos (referenciado en la model card): https://huggingface.co/datasets/ruslanmv/bot-mmorpg-ai-videos
