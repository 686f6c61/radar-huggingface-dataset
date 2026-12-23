# soumickmj/StRegA-containers

## Resumen

StRegA-containers es un repositorio de Hugging Face que distribuye un contenedor Apptainer/Singularity (imagen `.sif` de 3,7 GB) del pipeline StRegA para segmentación de anomalías en resonancia magnética cerebral. El modelo subyacente, StRegA, fue publicado por Soumick Chatterjee y colaboradores en *Computers in Biology and Medicine* (2022) y se orienta a la detección no supervisada de anomalías en imágenes de cerebro mediante entrenamiento con escaneos de sujetos sanos.

El contenedor no incluye pesos preentrenados: el flujo de trabajo consiste en preparar los escaneos, entrenar con sujetos sanos, calibrar el modelo y ejecutar la inferencia. Integra herramientas de preprocesamiento como FSL y HD-BET, así como los módulos de calibración e informes de MIRTO.

Es relevante porque empaqueta en una única imagen reproducible todo el pipeline (preprocesamiento, entrenamiento, calibración e inferencia) para investigación en neuroimagen, con soporte opcional de GPU NVIDIA. La licencia es restrictiva: uso exclusivamente de investigación y no comercial, y el autor advierte explícitamente de que no es un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de segmentación de anomalías (red neuronal; arquitectura concreta no disponible en la información proporcionada) |
| Parametros totales | no disponible (el contenedor no incluye pesos; se entrenan a partir de los datos del usuario) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (procesamiento de imágenes médicas) |
| Licencia | other / see-page; uso solo de investigación y no comercial (la imagen incluye FSL) |
| Formato de pesos | no disponible; el repositorio distribuye una imagen de contenedor Apptainer/Singularity (`strega-0.1.0.sif`, 3,7 GB) sin pesos |

## Arquitectura y entrenamiento

StRegA es un método de segmentación de anomalías en imágenes de resonancia magnética cerebral basado en aprendizaje no supervisado: se entrena únicamente con escaneos de sujetos sanos y detecta desviaciones respecto a la distribución aprendida. El pipeline completo, tal como se empaqueta en el contenedor, cubre la preparación de los escaneos, el entrenamiento sobre sujetos sanos, la calibración del modelo y la ejecución de la inferencia.

El contenedor integra FSL y HD-BET para el preprocesamiento (extracción de cerebro, normalización, etc.) y reutiliza los módulos de calibración e informes de MIRTO. La imagen no contiene pesos preentrenados: el usuario debe entrenar el modelo con sus propios datos. No se dispone en la información proporcionada de detalles sobre el número de tokens, la composición del dataset de entrenamiento original ni sobre el uso de técnicas de refinamiento como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Segmentación de anomalías en resonancia magnética cerebral mediante entrenamiento con sujetos sanos.
- Preprocesamiento integrado de escaneos con FSL y HD-BET (extracción de cerebro y normalización).
- Entrenamiento del modelo a partir de los datos del usuario dentro del propio contenedor.
- Calibración del modelo y generación de informes mediante los módulos de MIRTO.
- Ejecución en CPU o con aceleración por GPU NVIDIA (opción `--nv` en Apptainer/Singularity).
- Interfaz de línea de comandos con menú interactivo y subcomandos (`train`, etc.).
- Verificación de integridad de la imagen mediante suma SHA-256.
- No dispone de generación de texto, tool calling, capacidades de agentes ni soporte multilingüe, al tratarse de un modelo de imagen.

## Casos de uso

- Investigación en detección de anomalías cerebrales: el pipeline permite entrenar con una cohorte de sujetos sanos y aplicar el modelo a nuevos escaneos para obtener mapas de anomalías, sin necesidad de anotaciones patológicas.
- Estudios de neuroimagen reproducible: al distribuirse como contenedor Apptainer/Singularity con versiones fijadas de FSL, HD-BET y MIRTO, facilita la reproducibilidad entre centros y clusters de cálculo.
- Despliegue en entornos HPC: la imagen `.sif` se ejecuta con `apptainer run` en clusters con o sin GPU NVIDIA, enlazando directorios de escaneos en modo solo lectura (`--bind /path/to/my/scans:/data:ro`).
- Flujos de preprocesamiento estandarizados: el contenedor ejecuta la preparación de escaneos (extracción de cerebro con HD-BET, normalización con FSL) antes del entrenamiento, reduciendo la variabilidad entre estudios.
- Calibración y generación de informes: los módulos de MIRTO permiten calibrar las salidas del modelo y producir informes estructurados para revisión por parte del investigador.
- Validación de metodologías de segmentación: el subcomando `train` permite reentrenar el pipeline con datasets propios para comparar configuraciones o evaluar su comportamiento en dominios distintos.
- Docencia y formación en neuroimagen computacional: el menú interactivo del contenedor simplifica la ejecución del pipeline completo en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de rendimiento; únicamente referencia el artículo original (StRegA, *Computers in Biology and Medicine*, 2022), donde podrían encontrarse las evaluaciones del método.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de las imágenes y de la configuración del entrenamiento.
- GPU recomendadas: no se especifican modelos concretos; el contenedor admite aceleración con GPU NVIDIA mediante la opción `--nv` de Apptainer/Singularity.
- Ejecución en CPU: posible; la documentación indica omitir `--nv` en equipos sin GPU NVIDIA.
- Espacio en disco: la imagen `.sif` ocupa 3,7 GB, además del espacio necesario para los escaneos y los datos de entrenamiento.
- Opciones de despliegue: Apptainer o Singularity (`apptainer pull`, `apptainer run`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos suficientes para comparar StRegA con alternativas concretas (parámetros, contexto, rendimiento, licencia y disponibilidad). La model card no incluye comparativas con otros métodos de segmentación de anomalías cerebrales.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor indica explícitamente que no es un dispositivo médico y que no debe emplearse para diagnóstico ni para decisiones de tratamiento.
- Un mapa limpio no implica un cerebro sano: la ausencia de anomalías detectadas no descarta patología.
- Licencia no comercial: la imagen incluye FSL, por lo que se restringe el uso comercial; cada componente tiene su propia licencia, consultable con `apptainer run strega-0.1.0.sif licences`.
- Sin pesos preentrenados: el usuario debe entrenar el modelo con sus propios datos de sujetos sanos, lo que exige disponer de una cohorte adecuada y de recursos de cálculo.
- Dependencia de herramientas externas: FSL, HD-BET y MIRTO condicionan el funcionamiento y las licencias del pipeline.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje; no obstante, el rendimiento en dominios distintos al de entrenamiento (otras poblaciones, protocolos o equipos) no está documentado en la información disponible.
- Idiomas: no aplica; el modelo procesa imágenes, no texto.
- Verificación de integridad recomendada: el autor sugiere comparar `sha256sum strega-0.1.0.sif` con el fichero `strega-0.1.0.sif.sha256` antes de ejecutar.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/StRegA-containers
- Documentación del contenedor: https://github.com/soumickmj/StRegA/blob/HEAD/CONTAINER.md
- Código fuente: https://github.com/soumickmj/StRegA
- MIRTO (preprocesamiento, calibración e informes): https://github.com/soumickmj/MIRTO
- Artículo: https://doi.org/10.1016/j.compbiomed.2022.106093
