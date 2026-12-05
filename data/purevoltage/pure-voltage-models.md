# Purevoltage/pure-voltage-models

## Resumen

Pure Voltage Models es un repositorio agregador publicado por el usuario Purevoltage en Hugging Face que no contiene un modelo entrenado propio, sino una copia sin modificaciones de los tres modelos utilizados por el worker de RunPod del proyecto Pure Voltage. El paquete reúne dos modelos de la familia Qwen3 orientados al procesamiento de voz (Qwen3-ASR-1.7B y Qwen3-ForcedAligner-0.6B, ambos de Alibaba Cloud bajo licencia Apache 2.0) y un modelo de separación de fuentes musicales BS-RoFormer SW, obra de jarredou, distribuido bajo CC BY-NC-SA 4.0.

La relevancia del repositorio es operativa más que científica: actúa como espejo reproducible de un stack de transcripción y alineación forzada de audio pensado para desplegarse en GPU bajo demanda en RunPod. Resulta útil para quien quiera replicar un pipeline de ASR con marcas temporales a nivel de palabra sin depender de descargas individuales desde los repositorios originales.

No se dispone de información sobre arquitectura interna, número de parámetros efectivos, longitud de contexto ni composición del dataset de entrenamiento en la información proporcionada; los datos de la model card se limitan a la procedencia y las licencias de los componentes. El tamaño total del repositorio es de 7,2 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregador de tres modelos de audio) |
| Parametros totales | no disponible (los nombres sugieren 1.7B y 0.6B para los dos modelos Qwen; BS-RoFormer SW sin dato) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (compuesta: Apache 2.0 para los Qwen, CC BY-NC-SA 4.0 para BS-RoFormer SW) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni proceso de entrenamiento propios. Se limita a replicar tres artefactos de terceros: Qwen3-ASR-1.7B (reconocimiento automático del habla), Qwen3-ForcedAligner-0.6B (alineación forzada, es decir, asignación de marcas temporales a transcripciones existentes) y BS-RoFormer SW (separación de fuentes musicales basada en arquitectura RoFormer con atención rotatoria, en la variante SW de jarredou).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del corpus, ni si los modelos originales emplearon RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones técnicas concretas más allá de lo que implican las denominaciones de los modelos originales.

## Capacidades

- Reconocimiento automático del habla (ASR) mediante Qwen3-ASR-1.7B, orientado a transcribir audio a texto.
- Alineación forzada de transcripciones con el audio mediante Qwen3-ForcedAligner-0.6B, lo que permite obtener marcas temporales precisas por palabra o segmento.
- Separación de fuentes musicales (stems) mediante BS-RoFormer SW, útil para aislar voces o instrumentos.
- Procesamiento de audio en pipelines encadenados: ASR seguido de alineación para generar subtítulos sincronizados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni modo thinking en la información disponible.
- El soporte multilingüe no está confirmado en la información proporcionada.

## Casos de uso

- Generación de subtítulos sincronizados: se transcribe el audio con Qwen3-ASR-1.7B y se alinean las marcas temporales con Qwen3-ForcedAligner-0.6B, produciendo ficheros SRT o VTT con precisión a nivel de palabra.
- Transcripción de reuniones y entrevistas: el pipeline ASR más alineador permite obtener actas con marcas de tiempo para revisión posterior o navegación por el audio.
- Creación de datasets de voz etiquetados: la alineación forzada facilita anotar corpus de audio con transcripciones y tiempos para entrenar otros modelos.
- Producción musical y karaoke: BS-RoFormer SW aísla la pista vocal para generar letras sincronizadas o pistas instrumentales.
- Investigación en lingüística de corpus: la combinación de transcripción y alineación permite analizar fenómenos fonéticos con referencia temporal.
- Despliegue serverless en RunPod: el repositorio está pensado como origen de pesos para un worker que se aprovisiona bajo demanda, reduciendo la fricción de descargar cada modelo por separado.
- Postproducción de pódcast: separación de fuentes para limpiar ruido musical y transcripción alineada para notas del episodio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño de los pesos (1.7B y 0.6B en los modelos Qwen) es razonable esperar que quepan en GPUs de consumo, aunque no se confirma en la documentación.
- GPU recomendadas: no disponibles; el uso declarado en RunPod sugiere GPUs de datacenter (A100, H100, L4 o similares), sin especificar.
- Compatibilidad con GPU de consumo: probable para los modelos Qwen de 1.7B y 0.6B en cuantizaciones de 8 o 4 bits, no confirmada; BS-RoFormer SW sin dato.
- Opciones de despliegue: no se documentan en el repositorio; al tratarse de safetensors, cabría esperar compatibilidad con frameworks de inferencia de audio, pero no se especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pure Voltage Models (este repo) | no disponible (agrega 1.7B y 0.6B Qwen + BS-RoFormer SW) | no disponible | other (Apache 2.0 + CC BY-NC-SA 4.0) | Hugging Face |
| Qwen/Qwen3-ASR-1.7B | 1.7B (según denominación) | no disponible | Apache 2.0 | Hugging Face (original) |
| Qwen/Qwen3-ForcedAligner-0.6B | 0.6B (según denominación) | no disponible | Apache 2.0 | Hugging Face (original) |
| enerjazzer/BS-ROFO-SW-Fixed | no disponible | no disponible | CC BY-NC-SA 4.0 | Hugging Face (copia) |

La comparativa relevante es contra los repositorios originales, dado que este paquete no añade modificaciones técnicas. La ventaja práctica es la agregación en un único origen; la desventaja es la falta de documentación propia y la mezcla de licencias.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por Purevoltage: es una copia sin modificaciones de modelos de terceros, por lo que cualquier limitación de los originales se hereda íntegramente.
- La licencia declarada es "other" y combina Apache 2.0 (uso comercial permitido con atribución) con CC BY-NC-SA 4.0 (prohíbe uso comercial) para BS-RoFormer SW; usar el paquete completo en producción comercial puede infringir la licencia del componente de separación de fuentes.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas en la información disponible.
- No hay información sobre el contexto máximo de audio procesable ni sobre el rendimiento en audios largos.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que reduce la validación comunitaria.
- Al ser un espejo, no recibirá actualizaciones de los modelos originales salvo que el autor las sincronice manualmente.
- La model card está redactada en italiano y no incluye instrucciones de uso, ejemplos de código ni configuración de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Purevoltage/pure-voltage-models
- Modelo original ASR: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo original de alineación forzada: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Copia de BS-RoFormer SW usada como referencia: https://huggingface.co/enerjazzer/BS-ROFO-SW-Fixed
