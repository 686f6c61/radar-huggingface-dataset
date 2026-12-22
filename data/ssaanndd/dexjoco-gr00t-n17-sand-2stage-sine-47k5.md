# ssaanndd/dexjoco-gr00t-n17-sand-2stage-sine-47k5

## Resumen

`dexjoco-gr00t-n17-sand-2stage-sine-47k5` es un ajuste fino del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd en Hugging Face. El modelo se ha entrenado sobre el conjunto de datos DexJoCo, orientado a manipulacion diestra con mano Allegro en seis tareas de un solo brazo con acciones de 22 dimensiones, y esta disenado para generar acciones de control en lugar de texto.

La variante combina dos tecnicas: un ajuste en dos etapas con el metodo SaND (stage 2 sobre el checkpoint `sand-st1-27k5`, con el backbone congelado) y una transformacion de la accion consistente en PCA inversa con beta 0.02 y un warp de tipo seno suave. El checkpoint publicado corresponde al paso 20000 de su propia ejecucion, que acumula 47500 pasos de entrenamiento desde el modelo base. El repositorio ocupa 6.9 GB e incluye el modelo completo (backbone y cabeza de accion) en safetensors, junto con las configuraciones y estadisticas de normalizacion de GR00T.

Su relevancia radica en que documenta una receta reproducible de ajuste fino sobre un modelo fundacional de robotica, con baselines emparejados en la misma coleccion para comparar el efecto de SaND frente al ajuste convencional. La licencia es la NVIDIA Open Model License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de NVIDIA GR00T-N1.7-3B; el autor no detalla la arquitectura interna) |
| Parametros totales | no disponible (el identificador del modelo base indica 3B, pero el autor no verifica el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robotica, no orientado a texto) |
| Licencia | NVIDIA Open Model License (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano 6.9 GB, pipeline `robotics`, 20 descargas, 0 likes, creado el 2026-12-21.

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B y se ajusta con la receta "Two-stage SaND". La etapa 2 arranca desde el checkpoint `sand-st1-27k5`, congela el backbone y entrena la cabeza de accion durante 20000 pasos adicionales con un tamano de lote global de 128. La transformacion de la accion aplicada en esta etapa combina PCA inversa con beta 0.02 y un warp de tipo seno suave (`sine_soft`). El total acumulado desde el modelo base es de 47500 pasos.

El entrenamiento se realiza sobre DexJoCo con la mano Allegro, en seis tareas de manipulacion de un solo brazo y acciones de 22 dimensiones. El repositorio incluye las carpetas `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion usadas durante el entrenamiento, con las rutas locales sustituidas por rutas relativas. No se documenta en la informacion disponible el numero de tokens o episodios, la composicion del dataset ni el uso de RLHF o DPO, que en un modelo de robotica no serian el mecanismo habitual.

La innovacion tecnica destacable es el propio metodo SaND aplicado a la cabeza de accion, junto con la nomenclatura sistematica de la coleccion (`{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}`) que permite comparar directamente contra los baselines `dexjoco-gr00t-n17-base-47k5` y `dexjoco-gr00t-n17-sand-47k5`.

## Capacidades

- Generacion de acciones de control para manipulacion diestra de un solo brazo con mano Allegro, en seis tareas de DexJoCo.
- Salida de acciones de 22 dimensiones, adecuada para el espacio de actuacion de la mano Allegro.
- Ajuste fino especifico sobre el modelo fundacional GR00T-N1.7-3B, orientado a robotica y no a generacion de texto.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni de vision o audio en la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Manipulacion diestra en simulacion: el modelo genera acciones de 22 dimensiones para la mano Allegro en las seis tareas de DexJoCo, por lo que puede integrarse en un bucle de control simulado para evaluar politicas de agarre y destreza.
- Evaluacion comparativa de metodos de ajuste fino: al existir baselines emparejados (`base-47k5` y `sand-47k5`), el checkpoint sirve para medir el efecto de SaND y del warp seno suave frente al ajuste convencional en las mismas tareas.
- Transferencia a robot real como punto de partida: al derivar de GR00T-N1.7-3B, puede usarse como inicializacion para ajustes posteriores con datos propios de un brazo y una mano concretos.
- Investigacion en representaciones de accion: la combinacion de PCA inversa con beta 0.02 y warp seno suave permite estudiar como afecta la transformacion del espacio de accion al rendimiento de la politica.
- Reproduccion de experimentos: las configuraciones y estadisticas de normalizacion incluidas en `experiment_cfg/` y `processor/` permiten reconstruir el pipeline de entrenamiento y validacion.
- Generacion de datos sinteticos de trayectorias: las acciones producidas por el modelo pueden emplearse como demostraciones sinteticas para preentrenar o aumentar otros modelos de manipulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte explicitamente que el recuento de parametros no esta verificado y que no debe inferirse el tamano de pesos ni la VRAM a partir de el; el repositorio ocupa 6.9 GB en safetensors.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se documenta si cabe en tarjetas como RTX 4090.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, llama.cpp, Ollama, TGI). La carga de las variantes SaND requiere el codigo de la cabeza de accion de SaND, que el autor indica que se publicara junto con el articulo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexjoco-gr00t-n17-sand-2stage-sine-47k5` (este) | no disponible (base 3B) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face, 20 descargas |
| `ssaanndd/dexjoco-gr00t-n17-base-47k5` | no disponible (base 3B) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face, baseline emparejado |
| `ssaanndd/dexjoco-gr00t-n17-sand-47k5` | no disponible (base 3B) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face, baseline emparejado |
| `nvidia/GR00T-N1.7-3B` | 3B (segun identificador) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face, modelo base |

Los tres primeros comparten benchmark (DexJoCo), modelo base y pasos acumulados (47500), por lo que la comparacion directa entre ellos es la prevista por el autor. No se dispone de cifras de rendimiento para ninguno.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto, pero las politicas de robotica pueden producir acciones fuera de distribucion en estados no vistos durante el entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; el modelo no es de texto y no se documenta ventana de contexto.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License, heredada del modelo base; conviene revisar sus terminos antes de uso comercial.
- Requiere el codigo de la cabeza de accion de SaND para cargar las variantes SaND, que el autor indica que se publicara con el articulo; hasta entonces la carga puede no ser directa.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM.
- El ajuste esta restringido a seis tareas de un solo brazo con mano Allegro en DexJoCo; la generalizacion a otras manos, brazos o tareas no esta documentada.
- Las rutas locales de las configuraciones se han sustituido por rutas relativas, lo que puede requerir ajustes al reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-2stage-sine-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline `base`: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-47k5
- Baseline `sand`: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
