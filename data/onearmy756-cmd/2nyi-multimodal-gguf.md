# onearmy756-cmd/2nyi-multimodal-GGUF

## Resumen

2nyi-multimodal-GGUF es un repositorio de pesos en formato GGUF publicado por el usuario onearmy756-cmd que agrupa varios modelos multimodales destinados a un motor propio denominado `nyi-server`. No se trata de un modelo unico, sino de un paquete de artefactos: dos modelos de vision-lenguaje (SmolVLM-256M-Instruct y Qwen2-VL-2B-Instruct), un modelo de reconocimiento de voz (Whisper small), un modelo de sintesis de voz (Kokoro-82M) y un modelo de embeddings (bge-small-en-v1.5). Todos ellos se distribuyen en cuantizaciones GGUF y se acompanan de ficheros mmproj para las partes de vision y audio.

El repositorio tiene un tamano de 2,8 GB y declara 153.580.800 parametros en los metadatos del Hub, cifra que corresponde al modelo de mayor tamano del conjunto (Qwen2-VL-2B en Q4_K_M) y no al total agregado de todos los pesos. La licencia es Apache 2.0 y las etiquetas incluyen vision, asr, tts, embeddings y swahili, aunque la model card no detalla el soporte real de idiomas.

Su relevancia es practica: ofrece un conjunto coherente de modelos pequenos cuantizados para desplegar una pila multimodal completa (chat con imagenes, transcripcion, sintesis de voz y busqueda semantica) en una maquina de 15 GB de RAM, con carga y descarga bajo demanda de los modelos pequenos. No obstante, el motor `nyi-server` que los consume es privado y requiere token de acceso, por lo que el repositorio por si solo no es autosuficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos: VLM (SmolVLM-256M, Qwen2-VL-2B), ASR (Whisper small), TTS (Kokoro-82M), embeddings (bge-small-en-v1.5) |
| Parametros totales | 153.580.800 (metadatos del Hub; corresponde al mayor componente, no al agregado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, F32, q8_0 (segun componente) |
| Idiomas soportados | no disponible (etiqueta `swahili` en los tags, sin detalle en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para vision y audio) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor, sino pesos ya existentes de terceros convertidos a GGUF y empaquetados para su uso con el motor `nyi-server`. Los componentes son: SmolVLM-256M-Instruct en Q8_0 (0,5 GB) y Qwen2-VL-2B-Instruct en Q4_K_M (2,5 GB) para chat con imagenes; Whisper small en GGUF (0,5 GB) para reconocimiento de voz; Kokoro-82M en F32 (0,4 GB) para sintesis de voz; y bge-small-en-v1.5 en q8_0 (0,03 GB) para embeddings.

La model card no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO). La unica indicacion tecnica relevante es operativa: SmolVLM requiere una plantilla de chat externa (`tools/templates/smolvlm.jinja`) porque la incluida en el GGUF elimina el token de imagen y el modelo responde con una sola palabra. El motor arranca los modelos pequenos bajo demanda y los detiene tras 60 segundos de inactividad, lo que permite ejecutar gpt-oss-20b junto a ellos de forma secuencial en una maquina de 15 GB.

## Capacidades

- Chat con imagenes mediante dos alternativas de distinto coste: SmolVLM-256M para respuestas rapidas y Qwen2-VL-2B para mayor calidad.
- Reconocimiento automatico de voz (speech-to-text) con Whisper small.
- Sintesis de voz (text-to-speech) con Kokoro-82M.
- Generacion de embeddings de texto con bge-small-en-v1.5, orientada a busqueda semantica y recuperacion.
- Integracion en una unica interfaz web servida por `nyi-server` en el puerto 12000.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card solo etiqueta `swahili` sin especificar cobertura.

## Casos de uso

