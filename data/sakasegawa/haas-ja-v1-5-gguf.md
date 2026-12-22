# sakasegawa/Haas-ja-v1.5-GGUF

## Resumen

Haas-ja-v1.5-GGUF es la distribucion cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) Haas-ja-v1.5, desarrollado por Third Intelligence y empaquetado por el usuario sakasegawa para su uso con el runtime speech.cpp. Se trata de un reconocedor de japones basado en arquitectura FastConformer con decodificador TDT (Token-and-Duration Transducer), cuya red de prediccion incorpora capas Kimi Delta Attention. El modelo completo cuenta con aproximadamente 628,6 millones de parametros y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que el paquete GGUF no es compatible con llama.cpp, Ollama ni LM Studio: utiliza el layout propio de speech.cpp (version 0.20.0 o superior), lo que lo convierte en un runtime especializado para inferencia de voz en local, con soporte para Metal en macOS, Vulkan en Windows y Linux, y ejecucion en CPU. Ofrece modos de transcripcion literal o intencional, seguimiento de un hablante concreto mediante huella vocal y transcripcion en streaming.

El modelo esta orientado exclusivamente al idioma japones y su caso de uso principal es la transcripcion de audio en entornos locales sin depender de servicios en la nube, con tamanos de archivo que van desde 0,38 GB (Q4_K) hasta 1,26 GB (F16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT y capas Kimi Delta Attention en la red de prediccion |
| Parametros totales | 628.644.816 (aproximadamente 629M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; se recomienda VAD para grabaciones superiores a 30 s) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout propio de speech.cpp, no compatible con llama.cpp) |
| Tamano del repo | 3,3 GB |
| Runtime requerido | speech.cpp 0.20.0 o superior |
| Modelo base | third-intelligence/Haas-ja-v1.5 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura FastConformer, un encoder de tipo Conformer con subsampling que reduce la longitud de la secuencia de audio antes de procesarla. Sobre el encoder se situa un decodificador TDT (Token-and-Duration Transducer), que predice tanto el token como su duracion, lo que permite decodificacion no autoregresiva por bloques y un control mas fino de la alineacion temporal. La innovacion tecnica destacable es que la red de prediccion del decodificador TDT esta compuesta por capas Kimi Delta Attention, un mecanismo de atencion lineal que reduce el coste computacional frente a la atencion cuadratica clasica.

El paquete incluye en un unico archivo GGUF el frontend de audio, el encoder, la red de hablante (speaker network), la red de prediccion, el joint y el vocabulario. La decodificacion es greedy, siguiendo el esquema de Haas-ASR. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. En los archivos Q6_K, Q5_K y Q4_K, las matrices de la red de prediccion y dos del joint se almacenan en Q8_0 porque sus filas no son bloques completos de 256 valores; la red de hablante se mantiene en F16 en todas las cuantizaciones.

## Capacidades

- Reconocimiento automatico del habla en japones con decodificacion greedy.
- Modo de transcripcion literal (`verbatim`, por defecto), que incluye muletillas y reinicios.
- Modo de transcripcion intencional (`intended`), que elimina muletillas y reinicios para reflejar lo que el hablante queria decir.
- Seguimiento de un hablante concreto (focus mode) mediante huella vocal generada a partir de una grabacion de 0,5 a 60 segundos.
- Transcripcion en streaming con chunks de 80 o 160 ms y contexto derecho configurable (640 ms por defecto).
- Deteccion de actividad de voz (VAD) mediante integracion con Silero VAD para grabaciones largas.
- API HTTP y servidor integrado a traves de `speech serve`.
- Ejecucion en macOS con Metal, en Windows y Linux con Vulkan, y en CPU.
- No soporta tool calling, generacion de texto, vision ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones en japones: el modelo puede procesar grabaciones largas combinando `--vad silero-vad` para segmentar por regiones de habla y el modo `--transcript-mode intended` para obtener actas limpias sin muletillas.
- Subtitulado en tiempo real: gracias al streaming con chunks de 80 o 160 ms y contexto derecho de 640 ms, puede alimentar un pipeline de subtitulos en directo para contenido en japones.
- Identificacion y seguimiento de un hablante en grabaciones: el focus mode permite generar una huella vocal de una persona concreta y filtrar su voz en reuniones o entrevistas multiparticipante.
- Transcripcion local en dispositivos sin GPU dedicada: las cuantizaciones Q4_K (0,38 GB) y Q5_K (0,46 GB) permiten ejecutar el modelo en CPU, adecuado para portatiles o entornos con recursos limitados.
- Integracion en servidores de transcripcion bajo demanda: `speech serve haas-ja-v1.5 --open` expone una API HTTP que puede consumirse desde aplicaciones web o microservicios para transcribir audio enviado por clientes.
- Procesamiento de audio en entornos con requisitos de privacidad: al ejecutarse completamente en local con speech.cpp, los datos de voz no salen del dispositivo, lo que encaja en sectores con normativas estrictas de proteccion de datos.
- Analisis de llamadas o atencion al cliente en japones: el modo intencional y la capacidad de streaming permiten transcribir conversaciones telefonicas y extraer el contenido relevante sin ruido conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del archivo GGUF sirve como referencia aproximada (F16: 1,26 GB; Q8_0: 0,68 GB; Q6_K: 0,54 GB; Q5_K: 0,46 GB; Q4_K: 0,38 GB).
- GPU recomendadas: no se especifican modelos concretos; el runtime soporta Metal (macOS) y Vulkan (Windows y Linux), por lo que cualquier GPU compatible con estas APIs es apta.
- Cabe en GPU consumer: si, dado que el modelo completo en F16 ocupa 1,26 GB y las cuantizaciones reducen el peso hasta 0,38 GB.
- Opciones de despliegue: exclusivamente speech.cpp 0.20.0 o superior (CLI `speech asr`, servidor `speech serve`, API C). No es compatible con llama.cpp, Ollama, LM Studio, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada para realizar una comparativa rigurosa. Los modelos comparables serian otros reconocedores ASR en japones basados en FastConformer o Whisper, pero no se han facilitado sus datos.

| Modelo | Parametros | Contexto | Licencia | Runtime |
|---|---|---|---|---|
| Haas-ja-v1.5-GGUF | 629M | no disponible | Apache 2.0 | speech.cpp |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo reconoce japones; no soporta otros idiomas.
- Los archivos GGUF usan el layout propio de speech.cpp y no pueden cargarse en llama.cpp, Ollama, LM Studio ni otras herramientas que leen GGUF estandar.
- Requiere speech.cpp 0.20.0 o superior; versiones anteriores no son compatibles.
- Para grabaciones de mas de aproximadamente 30 segundos se recomienda usar VAD (`--vad silero-vad`) para segmentar por regiones de habla.
- El modo `verbatim` incluye muletillas y reinicios; para transcripciones limpias debe usarse `--transcript-mode intended`.
- No se han publicado datos de benchmarks, por lo que no es posible evaluar su precision frente a alternativas con cifras verificables.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Third Intelligence y se desconoce si existen restricciones adicionales en el modelo original.
- El campo `language` de una peticion solo se valida contra el idioma soportado; no hay soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/sakasegawa/Haas-ja-v1.5-GGUF
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Repositorio speech.cpp: https://github.com/nyosegawa/speech.cpp
- Documentacion de Haas en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/haas.md
- Documentacion de CLI: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentacion del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Instalacion de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
