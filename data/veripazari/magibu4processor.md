# veripazari/Magibu4Processor

## Resumen

Magibu4Processor es un procesador multimodal (tokenizer + preprocesador de imagen y vídeo) derivado de Google Gemma 4 31B, desarrollado originalmente por alibayram y archivado por VeriPazarı. Su objetivo es reducir el coste de tokenización del turco cotidiano: parte del vocabulario original de Gemma 4 31B, elimina 77.144 entradas y añade 19.800 piezas BPE específicas del turco, manteniendo intacto el preprocesamiento de texto, imagen y vídeo del modelo base.

El resultado es un vocabulario de 204.800 entradas (185.000 tokens Gemma retenidos más 19.800 tokens turcos nuevos) que, según las métricas del autor, emplea un 20,54 % menos de tokens en un conjunto de evaluación turco de 16.196 ejemplos. El coste de esta compresión es un ligero aumento en inglés (+4,39 % en FLORES-200) y en código (+1,74 %), mientras que el resto de lenguas apenas se ve afectado (+0,08 %).

Es relevante porque los procesadores específicos de idioma son una palanca barata para reducir longitud de secuencia, latencia y coste de inferencia en lenguas morfológicamente ricas como el turco. No obstante, se trata únicamente de un procesador: para generar texto hace falta un checkpoint adaptado con los pesos de embeddings y cabecera de salida remapeados a los nuevos ID.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Procesador multimodal sobre Gemma 4 31B (tokenizer BPE + preprocesador de imagen y vídeo) |
| Parametros totales | No disponible (el repositorio contiene solo el procesador, no pesos del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Turco (tr), inglés (en); el vocabulario retiene cobertura multilingüe del Gemma original |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; se distribuyen `tokenizer.json`, `tokenizer_config.json`, `processor_config.json`, `config.json` y `generation_config.json` |

## Arquitectura y entrenamiento

El procesador conserva el pipeline de tokenización BPE de Gemma 4 31B: orden de reglas BPE original, cobertura Unicode completa, byte fallback y tokens especiales. Sobre esa base se poda el vocabulario eliminando 77.144 entradas del diccionario Gemma y se añaden 19.800 piezas turcas seleccionadas por cobertura en corpus de turco cotidiano, multilingüe y código. El tokenizer final contiene 389.684 reglas BPE válidas y un total de 204.800 entradas (ID 0–184999 para Gemma retenido, ID 185000–204799 para las adiciones turcas).

El repositorio incluye mapas de ID bidireccionales (`gemma-old-to-new.json` y `cloner-target-to-source-ids.json`) que permiten remapear los embeddings y cualquier cabecera ligada al vocabulario de un checkpoint Gemma 4 31B original. Los nuevos tokens se generaron a partir de dos piezas Gemma existentes, de modo que la inicialización de sus embeddings puede hacerse promediando o combinando las de sus componentes. No se documenta entrenamiento adicional del modelo, ni RLHF/DPO, ni ajuste de los pesos: el trabajo es exclusivamente de tokenización y preprocesamiento. Las comprobaciones de imagen, vídeo y audio se validaron contra el procesador original; el Gemma 4 31B base no incorpora codificador de audio, por lo que las pruebas de audio se limitan a preprocesamiento e IDs de relleno.

## Capacidades

- Tokenización BPE optimizada para turco cotidiano, con reducción medida del 20,54 % en tokens sobre un set de evaluación de 16.196 ejemplos.
- Preprocesamiento multimodal completo: texto, imagen (parches visuales) y vídeo (características de vídeo), verificado contra el procesador original de Gemma 4 31B.
- Compatibilidad con el formato de prompt de Gemma 4 mediante `AutoProcessor` de Transformers (validado con la versión 5.26.0).
- Soporte de byte fallback y cobertura Unicode íntegra, lo que permite representar cualquier cadena sin tokens desconocidos.
- Mapas de ID para transferencia de pesos: permite reutilizar un checkpoint Gemma 4 31B remapeando embeddings y cabecera de salida.
- Capacidades de generación, razonamiento, código, matemáticas, tool calling o agentes: no disponibles en este repositorio, ya que dependen del checkpoint subyacente, no del procesador.
- Multilingüe limitado: turco e inglés declarados; el resto de lenguas conserva el vocabulario Gemma retenido con impacto mínimo (+0,08 % en 203 configuraciones FLORES).

## Casos de uso

- Ajuste fino de Gemma 4 31B para turco: usar el procesador junto con un checkpoint remapeado para reducir la longitud media de secuencia en un 20 % y, con ello, el coste de entrenamiento y el consumo de contexto en tareas de generación en turco.
- Despliegue de asistentes conversacionales en turco: la compresión de tokens reduce el número de pasos de decodificación por turno, lo que se traduce en menor latencia y mayor throughput en servicios de atención al cliente multi-turno.
- Procesamiento de documentos turcos (contratos, informes, prensa): la tokenización más eficiente permite encajar más texto dentro de la ventana de contexto del modelo base y abaratar el procesamiento por página.
- Búsqueda y recuperación aumentada (RAG) en turco: al reducirse el número de tokens por fragmento, caben más documentos en el contexto y disminuye el coste de indexación y de consulta al modelo.
- Investigación en tokenización multilingüe: los mapas de ID y las métricas por segmento (`token-metrics.csv`, `metrics.json`) sirven como referencia reproducible para estudiar el equilibrio entre compresión de un idioma y degradación de otros.
- Archivado y reproducibilidad de vocabularios: el repositorio documenta el proceso de poda y expansión con artefactos verificables, útil para equipos que necesiten auditar o replicar la construcción del vocabulario.
- Preprocesamiento multimodal en pipelines de imagen-texto: al conservar el procesador de imagen y vídeo, puede integrarse en flujos de captioning o VQA en turco sin reescribir la capa de preprocesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta métricas de tokenización:

| Segmento de evaluación | Tokens originales | Tokens nuevos | Cambio |
|---|---:|---:|---|
| Turco cotidiano con separación de autor (6.500 ejemplos) | 70.022 | 55.914 | −20,15 % |
| Turco cotidiano reciente (105 ejemplos) | 1.955 | 1.504 | −23,07 % |
| Turco total (16.196 ejemplos) | 314.530 | 249.911 | −20,54 % |
| Inglés FLORES-200 (1.012 ejemplos) | 27.114 | 28.303 | +4,39 % |
| Código (163 citas) | 48.694 | 49.540 | +1,74 % |
| 203 configuraciones FLORES no turcas | 10.544.421 | 10.552.998 | +0,08 % |

Métricas adicionales reportadas: el texto decodificado coincide con el tokenizer original en los 235.948 registros de evaluación sin tokens desconocidos; la sensibilidad a límites de raíz en el test UD turco baja del 47,36 % al 36,01 %; las últimas 4.800 adiciones aparecen como 1.937 tipos distintos y se generan 2.951 veces. El autor indica explícitamente que no se han realizado evaluaciones de calidad de generación ni de tareas downstream.

## Requisitos de hardware

- VRAM para inferencia: no disponible para el procesador (no contiene pesos). Para el modelo base Gemma 4 31B se requiere hardware acorde a un modelo de 31B parámetros; el fabricante del checkpoint no publica en esta ficha requisitos específicos.
- GPU recomendadas: no disponibles en la información proporcionada. Para un modelo de 31B en precisión completa se necesitan aceleradores de clase A100/H100; en cuantización de 4 bits podría caber en GPUs de consumo de gama alta, pero no hay datos verificados en esta ficha.
- Compatibilidad con GPU de consumo: no confirmada. Depende del checkpoint y de la cuantización elegida, no del procesador.
- Opciones de despliegue: el procesador se carga con `AutoProcessor` de Transformers (validado en 5.26.0). Para servidores de inferencia con el checkpoint remapeado se podría usar vLLM, TGI o llama.cpp, pero no se documenta soporte específico en el repositorio.
- Latencia y throughput: no disponibles. La única métrica indirecta es la reducción del 20,54 % en tokens turcos, que previsiblemente reduce el coste de decodificación en esa lengua, pero no se han publicado mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Magibu4Processor (este) | Procesador sobre Gemma 4 31B | No aplica (procesador) | No disponible | tr, en | Apache 2.0 | Hugging Face, 28 descargas |
| google/gemma-4-31B | Modelo multimodal | 31B | No disponible en esta ficha | Multilingüe | Términos Gemma | Hugging Face |
| alibayram/Magibu4Processor | Procesador original | No aplica (procesador) | No disponible | tr, en | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: el repositorio contiene solo el procesador y archivos de configuración; para generar texto se necesita un checkpoint Gemma 4 31B con embeddings y cabecera de salida remapeados a los nuevos ID.
- Sin evaluación downstream: el autor declara que no se han realizado evaluaciones de calidad de generación ni de tareas posteriores; las métricas se limitan a segmentación y longitud de secuencia.
- Regresión en inglés y código: el vocabulario nuevo consume un 4,39 % más de tokens en inglés FLORES-200 y un 1,74 % más en código, lo que puede encarecer cargas de trabajo mixtas.
- Segmentación morfológica: la sensibilidad a límites de raíz en turco baja del 47,36 % al 36,01 %, lo que indica que la tokenización es más eficiente pero menos alineada con la morfología de la palabra.
- Idiomas: solo turco e inglés están declarados; el resto de lenguas conserva el vocabulario Gemma retenido con impacto mínimo, pero sin optimización.
- Audio: el Gemma 4 31B base no incorpora codificador de audio; las pruebas de audio se reducen a preprocesamiento e IDs de relleno.
- Licencia: Apache 2.0 para el procesador, pero el uso del checkpoint Gemma subyacente queda sujeto a los términos de Google para Gemma, que pueden incluir restricciones de uso comercial y de redistribución.
- Repositorio de bajo uso (28 descargas, 0 likes) y mantenido por un tercero (VeriPazarı) sobre el trabajo original de alibayram; conviene verificar la integridad de los mapas de ID antes de usarlo en producción.
- Riesgo de alucinación y sesgos: no evaluados en esta ficha; dependen del checkpoint Gemma 4 31B que se utilice, no del procesador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/Magibu4Processor
- Procesador original: https://huggingface.co/alibayram/Magibu4Processor
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Configuración del modelo base: https://huggingface.co/google/gemma-4-31B/blob/main/config.json
- Métricas por segmento: https://huggingface.co/veripazari/Magibu4Processor/blob/main/evaluation/token-metrics.csv
- Métricas detalladas: https://huggingface.co/veripazari/Magibu4Processor/blob/main/evaluation/metrics.json
- Comprobaciones del procesador: https://huggingface.co/veripazari/Magibu4Processor/blob/main/evaluation/processor-checks.json
- Mapa Gemma a IDs destino: https://huggingface.co/veripazari/Magibu4Processor/blob/main/id-maps/gemma-old-to-new.json
- Mapa IDs destino a Gemma: https://huggingface.co/veripazari/Magibu4Processor/blob/main/id-maps/cloner-target-to-source-ids.json
- Candidatos turcos añadidos: https://huggingface.co/veripazari/Magibu4Processor/blob/main/id-maps/added-turkish-tokens.json
- Entradas Gemma eliminadas: https://huggingface.co/veripazari/Magibu4Processor/blob/main/id-maps/removed-gemma-tokens.json
- Plataforma del archivo: https://veripazari.com.tr
