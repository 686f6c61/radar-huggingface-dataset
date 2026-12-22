# ssaanndd/dexjoco-x-gr00t-n17-sand-wsd-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-wsd-47k5` es un ajuste fino (fine-tune) completo del modelo base `nvidia/GR00T-N1.7-3B`, un modelo de tipo vision-language-action (VLA) orientado a robótica y manipulación diestra. Lo publica el usuario `ssaanndd` en Hugging Face y está especializado en el benchmark DexJoCo-X con la mano Inspire y 3 tareas con acciones de 12 dimensiones.

El modelo parte de un checkpoint intermedio (`base-wsd-20k`) y aplica una receta denominada SaND junto con `warp`, seguida de un fine-tune completo de 27.500 pasos adicionales con decaimiento coseno del learning rate hasta 0. En total acumula 47.500 pasos de entrenamiento desde el modelo base original. El checkpoint publicado corresponde al paso 27.500 de su propia ejecución e incluye backbone y cabeza de acción en formato safetensors.

Su relevancia es acotada: se trata de un experimento de investigación reproducible que forma parte de una colección de ablaciones (variantes `base` y `sand` con los mismos pasos acumulados), útil para comparar el efecto de SaND frente a un fine-tune estándar de GR00T-N1.7 en tareas de manipulación diestra. No es un modelo de propósito general ni de uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de GR00T-N1.7; backbone más cabeza de acción |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, pero el recuento del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors (tamaño del repo: 12,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `nvidia/GR00T-N1.7-3B`, un modelo de robótica que combina percepción visual y lingüística con una cabeza de acción que produce comandos motores. La model card no detalla la arquitectura interna del backbone ni el número exacto de parámetros; únicamente indica que el checkpoint incluye el modelo completo (backbone más cabeza de acción).

El entrenamiento se realizó en dos fases: primero se partió de un checkpoint intermedio (`base-wsd-20k`) y se aplicó la receta SaND con `warp` activado, seguida de un fine-tune completo de 27.500 pasos con learning rate decaído a 0 mediante schedule coseno. El tamaño de batch global fue de 128. La suma de pasos desde el modelo base original es de 47.500. El dataset de ajuste es DexJoCo-X con la mano Inspire, 3 tareas y acciones de 12 dimensiones. El repositorio incluye las configuraciones de GR00T (`experiment_cfg/`) y las estadísticas de normalización (`processor/`) usadas en el entrenamiento, con rutas locales reemplazadas por relativas.

La innovación técnica destacable es precisamente la receta SaND aplicada a la cabeza de acción; según la model card, cargar las variantes SaND requiere el código de la cabeza de acción de SaND, que se publicará junto con el artículo correspondiente.

## Capacidades

- Manipulación robótica diestra: genera acciones de 12 dimensiones para la mano Inspire en las 3 tareas de DexJoCo-X.
- Control viso-motor: integra observaciones visuales y comandos de tarea para producir comandos de acción.
- Fine-tune específico de benchmark: no está pensado para generalización fuera del dominio DexJoCo-X.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni modo de razonamiento explícito.
- No se documenta soporte de visión conversacional, audio ni otras modalidades fuera del pipeline de robótica.

## Casos de uso

- Evaluación comparativa de recetas de fine-tune: sirve para medir el efecto de SaND frente a un fine-tune estándar de GR00T-N1.7 con los mismos pasos acumulados, comparándolo con `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5`.
- Reproducción de experimentos de manipulación diestra: al incluir `experiment_cfg/` y `processor/` con estadísticas de normalización, permite reproducir el pipeline de entrenamiento e inferencia en DexJoCo-X.
- Investigación en control de manos robóticas: las acciones de 12 dimensiones sobre la mano Inspire son un punto de partida para estudiar políticas de agarre y manipulación fina.
- Benchmarking de políticas VLA: puede usarse como línea base en estudios que comparen políticas VLA sobre el mismo conjunto de tareas y mano.
- Desarrollo de código de cabeza de acción: al requerir el código SaND para cargar las variantes SaND, es un caso de prueba para validar dicha implementación cuando se publique.
- Docencia y formación en robótica de manipulación: como ejemplo reproducible de fine-tune completo de un VLA de 3B con receta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 12,6 GB en safetensors, lo que da una cota inferior del espacio en disco, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI); el pipeline es de robótica y requiere el código de GR00T y, para variantes SaND, el código de la cabeza de acción de SaND.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-wsd-47k5` | No disponible (base 3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible (base 3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible (base 3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| `nvidia/GR00T-N1.7-3B` | 3B (según nombre) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |

Los tres primeros son variantes de la misma colección de ablaciones y comparten receta y pasos acumulados (47.500), diferenciándose en el uso de SaND y en el checkpoint de partida (`base-wsd-20k` en este caso). El modelo base `nvidia/GR00T-N1.7-3B` es el punto de partida común.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado a 3 tareas concretas de DexJoCo-X con la mano Inspire y acciones de 12 dimensiones; no se espera generalización fuera de ese dominio.
- Dependencia de código externo: cargar las variantes SaND requiere el código de la cabeza de acción de SaND, que aún no se ha publicado (se liberará con el artículo).
- Licencia: uso sujeto a la NVIDIA Open Model License, con las restricciones que dicha licencia impone para uso comercial y redistribución.
- Sin datos de benchmarks: no hay métricas publicadas que permitan evaluar su rendimiento frente a alternativas.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; al ser un modelo de robótica, los fallos se traducen en acciones físicas incorrectas.
- Recuento de parámetros no verificado: el tamaño real de pesos no está confirmado en la información disponible.
- Repositorio con muy baja adopción (15 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-wsd-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline `base`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline `sand`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
