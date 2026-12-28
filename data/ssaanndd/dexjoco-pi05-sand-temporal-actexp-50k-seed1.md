# ssaanndd/dexjoco-pi05-sand-temporal-actexp-50k-seed1

## Resumen
`dexjoco-pi05-sand-temporal-actexp-50k-seed1` es un ajuste fino del modelo pi0.5 (un Vision-Language-Action para robótica derivado de PaliGemma) realizada por el usuario `ssaanndd` sobre el conjunto de datos DexJoCo: manipulación diestra con mano Allegro en seis tareas de brazo único con un espacio de acción de 22 dimensiones. El modelo integra módulos SaND (según el nombre del registro y el fichero `sand.safetensors`), una variante de la receta que añade "temporal actexp" al ajuste del action-expert.

El artefacto tiene 3.353.433.872 parámetros en pesos completos (según metadatos del Hub) y un repositorio de 8,7 GB, con el modelo completo en `bf16` para evaluación y el action-expert separado en `fp32`. Se trata de un checkpoint de investigación experimental, publicado el 28 de diciembre de 2026 y con 0 descargas, pensado para reproducir experimentos de manipulación diestra más que para uso en producción.

Su relevancia es acotada: aporta un punto de partida reproducible (semilla 1, 50k pasos acumulados desde los pesos base de pi0.5, batch global 128) para investigar el efecto de SaND y del ajuste temporal sobre tareas de manipulación con mano de 22 grados/acciones. No hay model card extensa ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (pi0.5, derivada de PaliGemma) con action-expert; módulos SaND |
| Parametros totales | 3.353.433.872 (pesos completos, metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y action-expert en fp32) |
| Idiomas soportados | no disponible |
| Licencia | gemma (sujeta a Gemma Terms of Use) |
| Formato de pesos | safetensors (`model.safetensors`, `action_expert_fp32.safetensors`, `sand.safetensors`); `config.json` |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura pi0.5: un backbone de visión-lenguaje tipo PaliGemma que codifica observaciones visuales e instrucciones lingüísticas, y una cabeza o "action-expert" que genera acciones continuas. En esta versión el espacio de acción es de 22 dimensiones, correspondiente a la mano Allegro con brazo único. Los pesos usan los nombres de tensor de una implementación propia de pi0.5 en PyTorch (código pendiente de publicación junto con el artículo).

El entrenamiento parte de los pesos base de pi0.5 y acumula 50.000 pasos globales con batch de 128, de los cuales 30.000 corresponden a la etapa del action-expert en la semilla 1. La receta es idéntica a la de `pi05-sand-temporal-actexp-50k`, diferenciándose únicamente en la semilla. La model card describe el ajuste sobre DexJoCo (seis tareas de manipulación diestra con mano Allegro). No se detallan en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades
- Generación de acciones continuas de 22 dimensiones para manipulación diestra con mano Allegro en tareas de brazo único.
- Condicionamiento por instrucción en lenguaje natural (hereda la interfaz visión-lenguaje-acción de pi0.5).
- Percepción visual a partir de observaciones de cámara (backbone PaliGemma).
- Módulos SaND integrados y entrenados (`sand.safetensors`) para la variante experimental.
- Ejecución de tareas específicas del benchmark DexJoCo (seis tareas).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible / no declarado para este checkpoint.
- Capacidades multilingües: no disponibles / no evaluadas.

## Casos de uso
- Reproducción experimental de manipulación diestra: sirve como checkpoint de referencia (semilla 1) para comparar el efecto de SaND frente al ajuste plano en DexJoCo.
- Investigación sobre ajuste del action-expert: el fichero `action_expert_fp32.safetensors` permite congelar el backbone y reentrenar o analizar solo la cabeza de acción.
- Estudios de robustez a semillas: al compartir receta con la variante sin semilla explícita, permite medir varianza entre inicializaciones.
- Benchmarking en simulación con mano Allegro: evaluar políticas de 22-D en entornos de manipulación con brazo único.
- Docencia y prototipado VLA: ejemplo reproducible de un pipeline visión-lenguaje-acción con separación explícita de módulos.
- Punto de partida para transferencia a tareas reales: base experimental para experimentar con normalización (las estadísticas están en `config.json`) y ajustes posteriores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: ~6,7 GB solo por pesos (3.353 M de parámetros × 2 bytes), más activaciones y el action-expert en fp32; no disponible el pico exacto.
- GPU recomendadas: no disponible; por tamaño, una GPU con 16-24 GB (A100, L40S, RTX 4090) debería bastar para una inferencia razonable, sujeto a verificación.
- Cabe en consumer GPU: probablemente en GPUs de 24 GB (RTX 3090/4090) en bf16; no confirmado por el autor.
- Opciones de despliegue: no declaradas oficialmente; el modelo usa nombres de tensor de una implementación PyTorch propia aún no publicada, por lo que vLLM, llama.cpp, Ollama o TGI no están validados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dexjoco-pi05-sand-temporal-actexp-50k-seed1 | 3.353 M | no disponible | gemma | Hub, 0 descargas, checkpoint de investigación |
| pi0.5 base (referencia) | no disponible en la información | no disponible | gemma (según derivación) | pesos base previos al ajuste |
| pi05-sand-temporal-actexp-50k (variante sin semilla) | no disponible | no disponible | gemma | receta idéntica, otra semilla |

No se dispone de datos suficientes para comparar rendimiento frente a otros VLA como π0, OpenVLA o RT-2.

## Limitaciones y advertencias
- Checkpoint de investigación sin evaluaciones publicadas ni descargas: madurez mínima.
- Requiere código propio: los nombres de tensor no son estándar y la implementación PyTorch no está disponible hasta la publicación del artículo.
- Licencia Gemma: uso sujeto a Gemma Terms of Use; revisar restricciones antes de cualquier uso comercial.
- Modelo específico de dominio (DexJoCo, mano Allegro): no generaliza a otras morfologías sin reentrenamiento.
- Riesgo de sobreajuste a las seis tareas entrenadas; sin datos de validación.
- Configuración muy concreta (22-D de acción, normalización en `config.json`): cualquier cambio de plataforma exige recalibrar estadísticas.
- No hay información sobre sesgos, idioma o robustez fuera de distribución.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-pi05-sand-temporal-actexp-50k-seed1
- Model card del autor: incluida en la URL anterior
- Artículo, repositorio y demo: no disponibles en la información proporcionada
