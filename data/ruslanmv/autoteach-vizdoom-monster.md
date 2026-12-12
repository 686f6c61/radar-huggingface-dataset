# ruslanmv/autoteach-vizdoom-monster

## Resumen

AutoTeach · ViZDoom: where is the monster? es un clasificador de imágenes entrenado con la herramienta AutoTeach del proyecto BOT-MMORPG-AI, desarrollado por el usuario ruslanmv. Su tarea es muy concreta: a partir de una captura en primera persona del shooter libre ViZDoom (con arte de Freedoom), determina si el monstruo más cercano está a la izquierda, en el centro, a la derecha o fuera de la vista. Es, en la práctica, un módulo de percepción para un bot de apuntado.

El modelo se basa en una MobileNetV3 adaptada a entradas RGB de 160×120 píxeles y cuatro clases de salida. Se entrenó sobre grabaciones de las arenas `defend_the_center` y `defend_the_line` de ViZDoom 1.3, con etiquetas derivadas de los objetos reales del juego. El autor reporta una precisión del 97 % sobre partidas nuevas grabadas con otra semilla, lo que lo hace útil como componente de un agente de juego más amplio.

Su relevancia es acotada pero clara: es un ejemplo reproducible de cómo entrenar y desplegar un clasificador visual ligero para investigación en IA de videojuegos, con licencia MIT y pesos que se cargan de forma segura. No es un modelo de propósito general ni un LLM; es una pieza especializada dentro de un pipeline de automatización de bots.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (red neuronal convolucional) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 160×120 RGB) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (carga con `torch.load(weights_only=True)`, compatible con PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una MobileNetV3, una CNN ligera diseñada para inferencia eficiente en dispositivos con recursos limitados. La entrada es una imagen RGB de 160×120 píxeles y la salida es una clasificación en cuatro clases: `left`, `center`, `right` y `none`. El modelo se entrenó mediante el flujo Premium AutoTeach de BOT-MMORPG-AI y se refinó con la factoría de modelos del mismo proyecto.

Los datos provienen de las arenas `defend_the_center` y `defend_the_line` de ViZDoom 1.3, con capturas a 320×240 y un jugador que gira y ocasionalmente dispara. Las etiquetas se obtuvieron de los objetos reales del juego: se consideró el monstruo real más grande en pantalla, excluyendo efectos como destellos de bala, sangre y bolas de fuego. Se descartaron monstruos entre zonas, demasiado pequeños u ocultos para que la evaluación fuera justa. La versión 1 obtuvo 1435/1573 en partidas nuevas; la versión actual se reentrenó con más grabaciones. No se especifican el número de tokens ni el uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Clasificación visual de la posición del monstruo más cercano en cuatro clases: izquierda, centro, derecha y ninguno.
- Procesamiento de capturas en primera persona del shooter ViZDoom con arte de Freedoom.
- Integración como módulo de percepción en un bot de apuntado.
- Carga segura de pesos mediante `torch.load(weights_only=True)` con verificación de hash.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo de pensamiento, visión general, audio ni otras modalidades.

## Casos de uso

- Bot de apuntado en ViZDoom: el modelo recibe la vista en primera persona y devuelve la dirección del monstruo más cercano, lo que permite a un agente girar y disparar de forma automática. Es adecuado por su baja latencia y su precisión del 97 % en partidas nuevas.
- Investigación en IA de videojuegos: sirve como componente de percepción reproducible en experimentos de aprendizaje por refuerzo o imitación dentro de ViZDoom, con licencia MIT y sin archivos de juego incluidos.
- Docencia y aprendizaje: el flujo de AutoTeach y BOT-MMORPG-AI permite a estudiantes entrenar y evaluar clasificadores visuales sobre entornos de juego reales.
- Prototipado de agentes de shooter: se puede combinar con un módulo de movimiento para construir un agente completo que patrulle y defienda una posición.
- Evaluación de robustez visual: al haber sido probado con partidas grabadas con otra semilla, es útil para medir la generalización de clasificadores ligeros ante cambios de escenario.
- Integración en pipelines de automatización de bots: el comando `predict` del CLI de BOT-MMORPG-AI permite ejecutarlo sobre imágenes sueltas, lo que facilita su uso en pruebas automatizadas y comparativas de modelos.

## Benchmarks y rendimiento

| Prueba | Aciertos |
|---|---|
| Imágenes reservadas de las partidas de entrenamiento | 1342 / 1410 |
| Partidas nuevas, grabadas después con otra semilla | 1564 / 1611 (97 %) |
| Segunda grabación nueva | 1522 / 1573 (97 %) |
| Adivinar siempre "none" | 667 / 1573 (42 %) |

El autor señala que `center` es la clase más débil (F1 0.92) y que la mayoría de los errores se producen con monstruos cerca del borde de una zona o lejanos y pequeños. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y la arquitectura MobileNetV3, es previsible que quepa en GPU consumer, pero no se confirma en la información.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable por la arquitectura ligera, pero no confirmado.
- Opciones de despliegue: PyTorch con `torch.load(weights_only=True)`; el CLI de BOT-MMORPG-AI (`python -m bot_mmorpg.plugins.ai_training.cli predict`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores visuales para ViZDoom o bots de shooter).

## Limitaciones y advertencias

- El modelo solo distingue cuatro clases y no proporciona coordenadas ni distancia del monstruo.
- La clase `center` es la más propensa a errores (F1 0.92), especialmente con monstruos en bordes de zona o lejanos.
- Entrenado exclusivamente en las arenas `defend_the_center` y `defend_the_line` de ViZDoom 1.3; no se garantiza su funcionamiento en otros escenarios o versiones.
- No procesa texto ni mantiene contexto conversacional; no es un LLM.
- Riesgo de alucinación no aplica en el sentido habitual, pero puede clasificar erróneamente efectos visuales como monstruos si se parecen a los patrones aprendidos.
- Licencia MIT, permite uso comercial, pero el autor indica que su uso previsto es investigación y aprendizaje en ViZDoom.
- No se incluyen archivos de juego; requiere instalar ViZDoom y BOT-MMORPG-AI por separado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación externa de la comunidad.

## Enlaces

- [Hugging Face: ruslanmv/autoteach-vizdoom-monster](https://huggingface.co/ruslanmv/autoteach-vizdoom-monster)
- [BOT-MMORPG-AI (GitHub)](https://github.com/ruslanmv/BOT-MMORPG-AI)
- [ViZDoom (página oficial)](https://vizdoom.farama.org/)
