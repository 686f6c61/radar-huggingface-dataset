# ssaanndd/dexjoco-gr00t-n17-sand-temporal-actexp-80k

## Resumen

`dexjoco-gr00t-n17-sand-temporal-actexp-80k` es un checkpoint de robótica obtenido al ajustar (fine-tuning) el modelo fundacional de NVIDIA `GR00T-N1.7-3B` sobre el benchmark **DexJoCo**, centrado en manipulación diestra con mano Allegro en seis tareas de un solo brazo con acciones de 22 dimensiones. Lo publica el usuario `ssaanndd` en Hugging Face dentro de una colección de experimentos comparativos bajo la nomenclatura `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}`.

El checkpoint corresponde a la variante **SaND** con configuración temporal y *action expert*, entrenada desde el checkpoint `sand-temporal-actexp-50k` durante 30 000 pasos adicionales (80 000 pasos acumulados desde el modelo base). Se distribuye el modelo completo (backbone más cabeza de acción) en formato safetensors, con el tamaño de repositorio de 12,6 GB y un *global batch size* de 128.

Su relevancia es experimental: sirve para comparar el efecto de la técnica SaND y del *action expert* temporal frente a los baselines emparejados de la misma colección. La carga de las variantes SaND requiere código específico de la cabeza de acción que el autor indica que se publicará junto con el artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (backbone + cabeza de acción; arquitectura interna detallada no disponible) |
| Parametros totales | No disponible de forma verificada (derivado de nvidia/GR00T-N1.7-3B; el recuento de parametros de la ficha de Hugging Face no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica; no se documentan idiomas) |
| Licencia | nvidia-open-model-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (modelo completo: backbone + action head) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robótica con backbone y cabeza de acción diferenciados. En este checkpoint se ha aplicado un ajuste fino sobre el dataset DexJoCo con mano Allegro, cubriendo seis tareas de un solo brazo y un espacio de acción de 22 dimensiones. La receta parte del checkpoint `sand-temporal-actexp-50k`: se entrenan 30 000 pasos adicionales del *action expert* con el planificador de tasa de aprendizaje reiniciado y la misma configuración SaND y temporal, alcanzando 80 000 pasos acumulados desde el modelo base.

El entrenamiento emplea un *global batch size* de 128. El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas durante el entrenamiento (con rutas locales sustituidas por relativas). No se especifican en la información disponible el número de tokens o episodios de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación técnica destacada es la combinación SaND y temporal en la cabeza de acción, cuya implementación se publicará con el artículo.

## Capacidades

- Control robótico de manipulación diestra: generación de acciones de 22 dimensiones para mano Allegro en tareas de un solo brazo.
- Ejecución de seis tareas del benchmark DexJoCo bajo la configuración de entrenamiento proporcionada.
- Integración con el pipeline de GR00T: carga de configuraciones (`experiment_cfg/`) y estadísticas de normalización (`processor/`) incluidas en el repositorio.
- Variante experimental SaND con *action expert* temporal, pensada para comparación controlada frente a baselines `base` y `sand` de la misma colección.
- No se documentan capacidades de generación de texto, visión general, tool calling, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Evaluación comparativa de técnicas de entrenamiento: usar este checkpoint junto a los baselines emparejados (`base`, `sand`, variantes temporales) para medir el efecto de SaND y del *action expert* temporal en las seis tareas de DexJoCo con idéntico protocolo.
- Investigación en manipulación diestra: reproducir políticas de 22 dimensiones con mano Allegro para estudiar la transferencia de modelos fundacionales de robótica a tareas de dextreza.
- Punto de partida para nuevos ajustes finos: al ser un modelo completo en safetensors con configuraciones y normalización incluidas, puede servir como inicialización para experimentos posteriores en el mismo entorno.
- Análisis de escalado de pasos de entrenamiento: comparar el checkpoint de 80 000 pasos acumulados con el de 50 000 para estudiar curvas de rendimiento y saturación.
- Reproducibilidad de experimentos: el repositorio conserva `experiment_cfg/` y `processor/`, lo que facilita replicar la normalización y la configuración de inferencia del autor.
- Referencia para integración en pipelines GR00T: validar la carga del modelo completo (backbone más cabeza de acción) en el stack de inferencia de GR00T antes de desplegar variantes propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 12,6 GB, pero la ficha advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, llama.cpp, Ollama, TGI). La carga requiere el código de la cabeza de acción SaND, que el autor indica que se publicará con el artículo, además de los directorios `experiment_cfg/` y `processor/` del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-sand-temporal-actexp-80k | No disponible verificado (derivado de GR00T-N1.7-3B) | No disponible | Sin benchmarks publicados | nvidia-open-model-license | Hugging Face (0 descargas, 0 likes) |
| nvidia/GR00T-N1.7-3B | 3B (segun denominacion del modelo base; no verificado en esta ficha) | No disponible | No disponible | nvidia-open-model-license | Modelo base en Hugging Face |
| Baselines `base` y `sand` de la misma coleccion | No disponible | No disponible | No disponible | nvidia-open-model-license | Publicados por el mismo autor en la coleccion |

## Limitaciones y advertencias

- Modelo experimental de investigación: 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria.
- La carga de las variantes SaND requiere código de la cabeza de acción aún no publicado (el autor indica que se liberará con el artículo), por lo que el checkpoint no es directamente utilizable con el stack estándar de GR00T.
- El recuento de parámetros de la ficha de Hugging Face no está verificado; no deben inferirse requisitos de VRAM a partir del tamaño del repositorio (12,6 GB).
- No se documentan idiomas soportados ni capacidades de texto; no es un modelo de propósito general.
- No hay resultados de benchmarks publicados que respalden el rendimiento en las tareas de DexJoCo.
- Licencia NVIDIA Open Model License: uso sujeto a los términos del acuerdo de NVIDIA; revisar restricciones antes de cualquier uso comercial.
- El alcance se limita a seis tareas de un solo brazo con mano Allegro y acciones de 22 dimensiones; no hay evidencia de generalización fuera de esa configuración.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-temporal-actexp-80k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
