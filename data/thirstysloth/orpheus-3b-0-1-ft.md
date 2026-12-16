# thirstysloth/orpheus-3b-0.1-ft

## Resumen

Orpheus 3B 0.1 Finetuned es un modelo de texto a voz (TTS) basado en la arquitectura Llama, desarrollado por Canopy Labs y redistribuido en el Hub por el usuario `thirstysloth` como un fine-tune del modelo original `canopylabs/orpheus-3b-0.1-ft`. El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y ha sido adaptado para generar habla de alta calidad con entonación natural, emoción y capacidad de clonación de voz zero-shot.

Con 3.300.867.072 parámetros y un tamaño de repositorio de 6,6 GB en formato safetensors, el modelo está pensado para síntesis de voz en tiempo real: la model card declara una latencia de streaming de aproximadamente 200 ms, reducible a unos 100 ms con streaming de entrada. Su relevancia radica en que ofrece una alternativa abierta (licencia Apache 2.0) a modelos TTS propietarios, con control de emoción mediante etiquetas y capacidad de clonar voces sin reentrenamiento.

La ficha se centra en los datos disponibles en el Hub y en la model card del autor original. No hay información publicada sobre benchmarks, cuantizaciones específicas ni detalles del dataset de entrenamiento más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (Speech-LLM basado en Llama 3.2 3B Instruct) |
| Parametros totales | 3.300.867.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama de 3B parámetros, tomando como base `meta-llama/Llama-3.2-3B-Instruct` y pasando por un preentrenamiento específico de dominio (`canopylabs/orpheus-3b-0.1-pretrained`) antes del fine-tune final (`canopylabs/orpheus-3b-0.1-ft`). Se trata, por tanto, de un Speech-LLM: un modelo de lenguaje adaptado para emitir tokens de audio que se decodifican a forma de onda, en lugar de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card destaca como innovaciones la capacidad de clonación de voz zero-shot (sin fine-tuning previo) y el control de emoción e entonación mediante etiquetas simples en el prompt. El modelo está optimizado para streaming de baja latencia, lo que sugiere un diseño orientado a la generación incremental de audio.

## Capacidades

- Generación de voz humana con entonación, emoción y ritmo naturales según la model card.
- Clonación de voz zero-shot: permite replicar una voz sin reentrenamiento previo.
- Control guiado de emoción y entonación mediante etiquetas en el texto de entrada.
- Streaming de baja latencia: aproximadamente 200 ms, reducible a unos 100 ms con streaming de entrada.
- Salida de audio en tiempo real, adecuada para aplicaciones conversacionales.
- Modelo solo en inglés; no se declara soporte multilingüe.
- No se declara soporte de tool calling, function calling ni capacidades de agente.
- No se declara soporte de visión ni de audio de entrada (solo texto a voz).

## Casos de uso

