# ssaanndd/dexjoco-gr00t-n17-base-47k5-seed1

## Resumen

`dexjoco-gr00t-n17-base-47k5-seed1` es un ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo esta especializado en manipulacion diestra sobre el benchmark DexJoCo, con mano Allegro y seis tareas de brazo unico con espacio de acciones de 22 dimensiones (22-D action). Se trata de un checkpoint de investigacion orientado a evaluar recetas de entrenamiento, no de un modelo de proposito general.

El modelo conserva la arquitectura y el tamano del backbone original: 3.144.016.000 parametros totales en formato safetensors, con un repositorio de 12,6 GB que incluye tanto el backbone como la cabeza de accion (action head). La variante `base` corresponde a un ajuste fino plano de GR00T-N1.7, pensada para compararse contra las variantes `sand` (con SaND) y contra los baselines emparejados de la misma coleccion.

Su relevancia es acotada pero clara: sirve como referencia reproducible de una receta de fine-tuning (batch global de 128, 47.500 pasos acumulados desde GR00T-N1.7-3B, semilla de datos 1, una sola GPU) para quien investigue politicas de manipulacion diestra y quiera comparar variantes de cabeza de accion sobre el mismo conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (hereda la de NVIDIA GR00T-N1.7-3B; modelo fundacional de robotica con backbone y cabeza de accion) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible (modelo de robotica; no es un modelo de lenguaje conversacional) |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors (modelo completo: backbone + action head) |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica de 3.144.016.000 parametros. El checkpoint publicado contiene el modelo completo, es decir, backbone y cabeza de accion, y se acompana de los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion empleadas durante el entrenamiento (con las rutas locales sustituidas por rutas relativas).

El ajuste fino se realizo sobre DexJoCo, con mano Allegro y seis tareas de brazo unico con acciones de 22 dimensiones. La receta es identica a la del baseline `base-47k5`, con semilla de datos 1 y entrenamiento en una sola GPU. El checkpoint corresponde al paso 47.500 de su propia ejecucion, lo que suma 47.500 pasos acumulados desde GR00T-N1.7-3B, con un tamano de batch global de 128. La nomenclatura del autor es `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}`, donde `base` indica ajuste fino plano y `sand` indica ajuste con SaND. No se detallan en la informacion disponible innovaciones tecnicas adicionales del ajuste (por ejemplo, esquemas de RLHF, DPO o decodificacion especulativa), ni el numero de tokens o composicion del dataset de robotica.

## Capacidades

- Generacion de acciones de manipulacion diestra para robotica: salida en un espacio de accion de 22 dimensiones compatible con la mano Allegro.
- Ejecucion de politicas para seis tareas de brazo unico del benchmark DexJoCo.
- Modelo fundacional de robotica (vision-lenguaje-accion segun la familia GR00T-N1.7), con backbone y cabeza de accion entrenados de forma conjunta.
- Integracion con el ecosistema GR00T mediante los ficheros `experiment_cfg/` y `processor/` incluidos en el repositorio.
- No es un modelo de proposito general: no se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, razonamiento multi-paso ni multilingues.
- No se documentan modos especiales (thinking mode, vision, audio) en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de recetas de fine-tuning: el checkpoint sirve como referencia `base` para medir el efecto de variantes como SaND sobre el mismo dataset (DexJoCo) y la misma semilla, comparando contra `ssaanndd/dexjoco-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-gr00t-n17-sand-47k5`.
- Reproduccion de experimentos en robotica: al publicarse el checkpoint final (`checkpoint-47500`), el batch global (128), la semilla y el numero de pasos, otro equipo puede replicar el ajuste y verificar la curva de aprendizaje.
- Politicas de manipulacion con mano Allegro: el modelo puede emplearse como punto de partida para tareas de agarre y manipulacion diestra en simulacion o en laboratorio, siempre que se disponga de la pila GR00T y de las estadisticas de normalizacion incluidas.
- Investigacion en espacios de accion de alta dimension: el entrenamiento sobre acciones de 22 dimensiones lo hace util para estudiar el control de manos roboticas con muchos grados de libertad.
- Transferencia a tareas de brazo unico: las seis tareas de DexJoCo permiten evaluar la generalizacion del backbone GR00T-N1.7 a tareas concretas de manipulacion.
- Base para ajustes posteriores: al ser un modelo completo en safetensors, puede reutilizarse como inicializacion para nuevos experimentos de fine-tuning en robotica.
- Analisis de robustez y sesgo de politicas: permite estudiar el comportamiento del modelo frente a variaciones de datos y semillas dentro de una misma familia de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia orientativa, un modelo de 3.144.016.000 parametros en safetensors ocupa aproximadamente 12,6 GB en el repositorio, por lo que la inferencia en precision completa requerira del orden de 13 GB o mas de VRAM, sin contar el overhead de la pila GR00T.
- GPU recomendadas: no disponible; el autor indica que el entrenamiento se realizo en una sola GPU, pero no especifica el modelo.
- Cabe en GPU de consumo: no disponible; con 3.144.016.000 parametros, una GPU de 16 GB o superior seria el minimo razonable en precision completa, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: no disponible; el modelo requiere la pila GR00T y los ficheros `experiment_cfg/` y `processor/` incluidos. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-gr00t-n17-base-47k5-seed1` (este modelo) | 3.144.016.000 | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| `ssaanndd/dexjoco-gr00t-n17-base-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| `ssaanndd/dexjoco-gr00t-n17-sand-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| `nvidia/GR00T-N1.7-3B` (modelo base) | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada; la comparativa se limita a la relacion de linaje y a la disponibilidad publica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero no se documenta la fiabilidad de las politicas de accion fuera de las seis tareas de DexJoCo.
- Limitaciones de contexto o idioma: no disponible; el modelo no es de lenguaje conversacional y no se documenta ventana de contexto.
- Restricciones de licencia: se rige por la NVIDIA Open Model License, con terminos adicionales que deben revisarse antes de cualquier uso comercial; el campo `license` del repositorio es `other`.
- Caveat importante para produccion: es un checkpoint de investigacion de un usuario externo, con 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente documentada.
- Las variantes `sand` requieren el codigo de la cabeza de accion SaND, que el autor indica que se publicara junto con el articulo; este checkpoint `base` no lo necesita.
- El repositorio contiene rutas locales sustituidas por rutas relativas en `experiment_cfg/` y `processor/`, por lo que puede ser necesario ajustar configuraciones al integrarlo en una pila GR00T local.
- No se documentan resultados de benchmarks que respalden el rendimiento de la politica entrenada.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-47k5-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline emparejado: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-47k5
- Variante SaND: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
