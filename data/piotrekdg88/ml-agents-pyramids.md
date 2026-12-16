# Piotrekdg88/ML-Agents-Pyramids

## Resumen

ML-Agents-Pyramids es un modelo de aprendizaje por refuerzo (reinforcement learning) publicado por el usuario Piotrekdg88 en Hugging Face, entrenado con el entorno Pyramids de Unity ML-Agents. Se trata de una política exportada en formato ONNX que debe cargarse junto con el comportamiento correspondiente dentro de la escena Pyramids de Unity para su ejecución.

El modelo fue entrenado localmente como parte del curso de Deep Reinforcement Learning de Hugging Face, empleando el algoritmo PPO con recompensa intrínseca por curiosidad durante un objetivo de 1.000.000 de pasos de entrenamiento. No es un modelo de lenguaje ni un modelo fundacional: es un artefacto de política para un entorno de simulación concreto, sin parámetros de lenguaje, contexto ni capacidades generativas.

Su relevancia es limitada y de carácter educativo: sirve como ejemplo reproducible de un flujo de entrenamiento RL con ML-Agents y exportación a ONNX, pero no está pensado para uso en producción ni para tareas generales. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0.0 GB, lo que sugiere que el archivo de pesos no está presente o es despreciable en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para ML-Agents (PPO con curiosidad); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de simulación) |
| Tipos de cuantizacion | no disponible (exportación ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`Pyramids.onnx`) |

## Arquitectura y entrenamiento

El modelo es una política de aprendizaje por refuerzo entrenada con el algoritmo PPO (Proximal Policy Optimization) junto con una recompensa intrínseca de curiosidad, según indica la model card. El entrenamiento se realizó localmente con Unity ML-Agents para el curso de Deep Reinforcement Learning de Hugging Face, con un objetivo de 1.000.000 de pasos. La arquitectura concreta de la red (capas, unidades, función de activación) no se detalla en la información disponible.

La política se exportó a ONNX y, según el autor, superó una comprobación de inferencia con ONNX Runtime usando entradas sintéticas. La propia model card aclara que esa comprobación no mide el rendimiento en el juego. La configuración de entrenamiento omite la ruta del ejecutable local, que el usuario debe establecer a su propia build de Unity antes de entrenar.

## Capacidades

- Control de un agente en el entorno Pyramids de Unity ML-Agents mediante la política exportada en ONNX.
- Inferencia con ONNX Runtime (comprobada con entradas sintéticas según el autor).
- Entrenamiento reproducible con PPO y curiosidad en ML-Agents (requiere build propia de Unity).
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes conversacionales ni razonamiento multi-paso.
- No tiene capacidades multilingües.
- No dispone de modo de pensamiento, audio ni otras capacidades especiales.

## Casos de uso

- Ejemplo educativo de RL: usar el modelo como referencia para estudiar cómo se exporta una política PPO entrenada con ML-Agents a ONNX y cómo se integra en una escena de Unity.
- Reproducción de experimentos del curso: cargar `Pyramids.onnx` en la escena Pyramids con el comportamiento coincidente para observar el comportamiento de la política entrenada.
- Comparación de algoritmos: emplear este artefacto como línea base de PPO con curiosidad frente a otras configuraciones (sin curiosidad, distintos pasos) en el mismo entorno.
- Validación de pipelines de exportación: comprobar que el flujo ML-Agents a ONNX y la inferencia con ONNX Runtime funcionan en un entorno controlado.
- Pruebas de integración en Unity: verificar que la configuración del comportamiento y la carga del archivo ONNX son correctas antes de escalar a entrenamientos más largos.
- Docencia y talleres: ilustrar el ciclo completo de entrenamiento RL (configuración, entrenamiento, exportación, verificación) con un caso pequeño y acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que la política superó una comprobación de inferencia con ONNX Runtime usando entradas sintéticas, y aclara explícitamente que esa comprobación no mide el rendimiento en el juego.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una política pequeña para ML-Agents y un archivo ONNX, es previsible que requiera muy poca memoria, pero no hay datos confirmados.
- GPU recomendadas: no disponible; la inferencia ONNX Runtime puede ejecutarse en CPU o en GPU convencional.
- Cabe en consumer GPU: previsiblemente sí, aunque no hay datos confirmados en la información disponible.
- Opciones de despliegue: ONNX Runtime y el propio runtime de Unity ML-Agents; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (políticas RL para el entorno Pyramids de ML-Agents) en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades conversacionales.
- El rendimiento real en el entorno Pyramids no está medido; la única verificación reportada es de inferencia con entradas sintéticas.
- La configuración omite la ruta del ejecutable local de Unity; es necesario establecerla para entrenar.
- El repositorio figura con tamaño de 0.0 GB y 0 descargas, por lo que la disponibilidad efectiva de `Pyramids.onnx` no está garantizada.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial.
- El modelo está acoplado a una escena y un comportamiento concretos de Unity ML-Agents; no es transferible a otras tareas sin reentrenamiento.
- Entrenado con un objetivo de 1.000.000 de pasos, lo que puede ser insuficiente para converger en el entorno; no hay métricas de recompensa reportadas.
- No hay información sobre sesgos, idiomas ni riesgos de alucinación porque no aplican a este tipo de artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Piotrekdg88/ML-Agents-Pyramids
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
