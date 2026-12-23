# soumickmj/MIRTO-containers

## Resumen

MIRTO-containers es un repositorio de contenedores Apptainer/Singularity publicado por soumickmj que empaqueta nueve métodos de segmentación no supervisada de anomalías en resonancia magnética cerebral ponderada en T2, junto con sus pesos entrenados. El paquete está diseñado para ejecutarse sin conexión de red, lo que facilita su uso en entornos hospitalarios con restricciones de conectividad y en infraestructura de cálculo científico con GPUs NVIDIA.

El repositorio no distribuye un modelo generativo ni un transformer de lenguaje, sino una imagen de contenedor (`mirto-0.1.0.sif`) de 10,4 GB que expone una interfaz de línea de comandos (`infer`, `licences`) para procesar volúmenes NIfTI (`t2.nii.gz`) y producir mapas de anomalía. La relevancia actual radica en la reproducibilidad: al fijar versiones de código, pesos y dependencias (incluido FSL) dentro de una imagen verificable con SHA-256, se elimina la variabilidad de entorno que suele invalidar la comparación de métodos de segmentación en neuroimagen.

El proyecto se presenta explícitamente como material de investigación, no como dispositivo médico, y con restricción de uso no comercial debido a la inclusión de FSL en la imagen. La documentación asociada remite a un artículo en arXiv (2610.02136) y a un repositorio GitHub con guías para hospitales y detalles de licenciamiento por componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (colección de nueve métodos de segmentación no supervisada de anomalías; no se especifica la arquitectura de cada método en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión sobre volúmenes de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | `other` / `see-page`; uso no comercial (la imagen incluye FSL); cada componente tiene su propia licencia |
| Formato de pesos | Pesos incluidos dentro de la imagen Apptainer/Singularity (`mirto-0.1.0.sif`); formato de pesos individual no disponible |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los nueve métodos empaquetados. Se trata de métodos de segmentación no supervisada de anomalías aplicados a resonancia magnética cerebral ponderada en T2, lo que implica que no requieren ejemplos etiquetados de patología durante el entrenamiento y que detectan desviaciones respecto a la distribución de cerebros normales. El repositorio distribuye los pesos ya entrenados dentro de la imagen, por lo que el usuario no ejecuta el entrenamiento.

No se dispone de datos sobre el número de tokens, la composición del dataset de entrenamiento, el uso de RLHF/DPO (no aplicable a este tipo de modelo) ni innovaciones técnicas concretas como decodificación especulativa o atención lineal. La contribución técnica destacable del proyecto es de ingeniería de empaquetado: una imagen reproducible, ejecutable sin red, con verificación de integridad mediante `sha256sum` frente a `mirto-0.1.0.sif.sha256`, y con soporte opcional de GPU mediante el flag `--nv` de Apptainer.

## Capacidades

- Segmentación no supervisada de anomalías en resonancia magnética cerebral ponderada en T2.
- Nueve métodos distintos disponibles bajo una misma interfaz de línea de comandos, seleccionables mediante el argumento `--method` (el ejemplo de la model card usa `reflect`).
- Procesamiento de volúmenes en formato NIfTI (`.nii.gz`) como entrada y generación de resultados en un directorio de salida configurable.
- Ejecución completamente offline: la imagen no requiere descargar pesos ni dependencias en tiempo de inferencia.
- Ejecución con o sin GPU NVIDIA: con `--nv` se habilita la GPU; sin ese flag funciona en CPU.
- Verificación de integridad de la imagen mediante suma SHA-256.
- Consulta de licencias por componente desde la propia imagen (`apptainer run mirto-0.1.0.sif licences`).
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni soporte multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en neuroimagen: ejecutar comparativas reproducibles de nueve métodos de detección de anomalías sobre un mismo conjunto de volúmenes T2, fijando la versión de la imagen para que los resultados sean comparables entre laboratorios.
- Despliegue en hospitales con red restringida: al no necesitar conexión, la imagen puede instalarse en equipos de imagen médica aislados y ejecutarse localmente sobre los estudios del paciente con fines de investigación interna.
- Validación de pipelines de preprocesado: usar la salida del contenedor como referencia para comprobar que un pipeline propio de segmentación produce mapas coherentes con métodos consolidados.
- Docencia y formación: distribuir un entorno único con pesos y dependencias a estudiantes, evitando problemas de instalación de FSL y de librerías de aprendizaje profundo.
- Reproducibilidad de publicaciones: adjuntar la imagen y su hash SHA-256 como material suplementario para que revisores y lectores reproduzcan exactamente las figuras del artículo arXiv:2610.02136.
- Auditoría de licencias en entornos corporativos: ejecutar el comando `licences` dentro de la imagen para inventariar las licencias de cada componente (incluido FSL) antes de autorizar su uso interno.
- Procesamiento por lotes en clúster: lanzar trabajos con Apptainer/Singularity sobre un directorio de estudios montado en solo lectura (`/data:ro`) y un directorio de trabajo (`/work`), aprovechando el soporte de GPU para acelerar la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño de la imagen (10,4 GB) incluye pesos, código y dependencias (FSL), pero no equivale a la VRAM necesaria en ejecución.
- GPU recomendadas: no disponibles. La model card solo indica que se puede habilitar una GPU NVIDIA con `--nv` y que, sin ese flag, el contenedor funciona en CPU.
- Compatibilidad con GPU de consumo: no disponible; no se especifican modelos concretos (RTX 4090, A100, H100, etc.).
- Opciones de despliegue: Apptainer o Singularity (comandos `apptainer pull`, `apptainer run`, con `singularity` como alternativa). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros contenedores o métodos comparables con datos de parámetros, contexto, rendimiento o licencia que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Uso exclusivamente en investigación: la model card indica explícitamente "Research use only. Not a medical device" y que no debe emplearse para diagnóstico ni para decisiones de tratamiento.
- Un mapa de anomalía limpio no implica un cerebro sano: la propia documentación advierte de que la ausencia de detecciones no descarta patología.
- Restricción de uso no comercial: la imagen incluye FSL, lo que impide el uso comercial del contenedor tal como se distribuye.
- Licenciamiento fragmentado: cada componente tiene su propia licencia; es necesario revisar `docs/licensing.md` o ejecutar el comando `licences` antes de cualquier uso.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no se documentan tasas de falsos positivos o falsos negativos de los nueve métodos.
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre volúmenes de imagen, no sobre texto. No se especifica la resolución, el rango de intensidades ni los protocolos de adquisición soportados.
- Caveat de producción: el contenedor está orientado a investigación y no se documentan procesos de validación clínica, certificación regulatoria ni soporte técnico.
- Verificación obligatoria de integridad: conviene comparar `sha256sum mirto-0.1.0.sif` con el archivo `.sha256` antes de ejecutar la imagen en entornos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-containers
- Documentación de contenedores: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/containers.md
- Documentación para hospitales: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/hospitals.md
- Documentación de licencias: https://github.com/soumickmj/MIRTO/blob/HEAD/docs/licensing.md
- Artículo: https://arxiv.org/abs/2610.02136
- Repositorio de código y documentación: https://github.com/soumickmj/MIRTO
- Imagen directa: https://huggingface.co/soumickmj/MIRTO-containers/resolve/main/mirto-0.1.0.sif
