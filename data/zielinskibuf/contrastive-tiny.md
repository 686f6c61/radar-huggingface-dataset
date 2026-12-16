# Zielinskibuf/contrastive-tiny

## Resumen

`Zielinskibuf/contrastive-tiny` es un prototipo de investigación basado en la arquitectura Perceiver, orientado a tareas de aprendizaje contrastivo. Lo publica el usuario Zielinskibuf en Hugging Face bajo licencia MIT, con un conjunto de pesos de tan solo 49.600 parámetros, lo que lo sitúa en la categoría de modelo "tiny" pensado para pruebas de humo (smoke tests) y validación de formatos, no para uso en producción.

El repositorio incluye el código del modelo (`model.py`), la configuración de arquitectura (`config.json`), una receta de entrenamiento por defecto (`training_args.json`) y un checkpoint de inicialización en `model.safetensors`. El propio autor advierte explícitamente de que el checkpoint no ha sido entrenado ni evaluado con benchmarks, por lo que no debe interpretarse como un modelo con rendimiento verificado.

Su relevancia es limitada pero concreta: sirve como plantilla reproducible para experimentos contrastivos con Perceiver, y como ejemplo de cómo estructurar un repositorio de investigación con configuración, receta y pesos iniciales separados de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver (atención estándar, fusión bilineal, activación mish, normalización scalenorm) |
| Parametros totales | 49.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de inicialización) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Perceiver, un transformer con mecanismo de atención cruzada que proyecta entradas de cualquier modalidad sobre un conjunto reducido de latentes. La configuración registrada en la model card especifica atención estándar, fusión bilineal entre representaciones, activación mish y normalización scalenorm. El tamaño "tiny" y los 49.600 parámetros totales indican que se trata de una implementación mínima, adecuada para validar el flujo de código y los formatos de fichero.

No se ha completado ningún entrenamiento: el checkpoint `model.safetensors` es una inicialización válida para pruebas de humo. La receta por defecto usa optimizador SGD con planificador exponencial, pero el autor aclara que son valores de partida del script y no evidencia de una ejecución real. No hay datos sobre número de tokens, composición del dataset, RLHF, DPO ni innovaciones técnicas adicionales. El autor recomienda, para una evaluación significativa, entrenar todos los baselines con la misma exposición de datos, presupuesto de ajuste y semillas aleatorias.

## Capacidades

- No se ha documentado ninguna capacidad funcional verificada: el checkpoint no está entrenado.
- No hay soporte confirmado de generación de texto, razonamiento, código, matemáticas ni visión.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- No hay información sobre capacidades multilingües.
- El código incluye un punto de entrada ejecutable (`python model.py --help`) y un ejemplo de smoke test en el bloque `__main__`.
- Al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito.

## Casos de uso

- Validación de pipelines de carga de modelos: el checkpoint safetensors permite comprobar que un entorno de inferencia (PyTorch, safetensors) carga correctamente un Perceiver antes de invertir en un modelo entrenado.
- Plantilla para experimentos contrastivos: el repositorio separa `config.json`, `training_args.json` y pesos, lo que facilita replicar la receta con datos propios y comparar baselines bajo las mismas condiciones.
- Pruebas de humo en CI/CD: `python model.py --help` y el ejemplo del bloque `__main__` sirven para verificar que el código y las dependencias funcionan en un entorno nuevo.
- Referencia educativa sobre Perceiver: al ser una implementación mínima y legible, resulta útil para estudiar atención cruzada y fusión bilineal en un caso reducido.
- Base para adaptadores personalizados: al no cargarse con APIs automáticas, obliga a escribir un adaptador explícito, lo que sirve como ejercicio de integración en frameworks propios.
- Experimento de ablación a pequeña escala: con 49.600 parámetros, se puede entrenar en CPU en minutos para comparar recetas (SGD frente a Adam, schedules, activaciones) antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se reclama ninguna puntuación y que el checkpoint no está entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en precisión completa (49.600 parámetros), despreciable en cualquier GPU o CPU.
- GPU recomendadas: no se requiere GPU; el modelo cabe y se ejecuta en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU.
- Opciones de despliegue: PyTorch directo mediante `model.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y al ser una implementación personalizada requeriría un adaptador explícito.
- Latencia y throughput: no disponibles; al tratarse de un checkpoint de inicialización sin entrenar, las cifras no serían representativas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (Perceiver contrastivo en escala tiny) con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: no produce salidas útiles para ninguna tarea.
- No ha sido auditado en robustez, equidad ni transferencia de dominio, según el propio autor.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma, porque no hay evaluación.
- La licencia MIT permite uso comercial, pero el autor advierte de revisar por separado los términos de los datos externos que se usen con el repositorio.
- Implementación personalizada: las APIs automáticas de carga de Hugging Face no funcionan sin un adaptador explícito.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse por separado de los valores por defecto incluidos aquí.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que confirma su carácter de prototipo sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Zielinskibuf/contrastive-tiny
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
