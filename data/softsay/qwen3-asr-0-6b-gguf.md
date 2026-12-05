# softsay/Qwen3-ASR-0.6B-gguf

## Resumen

Qwen3-ASR-0.6B-gguf es una conversión a formato GGUF del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Esta versión concreta la publica el usuario softsay como parte de la infraestructura del producto SoftSay, una aplicación de transcripción para Macs con Apple Silicon, y corresponde al modelo que dicha aplicación descarga cuando el usuario selecciona el nivel "Balanced" en sus ajustes.

El modelo original es un sistema de ASR de aproximadamente 782 millones de parámetros (según los pesos en safetensors), pensado para transcripción de audio a texto con soporte conversacional. Esta conversión no reentrena ni ajusta los pesos: únicamente transforma los pesos originales al formato GGUF y los cuantiza a Q8_0, lo que reduce el peso del fichero a unos 850 MB y facilita su ejecución en hardware de consumo, en particular en equipos Apple Silicon mediante la librería transcribe.cpp.

Su relevancia práctica radica en que ofrece una vía sencilla de ejecutar un modelo ASR moderno y de licencia Apache 2.0 en local, sin depender de servicios en la nube, con un tamaño manejable y una integración directa en una aplicación de escritorio de transcripción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR; arquitectura interna no detallada en la información proporcionada) |
| Parámetros totales | 782.452.240 (pesos safetensors del modelo base) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (única cuantización publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Qwen3-ASR-0.6B-Q8_0.gguf`, 850.423.584 bytes) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Qwen3-ASR-0.6B en la información proporcionada. Por la naturaleza de la tarea (reconocimiento automático del habla) y el tamaño de parámetros, se trata de un modelo especializado en conversión de audio a texto, pero no se documentan aquí ni el tipo de encoder acústico, ni el decoder, ni la composición del dataset de entrenamiento, ni si hubo etapas de RLHF o DPO.

Lo que sí se documenta es el proceso de esta conversión concreta: softsay tomó los pesos originales del commit `5eb144179a02acc5e5ba31e748d22b0cf3e303b0` del repositorio Qwen/Qwen3-ASR-0.6B, los convirtió a GGUF y los cuantizó a Q8_0 sin reentrenamiento ni ajuste fino. El resultado es un único fichero de 850.423.584 bytes con hash SHA-256 `020c15e84c5559f9c0f9799f78637963d329d67e72ae33479aa904fddb4af7be`, ejecutable con la librería transcribe.cpp.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto), tarea principal del modelo.
- Modo conversacional, según la etiqueta `conversational` del repositorio.
- Ejecución local en Apple Silicon mediante transcribe.cpp, integrada en la aplicación SoftSay.
- Cuantización Q8_0 que preserva en gran medida la precisión del modelo original con un tamaño de fichero reducido.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede convertir el audio de una reunión en texto sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad y para su ejecución en un Mac con Apple Silicon.
- Dictado por voz en aplicaciones de escritorio: al integrarse mediante transcribe.cpp, puede alimentar funciones de dictado en editores de texto o herramientas de productividad, con una latencia baja al ejecutarse en el propio equipo.
- Generación de subtítulos para vídeo: la transcripción automática del audio permite producir pistas de subtítulos para contenido pregrabado, con un coste marginal nulo una vez descargado el modelo.
- Actas y notas de entrevistas: investigadores y periodistas pueden transcribir entrevistas largas en local, manteniendo la confidencialidad de las fuentes y evitando cuotas de servicios en la nube.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en entornos donde no se quiere depender de una API externa.
- Procesamiento por lotes de archivos de audio: al ser un fichero GGUF único y ligero, puede desplegarse en pipelines que transcriban grandes volúmenes de grabaciones en máquinas de sobremesa o portátiles.
- Integración en productos de terceros: al estar bajo Apache 2.0, puede incorporarse en aplicaciones comerciales de transcripción sin obligaciones de apertura del código propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q8_0 ocupa unos 850 MB, por lo que la inferencia requiere del orden de 1 a 2 GB de memoria disponible, dependiendo de la implementación y del audio procesado.
- GPU recomendadas: no se especifican; el caso de uso documentado es Apple Silicon (Macs con chip M-series) mediante transcribe.cpp.
- ¿Cabe en GPU de consumo? Sí, por tamaño (menos de 1 GB de pesos) cabría en cualquier GPU de consumo moderna, aunque no se documenta soporte CUDA específico en esta conversión.
- Opciones de despliegue: transcribe.cpp (librería indicada en el repositorio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI para este modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-gguf (esta ficha) | 782 M | no disponible | Apache 2.0 | GGUF Q8_0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B (original) | 782 M | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Whisper (variantes pequeñas) | no disponible en esta búsqueda | no disponible | MIT | varios | Hugging Face / OpenAI |
| Otros modelos ASR ligeros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación detallada con alternativas de la misma categoría no está disponible en la información proporcionada; los datos de Whisper y otros modelos ASR ligeros no se han verificado en esta búsqueda y no deben tomarse como cifras contrastadas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser una conversión sin ajuste, hereda los sesgos del Qwen3-ASR-0.6B original.
- Riesgo de alucinación en la transcripción: como todo modelo ASR, puede generar texto plausible que no corresponde al audio, especialmente con ruido de fondo o acentos no representados en el entrenamiento.
- Cobertura de idiomas no documentada en esta ficha; conviene verificar el comportamiento en castellano antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero es recomendable revisar los ficheros `LICENSE` y `NOTICE` del repositorio por si el modelo base añade condiciones adicionales.
- Esta conversión concreta la mantiene un tercero (softsay) y no el equipo Qwen; la actualización y el soporte dependen del autor de la conversión.
- Solo se publica la cuantización Q8_0; no hay variantes Q4, Q5 ni de menor tamaño para equipos con menos memoria.
- La librería de ejecución indicada es transcribe.cpp, menos extendida que llama.cpp u otras alternativas, lo que puede limitar la integración en pipelines existentes.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/softsay/Qwen3-ASR-0.6B-gguf
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Producto SoftSay (autor de la conversión): https://softsay.ai
- Librería transcribe.cpp: no disponible en la información proporcionada
