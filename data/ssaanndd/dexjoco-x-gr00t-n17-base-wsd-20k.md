# ssaanndd/dexjoco-x-gr00t-n17-base-wsd-20k

## Resumen

`dexjoco-x-gr00t-n17-base-wsd-20k` es un ajuste fino completo (full fine-tune) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo se ha entrenado sobre el conjunto de datos DexJoCo-X para manipulación diestra con la mano Inspire, cubriendo 3 tareas con acciones de 12 dimensiones (12-D action). Se trata de un checkpoint intermedio de una receta de entrenamiento más amplia: 20.000 pasos acumulados con un esquema de learning rate WSD (warmup, stable, decay) en su fase estable, y sirve como punto de partida de los checkpoints `base-wsd-47k5` y `sand-wsd-47k5`.

El modelo hereda la arquitectura y el tamaño del backbone de GR00T-N1.7-3B (la model card indica "3B" en el nombre del modelo base, aunque no se detalla la arquitectura interna ni el número exacto de parámetros activos). Su relevancia radica en que documenta una receta reproducible de ajuste fino para tareas de manipulación diestra sobre un benchmark concreto, con configuraciones y estadísticas de normalización incluidas en el repositorio (`experiment_cfg/` y `processor/`).

El repositorio ocupa 6,9 GB en formato safetensors e incluye el modelo completo (backbone más cabeza de acción). La licencia es la NVIDIA Open Model License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base GR00T-N1.7-3B, robótica) |
| Parametros totales | No disponible (el nombre del modelo base indica 3B; no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | No disponible (modelo de robótica, no de lenguaje) |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de NVIDIA GR00T-N1.7-3B, un modelo fundacional orientado a robótica y manipulación. La model card no detalla la arquitectura interna del backbone ni el diseño de la cabeza de acción, más allá de indicar que el checkpoint contiene el modelo completo (backbone + action head) y que las acciones son de 12 dimensiones para la mano Inspire en las 3 tareas de DexJoCo-X.

El entrenamiento consistió en un full fine-tune de 20.000 pasos con un tamaño de batch global de 128, siguiendo una receta WSD (warmup y después learning rate constante, correspondiente a la fase estable). Este checkpoint es el paso 20.000 de su propia ejecución y actúa como punto de partida de los checkpoints `base-wsd-47k5` y `sand-wsd-47k5`. La nomenclatura del autor distingue entre variantes `base` (ajuste fino simple de GR00T-N1.7) y `sand` (con SaND), y el repositorio incluye las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento en `experiment_cfg/` y `processor/`, con las rutas locales reemplazadas por relativas.

## Capacidades

- Control robótico y manipulación diestra: generación de acciones de 12 dimensiones para la mano Inspire en las 3 tareas de DexJoCo-X.
- Ajuste fino sobre un modelo fundacional de robótica (GR00T-N1.7-3B), orientado a políticas de manipulación.
- Reproducibilidad: el repositorio incluye configuraciones de entrenamiento (`experiment_cfg/`) y estadísticas de normalización (`processor/`).
- Punto de partida para entrenamientos posteriores (base de los checkpoints `base-wsd-47k5` y `sand-wsd-47k5`).
- No se documentan capacidades de generación de texto, código, visión general, tool calling, agentes ni multilingüismo; el pipeline declarado es `robotics`.

## Casos de uso

- Evaluación de políticas de manipulación diestra: el modelo puede desplegarse como política de referencia para las 3 tareas de DexJoCo-X con la mano Inspire, sirviendo de línea base para comparar contra los checkpoints `base-wsd-47k5` y `sand-wsd-47k5`.
- Reproducción de experimentos de ajuste fino: al incluir `experiment_cfg/` y `processor/` con estadísticas de normalización, permite reproducir la receta de 20.000 pasos con batch global 128 y esquema WSD.
- Punto de partida para nuevos ajustes finos: el checkpoint es explícitamente el inicio de los entrenamientos `base-wsd-47k5` y `sand-wsd-47k5`, por lo que es adecuado para continuar el entrenamiento sobre DexJoCo-X u otros conjuntos.
- Investigación en métodos de ajuste (SaND): permite comparar la variante `base` frente a la variante `sand` bajo la misma receta y presupuesto de pasos.
- Integración en pipelines de robótica simulada: al tratarse de un modelo de acciones 12-D para una mano concreta, encaja en entornos de simulación de manipulación diestra.
- Estudio de la fase estable del learning rate WSD: el checkpoint captura el estado tras 20.000 pasos en la fase constante, útil para analizar la dinámica de entrenamiento antes del decaimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,9 GB en safetensors, pero la model card no detalla el tamaño exacto de parámetros ni los requisitos de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El pipeline declarado es `robotics` y la carga requiere las configuraciones de GR00T incluidas en `experiment_cfg/` y `processor/`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-base-wsd-20k` | No disponible (base 3B en el nombre) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (18 descargas, 0 likes) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (mencionado en la model card) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (mencionado en la model card) |
| `nvidia/GR00T-N1.7-3B` | No disponible (3B en el nombre) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El modelo está especializado en las 3 tareas de DexJoCo-X con la mano Inspire y acciones de 12 dimensiones; su generalización fuera de ese dominio no está documentada.
- Las variantes `sand` requieren el código de la cabeza de acción SaND, que según la model card se publicará junto con el artículo; este checkpoint es de variante `base`.
- La licencia NVIDIA Open Model License impone restricciones adicionales al uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- No se han publicado métricas de rendimiento ni comparativas cuantitativas en la información disponible.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto o idioma, al no ser un modelo de lenguaje.
- El modelo tiene muy poca tracción pública (18 descargas, 0 likes) y fue creado en diciembre de 2026; conviene verificar su reproducibilidad antes de usarlo como referencia.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-wsd-20k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Checkpoint comparativo `base-47k5`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Checkpoint comparativo `sand-47k5`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
