# quantumaikr/findr-models

## Resumen

findr-models es un conjunto de modelos empaquetados por quantumaikr para la aplicación de búsqueda local findr, una herramienta que realiza búsqueda semántica sobre archivos del usuario sin salir del ordenador. El repositorio no contiene un único modelo, sino tres subconjuntos con funciones diferenciadas: `rank/` reordena los archivos candidatos comparándolos de nuevo con la consulta, `gate/` decide si existe o no un archivo relevante y calcula la probabilidad de acierto por candidato, y `qu/` descompone la pregunta en contenido, tiempo, persona y acción realizada. El conjunto suma 596.049.920 parámetros en formato safetensors, con variantes adicionales en ONNX y GGUF.

La relevancia del proyecto es acotada pero clara: ofrece un pipeline de recuperación y filtrado diseñado para ejecutarse íntegramente en el PC del usuario, con licencia Apache-2.0, lo que permite uso comercial y modificación. El modelo está orientado exclusivamente al coreano (tag `ko`) y su integración está pensada para el comando `findr setup`, que descarga únicamente los componentes necesarios.

No se dispone de información sobre la arquitectura interna de cada submodelo, el contexto máximo ni el proceso de entrenamiento; la model card se limita a describir la función de cada carpeta. Cualquier evaluación detallada debe hacerse a partir de los pesos publicados y del repositorio de la aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio con tres submodelos: rank, gate, qu) |
| Parametros totales | 596.049.920 (safetensors) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos en safetensors, ONNX y GGUF) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |
| Tamano del repositorio | 2,4 GB |
| Descargas | 151 |
| Fecha de creacion | 2026-11-07 |
| Ultima actualizacion | 2026-11-08 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de ninguno de los tres submodelos. Por la estructura del repositorio se deduce un diseño modular de recuperación: `rank/` actúa como reranker sobre los candidatos recuperados, `gate/` como clasificador de relevancia con salida de "ningún archivo coincide" más una puntuación por candidato, y `qu/` como extractor de campos estructurados de la consulta (contenido, tiempo, persona y acción). El submodelo `qu/` se ejecuta explícitamente mediante llama.cpp, lo que implica pesos en GGUF para ese componente.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. La model card únicamente indica que todo el procesamiento ocurre en el PC del usuario y remite al repositorio de GitHub de la aplicación para el flujo de instalación.

## Capacidades

- Reordenación de candidatos: comparación de cada archivo candidato con la consulta para producir un orden final de relevancia.
- Detección de ausencia de resultados: el componente `gate/` decide cuándo ningún archivo del índice responde a la pregunta.
- Puntuación de probabilidad por candidato: salida numérica de adecuación para cada archivo evaluado.
- Extracción estructurada de consultas: separación de contenido, referencia temporal, persona y acción realizada en la pregunta.
- Ejecución local: todo el pipeline corre en el dispositivo del usuario, sin llamadas a servicios externos.
- Integración con llama.cpp para el componente de análisis de consultas.
- Soporte exclusivo de coreano; no se declaran capacidades multilingües.
- No se documentan tool calling, razonamiento multi-paso, visión ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica de archivos personales: el pipeline `rank/` + `gate/` permite localizar documentos por descripción en lenguaje natural y descartar consultas sin coincidencia real, útil en gestores de archivos locales.
- Asistentes de escritorio con privacidad estricta: al ejecutarse íntegramente en local, encaja en productos donde los archivos del usuario no pueden salir del dispositivo, como despachos legales o entornos sanitarios.
- Filtrado previo en pipelines RAG domésticos: `gate/` puede usarse como primera etapa para evitar que un generador responda con contexto irrelevante cuando no hay documento adecuado.
- Búsqueda con filtros temporales: el componente `qu/` extrae referencias de tiempo y persona de la consulta, lo que permite acotar la recuperación a documentos de un periodo o autor concreto.
- Indexación de historiales de conversación o notas: la descomposición en contenido, tiempo, persona y acción facilita consultas del tipo "qué decidimos sobre X la semana pasada".
- Aplicaciones de escritorio para el mercado coreano: es el único idioma soportado, por lo que su nicho natural son herramientas para usuarios coreanohablantes.
- Evaluación de rerankers ligeros: con 596 millones de parámetros totales y licencia Apache-2.0, sirve como referencia para comparar rerankers multilingües de tamaño similar en tareas de recuperación en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión al no conocerse la arquitectura de cada submodelo. Como referencia, 596 millones de parámetros en fp16 ocupan aproximadamente 1,2 GB; en int8, unos 0,6 GB; en int4, unos 0,3 GB.
- GPU recomendadas: no disponibles. Por tamaño, el conjunto cabe en GPUs de consumo con 4-8 GB de VRAM, pero el autor no publica requisitos oficiales.
- GPU de consumo: previsiblemente compatible con RTX 3060, RTX 4060 y superiores, así como con ejecución en CPU mediante llama.cpp para el componente `qu/`.
- Opciones de despliegue: llama.cpp para `qu/` (indicado en la model card); ONNX Runtime para los pesos ONNX; los safetensors permiten carga con las librerías habituales de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con rerankers o clasificadores de recuperación de tamaño comparable. La comparación se limita a atributos objetivos:

| Modelo | Parametros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| findr-models (este) | 596 M (conjunto) | no disponible | coreano | Apache-2.0 |
| Alternativas de reranking multilingües | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- Cobertura lingüística restringida al coreano; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Ausencia total de datos de entrenamiento, evaluación y arquitectura, lo que impide auditar sesgos o estimar la tasa de alucinación del componente de extracción.
- El repositorio agrupa tres modelos con funciones distintas; no debe tratarse como un modelo generativo de propósito general.
- Sin benchmarks publicados, no hay garantía de calidad frente a alternativas en producción.
- Aunque la licencia Apache-2.0 permite uso comercial, la aplicación que lo consume (findr) puede tener sus propias condiciones; conviene revisar el repositorio de GitHub antes de integrarlo.
- El número de descargas (151) y la ausencia de likes indican una adopción muy limitada y poca validación externa.
- La fecha de creación indicada (2026-11-07) es futura respecto a los datos habituales de seguimiento, lo que conviene verificar antes de citar el modelo en documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantumaikr/findr-models
- Repositorio de la aplicación findr: https://github.com/quantumaikr/findr