- Asistente visual para soporte tecnico: se enviaria una captura de pantalla o foto de un producto y Qwen2-VL-2B generaria una descripcion o diagnostico, con SmolVLM-256M como primera pasada para descartar consultas triviales.
- Transcripcion de reuniones o notas de voz: Whisper small convierte audio en texto y el resultado se indexa con bge-small-en-v1.5 para busqueda posterior por similitud semantica.
- Accesibilidad y lectura en voz alta: Kokoro-82M sintetiza respuestas de texto a audio, util en interfaces donde el usuario no puede leer la pantalla.
- Busqueda semantica sobre documentacion interna: los embeddings de bge-small-en-v1.5 permiten construir un indice vectorial pequeno (0,03 GB de pesos) desplegable en el mismo servidor que el resto de la pila.
- Prototipado de agentes multimodales en local: al cargar y descargar modelos bajo demanda, un equipo puede probar flujos de voz a texto, texto a voz y vision en una maquina de 15 GB sin depender de APIs externas.
- Clasificacion y etiquetado de imagenes por lotes: Qwen2-VL-2B en Q4_K_M (2,5 GB) es lo bastante pequeno para ejecutarse en GPU de consumo y procesar catalogos de imagenes con prompts de descripcion estructurada.
- Demo educativa de pipeline multimodal completo: el script `run-all.sh` levanta chat, vision, ASR y TTS tras una sola interfaz, adecuado para talleres y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluacion de ASR (WER) o TTS (MOS) para ninguno de los componentes.

## Requisitos de hardware

- VRAM estimada: el conjunto completo de este repositorio ocupa 2,8 GB en disco; Qwen2-VL-2B en Q4_K_M ronda los 2,5 GB de pesos y necesita espacio adicional para el contexto y la proyeccion visual (mmproj). SmolVLM, Whisper small, Kokoro y bge-small suman aproximadamente 1,4 GB.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM es suficiente para el componente de vision mas grande; para ejecutar en paralelo con el modelo de texto gpt-oss-20b (11,7 GB) se requiere una GPU de 24 GB o mas (RTX 3090, RTX 4090, A100, H100).
- GPU de consumo: si, el conjunto cabe en tarjetas de 6-8 GB (RTX 3060, RTX 4060, RTX 2070) y, con carga secuencial, en equipos de 15 GB de RAM sin GPU dedicada.
- Opciones de despliegue: el autor indica `nyi-server` (codigo privado, requiere token) y `run-all.sh`; al ser GGUF, los componentes son compatibles en principio con llama.cpp y Ollama, aunque la model card no documenta esas rutas. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: no disponible. La unica referencia es el apagado automatico tras 60 segundos de inactividad de los modelos pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2nyi-multimodal-GGUF (conjunto) | 153,6 M en el mayor componente | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos GGUF |
| SmolVLM-256M-Instruct | 256 M | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF incluido aqui |
| Qwen2-VL-2B-Instruct | 2 B | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF incluido aqui |
| Whisper small | 244 M | no aplica | no disponible | MIT (modelo original) | Hugging Face, GGUF incluido aqui |

La comparativa se limita a los propios componentes, ya que el repositorio no define un modelo unico frente al que medirse y no hay datos de rendimiento publicados.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: depende de `nyi-server`, cuyo codigo es privado y exige un token de acceso, lo que impide reproducir el despliegue sin autorizacion del autor.
- Los metadatos de parametros (153.580.800) no representan el total del conjunto; tomarlos como cifra global induce a error.
- La plantilla de chat por defecto de SmolVLM en el GGUF esta rota: sin `tools/templates/smolvlm.jinja` el modelo responde con una sola palabra.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluacion de calidad; al tratarse de pesos de terceros reempaquetados, heredan las limitaciones de los modelos originales.
- El soporte de idiomas no esta documentado; la etiqueta `swahili` no viene acompanada de datos de cobertura ni de evaluacion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero no cubre el motor privado necesario para ejecutarlos.
- Los modelos de 256M y 82M tienen capacidad muy limitada para tareas complejas; no son adecuados como sustituto de modelos de mayor tamano en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onearmy756-cmd/2nyi-multimodal-GGUF
- Motor privado referenciado en la model card: https://huggingface.co/onearmy756-cmd/2nyi-engine
- SmolVLM-256M-Instruct (modelo original): https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
- Qwen2-VL-2B-Instruct (modelo original): https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Whisper small (modelo original): https://huggingface.co/openai/whisper-small
- Kokoro-82M (modelo original): https://huggingface.co/hexgrad/Kokoro-82M
- bge-small-en-v1.5 (modelo original): https://huggingface.co/BAAI/bge-small-en-v1.5
