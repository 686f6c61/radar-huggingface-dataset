# podolinsky/cosmos3-edge-libero-x-level123

## Resumen

Cosmos3-Edge-Libero-X-Level123 es un ajuste fino (fine-tune) del modelo base lerobot/Cosmos3-Edge, desarrollado por el usuario podolinsky y publicado en Hugging Face. Se trata de un modelo de robótica orientado a políticas visuomotoras, entrenado sobre el conjunto de datos podolinsky/libero-x-level123-cosmos3 y empaquetado con la librería LeRobot. El pipeline declarado es "robotics", lo que sitúa al modelo en el ecosistema de aprendizaje por imitación para control de manipuladores, no en el de modelos de lenguaje generativo de propósito general.

El modelo cuenta con aproximadamente 4.560 millones de parámetros almacenados en formato safetensors, con un repositorio de 36,5 GB. Deriva del modelo Cosmos3-Edge de LeRobot, lo que sugiere una arquitectura basada en los modelos Cosmos de NVIDIA adaptada al marco LeRobot para políticas robóticas. El ajuste se ha realizado sobre el benchmark LIBERO-X, una variante extendida del conocido conjunto de tareas de manipulación LIBERO, lo que indica que el modelo está especializado en tareas de manipulación con instrucciones en lenguaje natural.

La relevancia de este modelo es acotada: se trata de una publicación de investigación con solo 2 descargas y ningún "like" en el momento de la consulta, y su acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face. No obstante, resulta interesante como ejemplo de ajuste fino de un modelo Cosmos de robótica sobre un subconjunto específico de LIBERO-X, y como referencia para quienes trabajen con políticas visuomotoras en LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de lerobot/Cosmos3-Edge; presumiblemente política visomotora basada en Cosmos) |
| Parametros totales | 4.563.688.396 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | openmdw1.1-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la información proporcionada. El modelo deriva de lerobot/Cosmos3-Edge, un modelo del ecosistema Cosmos integrado en LeRobot, lo que apunta a una política visomotora que procesa observaciones visuales y posiblemente instrucciones en lenguaje para producir acciones de control robótico. El ajuste fino se ha realizado sobre el dataset podolinsky/libero-x-level123-cosmos3, presumiblemente un subconjunto de LIBERO-X correspondiente al nivel 123 de dificultad o a un conjunto de tareas con esa denominación.

No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades

- Control robótico visomotor: el modelo está diseñado para generar acciones de manipulación a partir de observaciones visuales, en el marco de LeRobot.
- Ejecución de tareas de manipulación del benchmark LIBERO-X, presumiblemente con instrucciones en lenguaje natural asociadas a cada tarea.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue de políticas.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión de propósito general, tool calling, agentes multi-paso ni multilingüismo.
- No se documentan modos especiales como thinking mode, audio o visión general más allá de la observación visual propia de la política robótica.

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo sirve como punto de partida para reproducir o comparar resultados de ajuste fino sobre LIBERO-X en el marco LeRobot, especialmente para el subconjunto level123.
- Evaluación de políticas visuomotoras: puede emplearse para medir la tasa de éxito en tareas de manipulación de LIBERO-X y comparar con el modelo base Cosmos3-Edge sin ajustar.
- Desarrollo de pipelines de robótica con LeRobot: al estar empaquetado con la librería LeRobot, se integra en flujos de entrenamiento y evaluación existentes para manipulación con instrucciones.
- Estudio de especialización por subconjunto de datos: permite analizar cómo un ajuste fino sobre un nivel concreto de LIBERO-X afecta al rendimiento frente al modelo base, útil para investigar transferencia y sobreajuste.
- Base para nuevos ajustes finos: investigadores que trabajen con variantes de LIBERO-X pueden partir de este checkpoint en lugar de entrenar desde cero, reduciendo coste computacional.
- Reproducibilidad de experimentos: al estar publicado con licencia openmdw1.1 y formato safetensors, facilita la verificación de resultados en entornos de investigación con acceso aprobado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.560 millones de parámetros en safetensors (presumiblemente fp32 o bf16), se estiman del orden de 9-18 GB en precisión nativa; en cuantizaciones de 8 bits o 4 bits podría reducirse, aunque no se documentan cuantizaciones disponibles.
- GPU recomendadas: no disponible de forma específica; por tamaño, una GPU con al menos 16-24 GB de VRAM (RTX 4090, A100 40 GB, H100) sería adecuada para inferencia en precisión nativa.
- Compatibilidad con GPU de consumo: probablemente sí en tarjetas con 24 GB o más (RTX 3090, RTX 4090) en precisión reducida; no confirmado.
- Opciones de despliegue: LeRobot es la librería declarada; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son el marco habitual para políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| podolinsky/cosmos3-edge-libero-x-level123 | 4.563.688.396 | No disponible | No disponible | openmdw1.1-license | Gated en Hugging Face |
| lerobot/Cosmos3-Edge (modelo base) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otras políticas de LIBERO en LeRobot | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato y su reproducibilidad.
- Especialización estrecha: el ajuste se ha realizado sobre un subconjunto concreto de LIBERO-X (level123), por lo que su rendimiento fuera de esas tareas es incierto.
- Ausencia de documentación: no se detallan arquitectura, datos de entrenamiento, hiperparámetros ni evaluación, lo que dificulta la validación rigurosa.
- Riesgo de sobreajuste al subconjunto de datos de ajuste fino, con posible degradación de la generalización respecto al modelo base.
- Licencia openmdw1.1-license: deben revisarse las condiciones exactas para uso comercial, ya que se etiqueta como "other" y no se detallan restricciones en la información disponible.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas: al ser un modelo de robótica, estas categorías no aplican del mismo modo, pero no hay información al respecto.
- Publicación con muy baja adopción (2 descargas, 0 likes): no hay evidencia comunitaria de su calidad o estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/podolinsky/cosmos3-edge-libero-x-level123
- Modelo base: https://huggingface.co/lerobot/Cosmos3-Edge
- Dataset de ajuste: https://huggingface.co/datasets/podolinsky/libero-x-level123-cosmos3
- LeRobot (librería): https://github.com/huggingface/lerobot
- Licencia openmdw1.1: no disponible en la información proporcionada.
