# Neurobrix/Voxtral-Mini-3B-2507-nbx

## Resumen

Voxtral-Mini-3B-2507-nbx es una conversión al formato NBX de Neurobrix del modelo Voxtral-Mini-3B-2507 de Mistral AI, un modelo multimodal de audio y texto orientado a tareas audio-text-to-text. La ficha corresponde a la variante empaquetada por Neurobrix para inferencia local acelerada con Triton, con el objetivo de ejecutar el modelo fuera de las infraestructuras habituales de Mistral y sobre hardware propio.

El modelo base Voxtral-Mini-3B-2507 combina un codificador de audio con un modelo de lenguaje de aproximadamente 3.000 millones de parámetros, lo que lo sitúa en la gama compacta de los modelos de audio-LLM. Su pipeline en Hugging Face es audio-text-to-text, lo que cubre tareas como transcripción, comprensión de audio y respuesta en texto a partir de una entrada de audio.

La relevancia de esta variante radica en su empaquetado: el formato NBX y el stack neurobrix buscan simplificar el despliegue local con kernels Triton, manteniendo la licencia Apache 2.0 del modelo base. No obstante, el acceso al repositorio está restringido (gated) y la información pública disponible sobre el proceso de conversión, los idiomas soportados y el rendimiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Voxtral-Mini-3B-2507; codificador de audio más LLM de ~3B) |
| Parametros totales | ~3.000 millones (según el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene el formato NBX; no se detallan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NBX (formato propietario de Neurobrix); el modelo base usa safetensors |
| Tamano del repositorio | 37,5 GB |
| Pipeline | audio-text-to-text |
| Libreria | neurobrix |
| Modelo base | mistralai/Voxtral-Mini-3B-2507 |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de esta conversión. Se conoce únicamente que deriva de mistralai/Voxtral-Mini-3B-2507, un modelo de audio-LLM de Mistral AI que combina un codificador de audio con un modelo de lenguaje de aproximadamente 3.000 millones de parámetros. El nombre del modelo indica la gama de tamaño y la fecha de referencia (julio de 2025), pero no se especifican en la ficha los detalles de la arquitectura del codificador de audio, la longitud de contexto, el número de tokens de entrenamiento ni la composición del dataset.

Tampoco se documenta en la información disponible si el proceso de conversión a formato NBX ha implicado algún ajuste fino, cuantización o modificación de pesos, ni si se han aplicado técnicas de alineación como RLHF o DPO en el modelo base. Dado que el repositorio ocupa 37,5 GB, el empaquetado incluye los pesos en precisión alta o varias variantes, pero no se detalla su composición. Para conocer la arquitectura y el entrenamiento del modelo base es necesario consultar la ficha de mistralai/Voxtral-Mini-3B-2507.

## Capacidades

- Entrada de audio y salida de texto (pipeline audio-text-to-text).
- Transcripción de audio a texto, según la naturaleza del modelo base.
- Comprensión de audio y respuesta en lenguaje natural a partir de la entrada de audio.
- Generación de texto en respuesta a contenido de audio.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los idiomas no están documentados.
- Capacidades especiales (modo thinking, visión, audio bidireccional): no disponibles; solo se confirma la modalidad de audio y texto.
- Ejecución local con el stack neurobrix y kernels Triton.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo recibe audio y devuelve texto, lo que permite convertir grabaciones en actas o resúmenes; su tamaño de ~3B facilita ejecutarlo en local sin depender de servicios en la nube.
- Subtitulado y accesibilidad: procesar audio de vídeos o podcasts para generar transcripciones que alimenten sistemas de subtítulos o lectura asistida.
- Análisis de llamadas de atención al cliente: transcribir y comprender conversaciones telefónicas para extraer incidencias o resúmenes, aprovechando la inferencia local para mantener la privacidad de los datos.
- Asistentes de voz en dispositivos: integrar el modelo en aplicaciones de escritorio o servidores locales que reciben comandos hablados y responden en texto, con coste de cómputo moderado.
- Procesamiento de audio en pipelines de datos: extraer texto de archivos de audio en lote dentro de flujos ETL o de etiquetado de datasets, usando el formato NBX con Triton para acelerar la ejecución.
- Investigación y prototipado en audio-LLM: servir como punto de partida para experimentos de comprensión de audio en entornos con GPU de gama media, gracias a su tamaño compacto y a la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño, un modelo de ~3B en FP16 requiere del orden de 6-8 GB solo para los pesos, pero el repo de 37,5 GB sugiere que el empaquetado NBX puede incluir varias precisiones o componentes de audio; no se confirma.
- GPU recomendadas: no disponible. No se especifica hardware objetivo en la ficha.
- ¿Cabe en GPU de consumo? No disponible; no consta confirmación ni lista de GPUs compatibles.
- Opciones de despliegue: stack neurobrix (librería `neurobrix`) con kernels Triton. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neurobrix/Voxtral-Mini-3B-2507-nbx | ~3B (según nombre del base) | no disponible | Apache 2.0 | Gated en HF | Conversión NBX del modelo de Mistral |
| mistralai/Voxtral-Mini-3B-2507 | ~3B (según nombre) | no disponible en esta ficha | Apache 2.0 | Público en HF | Modelo base original |
| Otras alternativas de audio-LLM de ~3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base.

## Limitaciones y advertencias

- Acceso restringido: el repositorio está en modo gated y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Datos incompletos: no se documentan idiomas, longitud de contexto, cuantizaciones ni arquitectura interna; esto complica la evaluación previa a producción.
- Formato propietario: los pesos están en formato NBX y dependen de la librería `neurobrix`; no se confirma compatibilidad con herramientas estándar como vLLM, llama.cpp u Ollama.
- Riesgo de alucinación: al tratarse de un modelo de lenguaje aplicado a audio, son posibles transcripciones erróneas o respuestas inventadas ante audio ambiguo o ruidoso; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos: no disponible; no hay información sobre sesgos conocidos del modelo base en la ficha.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones adicionales de la conversión NBX y del acceso gated.
- Repositorio de gran tamaño: 37,5 GB, lo que exige espacio en disco y ancho de banda considerables para la descarga.
- Sin benchmarks publicados: no hay datos verificables de rendimiento para respaldar decisiones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Voxtral-Mini-3B-2507-nbx
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
