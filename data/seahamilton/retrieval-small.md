# seahamilton/retrieval-small

## Resumen

`seahamilton/retrieval-small` es un repositorio experimental de Hugging Face que contiene una implementación en PyTorch de un modelo Poolformer orientado a tareas de recuperación (retrieval). Lo publica el usuario seahamilton bajo licencia MIT y se distribuye como un esqueleto de código con configuración de arquitectura, receta de entrenamiento por defecto y un checkpoint de inicialización válido para pruebas de humo.

El punto clave es que el modelo no ha sido entrenado ni evaluado: la propia model card indica explícitamente que `model.safetensors` es un checkpoint de inicialización y no un modelo entrenado con benchmarks. Los metadatos del Hub registran 24.832 parámetros en pesos, lo que confirma que se trata de una configuración mínima de juguete y no de un modelo de producción. Su relevancia es, por tanto, como base reproducible para experimentar con arquitecturas Poolformer aplicadas a retrieval, no como herramienta lista para usar.

No se dispone de información sobre idiomas soportados, pipeline de inferencia ni resultados de evaluación. Cualquier uso en producción requeriría entrenar el modelo desde cero y validarlo con un protocolo experimental adecuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Poolformer (transformer sin atención clásica basado en pooling) |
| Parametros totales | 24.832 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de inicialización) |

## Arquitectura y entrenamiento

La arquitectura declarada es Poolformer, con escala etiquetada como "large" en la model card, atención estándar, fusión bilineal, activación gelu tanh y normalización InstanceNorm. El repositorio incluye `config.json` con los ajustes de arquitectura generados y `training_args.json` con la receta de experimento por defecto, que emplea el optimizador LAMB con un schedule exponencial.

No hay evidencia de un entrenamiento completado. La model card indica que los valores de la receta son puntos de partida del script y no resultados de una ejecución real. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. El checkpoint `model.safetensors` se describe como una inicialización válida para pruebas de humo, no como un modelo entrenado.

## Capacidades

- Generación de embeddings para tareas de recuperación (retrieval), según el propósito declarado del repositorio.
- Implementación en PyTorch con un script `inference.py` que incluye un ejemplo de prueba de humo y un punto de entrada de entrenamiento.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni de agentes.
- No se documenta capacidad multilingüe.
- No se documenta ningún modo especial (thinking, audio, etc.).

## Casos de uso

- Prototipado de arquitecturas Poolformer para retrieval: el repositorio permite inspeccionar cambios de arquitectura antes de lanzar un entrenamiento completo, según indica la propia model card.
- Pruebas de humo de pipelines de PyTorch: el checkpoint de inicialización sirve para verificar que el código carga y ejecuta sin errores antes de invertir recursos en entrenamiento.
- Base para experimentos reproducibles: la configuración y la receta incluidas permiten comparar variantes con el mismo presupuesto de datos y semillas.
- Evaluación académica de retrieval: la model card sugiere usar Flickr30k como primera evaluación, reportando la métrica de la tarea con al menos tres semillas y una línea base de capacidad equivalente.
- Integración como componente personalizado: al ser una implementación propia, requiere un adaptador explícito para APIs de carga genéricas, lo que lo hace útil como ejercicio de integración.
- Referencia para investigación sobre Poolformer: permite estudiar el comportamiento de mecanismos de pooling frente a atención estándar en tareas de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara explícitamente que no se reclama ninguna puntuación de benchmark en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 24.832 parámetros, el modelo cabe holgadamente en cualquier GPU consumer, pero no hay mediciones publicadas.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, cualquier GPU consumer (incluso integradas) sería suficiente para pruebas de humo.
- Cabe en GPU consumer: sí, por el tamaño trivial de los pesos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La model card indica que, al ser una implementación personalizada, las APIs de carga automática requieren un adaptador explícito; el punto de entrada es `python inference.py --help`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (Poolformer para retrieval) con los que establecer una comparación rigurosa.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: `model.safetensors` es una inicialización para pruebas de humo, no un modelo funcional para retrieval real.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según la propia model card.
- No hay resultados de benchmarks ni métricas de evaluación publicadas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma.
- La licencia MIT permite uso comercial del código, pero la model card advierte de revisar por separado los términos de los datos de origen si se usan datasets externos.
- Al ser una implementación personalizada, no es compatible con APIs de carga automática sin un adaptador explícito.
- Cualquier resultado obtenido con un checkpoint futuro entrenado debe documentarse por separado de los valores por defecto del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/seahamilton/retrieval-small
- Repositorio de archivos incluidos: `inference.py`, `README.md`, `config.json`, `training_args.json`, `model.safetensors` (accesibles desde la página del modelo en Hugging Face).
