# XUDONG725/LI-JEPA-542.60M

## Resumen

LI-JEPA 542.60M es una política robótica de un solo brazo desarrollada por el usuario XUDONG725, publicada en Hugging Face bajo el identificador `XUDONG725/LI-JEPA-542.60M`. El modelo sigue un enfoque de imitation learning basado en JEPA (Joint Embedding Predictive Architecture) y está orientado a tareas de manipulación robótica en los entornos de benchmark LIBERO y LIBERO-Plus. La versión publicada corresponde al checkpoint `w16-5500` e incluye el peso de la política en formato PyTorch (`policy.pt`, 2,17 GB) junto con un informe técnico en chino.

La política consume dos cámaras, instrucciones en lenguaje natural, el estado propioceptivo del robot y las cinco acciones anteriores, y predice una representación de 128 dimensiones de las seis acciones futuras. La cabeza de acción genera diez pasos de control por inferencia, de los cuales el controlador ejecuta habitualmente cinco antes de volver a observar. Cuenta con 542.595.574 parámetros entrenables (sin incluir el codificador de texto SigLIP congelado) y se entrenó durante 5.500 actualizaciones con un batch de 128 sobre 40 tareas de LIBERO con 50 demostraciones cada una.

Su relevancia radica en que publica pesos y evaluación completa en LIBERO-Plus (6.350/10.030, 63,31 %), un benchmark que mide la generalización ante perturbaciones de escena. No obstante, el repositorio no incluye código fuente, profesor de entrenamiento, dataset ni el codificador de texto congelado, por lo que su reproducibilidad práctica está limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WideLI(16) con objetivo JEPA (arquitectura Duet Relay descrita en el informe) |
| Parametros totales | 542.595.574 entrenables (sin el codificador de texto congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de 5 acciones y predicción de 6 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (instrucciones en chino) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`policy.pt`, 2.170.453.765 bytes) |
| Libreria | pytorch |
| Tamano del repo | 2,2 GB |
| SHA-256 del checkpoint | `6e002ad614066ffcb39d85ca08cbafbf6d994eba732a81d75e54f730f9dff906` |
| Version | w16-5500 |

## Arquitectura y entrenamiento

La política se basa en la arquitectura que el autor denomina Duet Relay, con un módulo de red `WideLI(16)` y un objetivo de aprendizaje JEPA: en lugar de predecir directamente las acciones futuras, el modelo predice una representación latente de 128 dimensiones de las seis acciones siguientes a partir de las observaciones actuales y las cinco acciones previas. La entrada combina dos cámaras, la instrucción en lenguaje natural, el estado propioceptivo de 12 dimensiones y el historial de acciones. La cabeza de acción produce diez pasos de control por inferencia, y el controlador ejecuta cinco antes de re-observar, lo que reduce la frecuencia de inferencia necesaria en bucle cerrado.

El entrenamiento se realizó sobre 40 tareas del benchmark LIBERO, con 50 demostraciones por tarea (2.000 episodios en total), durante 5.500 actualizaciones con batch de 128 y una única semilla de entrenamiento. El checkpoint publicado corresponde a la media móvil exponencial (EMA) de los parámetros e incluye estadísticas de normalización: `mu` y `std` para el estado propioceptivo de 12 dimensiones, y `scale` para los seis primeros componentes continuos de la acción. El codificador de texto SigLIP utilizado para procesar las instrucciones está congelado y no se distribuye en el repositorio.

## Capacidades