- Asistentes de voz en tiempo real: el modelo puede generar respuestas habladas con latencia de ~200 ms, lo que permite integrarlo en agentes conversacionales por voz o en interfaces de atención al cliente donde la respuesta inmediata es crítica.
- Audiolibros y narración automatizada: la capacidad de controlar emoción y entonación mediante etiquetas permite producir narraciones con variaciones expresivas sin intervención manual, y la clonación zero-shot facilita mantener una voz consistente en capítulos largos.
- Accesibilidad y lectura de pantalla: síntesis de voz natural para lectores de pantalla y aplicaciones de accesibilidad, con voces personalizables mediante clonación zero-shot para usuarios que deseen una voz concreta.
- Doblaje y locución de contenido: generación de locuciones para vídeos, podcasts o anuncios, con control de emoción para ajustar el tono según el guion y capacidad de clonar la voz del locutor original con su consentimiento.
- Sistemas de IVR y telefonía: respuestas de voz pregrabadas dinámicamente para menús telefónicos y notificaciones, aprovechando el streaming de baja latencia para reducir la sensación de espera.
- Prototipado de interfaces conversacionales: equipos que desarrollan asistentes o chatbots pueden integrar el modelo para validar experiencias de voz antes de invertir en soluciones propietarias, gracias a su licencia Apache 2.0.
- Generación de contenido educativo: creación de material de audio para cursos y tutoriales con voces claras y expresivas, ajustando la entonación para enfatizar conceptos clave mediante etiquetas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona de forma cualitativa que el modelo logra una calidad de voz "superior a modelos SOTA de código cerrado" y una latencia de streaming de ~200 ms (~100 ms con streaming de entrada), pero no se aportan métricas objetivas como MOS, WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 3.300.867.072 parámetros en precisión completa (fp16/bf16) se requieren aproximadamente 6,6 GB solo para los pesos, más overhead de activaciones y del decodificador de audio; en cuantización de 8 bits rondaría los 3,5-4 GB y en 4 bits unos 2-2,5 GB, aunque estas cifras son estimaciones y no están confirmadas en la documentación.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cabría en GPUs consumer de gama alta (por ejemplo, RTX 3090/4090 con 24 GB) en fp16, y en GPUs con 8-16 GB usando cuantización.
- Cabe en consumer GPU: previsiblemente sí en fp16 en GPUs de 24 GB y en cuantización en GPUs de 8-12 GB, aunque no hay confirmación oficial.
- Opciones de despliegue: la librería declarada es `transformers`; el repositorio incluye la etiqueta `text-generation-inference` y `endpoints_compatible`, lo que sugiere compatibilidad con TGI y con los endpoints gestionados de Hugging Face. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: latencia de streaming de ~200 ms, reducible a ~100 ms con streaming de entrada, según la model card. No se proporcionan cifras de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible elaborar una comparativa cuantitativa fiable. Como referencia cualitativa, la categoría de Speech-LLM de ~3B parámetros incluye modelos como los de la familia Orpheus (del propio Canopy Labs) y otras alternativas TTS abiertas, pero no hay datos en la documentación para comparar parámetros, contexto, rendimiento o licencia de forma rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thirstysloth/orpheus-3b-0.1-ft | 3.300.867.072 | no disponible | apache-2.0 | Hugging Face |
| canopylabs/orpheus-3b-0.1-ft | no disponible | no disponible | no disponible | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado solo en inglés, el modelo no cubre otros idiomas y puede producir resultados deficientes fuera del inglés.
- Riesgo de alucinación: no aplica de forma directa a la salida de audio, pero el modelo puede generar prosodia o contenido no fiel al texto de entrada; no hay evaluación publicada al respecto.
- Limitaciones de contexto o idioma: solo inglés declarado; la longitud de contexto no está disponible, lo que dificulta planificar entradas largas.
- Restricciones de licencia: la licencia es Apache 2.0, que permite uso comercial, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia de Llama, por lo que conviene revisar las condiciones de la licencia de Llama antes de un uso comercial.
- Caveats para producción: la model card advierte explícitamente contra el uso para suplantación de identidad sin consentimiento, desinformación o engaño (incluidas noticias falsas o llamadas fraudulentas). La clonación de voz zero-shot plantea riesgos de uso indebido que deben mitigarse con controles de consentimiento y verificación.
- Este repositorio concreto (`thirstysloth/orpheus-3b-0.1-ft`) tiene 0 descargas y 0 likes, y no aporta documentación propia más allá de la model card heredada; conviene verificar la integridad de los pesos frente al repositorio original de Canopy Labs antes de usarlo en producción.
- No se dispone de información sobre cuantizaciones oficiales ni sobre el proceso de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/thirstysloth/orpheus-3b-0.1-ft
- Repositorio GitHub de Orpheus TTS: https://github.com/canopyai/Orpheus-TTS
- Blog de lanzamientos de Canopy Labs: https://canopylabs.ai/model-releases
- Notebook de inferencia en Colab: https://colab.research.google.com/drive/1KhXT56UePPUHhqitJNUxq63k-pQomz3N?usp=sharing
- Modelo base en Hugging Face: https://huggingface.co/canopylabs/orpheus-3b-0.1-ft
- Modelo preentrenado en Hugging Face: https://huggingface.co/canopylabs/orpheus-3b-0.1-pretrained
- Modelo Llama base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
