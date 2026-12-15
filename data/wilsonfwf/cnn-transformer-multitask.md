# wilsonfwf/cnn-transformer-multitask

## Resumen

`wilsonfwf/cnn-transformer-multitask` es un repositorio experimental publicado por el usuario wilsonfwf en Hugging Face que contiene una implementación propia de una arquitectura híbrida CNN-Transformer orientada a tareas múltiples (multitask). No se trata de un modelo entrenado ni de un checkpoint con pesos útiles: el propio autor indica que `model.safetensors` es un checkpoint de inicialización válido únicamente para pruebas de humo (smoke tests) y que no se reclama ninguna puntuación de benchmark.

El repositorio está pensado como base de código para inspeccionar cambios de arquitectura antes de lanzar un entrenamiento completo. Incluye `model.py` con la definición del modelo y un punto de entrada ejecutable, `config.json` con los ajustes de arquitectura generados, `training_args.json` con la receta de experimento por defecto y `model.safetensors` como inicialización. La escala declarada es "small", con atención multi-query, fusión mediante concatenación y MLP, activación Mish y normalización RMSNorm.

Su relevancia es limitada pero clara para quien investigue arquitecturas híbridas CNN-Transformer: ofrece un esqueleto reproducible y ligero (49.600 parámetros según los metadatos del Hub) para experimentar con fusión multimodal y entrenamiento multitarea, bajo licencia Apache 2.0. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN-Transformer híbrida (atención multi-query, fusión concat + MLP, activación Mish, normalización RMSNorm) |
| Parametros totales | 49.600 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuye safetensors en precisión de inicialización) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de inicialización, no entrenado) |

## Arquitectura y entrenamiento

La arquitectura combina bloques convolucionales con bloques de atención tipo Transformer. Según la model card, emplea atención multi-query (MQA), fusión mediante concatenación seguida de MLP, activación Mish y normalización RMSNorm. La escala es "small" y el diseño está orientado a tareas múltiples (multitask), aunque la model card no detalla qué cabezas o tareas concretas se contemplan ni cómo se combinan las pérdidas.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si se aplicó RLHF o DPO. La receta por defecto registrada en `training_args.json` usa el optimizador RMSprop con un scheduler OneCycle, pero el autor aclara explícitamente que son valores de partida en el script y no evidencia de un entrenamiento completado. El checkpoint `model.safetensors` es una inicialización para pruebas de humo, no un modelo entrenado. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- No hay capacidades verificadas: el modelo no ha sido entrenado ni evaluado.
- El código está orientado a tareas múltiples (multitask), pero la model card no especifica qué tareas concretas soporta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- No se documentan capacidades especiales (modo thinking, visión, audio).

## Casos de uso

- Prototipado de arquitecturas híbridas CNN-Transformer: el repositorio sirve para inspeccionar y modificar la fusión concat+MLP y la atención multi-query antes de escalar a un entrenamiento completo, gracias a que el código es autocontenido y ligero.
- Pruebas de humo de pipelines de entrenamiento: `model.py --help` y el bloque `__main__` permiten validar que el entorno, la carga de `model.safetensors` y el forward pass funcionan antes de invertir cómputo en un run real.
- Investigación sobre normalización y activaciones: al usar RMSNorm y Mish de forma explícita, el código facilita experimentos controlados comparando estas elecciones frente a LayerNorm y GELU/ReLU.
- Benchmarking reproducible de baselines multitarea: la model card propone evaluar con un conjunto held-out específico de la tarea, al menos tres semillas y un baseline de capacidad equivalente, lo que convierte el repo en plantilla para ese protocolo.
- Docencia y formación en arquitecturas híbridas: el tamaño reducido (49.600 parámetros) y la separación entre `config.json`, `training_args.json` y `model.py` lo hacen adecuado para explicar cómo se compone un modelo multimodal/multitarea desde cero.
- Punto de partida para adaptadores personalizados: al ser una implementación propia, requiere un adaptador explícito para APIs de carga automática, lo que obliga a escribir integración a medida y sirve como ejercicio de integración con frameworks de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint no está entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 49.600 parámetros el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer (por ejemplo, series RTX 20/30/40) o incluso CPU es suficiente para pruebas de humo.
- Cabe en consumer GPU: sí, en cualquier modelo actual y en la mayoría de sistemas integrados.
- Opciones de despliegue: no hay soporte estándar en vLLM, llama.cpp, Ollama ni TGI, porque es una implementación propia que requiere un adaptador explícito; el despliegue se realiza ejecutando `model.py` directamente con PyTorch.
- Latencia y throughput estimados: no disponibles; al tratarse de un checkpoint de inicialización sin entrenar, las métricas de rendimiento carecen de sentido práctico.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (híbridos CNN-Transformer multitarea experimentales de escala "small") con los que establecer una comparación rigurosa.

## Limitaciones y advertencias

- El checkpoint `model.safetensors` no está entrenado: es una inicialización para pruebas de humo, por lo que sus salidas no son significativas.
- No se ha auditado robustez, equidad ni transferencia de dominio, según reconoce el propio autor.
- No hay información sobre sesgos conocidos, riesgo de alucinación ni comportamiento en contextos largos, porque no existe evaluación.
- No se declaran idiomas soportados; no debe asumirse cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial del código, pero el autor advierte de revisar por separado los términos de los datos de origen si se usan datasets externos.
- La implementación es personalizada, por lo que las APIs de carga automática de Hugging Face no funcionan sin un adaptador explícito.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse por separado de los valores por defecto aquí incluidos.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB, lo que sugiere un artefacto mínimo sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/wilsonfwf/cnn-transformer-multitask
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la información disponible.
