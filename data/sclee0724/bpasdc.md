# sclee0724/BPASDC

## Resumen

BPASDC es un conjunto de checkpoints de investigación publicados por el usuario sclee0724 en Hugging Face, orientado a tareas de transmisión de imágenes mediante comunicación semántica (semantic communication) y redes slimmable. El repositorio no contiene un modelo de lenguaje, sino varios componentes de un sistema de comunicaciones neuronales: un transceptor inicial, un transceptor slimmable seleccionado, un clasificador congelado de CIFAR-100, un transceptor 16-QAM con demapper neuronal y códebooks de cuantización Q64/Q128/Q256 con sus demappers neuronales.

El proyecto combina técnicas de optimización bayesiana segura (SafeBO) para la selección de tasas, redes slimmable para adaptar la capacidad del transceptor y experimentos sin codificación sobre el simulador Sionna, evaluados sobre el conjunto de datos CIFAR-100. El repositorio ocupa 1,8 GB y se distribuye como pesos de PyTorch sin una licencia declarada ni idiomas especificados.

Su relevancia es acotada pero concreta: sirve como material reproducible para investigadores que trabajan en comunicación semántica de imágenes, redes slimmable y optimización bayesiana aplicada a sistemas de transmisión, con código y figuras complementarias en un repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal slimmable de transceptor y demapper neuronal (detalles concretos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (códebooks Q64/Q128/Q256 como componentes del sistema, no cuantización de pesos) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | Checkpoints de PyTorch (librería pytorch) |
| Pipeline | image-to-image |
| Tamano del repositorio | 1,8 GB |
| Dataset de evaluacion | CIFAR-100 |
| Componentes incluidos | initialization, base, classifier, qam, codebook |

## Arquitectura y entrenamiento

La model card describe cinco carpetas de checkpoints que componen el sistema: `initialization` (transceptor inicial para entrenamiento), `base` (transceptor slimmable seleccionado), `classifier` (clasificador congelado de CIFAR-100 y política de evaluación), `qam` (transceptor 16-QAM y demapper neuronal) y `codebook` (transceptores Q64/Q128/Q256 y demappers neuronales). La arquitectura combina una red slimmable, que permite ajustar la capacidad del modelo en tiempo de inferencia, con un esquema de selección de tasa basado en optimización bayesiana segura (SafeBO) y experimentos sin codificación sobre Sionna.

No se proporcionan en la información disponible el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o muestras, ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detallan innovaciones técnicas específicas más allá de las etiquetas declaradas: semantic-communication, slimmable-network, safe-bayesian-optimization y sionna.

## Capacidades

- Transmisión de imágenes mediante comunicación semántica sobre CIFAR-100.
- Red slimmable que permite ajustar la capacidad del transceptor según la tasa seleccionada.
- Selección de tasa mediante optimización bayesiana segura (SafeBO).
- Transceptor 16-QAM con demapper neuronal.
- Códebooks de cuantización Q64, Q128 y Q256 con demappers neuronales asociados.
- Clasificador congelado de CIFAR-100 y política de evaluación incluidos en el repositorio.
- Experimentos sin codificación sobre el simulador Sionna.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en comunicación semántica de imágenes: el repositorio proporciona checkpoints listos para reproducir experimentos de transmisión de imágenes sobre CIFAR-100, lo que permite comparar esquemas de codificación semántica frente a enfoques clásicos.
- Evaluación de redes slimmable en sistemas de transmisión: el transceptor `base` permite estudiar cómo varía el rendimiento al ajustar la capacidad del modelo, útil para diseñar sistemas adaptativos a condiciones de canal cambiantes.
- Selección adaptativa de tasa con SafeBO: los checkpoints y scripts permiten validar políticas de selección de tasa basadas en optimización bayesiana segura en escenarios de comunicación con restricciones de fiabilidad.
- Estudio de demappers neuronales en modulaciones QAM: el componente `qam` (16-QAM con demapper neuronal) sirve para analizar el rendimiento de demappers aprendidos frente a demappers clásicos.
- Experimentos de cuantización con códebooks: los códebooks Q64/Q128/Q256 permiten evaluar el compromiso entre tasa de compresión y precisión de clasificación en la transmisión de imágenes.
- Reproducción de resultados con Sionna: los experimentos sin codificación sobre Sionna permiten validar el sistema en un simulador de comunicaciones ampliamente utilizado en investigación.
- Docencia y formación en comunicaciones neuronales: el conjunto de checkpoints y el código asociado en GitHub sirven como material didáctico para cursos sobre aprendizaje profundo aplicado a comunicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,8 GB en disco, pero no se detalla el tamaño de cada checkpoint ni el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible. Al tratarse de un sistema de comunicación semántica sobre CIFAR-100, es probable que pueda ejecutarse en GPU de consumo, pero no se confirma en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los checkpoints se cargan con PyTorch; el repositorio de GitHub incluye el script `scripts/get_models.py` para descargar los pesos en la estructura esperada por los scripts de entrenamiento y evaluación. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (comunicación semántica de imágenes con redes slimmable y SafeBO) ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- Licencia no disponible: no se declara licencia, por lo que el uso comercial y la redistribución deben consultarse con el autor antes de cualquier aplicación en producción.
- Sesgos conocidos: no disponibles; al entrenarse y evaluarse sobre CIFAR-100, el sistema está limitado a las 100 clases de ese conjunto de datos y a imágenes de baja resolución (32x32 píxeles).
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero el clasificador y los demappers neuronales pueden producir errores de clasificación o de reconstrucción en condiciones de canal no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje.
- Caveats para producción: se trata de checkpoints de investigación con 0 descargas y 0 likes en el momento de la consulta, sin documentación exhaustiva de hiperparámetros ni de condiciones de entrenamiento; no se recomienda su uso directo en sistemas de comunicaciones reales sin una validación adicional.
- Dependencia de código externo: la carga y evaluación de los checkpoints requiere el repositorio de GitHub del autor y el script `scripts/get_models.py`, lo que introduce una dependencia de mantenimiento externo.

## Enlaces

- Hugging Face: https://huggingface.co/sclee0724/BPASDC
- GitHub (código y figuras): https://github.com/sclee0724/BPASDC
