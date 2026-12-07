# wsdwJohn1231/proj-hk

## Resumen

`wsdwJohn1231/proj-hk` no es un modelo de lenguaje generativo al uso, sino un repositorio de investigación que contiene el código experimental de un estudio sobre dinámicas de difusión. El autor lo publica bajo el identificador `proj-hk` y el contenido del README describe un marco de trabajo denominado `diffusionlab` orientado a estudiar la relación entre la pérdida de denoising, la calidad de la distribución generada y la memorización de muestras de entrenamiento a lo largo del proceso de entrenamiento.

El repositorio incluye implementaciones de experimentos analíticos con mezclas gaussianas (GMM), modelos UNet y DiT entrenados sobre CIFAR-10, arquitecturas de expertos compartidos y desacoplados, ablaciones de pesos, diagnósticos con ruido fijo, concatenación de checkpoints y exportación de resultados. El tamaño del repositorio es de 0,3 GB y no contiene pesos de modelo ni tensores de muestreo, ya que el autor excluye explícitamente esos artefactos de la sincronización con Git.

Se trata, por tanto, de un proyecto de investigación reproducible más que de un modelo desplegable. No dispone de pipeline declarado, licencia especificada ni idiomas soportados, y en el momento de la consulta registra cero descargas y cero likes. Su interés radica en la metodología experimental que documenta, no en capacidades de inferencia listas para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet inspirada en ADM y DiT (Diffusion Transformer) incondicional en espacio de píxeles; experimentos analíticos con GMM |
| Parametros totales | Aproximadamente 32,55 M (UNet) y 32,47 M (DiT) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio excluye pesos de modelo; solo código, configuraciones, métricas y logs) |

## Arquitectura y entrenamiento

El componente de imágenes emplea dos arquitecturas de difusión: una UNet inspirada en ADM y un DiT incondicional que operan directamente en espacio de píxeles, sin VAE, sin condicionamiento por clase y sin pesos de difusión preentrenados. Ambos rondan los 32,5 millones de parámetros. El entrenamiento se plantea sobre CIFAR-10 con un objetivo epsilon estándar, con configuraciones por defecto de 30 000 pasos, batch de 128 y 15 checkpoints espaciados logarítmicamente. Los experimentos con GMM usan 20 000 pasos y batch de 512. El autor indica que el entrenamiento formal y la evaluación a gran escala se ejecutan en 4 GPU H100.

La innovación metodológica principal es el estudio sistemático de la memorización y la calidad de la distribución mediante concatenación de checkpoints. El pipeline permite seleccionar un checkpoint temprano (E, el de mejor pérdida de validación global) y uno tardío (L, el último), y generar ocho estrategias de concatenación E/L, además de una concatenación por diez buckets de log-SNR. Se incluyen controles con score empírico, score poblacional real, copia pura y muestras poblacionales independientes para verificar la dirección de las métricas de memorización. El muestreo por defecto es DDIM con eta=0, con opción de Heun ODE mediante transformación de coordenadas VP→VE y truncamiento por defecto en log-SNR de -10 para evitar la amplificación numérica del error epsilon en la cola de alpha cercana a cero.

## Capacidades

- Ejecución de experimentos analíticos de difusión sobre mezclas gaussianas con parámetros de distribución, conjuntos de entrenamiento, validación y referencia independientes.
- Entrenamiento de modelos de difusión de imagen (UNet y DiT) sobre CIFAR-10 en espacio de píxeles.
- Diagnóstico con ruido fijo y sondas deterministas de entrenamiento y validación.
- Cálculo de FID con pesos Inception fijos de `torch-fidelity`, y métricas extendidas DINOv2, LPIPS y precision-recall.
- Concatenación de checkpoints con ocho estrategias E/L, parada temprana por validación global, concatenación por segmentos y concatenación por buckets de log-SNR.
- Exportación de resultados a PDF, PNG, CSV, JSON de métricas, configuraciones y logs de texto.
- Reanudación de entrenamientos interrumpidos desde `last.pt`, preservando optimizador, pesos raw y EMA, estado de RNG y estado de compuertas adaptativas.
- Presupuesto temporal por proceso mediante `training.max_seconds`, con marcado de `budget_exhausted` y posibilidad de reanudar.
- Verificación de pipeline en CPU mediante `smoke_cpu.sh`, sin constituir resultado científico.

## Casos de uso

