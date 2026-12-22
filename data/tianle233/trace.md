# tianle233/TRACE

## Resumen

TRACE (acrónimo de la línea de trabajo "Do What You Say: Towards Verifiable Reasoning for Scientific Editing", publicada en ICLR 2027) es una colección de checkpoints de Transformers orientados a edición científica verificable. El repositorio `tianle233/TRACE` agrupa múltiples checkpoints independientes, cada uno en su propia carpeta, que cubren tareas como edición molecular (`tomg`, MolOpt) y edición estructural, además de checkpoints "answer-only" usados como modelos de comparación.

El modelo no es un único modelo base, sino un conjunto de ajustes finos derivados de Qwen3 (licencia Apache-2.0) y de Llama (Llama 3.1 Community License), según indica la model card. Cada carpeta contiene un checkpoint autónomo de Transformers con pesos en safetensors. El repositorio ocupa 221,7 GB, lo que refleja la acumulación de todos los checkpoints y sus variantes.

Su relevancia radica en el enfoque de razonamiento verificable aplicado a dominios científicos: el modelo debe justificar sus ediciones de forma comprobable, y las evaluaciones se realizan con prompts y evaluadores específicos publicados en el repositorio de código. Está pensado para investigación en benchmarks computacionales, no para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (checkpoints derivados de Qwen3 y Llama) |
| Parametros totales | No disponible (varía por checkpoint; se menciona Qwen3-1.7B en el ejemplo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | per-checkpoint (Qwen3: Apache-2.0; Llama: Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que los checkpoints se obtienen mediante ajuste fino (SFT y GRPO) de modelos Qwen3 y Llama. La model card menciona que, para la tarea TOMG, el SFT cubre las seis tareas, y que existen checkpoints GRPO específicos: uno de MolOpt para tareas de propiedades y otro de Structure para ediciones estructurales. También se incluyen checkpoints "answer-only" como modelos de comparación.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni los detalles de la arquitectura interna más allá de ser Transformers. El enfoque técnico destacable es el razonamiento verificable para edición científica, con evaluadores y prompts dedicados en el repositorio de código. Para la tarea Codon, el autor indica que no se redistribuyen datos ni checkpoints por falta de permiso, y solo se proporcionan código de construcción e índices de partición.

## Capacidades

- Edición científica verificable en dominios específicos (edición molecular y estructural).
- Razonamiento con justificación comprobable mediante evaluadores dedicados.
- Ajuste fino con SFT y GRPO (optimización de política con recompensa verificable).
- Checkpoints "answer-only" para comparación de líneas base.
- Soporte de carga mediante `transformers` y `huggingface_hub` (descarga selectiva por subcarpeta).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Investigación en edición molecular: usar el checkpoint GRPO de MolOpt para tareas de propiedades, evaluando las ediciones con el evaluador del repositorio de código.
- Edición estructural de moléculas: emplear el checkpoint GRPO de Structure para ediciones estructurales dentro de un pipeline de benchmark.
- Evaluación comparativa de razonamiento verificable: utilizar los checkpoints "answer-only" como líneas base frente a los checkpoints TRACE con razonamiento.
- Reproducción de experimentos del paper ICLR 2027: descargar checkpoints específicos por tarea con `snapshot_download` y ejecutar los prompts y evaluadores oficiales.
- Estudio de SFT frente a GRPO: comparar el checkpoint SFT de TOMG (que cubre las seis tareas) con los checkpoints GRPO especializados.
- Desarrollo de nuevos benchmarks de edición científica: reutilizar la infraestructura de prompts y evaluadores del repositorio para tareas análogas.
- Análisis de verificabilidad en dominios científicos: inspeccionar las justificaciones generadas por el modelo y medir su comprobabilidad con los evaluadores proporcionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio completo ocupa 221,7 GB, pero cada checkpoint se descarga por separado. El ejemplo de la model card usa Qwen3-1.7B, que en precisión completa requiere aproximadamente 3,4 GB de VRAM más overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: probable para checkpoints de 1,7B como el del ejemplo, pero no confirmado para el resto de checkpoints.
- Opciones de despliegue: carga mediante `transformers` y `huggingface_hub` con descarga selectiva por subcarpeta (`allow_patterns`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (edición científica verificable) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los modelos están destinados exclusivamente a investigación en benchmarks computacionales; los resultados no han sido validados experimentalmente.
- La licencia es "per-checkpoint": los checkpoints derivados de Qwen3 están bajo Apache-2.0, mientras que los derivados de Llama están sujetos a la Llama 3.1 Community License y su Acceptable Use Policy. Es necesario revisar cada carpeta para conocer los términos aplicables.
- No se redistribuyen datos ni checkpoints de la tarea Codon por falta de permiso para redistribuir datos de CodonBERT; solo se proporcionan código de construcción e índices de partición.
- Solo están disponibles las carpetas presentes en "Files and versions" del repositorio.
- No se documentan sesgos conocidos, riesgo de alucinación, limitaciones de contexto o idioma en la información proporcionada.
- El tamaño del repositorio (221,7 GB) implica que la descarga completa es costosa; se recomienda descargar únicamente las subcarpetas necesarias.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tianle233/TRACE
- Repositorio de código y evaluación: https://github.com/ztlmememe/TRACE
- Datasets: https://huggingface.co/datasets/tianle233/TRACE
- Licencias del modelo: https://huggingface.co/tianle233/TRACE#licenses
