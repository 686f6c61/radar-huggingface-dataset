# omar122250/nexus-300m-alpha-0.2

## Resumen

NEXUS 300M Alpha 0.2 es un modelo de lenguaje de tipo decoder-only Transformer de 303.344.640 parámetros desarrollado por Omar Al-Dahamsheh (handle UZX_OMAR). Se trata de un modelo experimental de investigación, no de un asistente de producción verificado, entrenado mediante preentrenamiento continuado por predicción del siguiente token a partir de NEXUS Alpha 0.1 y una fase posterior de SFT con pares de instrucción-respuesta en árabe.

El modelo emplea un tokenizador BPE propio con un vocabulario de 32.768 entradas, sin cambios respecto a la versión Alpha 0.1, y está orientado a generación de texto en árabe e inglés. Su relevancia radica en ser un ejemplo de entrenamiento reproducible y de bajo coste con pipeline de datos documentado (`data_manifest.json`, informes de evaluación), útil para investigar el comportamiento de modelos pequeños en contextos multilingües árabe-inglés.

Al ser un modelo de 300 millones de parámetros con datos y cómputo limitados, su uso está restringido a experimentación y análisis, no a aplicaciones de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado |
| Parametros totales | 303.344.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos PyTorch, repo de 1,8 GB) |
| Idiomas soportados | ar, en |
| Licencia | other |
| Formato de pesos | PyTorch (biblioteca `pytorch`) |

## Arquitectura y entrenamiento

NEXUS Alpha 0.2 es un Transformer decoder-only de arquitectura personalizada con 303.344.640 parámetros y un tokenizador BPE original de vocabulario 32.768. El entrenamiento se realizó en dos fases: primero, preentrenamiento continuado por predicción del siguiente token desde NEXUS Alpha 0.1; después, una fase corta de SFT con pares de instrucción-respuesta en árabe extraídos de OpenAssistant (revisados por humanos, con `synthetic == false`, no eliminados y con valoración positiva) junto con ejemplos de identidad redactados manualmente.

El pipeline de datos aplica retención de documentos para validación, filtrado de IADD a muestras levantinas y egipcias con país conocido, y limitación de repetición de datasets. Para CodeSearchNet se usan los campos originales de código y docstring, excluyendo el campo de resumen generado. El repositorio incluye un manifiesto de datos con identificadores de fuentes, declaraciones de licencia, filtrado y recuentos, así como informes de evaluación de preentrenamiento y SFT.

## Capacidades

- Generación de texto autoregresiva en árabe e inglés.
- Seguimiento básico de instrucciones en árabe gracias a la fase de SFT.
- Capacidad de identidad: responde sobre su desarrollador (Omar Al-Dahamsheh, handle UZX_OMAR) mediante ejemplos de identidad entrenados manualmente.
- Procesamiento de código en la fase de preentrenamiento (uso de CodeSearchNet con campo de docstring), aunque no se documenta una capacidad específica de generación de código.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta capacidad multimodal (visión, audio).

## Casos de uso

- Investigación sobre modelos pequeños multilingües: el modelo sirve como base experimental para estudiar el efecto del preentrenamiento continuado y del SFT en árabe con un presupuesto de cómputo reducido.
- Experimentos de alineación e identidad: los ejemplos de identidad entrenados manualmente permiten estudiar cómo un modelo de 300M aprende y mantiene atribuciones de autoría.
- Evaluación de pipelines de curación de datos: el repositorio incluye manifiestos de datos y filtrado (IADD, OpenAssistant, CodeSearchNet), útil para reproducir y auditar procesos de limpieza.
- Prototipado de generación de texto en árabe en entornos con recursos muy limitados, donde un modelo de 300M puede ejecutarse en CPU o en GPU de gama baja.
- Análisis de pérdida de validación y calidad de muestras: el autor documenta informes de evaluación que permiten comparar pérdida en held-out frente a muestras generadas.
- Docencia y formación: ejemplo didáctico de arquitectura decoder-only personalizada, tokenizador BPE propio y pipeline de SFT con datos revisados por humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `training_report.json`, `evaluation/pretrain_log.json` y `evaluation/sft_report.json` para métricas de pérdida y muestras, pero no incluye cifras de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El propio autor advierte que una pérdida de entrenamiento menor no implica mejor calidad lingüística.

## Requisitos de hardware

- VRAM estimada para inferencia: con 303M parámetros en fp32 se requieren aproximadamente 1,2 GB de pesos; en fp16/bf16 unos 0,6 GB; en cuantización de 8 bits unos 0,3 GB y en 4 bits unos 0,15 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; no se documentan requisitos específicos.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: al ser pesos PyTorch con biblioteca `pytorch`, se puede cargar con PyTorch directamente; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y al no haber formato GGUF publicado no hay despliegue directo en llama.cpp sin conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXUS 300M Alpha 0.2 | 303M | no disponible | ar, en | other | Hugging Face (pytorch) |
| Modelos comparables de ~300M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría. El modelo es experimental y no se han publicado benchmarks que permitan compararlo con otros modelos de tamaño similar.

## Limitaciones y advertencias

- Modelo experimental de investigación: el autor indica explícitamente que no es un asistente de producción verificado.
- Riesgo de alucinación y contenido incorrecto o incoherente: el autor advierte que el modelo es pequeño, con cómputo y datos limitados.
- No debe usarse para decisiones médicas, legales, financieras ni de alto riesgo.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento con IADD filtrado a muestras levantinas y egipcias puede introducir sesgo geográfico y dialectal.
- Limitaciones de contexto: la longitud de contexto no está documentada en la model card.
- Limitaciones de idioma: solo árabe e inglés; el árabe se cubre principalmente con muestras levantinas y egipcias.
- Restricciones de licencia: licencia "other"; el autor advierte que las licencias de los datasets y fuentes subyacentes pueden diferir y que publicar los pesos no concede automáticamente derechos de redistribución de todas las fuentes de entrenamiento. Es necesario revisar las licencias originales antes de uso comercial o redistribución.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/omar122250/nexus-300m-alpha-0.2
- Instagram del desarrollador: https://www.instagram.com/uzx_OMAR/
- Manifiesto de datos: `data/data_manifest.json` (referenciado en la model card, dentro del repositorio)
- Informe de entrenamiento: `training_report.json` (referenciado en la model card)
- Evaluación de preentrenamiento: `evaluation/pretrain_log.json` (referenciado en la model card)
- Informe de SFT: `evaluation/sft_report.json` (referenciado en la model card)
