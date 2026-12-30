# soumickmj/MIRTO-containers

## Resumen

MIRTO-containers es un repositorio de imágenes Apptainer/Singularity que empaqueta nueve métodos de segmentación no supervisada de anomalías en resonancia magnética cerebral potenciada en T2 (T2-weighted brain MRI), junto con sus pesos preentrenados y un conjunto de herramientas para inferencia, entrenamiento y ajuste fino. Lo desarrolla el usuario de Hugging Face soumickmj y el código fuente asociado reside en github.com/soumickmj/MIRTO, con articulo en arXiv:2610.02136.

El problema que resuelve es la detección de anomalías cerebrales sin necesidad de etiquetas anotadas: para cada escaneo el sistema genera un mapa de anomalías, una segmentación y un veredicto verdadero/falso por corte y por volumen. La relevancia práctica reside en que todo el flujo (inferencia, entrenamiento desde cero y ajuste fino, incluido LoRA) funciona sin conexión de red y sin instalar dependencias, mediante un único fichero `.sif` de 32,3 GB.

A diferencia de una ficha habitual de un modelo de lenguaje, este artefacto no es un modelo único con parámetros y ventana de contexto publicados, sino un contenedor de varios métodos de visión. Los datos de arquitectura, parámetros, cuantización y longitud de contexto no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de nueve métodos independientes de segmentación de anomalías; no se detalla la arquitectura de cada uno ni los parametros por método) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa volumenes de RM cerebral en formato NIfTI, `t2.nii.gz`; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto; la documentación está en inglés) |
| Licencia | other / see-page (uso exclusivamente de investigación, no comercial; la imagen incluye FSL con su propia licencia) |
| Formato de pesos | pesos incluidos dentro de una imagen Apptainer/Singularity (`.sif`, versión 0.3.0); no se especifican formatos individuales de pesos (safetensors, GGUF, etc.) |

## Arquitectura y entrenamiento

El artefacto agrupa nueve métodos de detección de anomalías no supervisada aplicados a RM cerebral potenciada en T2. No se proporciona en la información disponible el detalle técnico de cada método, ni el número de parámetros, ni los datos concretos de entrenamiento. Sí se indica que todos los métodos, salvo AnomalyDINO, pueden entrenarse y ajustarse finamente con la propia imagen; AnomalyDINO emplea un banco de memoria en lugar de una red entrenable, lo que explica la excepción al soporte de LoRA.

El flujo de entrenamiento y ajuste fino tiene lugar sobre escaneos T2 de sujetos sanos. La imagen ofrece tres modos: `finetune` con todos los pesos, `finetune --lora` para ajuste eficiente con LoRA (disponible para todos los métodos excepto AnomalyDINO) y `train` para entrenamiento desde cero. La gestión de pesos es local: `infer --weights my_madad` permite cargar los pesos resultantes del ajuste sin salir del contenedor.

## Capacidades

- Segmentación de anomalías en RM cerebral T2 sin etiquetas de supervisión, con nueve métodos alternativos seleccionables mediante `--method`.
- Generación de un mapa de anomalías, una máscara de segmentación y una clasificación verdadero/falso por corte y por volumen para cada escaneo.
- Inferencia offline: el contenedor contiene los pesos y no requiere acceso a red.
- Entrenamiento desde cero y ajuste fino sobre datos T2 de sujetos sanos.
- Ajuste fino eficiente con LoRA para todos los métodos excepto AnomalyDINO (que usa banco de memoria).
- Ejecución con o sin GPU: el flag `--nv` activa NVIDIA; sin él el contenedor funciona sobre CPU.
- Compatibilidad de trazabilidad mediante fichero de suma de comprobación `mirto-0.3.0.sif.sha256`.
- Consulta de licencias integradas con el subcomando `licences`.
- No dispone de capacidades de generación de texto, visión general, tool calling, agentes ni multilingüismo de LLM.

## Casos de uso

