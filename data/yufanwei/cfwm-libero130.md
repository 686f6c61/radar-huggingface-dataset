# yufanwei/cfwm-libero130

## Resumen

cfwm-libero130 es un modelo de mundo (world model) para entornos embodied, desarrollado por el usuario yufanwei y publicado en Hugging Face bajo licencia Apache 2.0 con acceso restringido (gated). El modelo se construye sobre la base de Wan2.1, un modelo generativo de vídeo de gran escala, y se especializa en inferencia contrafactual dentro del benchmark LIBERO, un conjunto de tareas de manipulación robótica diseñado para evaluar agentes en entornos simulados.

La propuesta técnica combina flow matching con un enfoque de modelado del mundo orientado a la predicción de consecuencias de acciones: dado un estado visual y una acción, el modelo genera la evolución futura del entorno. Esto lo sitúa en la intersección entre la generación de vídeo condicionada y la planificación de agentes, un área de creciente interés para el entrenamiento y la evaluación de políticas robóticas sin necesidad de interacción física real.

El repositorio ocupa 20,2 GB y se distribuye en formato PyTorch, lo que sugiere pesos en precisión completa o media, probablemente safetensors o checkpoints nativos de PyTorch. Al tratarse de un modelo derivado de Wan2.1 con acceso restringido, su uso está condicionado a la aceptación de términos en la plataforma, y la información pública disponible sobre arquitectura detallada, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo basado en Wan2.1 (generativo de vídeo) con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a visión/acción, no a texto) |
| Licencia | Apache 2.0, con acceso restringido (gated) en Hugging Face |
| Formato de pesos | PyTorch (librería declarada: pytorch); formato exacto de checkpoint no disponible |

## Arquitectura y entrenamiento

El modelo se apoya en Wan2.1, un generador de vídeo de difusión/flow matching de gran escala, y lo adapta como modelo de mundo para el dominio LIBERO. La etiqueta "flow-matching" indica que el proceso generativo se formula como un transporte de probabilidad continuo entre ruido y datos, en lugar de la formulación clásica de difusión con predicción de ruido. La etiqueta "counterfactual-inference" sugiere que el modelo está entrenado o evaluado para responder a preguntas del tipo "¿qué habría pasado si se hubiera ejecutado otra acción?", una capacidad central para la planificación y el aprendizaje por refuerzo basado en modelo.

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de ajuste fino con RLHF o DPO (poco probables en un modelo de mundo visual). Tampoco se detalla si se emplearon técnicas como decodificación especulativa o atención lineal. El nombre "libero130" sugiere un ajuste específico sobre el benchmark LIBERO, posiblemente con 130 tareas o configuraciones, pero este extremo no está confirmado en la información disponible.

## Capacidades

- Predicción de evolución visual de escenas robóticas condicionada por acciones.
- Inferencia contrafactual: evaluación de trayectorias alternativas sin ejecutarlas en el simulador.
- Modelado de mundo para planificación de agentes embodied en entornos tipo LIBERO.
- Generación de vídeo condicionada (heredada de la base Wan2.1).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: aplicable como componente de planificación, pero sin API documentada.
- Capacidades multilingües: no aplicables (modelo visión-acción).
- Modo thinking, visión o audio: visión sí (entrada visual); audio y thinking no disponibles.

## Casos de uso

- Evaluación de políticas robóticas sin simulador físico: el modelo predice el resultado visual de una acción sobre el estado actual, permitiendo comparar políticas candidatas antes de desplegarlas en el entorno real o en LIBERO.
- Planificación basada en modelo (model-based RL): usar el world model para simular rollouts y estimar recompensas, reduciendo el número de interacciones necesarias con el simulador.
- Aumento de datos para entrenamiento de agentes: generar trayectorias sintéticas plausibles a partir de estados y acciones para ampliar el dataset de entrenamiento de políticas.
- Análisis contrafactual de fallos: dado un episodio fallido, generar la evolución alternativa bajo una acción distinta para diagnosticar la causa del error.
- Investigación en flow matching aplicado a embodied AI: servir como referencia reproducible para comparar formulaciones generativas en modelado de mundo.
- Prototipado de entornos de manipulación: sustituir parcialmente el simulador en fases tempranas de desarrollo de un agente, con menor coste computacional que un motor físico completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio de 20,2 GB sugiere pesos que, en fp16, requieren al menos ~20 GB de VRAM solo para carga, más memoria para activaciones y vídeo generado.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia cómoda; RTX 4090 (24 GB) podría ser ajustada y requeriría cuantización u offloading.
- Cabe en GPU consumer: probablemente solo en RTX 4090 o superiores con cuantización; no confirmado.
- Opciones de despliegue: PyTorch nativo; compatibilidad con vLLM, llama.cpp, Ollama o TGI no aplica (no es un LLM) ni está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Dominio | Licencia | Acceso | Contexto / parámetros |
|---|---|---|---|---|---|
| cfwm-libero130 | Wan2.1 | World model LIBERO | Apache 2.0 | Gated | no disponible |
| Wan2.1 | — | Generación de vídeo | Apache 2.0 | Abierto | no disponible en esta ficha |
| Otros world models para LIBERO | no disponible | Robótica simulada | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Información pública muy escasa: no hay model card detallada, benchmarks ni datos de entrenamiento verificables.
- Especialización estrecha: ajustado al dominio LIBERO; su generalización a otros entornos robóticos es incierta.
- Riesgo de alucinación visual: como modelo generativo, puede producir evoluciones plausibles pero físicamente incorrectas.
- Sin datos sobre sesgos: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales del autor.
- No es un modelo de lenguaje: no debe evaluarse con métricas de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/yufanwei/cfwm-libero130
- Wan2.1 (base): no se proporciona enlace en la información disponible
- Paper o blog del modelo: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