- Control robótico de un solo brazo mediante imitación: genera comandos de acción de 6 componentes (los 6 primeros continuos, normalizados con `scale`).
- Procesamiento multimodal de observaciones: dos cámaras RGB más estado propioceptivo de 12 dimensiones.
- Condicionamiento por instrucciones en lenguaje natural en chino.
- Predicción de representaciones latentes de acciones futuras (JEPA) con horizonte de 6 pasos.
- Generación de secuencias de 10 pasos de control por inferencia, con ejecución de 5 pasos y re-observación.
- Aprendizaje por imitación (imitation learning) sobre demostraciones de LIBERO.
- Evaluación de generalización ante perturbaciones de escena mediante LIBERO-Plus.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en laboratorio con LIBERO: la política está entrenada específicamente sobre las 40 tareas de LIBERO y puede ejecutarse en ese entorno con el controlador de bucle cerrado descrito en el informe, re-observando cada 5 pasos.
- Evaluación de generalización ante perturbaciones: el checkpoint se evaluó en LIBERO-Plus (6.350/10.030, 63,31 %), por lo que es adecuado como línea base para medir robustez frente a cambios de iluminación, texturas o posiciones de objetos.
- Investigación en imitation learning con objetivos JEPA: la combinación de representaciones latentes de acciones futuras y política de control permite estudiar cómo los objetivos predictivos en espacio latente afectan a la estabilidad del entrenamiento por imitación.
- Prototipado de políticas condicionadas por lenguaje en chino: útil para experimentar con instrucciones en chino en tareas de manipulación, siempre que se reconstruya el pipeline de observación y el codificador SigLIP congelado.
- Benchmarking comparativo de políticas de un brazo: como referencia reproducible (con el caveat de que falta el código) para comparar arquitecturas en LIBERO-Plus con la misma configuración de evaluación (primer estado inicial, una ejecución por variante).
- Estudio de reducción de frecuencia de inferencia: la generación de 10 pasos con ejecución de 5 permite analizar el compromiso entre latencia de control y precisión en tareas de manipulación.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| LIBERO-Plus (evaluación completa) | 6.350 / 10.030 (63,31 %) | Una ejecución por variante desde el primer estado inicial; sin fine-tuning en variantes Plus |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint en fp32 ocupa 2,17 GB, por lo que se requiere al menos ~2,5-3 GB de VRAM para cargar los pesos, más el codificador SigLIP congelado (no incluido) y los buffers de inferencia.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU con >= 4 GB de VRAM debería poder cargarlo, aunque no se especifican requisitos oficiales.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con >= 4 GB de VRAM (p. ej. RTX 3050, RTX 4060), aunque no hay confirmación del autor.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load(..., weights_only=True, mmap=True)`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de políticas de imitación para manipulación robótica en LIBERO, pero no se han incluido referencias a alternativas como Diffusion Policy, ACT, OpenVLA u otras en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LI-JEPA 542.60M | 542,6 M | no aplica | LIBERO-Plus 63,31 % | no disponible | Hugging Face (solo pesos) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye el código fuente del modelo, el profesor de entrenamiento, el dataset ni el codificador de texto SigLIP congelado; ejecutar la política requiere reconstruir la red `WideLI(16)` y el pipeline de observación/acción según el informe técnico.
- La licencia no está especificada, lo que impide determinar si el uso comercial está permitido.
- El entrenamiento se realizó con una única semilla y sobre 40 tareas de LIBERO, por lo que la variabilidad entre semillas y la generalización fuera de ese dominio no están caracterizadas.
- La evaluación en LIBERO-Plus se hizo con una sola ejecución por variante desde el primer estado inicial, lo que limita la significación estadística de los resultados.
- El modelo está condicionado por instrucciones en chino; no se documenta soporte multilingüe.
- El autor advierte explícitamente de que los resultados miden la generalización ante perturbaciones de escena y no permiten inferir capacidad de comprensión de intenciones de un compañero humano.
- Riesgo de alucinación y sesgos: no evaluados en la documentación disponible; al ser una política de control, los fallos se manifiestan como acciones incorrectas más que como texto inventado.
- No se proporcionan requisitos de hardware oficiales ni métricas de latencia, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/XUDONG725/LI-JEPA-542.60M
- Descarga directa del checkpoint: https://huggingface.co/XUDONG725/LI-JEPA-542.60M/resolve/main/policy.pt?download=true
- Informe técnico en chino (Markdown): https://huggingface.co/XUDONG725/LI-JEPA-542.60M/blob/main/LI-JEPA-542.60M.md
- Informe técnico en PDF (9 páginas): https://huggingface.co/XUDONG725/LI-JEPA-542.60M/resolve/main/LI-JEPA-542.60M.pdf?download=true
