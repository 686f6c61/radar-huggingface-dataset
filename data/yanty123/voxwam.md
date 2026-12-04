# yanty123/voxwam

## Resumen

VoxWAM es un conjunto de pesos de inferencia para robótica de manipulación, publicado por el usuario yanty123 bajo licencia Apache 2.0. No se trata de un modelo de lenguaje generativo al uso, sino de un paquete modular de componentes (VAE, codec de historial, módulo perceptivo, world model y política) orientado a tareas de manipulación sobre el benchmark LIBERO. El repositorio ocupa 2,3 GB y se distribuye en formato safetensors, con el pipeline declarado como "robotics" en Hugging Face.

La publicación se organiza en cinco paquetes indexados por módulo: VoxWAM-VAE-ABC8, VoxWAM-History-Codec, VoxWAM-Perc-LIBERO, VoxWAM-WM-LIBERO y VoxWAM-Policy-LIBERO-RGB. La model card remite al repositorio de GitHub del autor para el código de inferencia y las instrucciones de instalación, e indica que los pesos se descargan mediante un script (`scripts/download_weights.py`) desde el propio repositorio.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el modelo no tiene descargas ni likes, la model card es mínima y no aporta información sobre arquitectura, datos de entrenamiento, parámetros ni resultados de benchmarks. Todos los detalles técnicos que no aparecen en la información disponible se marcan explícitamente como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (paquete modular con componentes VAE, codec, perceptivo, world model y política) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. La estructura de paquetes sugiere una descomposición en módulos: un VAE (VoxWAM-VAE-ABC8), un codificador de historial (VoxWAM-History-Codec), un módulo perceptivo para LIBERO (VoxWAM-Perc-LIBERO), un world model (VoxWAM-WM-LIBERO) y una política de acción condicionada por RGB (VoxWAM-Policy-LIBERO-RGB). Esta descomposición es coherente con arquitecturas de aprendizaje por imitación o de planificación basada en modelos del mundo para manipulación robótica, pero no se confirma en la documentación.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El único dato de entrenamiento implícito es la referencia a LIBERO, un benchmark de manipulación robótica de largo horizonte, lo que sugiere que los módulos Perc, WM y Policy están ajustados o evaluados sobre ese entorno.

## Capacidades

- Manipulación robótica: los pesos están orientados a tareas de manipulación, presumiblemente en entornos LIBERO.
- Percepción visual: el módulo Policy-LIBERO-RGB indica condicionamiento por imágenes RGB.
- Modelado del mundo: el módulo WM-LIBERO sugiere predicción de dinámica o planificación.
- Codificación de historial: el módulo History-Codec apunta a representación de secuencias de observaciones.
- Compresión latente: el módulo VAE-ABC8 indica codificación/decodificación latente.
- Generación de texto: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): visión RGB probable según el nombre del módulo; el resto no disponible.

## Casos de uso

- Investigación en manipulación robótica sobre LIBERO: el paquete está diseñado para reproducir o evaluar políticas en las tareas de LIBERO, usando los cinco módulos de forma conjunta.
- Evaluación de world models: el módulo VoxWAM-WM-LIBERO permite estudiar la calidad de las predicciones de dinámica en entornos de manipulación simulados.
- Estudio de representaciones latentes: el VAE y el History-Codec facilitan experimentos sobre compresión de observaciones y representación de secuencias.
- Comparación de políticas condicionadas por RGB: el módulo Policy-LIBERO-RGB sirve como referencia para políticas visuales en tareas de agarre y colocación.
- Reproducción de pipelines de inferencia: el script de descarga y el repositorio de GitHub permiten montar un entorno de inferencia reproducible para validar resultados.
- Docencia y prototipado en robótica: al ser Apache 2.0 y de tamaño moderado (2,3 GB), puede usarse en cursos o proyectos académicos de aprendizaje por imitación.
- Integración en simuladores: los pesos pueden conectarse a entornos compatibles con LIBERO para pruebas de planificación a corto plazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo (2,3 GB) sugiere que los pesos en safetensors caben en GPUs de consumo con al menos 8 GB, pero no se confirma.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño de repo, pero no confirmado.
- Opciones de despliegue: el autor proporciona un script de descarga y código de inferencia en GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxWAM (yanty123) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas de manipulación LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa fiable con otros modelos de manipulación robótica.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, entrenamiento ni métricas, lo que dificulta su evaluación rigurosa.
- Sin benchmarks publicados: no hay evidencia de rendimiento en LIBERO ni en otros entornos.
- Sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta.
- Idiomas no especificados: no aplica a generación de texto, pero impide evaluar sesgos lingüísticos.
- Riesgo de sobreajuste al benchmark LIBERO: los módulos están etiquetados específicamente para LIBERO, por lo que la generalización a otros entornos no está garantizada.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Fecha de creación futura (2026-12-03): conviene verificar la integridad y procedencia de los pesos antes de usarlos en producción.
- No se indica si los pesos son compatibles con versiones concretas del código de inferencia; posibles incompatibilidades de API.

## Enlaces

- Hugging Face: https://huggingface.co/yanty123/voxwam
- Repositorio de código e instrucciones de inferencia: https://github.com/yanty123/voxwam
