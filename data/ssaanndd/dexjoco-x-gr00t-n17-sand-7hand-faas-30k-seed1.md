# ssaanndd/dexjoco-x-gr00t-n17-sand-7hand-faas-30k-seed1

## Resumen

`dexjoco-x-gr00t-n17-sand-7hand-faas-30k-seed1` es un punto de control de robótica obtenido al ajustar el modelo base `nvidia/GR00T-N1.7-3B` sobre el conjunto de datos DexJoCo-X, orientado a manipulación diestra con 7 manos y 3 tareas con acciones de 32 dimensiones. Lo publica el usuario `ssaanndd` como parte de una colección de experimentos comparativos; en concreto, esta variante corresponde a la receta «SaND» con semilla 1, tras 30 000 pasos acumulados de entrenamiento desde el modelo base.

La relevancia de esta publicación es metodológica: permite reproducir y comparar el efecto de la técnica SaND frente al ajuste fino plano de GR00T-N1.7 bajo un mismo presupuesto de entrenamiento y un mismo lote global de 128. El repositorio ocupa 12,6 GB e incluye el modelo completo (columna vertebral y cabeza de acción) en formato safetensors, junto con las configuraciones de experimento y las estadísticas de normalización empleadas.

Conviene advertir de que se trata de un punto de control de investigación con 0 descargas y 0 «likes» en el momento de la consulta, y de que la carga de las variantes SaND exige el código de la cabeza de acción SaND, que el autor indica que se publicará junto con el artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de política robótica basado en GR00T N1.7 (visión-lenguaje-acción); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo base indica 3B; el recuento del repositorio no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `nvidia/GR00T-N1.7-3B`, un modelo de robótica de tipo visión-lenguaje-acción. La ficha del autor no detalla la arquitectura interna, el número de capas ni el mecanismo de atención; sí especifica que el punto de control incluye la columna vertebral completa más la cabeza de acción, y que la variante `sand` requiere el código de la cabeza de acción SaND, pendiente de publicación con el artículo.

El entrenamiento consistió en un ajuste fino sobre DexJoCo-X, con 7 manos diestras y 3 tareas, con un vector de acción de 32 dimensiones. Se ejecutaron 30 000 pasos acumulados desde GR00T-N1.7-3B con un lote global de 128, y el checkpoint publicado es el paso 30 000 de su propia ejecución, con la misma receta que `sand-7hand-faas-30k` pero semilla 1. No se indica en la información disponible el volumen de tokens, la composición del conjunto de datos ni si hubo etapas de refuerzo o preferencias. El repositorio incluye las carpetas `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento, con las rutas locales convertidas a relativas.

## Capacidades

- Generación de acciones robóticas de 32 dimensiones para manipulación diestra con 7 manos.
- Ejecución de 3 tareas definidas en el conjunto DexJoCo-X (no se detallan cuáles en la información disponible).
- Integración con el ecosistema GR00T N1.7 y sus configuraciones de experimento y normalizadores.
- Punto de control final de una ejecución de 30 000 pasos, apto para evaluaciones comparativas con otras semillas y variantes de la colección.
- Soporte de tool calling, agentes, visión, audio y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Comparativa controlada de métodos de ajuste: el modelo sirve como réplica con semilla 1 de la receta SaND frente a la variante `base` de ajuste fino plano de GR00T-N1.7, con el mismo presupuesto de 30 000 pasos y lote 128.
- Reproducción de resultados de investigación: al incluir `experiment_cfg/` y `processor/` con las rutas relativizadas, permite reconstruir el pipeline de evaluación sobre DexJoCo-X en otra máquina.
- Estudio de sensibilidad a la semilla: junto con otras semillas y variantes de la colección, facilita medir la varianza del ajuste fino en escenarios de manipulación diestra.
- Base para ajuste posterior en tareas propias: el checkpoint es un punto de partida ya adaptado al dominio de manos diestras, lo que reduce el número de pasos necesarios para un ajuste adicional sobre tareas cercanas.
- Evaluación de robustez en manipulación con múltiples manos: el vector de acción de 32 dimensiones y el entrenamiento con 7 manos permiten probar políticas sobre configuraciones de mano poco frecuentes en modelos generalistas.
- Referencia en revisiones de literatura de robótica: sirve como artefacto citable y verificable de una receta concreta de ajuste de GR00T N1.7, siempre que se cite la condición de semilla y método.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (12,6 GB) corresponde a pesos en safetensors, pero la ficha no detalla precisamente el número de parámetros ni el formato de carga en memoria.
- GPU recomendadas: no disponible en la información proporcionada.
- Ejecución en GPU de consumo: no disponible; la información no indica si el punto de control cabe en tarjetas de gama consumidor.
- Opciones de despliegue: no se menciona vLLM, llama.cpp, Ollama ni TGI; el modelo pertenece al pipeline `robotics` y su carga requiere el código de GR00T y, para la variante SaND, el código de la cabeza de acción SaND.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-7hand-faas-30k-seed1` (este) | No disponible | No disponible | Manipulación diestra, DexJoCo-X, 7 manos, 32-D | NVIDIA Open Model License | Público en Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` | 3B (según el nombre) | No disponible | Visión-lenguaje-acción robótica | NVIDIA Open Model License | Modelo base público |
| Variantes `base` y `sand` de la misma colección (p. ej. `sand-7hand-faas-30k`) | No disponible | No disponible | Manipulación diestra, DexJoCo-X | NVIDIA Open Model License | Públicas en la colección del mismo autor |

## Limitaciones y advertencias

- Metadatos mínimos: no se documentan sesgos, composición del conjunto de datos ni dominios de fallo.
- Riesgo de alucinación y errores de política: no se reportan métricas de éxito ni de seguridad física en la manipulación; cualquier despliegue en un robot real requiere evaluación propia y salvaguardas.
- Requisito de código externo: las variantes SaND necesitan el código de la cabeza de acción SaND, que según el autor se publicará con el artículo; hasta entonces no es directamente cargable.
- Licencia: el uso está sujeto a la NVIDIA Open Model License, que establece restricciones específicas de uso comercial que deben revisarse antes de producción.
- Tamaño del repositorio: 12,6 GB, con requisitos de almacenamiento y de memoria no detallados.
- Cobertura limitada: el ajuste se circunscribe a DexJoCo-X (7 manos, 3 tareas, 32-D), por lo que la generalización fuera de ese dominio no está caracterizada.
- Checkpoint de investigación con 0 descargas y 0 «likes»: no hay validación comunitaria ni reportes independientes de resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-7hand-faas-30k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Artículo de SaND y código de la cabeza de acción: no disponible en los enlaces proporcionados.