- Reproducción de experimentos sobre memorización en difusión: el repositorio permite replicar el protocolo completo, desde la preparación de datos hasta la concatenación de checkpoints, para estudiar cuándo un modelo de difusión empieza a memorizar muestras de entrenamiento.
- Investigación sobre la relación entre pérdida de denoising y calidad de muestra: los controles con score empírico y poblacional permiten aislar el error del sampler del error del modelo y validar la dirección de las métricas.
- Estudio de arquitecturas de difusión a pequeña escala: con unos 32,5 M de parámetros, la UNet y el DiT sirven como banco de pruebas de bajo coste para comparar familias de arquitecturas en CIFAR-10.
- Docencia y formación en modelos generativos: el pipeline de smoke test en CPU permite a estudiantes ejecutar el flujo completo de entrenamiento, diagnóstico y evaluación sin acceso a GPU.
- Desarrollo de metodología de evaluación: la implementación de FID con protocolo fijo, DINOv2, LPIPS y precision-recall sirve como referencia para construir evaluaciones reproducibles con etiquetas de versión.
- Análisis de dinámicas de expertos compartidos frente a desacoplados: los experimentos de ablación de pesos y de compuertas adaptativas permiten estudiar el enrutamiento y la especialización en modelos con múltiples expertos.
- Infraestructura de experimentación en clúster: los scripts de lanzamiento por colas con asignación serial de tareas por GPU y reanudación automática son reutilizables para gestionar barridos de hiperparámetros en 4×H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El README describe configuraciones de entrenamiento y protocolos de evaluación, pero no incluye valores numéricos de FID, precisión, recall ni métricas de memorización obtenidos.

## Requisitos de hardware

- Entrenamiento formal y evaluación a gran escala: 4 GPU H100, según indica el autor.
- Desarrollo, descarga, preprocesado y comprobaciones: CPU, mediante `smoke_cpu.sh` y modelos reducidos.
- VRAM estimada para inferencia: no disponible; el repositorio no distribuye pesos y no documenta requisitos de memoria para servir los modelos.
- GPU de consumo: no disponible; no se especifica compatibilidad con RTX 4090 u otras tarjetas consumer.
- Despliegue: no aplica; no hay pipeline de inferencia ni formatos de pesos publicados. Las herramientas de despliegue habituales (vLLM, llama.cpp, Ollama, TGI) no son relevantes para este repositorio.
- Latencia y throughput: no disponibles; el README menciona un comando `diffusionlab.benchmark` para medir tiempo por paso de entrenamiento y por muestreo, pero no publica cifras.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo publicado con pesos ni una tarjeta de modelo comparable; es un conjunto de código experimental. No se han identificado en la información proporcionada alternativas equivalentes con las que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: el repositorio excluye explícitamente pesos de modelo, tensores de muestreo y datos crudos de la sincronización con Git.
- Ausencia de licencia: no se especifica licencia, por lo que no se puede asumir permiso para uso comercial ni para redistribución.
- Ausencia de pipeline declarado: la tarjeta de Hugging Face no identifica una tarea de inferencia concreta.
- Resultados no publicados: el README advierte que las cifras de pasos son configuraciones experimentales y no garantías de tiempo, y que el smoke test en CPU no constituye resultado científico.
- Riesgo de conclusiones inválidas por selección de checkpoints: el propio autor señala que si el checkpoint temprano y el tardío coinciden, o si el tardío aún no muestra memorización, las ocho estrategias de concatenación no permiten sostener conclusiones sobre el mecanismo de memorización.
- Protocolos de evaluación sensibles: mezclar FID calculado con 2048 muestras y con 10 000 muestras se considera incorrecto; cambiar el número de muestras, el sampler, los pasos o la precisión exige una nueva etiqueta de resultados.
- Coste computacional de precision-recall: la implementación por bloques tiene complejidad cuadrática y puede resultar muy costosa.
- Sesgos conocidos y riesgo de alucinación: no aplica en el sentido habitual, al no tratarse de un modelo de lenguaje; no se documentan sesgos de datos más allá del uso de CIFAR-10.
- Idiomas y contexto: no disponibles, al no ser un modelo lingüístico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wsdwJohn1231/proj-hk
- Documentación de recursos para el artículo (referenciada en el README): `docs/paper_assets.md` dentro del repositorio
- Instrucciones de ejecución de experimentos posteriores (referenciadas en el README): sección de "后续实验执行说明" dentro del repositorio
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios externos o demos.
