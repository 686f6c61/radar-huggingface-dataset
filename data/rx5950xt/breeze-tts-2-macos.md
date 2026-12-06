# RX5950XT/Breeze-TTS-2-macOS

## Resumen

Breeze-TTS-2-macOS es un repositorio de distribucion de binarios, no un modelo de pesos. Contiene compilaciones del servidor `breeze-server` para macOS, generadas a partir del codigo fuente sin modificar del proyecto upstream HoppouAI/Breeze-TTS-2.cpp (etiqueta v0.1.0). El autor, RX5950XT, lo publica porque el proyecto original solo distribuye binarios para Windows y Linux, dejando sin soporte a los usuarios de macOS.

El paquete resuelve un problema de empaquetado y compilacion cruzada: ofrece ejecutables listos para Apple Silicon (arm64 con Metal y CPU) y para Mac Intel (x64 con CPU y Metal compilado). Los binarios enlazan estaticamente ggml, embeben la biblioteca Metal, estan firmados de forma ad-hoc y requieren macOS 12 o superior. El repositorio lo utiliza el proyecto AxonDeck como runtime local de sintesis de voz en macOS.

Es importante subrayar que este repositorio no incluye los pesos del modelo. Para ejecutar la sintesis de voz es necesario descargar el archivo `breeze-tts-2-q8_0.gguf` desde el repositorio upstream HoppouAI/Breeze-TTS-2.cpp en Hugging Face. El tamano del repositorio es de 0,0 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio distribuye binarios del motor Breeze-TTS-2.cpp, basado en ggml) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos de referencia en formato GGUF q8_0 (archivo `breeze-tts-2-q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (los pesos no se incluyen en este repositorio; se obtienen del upstream) |
| Plataformas objetivo | macOS 12+, arm64 (Apple Silicon) y x64 (Intel) |
| Backends de computo | Metal y CPU (`--cpu`) |
| Dependencias embebidas | ggml (enlazado estatico), biblioteca Metal embebida, cpp-httplib, shine |
| Firma | ad-hoc |

## Arquitectura y entrenamiento

No disponible. Este repositorio no contiene informacion sobre la arquitectura de la red neuronal, el volumen de datos de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO). El contenido se limita a artefactos de compilacion del servidor de inferencia Breeze-TTS-2.cpp, un motor de sintesis de voz escrito en C++ sobre la biblioteca ggml.

La unica innovacion tecnica documentada es de caracter de despliegue: la compilacion estatica de ggml, la incorporacion de la biblioteca Metal dentro del binario y la firma ad-hoc para facilitar la ejecucion en macOS sin dependencias externas. Los binarios fueron generados y probados mediante el flujo de trabajo de GitHub Actions `build-breeze-macos`, que incluye una prueba de humo con generacion real de voz en CPU.

## Capacidades

- Sintesis de texto a voz (pipeline `text-to-speech`) mediante el servidor `breeze-server`.
- Ejecucion local en macOS sobre Apple Silicon con aceleracion Metal y fallback a CPU.
- Ejecucion local en Mac Intel en CPU, con Metal compilado en el binario.
- Servidor HTTP para integracion con aplicaciones cliente (dependencia cpp-httplib).
- Integracion como runtime de voz local en el proyecto AxonDeck.
- No se documentan capacidades de clonacion de voz, control de emocion, multilinguismo ni streaming; no disponible.

## Casos de uso

- Runtime de voz local en aplicaciones de escritorio macOS: el binario `breeze-server` se lanza como proceso local y expone un servidor HTTP que la aplicacion consume para sintetizar voz sin depender de servicios en la nube; es el escenario para el que se creo, segun la model card (AxonDeck).
- Lectura por voz de documentos en Mac Intel: la compilacion x64 permite sintetizar texto en equipos antiguos sin GPU compatible con Metal, usando el modo CPU.
- Asistentes de accesibilidad en Apple Silicon: la version arm64 con Metal reduce la latencia de sintesis en flujos de lectura de pantalla o narracion de contenido.
- Prototipado de interfaces conversacionales: al ejecutarse en local y con licencia Apache-2.0, sirve para experimentar con TTS en entornos de desarrollo sin coste por peticion.
- Integracion en pipelines de CI para macOS: el flujo de GitHub Actions documentado permite recompilar y verificar la generacion de voz de forma automatizada en runners macOS.
- Distribucion empaquetada para equipos de desarrollo: al estar firmado de forma ad-hoc y enlazar ggml estaticamente, simplifica el despliegue en estaciones de trabajo macOS sin gestionar dependencias nativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una prueba de humo con generacion real de voz en CPU, sin metricas de latencia, throughput ni calidad (MOS).

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de un modelo TTS en formato GGUF q8_0, el consumo depende del tamano de pesos del upstream, que no se especifica.
- GPU recomendadas: no disponible. En Apple Silicon se usa el backend Metal del propio SoC; no se documentan GPU discretas.
- Compatibilidad con GPU de consumo: el binario arm64 esta pensado para Apple Silicon (M1 y posteriores, presumiblemente); el x64 funciona en CPU en Mac Intel.
- Sistema operativo: macOS 12 o superior.
- Opciones de despliegue: ejecucion directa del binario `breeze-server` empaquetado en los archivos `.tar.gz`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (TTS local en macOS) ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia de contexto, el propio upstream HoppouAI/Breeze-TTS-2.cpp es la alternativa directa, pero solo publica binarios para Windows y Linux.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; sin descargar `breeze-tts-2-q8_0.gguf` desde el upstream, los binarios no pueden generar voz.
- Los binarios estan firmados de forma ad-hoc, no con un certificado de desarrollador de Apple; Gatekeeper puede requerir autorizacion manual en macOS.
- Solo se distribuyen dos arquitecturas (arm64 y x64); no hay binarios universales ni soporte para otras plataformas.
- No se documentan los idiomas soportados por el modelo TTS subyacente.
- No hay informacion sobre sesgos, riesgo de alucinacion o calidad de sintesis; no disponible.
- La licencia Apache-2.0 se hereda del upstream y cubre el codigo; conviene revisar los avisos de terceros (ggml, cpp-httplib, shine) incluidos en cada archivo comprimido antes de su redistribucion.
- El repositorio registra cero descargas y cero likes, y su fecha de creacion es posterior a la de la consulta; la trazabilidad y el mantenimiento no estan garantizados.
- Depende de la etiqueta v0.1.0 del upstream; futuras versiones del motor requeriran recompilacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RX5950XT/Breeze-TTS-2-macOS
- Upstream del motor (codigo fuente): https://github.com/HoppouAI/Breeze-TTS-2.cpp
- Pesos del modelo en Hugging Face: https://huggingface.co/HoppouAI/Breeze-TTS-2.cpp
- Proyecto AxonDeck: https://github.com/RX5950XT/AxonDeck
- Flujo de compilacion macOS: https://github.com/RX5950XT/AxonDeck/blob/feat/macos-port/.github/workflows/build-breeze-macos.yml
