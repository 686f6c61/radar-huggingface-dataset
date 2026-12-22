# Soothsayer-CK/lang-id-voxlingua107-xls-r-300m

## Resumen

`Soothsayer-CK/lang-id-voxlingua107-xls-r-300m` es una conversión a GGUF en precisión de 16 bits del modelo de identificación de idioma (language ID) VoxLingua107 XLS-R 300M desarrollado por TalTech NLP. El modelo clasifica audio de voz y determina cuál de 107 idiomas se está hablando, empleando como backbone Wav2Vec2/XLS-R de 300 millones de parámetros. El repositorio es una copia mantenida por Soothsayer-CK para el proyecto Soothsayer Saga, que la descarga directamente desde aquí; el autor original no respalda esta distribución.

La relevancia práctica reside en que el formato GGUF permite ejecutar el clasificador en entornos con CPU y herramientas del ecosistema llama.cpp, sin necesidad de infraestructura GPU dedicada, algo útil para pipelines de preprocesado de audio, transcripción multilingüe o enrutado de llamadas. Con 316.810.027 parámetros y un tamaño de repositorio de 0,6 GB, el modelo cabe holgadamente en memoria de cualquier máquina moderna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 / XLS-R (transformer de audio auto-supervisado) |
| Parametros totales | 316.810.027 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de audio, no de texto) |
| Tipos de cuantizacion | F16 (16-bit float) en GGUF |
| Idiomas soportados | 107 idiomas (clasificación, no generación) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (`voxlingua107-xls-r-300m-F16.gguf`, 0,64 GB) |

## Arquitectura y entrenamiento

El modelo se basa en XLS-R 300M, una variante de Wav2Vec2 preentrenada de forma auto-supervisada sobre audio multilingüe, y se ha ajustado para la tarea de identificación de idioma sobre el corpus VoxLingua107, que cubre 107 idiomas. La arquitectura procesa la señal de audio directamente y produce una distribución de probabilidad sobre las 107 clases de idioma.

No se dispone en la información proporcionada de detalles sobre el número de tokens o horas de audio de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino adicionales como RLHF o DPO, que en un modelo de clasificación no serían aplicables de forma estándar. La única modificación documentada respecto al modelo original es la conversión a GGUF en 16 bits, sin cambios en los pesos ni en el comportamiento del clasificador.

## Capacidades

- Clasificación de idioma hablado entre 107 clases a partir de audio de entrada.
- Procesamiento directo de señal de audio (no requiere transcripción previa a texto).
- Identificación del idioma dominante en fragmentos de voz; no genera texto ni traducciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión.
- Capacidad multilingüe limitada a la clasificación entre los 107 idiomas cubiertos por VoxLingua107.

## Casos de uso

- Enrutado de llamadas en centros de atención al cliente: el modelo identifica el idioma del hablante en los primeros segundos de audio y permite derivar la llamada al agente o al modelo de transcripción adecuado.
- Preprocesado en pipelines de transcripción multilingüe: antes de aplicar un modelo ASR, se detecta el idioma para seleccionar el modelo o el vocabulario correcto, reduciendo errores de transcripción.
- Moderación y análisis de contenido audiovisual: clasificación automática de grandes volúmenes de grabaciones para inventariar idiomas presentes y detectar contenido fuera de la política lingüística.
- Investigación lingüística y sociolingüística: análisis de corpus de audio para cuantificar la distribución de idiomas en encuestas, entrevistas o grabaciones de campo.
- Detección de idioma en dispositivos edge: al estar en GGUF F16, puede ejecutarse en CPU en equipos sin GPU, integrándose en sistemas embebidos o servidores modestos para clasificación en tiempo real.
- Filtrado previo en datasets de entrenamiento: identificación automática del idioma de clips de audio para etiquetar o descartar muestras antes de construir corpus de entrenamiento para otros modelos.
- Sistemas de accesibilidad: detección del idioma para activar subtítulos o interfaces en el idioma correcto en aplicaciones de transcripción en directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,64 GB en F16 (tamaño del archivo GGUF); en CPU requiere alrededor de 0,7-1 GB de RAM.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de VRAM puede ejecutarlo, incluidas GTX 1050, RTX 3050 o superiores.
- Cabe en cualquier GPU de consumo actual y en la mayoría de CPUs modernas.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF; no se documentan soportes específicos para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Soothsayer-CK/lang-id-voxlingua107-xls-r-300m | 316,8 M | Clasificación de idioma | 107 | CC-BY-4.0 | GGUF F16 |
| TalTechNLP/voxlingua107-xls-r-300m-wav2vec | 316,8 M | Clasificación de idioma | 107 | CC-BY-4.0 | PyTorch (original) |
| Modelos de language ID basados en ECAPA-TDNN (SpeechBrain) | no disponible | Clasificación de idioma | variable | variable | PyTorch |

La alternativa más directa es el modelo original de TalTech NLP, idéntico en pesos y licencia pero en formato PyTorch; esta copia GGUF añade compatibilidad con llama.cpp a costa de depender de un repositorio de terceros. No se dispone de datos comparativos de rendimiento entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Es una copia no oficial: TalTech NLP no respalda esta distribución, por lo que la trazabilidad y el mantenimiento dependen de Soothsayer-CK.
- El modelo clasifica idioma, no transcribe ni traduce; no debe usarse para tareas generativas.
- Riesgo de confusión entre idiomas cercanos o con pocos datos en VoxLingua107; no se documentan tasas de error por idioma.
- El rendimiento puede degradarse con audio ruidoso, música de fondo, hablantes no nativos o fragmentos muy cortos.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria al autor original (TalTech NLP) y a la conversión; es necesario conservar el archivo LICENSE.
- Solo se ofrece cuantización F16; no hay versiones Q4/Q8 que reduzcan aún más el tamaño.
- No se documentan sesgos específicos ni evaluaciones de robustez en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soothsayer-CK/lang-id-voxlingua107-xls-r-300m
- Modelo original: https://huggingface.co/TalTechNLP/voxlingua107-xls-r-300m-wav2vec
