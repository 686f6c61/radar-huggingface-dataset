# ShawnRicardo/Flow2Act-HF

## Resumen

Flow2Act es un modelo de política (policy) para robótica encarnada desarrollado por un consorcio académico liderado por la Wuhan University, junto con The Chinese University of Hong Kong, Hong Kong Embodied AI Lab, Beihang University, University of Hong Kong y Nanjing University. El modelo aborda el problema de la anticipación de movimiento geométricamente fundamentada: en lugar de predecir acciones directamente, aprende a anticipar desplazamientos 2D/3D y profundidad antes de emitir comandos motores, lo que mejora la generalización espacial en tareas de manipulación.

El repositorio de Hugging Face (ShawnRicardo/Flow2Act-HF) contiene el checkpoint de inferencia en formato OpenPI (EMA policy), junto con la configuración de inferencia, estadísticas de normalización y tokenizer. Se distribuye como pesos `safetensors` con un tamaño de repositorio de 28,9 GB, lo que sugiere un modelo de escala media-grande orientado a inferencia robótica de alta fidelidad.

La relevancia actual reside en su enfoque de "decisiones escasas en el historial" combinado con consultas futuras aprendibles y supervisión geométrica densa, una línea de investigación activa en políticas visuomotoras. No obstante, la información pública disponible es limitada: no se especifican parámetros, contexto, licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuomotora basada en transformer con consultas futuras aprendibles y experto de acción (detalles exactos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (modelo de acción, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint OpenPI con configuración y estadísticas de normalización) |

## Arquitectura y entrenamiento

La arquitectura, según el diagrama del repositorio, se compone de un historial de decisiones escaso (sparse decision history), consultas futuras aprendibles (learnable future queries), supervisión de profundidad y desplazamientos 2D/3D, y un experto de acción (action expert). El modelo anticipa movimiento geométricamente fundamentado antes de generar la acción, lo que constituye su innovación central frente a políticas que predicen acciones de forma directa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal. El checkpoint publicado es una política EMA (exponential moving average) para inferencia mediante OpenPI.

## Capacidades

- Anticipación de movimiento geométricamente fundamentada: predicción de profundidad y desplazamientos 2D/3D como paso intermedio hacia la acción.
- Generación de acciones motoras para control robótico (manipulación encarnada).
- Inferencia mediante servidor OpenPI (`scripts/serve_policy_flow2act.py`).
- Integración con el código `Flow2Act-openpi` y su entorno de política.
- Capacidades de lenguaje, tool calling, agentes multi-paso, multilingüismo o visión general: no documentadas en la información disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Manipulación robótica de precisión: el modelo anticipa desplazamientos 3D antes de actuar, lo que resulta adecuado para tareas de ensamblaje o colocación donde la geometría espacial es crítica.
- Control visuomotor en entornos cambiantes: la supervisión de profundidad permite adaptar la acción a variaciones de perspectiva sin reentrenamiento específico.
- Investigación en políticas encarnadas: sirve como checkpoint de referencia para reproducir y comparar el enfoque de anticipación geométrica frente a políticas directas.
- Despliegue en servidor de inferencia: mediante el script OpenPI se puede servir la política en un puerto para integrarla en un bucle de control robótico.
- Evaluación de generalización espacial: útil para estudiar cómo la anticipación de movimiento mejora la transferencia a nuevas configuraciones de escena.
- Prototipado en laboratorio de robótica: el formato safetensors y la configuración OpenPI facilitan la carga del checkpoint en pipelines de investigación existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio de 28,9 GB sugiere que la carga completa en precisión nativa requiere al menos ~30 GB de VRAM, aunque no se confirma el número de parámetros.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, se infiere la necesidad de GPU de datacenter (A100, H100) o GPUs consumer de gama alta con suficiente VRAM, pero no hay confirmación oficial.
- Cabe en GPU consumer: no confirmado; probablemente solo en modelos con 24 GB o más si se aplica cuantización, no documentada.
- Opciones de despliegue: servidor OpenPI mediante `scripts/serve_policy_flow2act.py` con el entorno de política `Flow2Act-openpi`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa con otras políticas visuomotoras.

## Limitaciones y advertencias

- Información pública muy limitada: no se especifican parámetros, contexto, licencia ni idiomas, lo que dificulta la evaluación previa al uso.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con los autores antes de cualquier despliegue productivo.
- Modelo especializado en robótica: no es un modelo de lenguaje general; no debe emplearse para tareas de texto, código o razonamiento lingüístico.
- Riesgo de alucinación geométrica: al predecir profundidad y desplazamientos, errores en la anticipación pueden propagarse a la acción final.
- Dependencia de la configuración OpenPI y del entorno `Flow2Act-openpi`: el checkpoint no es autónomo sin el código y las estadísticas de normalización asociadas.
- Sesgos y limitaciones de contexto o idioma: no documentados en la información disponible.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ShawnRicardo/Flow2Act-HF
- Paper (arXiv): https://arxiv.org/abs/2611.39834
- Project page: https://shawnricardo.github.io/Flow2Act.github.io/
- Código: https://github.com/ShawnRicardo/Flow2Act
- Página del autor principal: https://shawnricardo.github.io/
- Página del coautor: https://maxwell-zhao.github.io/