- **Detección de anomalías en estudios de neuroimagen de investigación:** ante un volumen `t2.nii.gz`, ejecutar `infer --method reflect` obtiene mapa de anomalías, segmentación y la etiqueta por corte y por volumen; el flujo offline evita depender de servicios externos en entornos con datos sensibles.
- **Comparación metodológica reproducible:** los nueve métodos conviven en la misma imagen y comparten interfaz de línea de comandos, lo que permite lanzar los nueve sobre el mismo conjunto de escaneos con parámetros homogéneos y comparar resultados en `docs/results.md`.
- **Ajuste de dominio a protocolos locales:** si el escáner o la secuencia T2 de la institución difiere de la distribución de entrenamiento, `finetune --method madad --data /data/healthy` reajusta los pesos con escaneos sanos propios; con `--lora` reduce el coste de ajuste.
- **Entrenamiento de un detector propio desde cero:** el subcomando `train` permite reentrenar completamente un método con los datos locales de sujetos sanos, útil cuando reglamentariamente no se pueden reutilizar pesos externos.
- **Procesamiento por lotes en clúster de cómputo:** el binario `apptainer`/`singularity` es el estándar de facto en HPC; enlazando un directorio de estudios con `--bind /path/to/my/scans:/data:ro`, el contenedor puede planificarse en cola sobre decenas de volúmenes idénticos en formato operativo.
- **Uso en estaciones sin GPU:** al omitir `--nv`, el contenedor se ejecuta sin GPU NVIDIA, lo que permite inferencia o validación en equipos de análisis sin aceleración dedicada.
- **Integración en comunicación científica:** el repositorio apunta a `docs/results.md` y a la publicación arXiv:2610.02136, por lo que también sirve como material de reproducción para revisión por pares de resultados de segmentación no supervisada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio enlaza a `docs/results.md` y al artículo arXiv:2610.02136, pero las cifras concretas (por ejemplo, métricas Dice, AUROC o tiempo por volumen) no figuran en los datos proporcionados.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible en los datos proporcionados; el tamaño del repositorio (32,3 GB) corresponde a la imagen completa con pesos y software, no a la huella de memoria en ejecución.
- **GPU recomendadas:** no se indican modelos concretos; el contenedor contempla NVIDIA con `--nv` y ejecución en CPU si se omite ese flag.
- **Uso en GPU de consumo:** no confirmado; no hay datos publicados de VRAM mínima para afirmar compatibilidad con RTX 4090 u otras tarjetas de consumo.
- **Despliegue y ejecución:** Apptainer o Singularity (compatible `singularity` en lugar de `apptainer`), a partir del fichero `mirto-0.3.0.sif` descargado de Hugging Face. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- **Latencia y throughput:** no disponibles.
- **Almacenamiento:** la imagen ocupa 32,3 GB por descarga; conviene prever espacio adicional para los directorios de entrada y de resultados enlazados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros conjuntos de métodos o contenedores comparables, ni métricas propias que permitan un cotejo cuantitativo.

## Limitaciones y advertencias

- **Restricción de licencia:** la licencia es `other` / `see-page`; la card declara uso exclusivamente de investigación y no comercial, en parte porque la imagen incluye FSL. El uso comercial directo no está permitido.
- **Licencias heterogéneas por componente:** cada parte de la imagen tiene su propia licencia; deben revisarse con `apptainer run mirto-0.3.0.sif licences` o en `docs/licensing.md` antes de redistribuir.
- **Modalidad y dominio estrechos:** solo aplica a RM cerebral T2; no se establece su comportamiento en otras secuencias (T1, FLAIR, difusión) ni en otras regiones anatómicas.
- **Alcance de LoRA:** no es aplicable a AnomalyDINO, agua que utiliza banco de memoria en lugar de red entrenada; un ajuste LoRA sobre ese método no es posible.
- **Ausencia de parámetros publicados:** no se detallan número de parámetros, memoria requerida, ni tiempos de ejecución, lo que dificulta el dimensionamiento de infraestructura antes de probar.
- **Riesgo clínico:** se trata de una herramienta de investigación; los mapas de anomalías y las etiquetas verdadero/falso no constituyen un diagnóstico médico validado.
- **Integridad de la descarga:** el fichero `mirto-0.3.0.sif.sha256` debe verificarse con `sha256sum` antes de ejecutar, especialmente en despliegues en infraestructura compartida.
- **Reproducibilidad de resultados especiales:** las métricas no están en la ficha; para juzgar el rendimiento hay que consultar la documentación externa y el artículo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/soumickmj/MIRTO-containers
- Descarga directa de la imagen: https://huggingface.co/soumickmj/MIRTO-containers/resolve/main/mirto-0.3.0.sif
- Artículo: https://arxiv.org/abs/2610.02136
- Código y documentación: https://github.com/soumickmj/MIRTO
- Resultados: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/results.md
- Documentación de contenedores: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/containers.md
- Entrenamiento y ajuste fino: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/training.md
- Licencias: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/licensing.md
