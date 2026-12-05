# seahamilton/cnn-transformer-experiment

## Resumen

`seahamilton/cnn-transformer-experiment` es un repositorio experimental publicado en Hugging Face por el usuario seahamilton. No se trata de un modelo entrenado ni de un checkpoint listo para producción, sino de un esqueleto de código que combina una arquitectura híbrida de red convolucional y transformer (CNN-Transformer) orientada a aprendizaje contrastivo. El autor lo presenta explícitamente como un punto de partida para inspeccionar cambios de arquitectura antes de lanzar un entrenamiento completo.

El repositorio incluye el código del modelo (`predict.py`), un `config.json` con los ajustes de arquitectura, un `training_args.json` con la receta de experimento por defecto y un `model.safetensors` que es únicamente un checkpoint de inicialización válido para pruebas de humo. El recuento real de parámetros en safetensors es de 49.600, un tamaño mínimo que confirma que no hay un modelo preentrenado de utilidad práctica.

La relevancia de esta ficha es, por tanto, acotada: sirve para documentar un artefacto de investigación incipiente, no un modelo evaluable. No se declaran benchmarks, no hay idiomas especificados y no se ha auditado el checkpoint para robustez, equidad ni transferencia de dominio. Cualquier uso en producción sería inapropiado sin un entrenamiento y una evaluación previos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN-Transformer (híbrida convolucional + transformer) |
| Parametros totales | 49.600 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

La arquitectura declarada es una CNN-Transformer de escala "base" con atención multi-query, fusión mediante descomposición de Tucker, activación ReLU y normalización por lotes (batchnorm). La combinación de capas convolucionales con bloques de atención sugiere un diseño orientado a extraer características locales y modelar dependencias globales, aunque el autor no detalla la disposición exacta de los bloques ni el número de capas. La fusión de Tucker es un mecanismo poco habitual en transformers estándar y apunta a un experimento de investigación más que a una receta consolidada.

No se ha ejecutado ningún entrenamiento. El `model.safetensors` incluido es un checkpoint de inicialización, no un modelo entrenado, y el propio autor lo describe como válido solo para pruebas de humo. La receta por defecto usa el optimizador AdamW con un schedule coseno, pero se presentan como valores de partida, no como evidencia de una ejecución completada. No hay datos sobre volumen de tokens, composición del dataset, RLHF, DPO ni ninguna otra fase de alineamiento.

## Capacidades

- No dispone de capacidades de generación de texto, razonamiento, código ni matemáticas verificadas: el checkpoint no ha sido entrenado.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- No hay capacidades multilingües declaradas.
- No hay modo de razonamiento explícito, visión, audio ni otras capacidades especiales.
- El único artefacto funcional es el código de ejemplo y el entry point de entrenamiento en `predict.py`, pensado para experimentación con la arquitectura.

## Casos de uso

- Pruebas de humo de arquitectura: cargar el checkpoint de inicialización para verificar que el grafo computacional se construye y ejecuta correctamente antes de invertir en un entrenamiento completo.
- Investigación en arquitecturas híbridas CNN-Transformer: servir como base para modificar la disposición de bloques convolucionales y de atención y medir el impacto en tareas concretas.
- Experimentación con fusión de Tucker: estudiar cómo se comporta este mecanismo de fusión frente a alternativas como concatenación o suma en tareas de representación.
- Aprendizaje contrastivo: reutilizar el esqueleto para montar un pipeline de entrenamiento contrastivo con pares positivos y negativos sobre un dataset propio.
- Docencia y formación: usar el repositorio como ejemplo didáctico de estructura de proyecto PyTorch con `config.json`, `training_args.json` y checkpoint en safetensors.
- Reproducción de baselines: emplear la receta AdamW con schedule coseno como punto de partida controlado para comparar contra otras arquitecturas con el mismo presupuesto de cómputo y semillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se reclama ninguna puntuación de benchmark en el repositorio y que el checkpoint no está entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con 49.600 parámetros en precisión completa; irrelevante en la práctica al no ser un modelo entrenado.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente para ejecutar el checkpoint de inicialización.
- Cabe en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: al ser una implementación personalizada, las APIs automáticas de carga genéricas requieren un adaptador explícito. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no tiene sentido medirlos sobre un checkpoint sin entrenar.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (CNN-Transformer con fusión de Tucker para aprendizaje contrastivo) ni alternativas con las que establecer una comparación significativa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: no produce salidas útiles para ninguna tarea.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según declara el propio autor.
- No hay datos de sesgos conocidos porque no hay modelo entrenado que evaluar.
- Riesgo de alucinación no aplicable en el sentido habitual, al no ser un modelo generativo entrenado; el riesgo real es interpretar el repositorio como un modelo listo para usar.
- No hay información sobre limitaciones de contexto ni de idioma.
- La licencia MIT permite uso comercial del código, pero el autor advierte de que deben revisarse por separado los términos de los datos de origen si se usa con datasets externos.
- Para producción sería necesario entrenar el modelo, documentar los resultados por separado de los valores por defecto y realizar una evaluación con al menos tres semillas y una línea base de capacidad equiparable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/seahamilton/cnn-transformer-experiment
