# wawramos/perceiver-demo

## Resumen

`wawramos/perceiver-demo` es un repositorio de Hugging Face publicado por el usuario wawramos que contiene una implementación compacta y personalizada en PyTorch de una arquitectura Perceiver orientada a tareas de generación. Se trata de la configuración denominada "nano", concebida explícitamente por el autor para revisión de código, pruebas de humo (smoke tests) y experimentos controlados de pequeña escala, no como una release preentrenada lista para producción. El checkpoint incluido es una inicialización válida, no un modelo entrenado ni evaluado.

El modelo cuenta con 49.600 parámetros totales según los metadatos de safetensors, lo que lo sitúa en un orden de magnitud de juguete, muy por debajo de cualquier modelo de lenguaje utilizable. La arquitectura emplea atención de ventana deslizante, fusión mediante concatenación y MLP, activación mish y normalización groupnorm, según la model card. No se declaran idiomas soportados ni resultados de benchmarks.

Su relevancia es fundamentalmente didáctica: sirve como punto de partida reproducible para estudiar la familia Perceiver, validar pipelines de entrenamiento con Adafactor y warmup lineal, o construir adaptadores de carga personalizados, dado que las APIs genéricas de carga automática requieren un adaptador explícito. No debe confundirse con un modelo desplegable para inferencia real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver (atención de ventana deslizante, fusión concat + MLP, activación mish, normalización groupnorm) |
| Parametros totales | 49.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (checkpoint de inicialización) |

## Arquitectura y entrenamiento

La arquitectura es un Perceiver personalizado con atención de ventana deslizante, mecanismo de fusión basado en concatenación seguida de una capa MLP, función de activación mish y normalización groupnorm. La configuración "nano" registrada en `config.json` define los hiperparámetros de arquitectura generados. El repositorio incluye un único artefacto principal, `predict.py`, que contiene tanto la definición del modelo como un ejemplo ejecutable o punto de entrada de entrenamiento.

No se ha completado ningún entrenamiento: `model.safetensors` es un checkpoint de inicialización válido para pruebas de humo, y la model card indica explícitamente que no se presenta como un checkpoint entrenado ni se reclama ninguna puntuación de benchmark. La receta de experimento por defecto usa el optimizador Adafactor con un schedule de warmup lineal, valores de partida en el script y no evidencia de una ejecución finalizada. El autor recomienda, para una evaluación significativa, entrenar todos los baselines con la misma exposición de datos, presupuesto de tuning y semillas aleatorias.

## Capacidades

- Generación de texto: la arquitectura está etiquetada para generación, pero al ser un checkpoint sin entrenar no produce salidas coherentes de forma fiable.
- Revisión de código y pruebas de humo: el repositorio está pensado para validar que el pipeline de carga, forward pass y ejemplo de `predict.py` funcionan correctamente.
- Experimentos controlados de pequeña escala: permite probar recetas de entrenamiento (Adafactor, warmup lineal) y comparar baselines con presupuesto equivalente.
- Punto de partida para adaptadores de carga: al ser una implementación personalizada, requiere un adaptador explícito para integrarse con APIs de carga automática.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Revisión de código de arquitecturas Perceiver: usar `predict.py` como referencia legible para estudiar cómo se implementan atención de ventana deslizante, fusión concat + MLP y groupnorm en un modelo compacto.
- Pruebas de humo en CI/CD: ejecutar `python predict.py --help` y el bloque `__main__` para verificar que el entorno de PyTorch, la carga de safetensors y el forward pass funcionan antes de escalar a modelos mayores.
- Validación de pipelines de entrenamiento: emplear la receta de Adafactor con warmup lineal como plantilla para comprobar que el bucle de entrenamiento, el logging y la gestión de semillas operan correctamente.
- Desarrollo de adaptadores de carga personalizados: servir de banco de pruebas para escribir el adaptador que permita cargar este checkpoint con APIs genéricas de Hugging Face.
- Experimentos académicos de bajo coste: comparar variantes arquitectónicas (ventana deslizante frente a atención completa, mish frente a otras activaciones) con presupuesto y semillas controlados.
- Docencia y formación: ilustrar las diferencias entre un checkpoint de inicialización y un modelo entrenado, y por qué no deben publicarse resultados de benchmarks sin un entrenamiento y evaluación rigurosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint no ha sido entrenado ni auditado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 49.600 parámetros el modelo cabe holgadamente en cualquier GPU, e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU sin problema.
- Cabe en consumer GPU: sí, en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo mediante `predict.py`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y al ser una implementación personalizada requeriría un adaptador para APIs genéricas.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (Perceiver para generación en configuración nano), y el propio repositorio se declara como implementación de referencia sin checkpoint entrenado, por lo que una comparación de rendimiento carecería de sentido.

## Limitaciones y advertencias

- El checkpoint `model.safetensors` es una inicialización, no un modelo entrenado; las salidas no son fiables ni coherentes.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según la propia model card.
- No se declaran idiomas soportados; no hay garantía de comportamiento multilingüe.
- No se han publicado resultados de benchmarks ni métricas de evaluación.
- Las APIs genéricas de carga automática requieren un adaptador explícito; no se puede cargar directamente con `AutoModel`.
- Licencia BSD-3-Clause: permite uso comercial con atribución, pero el autor advierte de revisar por separado los términos de los datos de origen cuando se use con datasets externos.
- Riesgo de alucinación: no aplica de forma significativa al no ser un modelo entrenado, pero cualquier resultado obtenido tras un entrenamiento futuro debe documentarse por separado de los valores por defecto aquí incluidos.
- No apto para producción: el autor lo describe como punto de partida experimental para revisión de código y pruebas de humo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wawramos/perceiver-demo
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos asociados.
