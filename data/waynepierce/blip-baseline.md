# waynepierce/blip-baseline

## Resumen

`waynepierce/blip-baseline` es un repositorio de Hugging Face que contiene una implementación experimental de BLIP (Bootstrapping Language-Image Pre-training) para tareas multitarea, en una configuración de escala "nano". Lo publica el usuario `waynepierce` bajo licencia MIT y el repositorio incluye código de inferencia/entrenamiento (`predict.py`), configuración de arquitectura (`config.json`), receta de entrenamiento (`training_args.json`) y un checkpoint de inicialización en formato safetensors.

El autor es explícito en la model card: el checkpoint **no ha sido entrenado** y no se presenta como un modelo con resultados de benchmark. Se trata de un punto de partida reproducible para pruebas de humo (smoke tests), no de un modelo listo para producción. Esta honestidad metodológica es el principal valor del repositorio, pero también define sus límites: cualquier uso real requeriría entrenamiento desde cero o ajuste fino sobre datos propios.

Por su escala nano y su naturaleza no entrenada, el modelo es relevante únicamente como base arquitectónica o como referencia didáctica para experimentos de visión-lenguaje multitarea. No debe confundirse con los checkpoints BLIP/BLIP-2 oficiales de Salesforce, que sí están entrenados y publicados con benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BLIP (vision-language, fusión por cross-attention) |
| Parámetros totales | 49.600 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

Detalles arquitectónicos declarados en la model card: atención de tipo flash, fusión por cross-attention, activación mish y normalización layernorm.

## Arquitectura y entrenamiento

La arquitectura sigue el esquema BLIP: un codificador de imagen y un codificador/decodificador de texto combinados mediante cross-attention para tareas multitarea (típicamente image captioning, VQA y recuperación imagen-texto). La configuración es "nano", con atención flash, activación mish y layernorm. El repositorio incluye `config.json` con los ajustes generados de arquitectura y `training_args.json` con la receta por defecto: optimizador SGD con scheduler coseno.

No hay evidencia de entrenamiento completado. La model card indica que `model.safetensors` es un checkpoint de inicialización válido para smoke tests, no un checkpoint entrenado. No se especifican número de tokens, composición del dataset, ni si hubo RLHF/DPO. El autor recomienda, para una evaluación significativa, entrenar todos los baselines con la misma exposición de datos, presupuesto de ajuste y semillas aleatorias, y reportar la métrica de tarea sobre al menos tres semillas junto con un baseline de capacidad equivalente.

## Capacidades

- Implementación de referencia de BLIP para tareas multitarea visión-lenguaje (captioning, VQA, recuperación imagen-texto en principio).
- Punto de entrada ejecutable (`predict.py`) con ejemplo de smoke test en el bloque `__main__`.
- Configuración de arquitectura y receta de entrenamiento incluidas en el repo.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No se declara soporte multilingüe ni idiomas concretos.
- Al no estar entrenado, no se puede afirmar ninguna capacidad funcional real de generación o comprensión.

## Casos de uso

- Pruebas de humo de pipelines de visión-lenguaje: usar el checkpoint de inicialización para verificar que el flujo de carga, tokenización y forward pass funciona en un entorno de desarrollo antes de entrenar un modelo real.
- Base para experimentos de investigación en arquitecturas BLIP: partir de esta implementación transparente para comparar variantes de fusión, activación o atención con un baseline de capacidad controlada.
- Referencia didáctica: estudiar el código de `predict.py` y `config.json` para entender cómo se ensambla un modelo BLIP multitarea en PyTorch.
- Integración en pipelines de CI/CD como test de regresión: comprobar que cambios en dependencias (PyTorch, transformers, flash-attention) no rompen la carga del checkpoint.
- Punto de partida para ajuste fino sobre un dataset propio pequeño: entrenar el modelo desde la inicialización con datos específicos de una tarea (por ejemplo, captioning de un dominio concreto) y evaluar con la métrica de tarea.
- Reproducibilidad de experimentos: usar `training_args.json` como receta por defecto para replicar condiciones de entrenamiento entre distintos baselines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint no está entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por la escala nano (49.600 parámetros según metadatos del Hub); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y también CPU.
- Cabe en GPU consumer: sí, en todas las actuales.
- Opciones de despliegue: el autor indica que, al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| waynepierce/blip-baseline | 49.600 | no disponible | No (inicialización) | MIT | Hugging Face |
| BLIP oficial (Salesforce) | cientos de millones | no disponible | Sí | BSD-3-Clause (según versión) | Hugging Face |
| BLIP-2 oficial (Salesforce) | miles de millones (según variante) | no disponible | Sí | BSD-3-Clause (según versión) | Hugging Face |

La comparativa es cualitativa: el repositorio de `waynepierce` no es comparable en rendimiento con los BLIP oficiales porque no está entrenado. Su utilidad es como implementación de referencia y base de experimentación, no como alternativa funcional.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado ni auditado en robustez, equidad o transferencia de dominio; debe tratarse como punto de partida experimental.
- Riesgo de alucinación y de salidas sin sentido: al no estar entrenado, las predicciones no son fiables.
- No hay datos de sesgos conocidos, idiomas soportados ni longitud de contexto.
- Restricciones de licencia: MIT permite uso comercial, pero el autor advierte de revisar por separado los términos de los datos de origen si se usa con datasets externos.
- Las APIs genéricas de carga automática requieren un adaptador explícito por ser una implementación personalizada.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse por separado de los valores por defecto aquí incluidos.
- No apto para producción sin entrenamiento y evaluación previos.

## Enlaces

- Hugging Face: https://huggingface.co/waynepierce/blip-baseline
