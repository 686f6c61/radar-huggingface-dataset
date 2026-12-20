# norfila/voicenotes-models

## Resumen

`norfila/voicenotes-models` no es un modelo entrenado, sino un repositorio espejo que agrupa copias sin modificar de los modelos on-device que descarga la aplicacion Android VoiceNotes. El repositorio contiene un conjunto heterogeneo de artefactos: deteccion de actividad de voz (Silero VAD v5.1.2), cuatro variantes cuantizadas de Whisper en formato GGML (tiny, base, small y large-v3-turbo), Parakeet TDT 0.6B v3 en GGML q8_0 y tres ficheros LiteRT-LM con Gemma 4 E2B y E4B instruction-tuned.

El proposito del repositorio es la reproducibilidad: cada fichero es identico byte a byte al original publicado por su autor, y la model card documenta el SHA-256 de cada uno para que la aplicacion verifique las descargas. El tamano total del repositorio es de 11,0 GB y la licencia es mixta, ya que cada artefacto conserva la licencia de su proyecto de origen (MIT, CC-BY-4.0 y Apache-2.0).

Es relevante para desarrolladores que necesiten un punto de descarga estable y verificado de este stack concreto de reconocimiento de voz y modelos de lenguaje on-device, especialmente en entornos Android con aceleracion LiteRT-LM, aunque no aporta ninguna innovacion tecnica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo unico: incluye VAD (Silero), ASR encoder-decoder (Whisper), ASR TDT (Parakeet) y LLM (Gemma 4) |
| Parametros totales | No disponible de forma agregada; Parakeet TDT 0.6B v3 declara 0,6B; Whisper tiny/base/small/large-v3-turbo y Gemma 4 E2B/E4B segun nomenclatura de sus autores |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q5_1 (Whisper tiny, base, small), q5_0 (Whisper large-v3-turbo), q8_0 (Parakeet TDT 0.6B v3), LiteRT-LM (Gemma 4 E2B/E4B) |
| Idiomas soportados | No disponible en la model card del espejo |
| Licencia | Mixta: MIT (Silero VAD, Whisper), CC-BY-4.0 (Parakeet TDT 0.6B v3), Apache-2.0 (Gemma 4) |
| Formato de pesos | GGML (`.bin`) para VAD, Whisper y Parakeet; LiteRT-LM (`.litertlm`) para Gemma 4 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los artefactos proceden de proyectos externos: Silero VAD v5.1.2 convertido a GGML por ggml-org; Whisper de OpenAI convertido y cuantizado a GGML por whisper.cpp; Parakeet TDT 0.6B v3 de NVIDIA convertido a GGML y cuantizado a q8_0 por ggml-org; y Gemma 4 E2B/E4B de Google DeepMind convertido a LiteRT-LM por la comunidad LiteRT. La model card indica que los dos ficheros Gemma sin sufijo de Tensor G5 corresponden a versiones publicadas antes de que el upstream las reemplazase el 2026-12-14, y que las versiones nuevas no estan replicadas.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO en la informacion disponible. Tampoco se describen innovaciones tecnicas propias del repositorio: el valor anadido es la fijacion de versiones mediante SHA-256.

## Capacidades

- Deteccion de actividad de voz (VAD) con Silero VAD v5.1.2 para segmentar audio antes de la transcripcion.
- Reconocimiento automatico del habla (ASR) con cuatro tamanos de Whisper (tiny, base, small, large-v3-turbo) y con Parakeet TDT 0.6B v3.
- Generacion de texto y razonamiento con Gemma 4 E2B y E4B instruction-tuned en formato LiteRT-LM, pensado para ejecucion on-device.
- Variante especifica de Gemma 4 E2B compilada para Google Tensor G5.
- Integracion en aplicaciones Android mediante LiteRT-LM y whisper.cpp/ggml.
- No se documenta soporte de tool calling, agentes, vision, audio nativo en Gemma ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Transcripcion de notas de voz en Android: la aplicacion combina Silero VAD para detectar fragmentos de voz y Whisper (tiny/base/small) o Parakeet para transcribir, eligiendo el tamano segun el dispositivo.
- Dictado offline en movil: Whisper tiny q5_1 y base q5_1 caben en dispositivos de gama media y permiten transcripcion sin conexion.
- Resumen y limpieza de transcripciones: Gemma 4 E2B/E4B en LiteRT-LM puede postprocesar el texto ASR (puntuacion, resumen, extraccion de tareas) en el propio dispositivo.
- Verificacion de integridad en pipelines de distribucion: los SHA-256 documentados permiten a un cliente Android o a un script de CI comprobar que las descargas coinciden con los ficheros probados.
- Investigacion en ASR comparado: el repositorio reune en un solo lugar Whisper en varios tamanos y Parakeet TDT 0.6B v3 en GGML, util para comparar latencia y precision en el mismo dispositivo.
- Prototipado de asistentes de voz on-device: la combinacion VAD + ASR + LLM LiteRT-LM cubre el ciclo completo sin salir del terminal.
- Archivado reproducible: equipos que necesiten fijar exactamente las versiones de modelo usadas en una release de su app pueden apuntar a este espejo en lugar de depender del upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 11,0 GB en disco.
- Whisper tiny q5_1 y base q5_1 estan pensados para ejecucion en CPU movil; Whisper small q5_1 y large-v3-turbo q5_0 requieren mas memoria y son mas adecuados para dispositivos de gama alta o con aceleracion.
- Parakeet TDT 0.6B v3 en q8_0 ronda el orden de 0,6 GB de pesos, apto para moviles modernos.
- Gemma 4 E2B y E4B en LiteRT-LM estan disenados para ejecucion on-device; la variante Tensor G5 esta compilada especificamente para ese SoC.
- No se proporcionan cifras de VRAM, GPU recomendadas, latencia ni throughput en la informacion disponible.
- Opciones de despliegue: whisper.cpp y ggml para los ficheros `.bin`; LiteRT-LM para los `.litertlm`. No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp para estos artefactos concretos.

## Comparativa con modelos similares

| Aspecto | norfila/voicenotes-models | ggerganov/whisper.cpp | ggml-org/parakeet-GGUF | litert-community (Gemma 4) |
|---|---|---|---|---|
| Naturaleza | Espejo agregado de varios modelos | Repositorio upstream de Whisper GGML | Repositorio upstream de Parakeet GGML | Repositorio upstream de Gemma LiteRT-LM |
| Contenido | VAD + Whisper + Parakeet + Gemma 4 | Whisper en varios tamanos y cuantizaciones | Parakeet TDT 0.6B v3 | Gemma 4 E2B/E4B |
| Licencia | Mixta (MIT, CC-BY-4.0, Apache-2.0) | MIT | CC-BY-4.0 | Apache-2.0 |
| Mantenimiento | Espejo puntual, sin cambios propios | Activo | Activo | Activo |
| Valor anadido | Fijacion por SHA-256 para una app concreta | Upstream | Upstream | Upstream |

## Limitaciones y advertencias

- No es un modelo propio: cualquier correccion, mejora o soporte debe buscarse en los proyectos upstream, no en este repositorio.
- La licencia es mixta; cada fichero queda sujeto a su licencia original. Parakeet TDT 0.6B v3 exige atribucion (CC-BY-4.0), por lo que su uso comercial requiere cumplir con esa condicion.
- Los dos ficheros Gemma sin sufijo Tensor G5 corresponden a versiones antiguas reemplazadas upstream el 2026-12-14; pueden contener errores ya corregidos en las versiones nuevas.
- La model card no documenta idiomas soportados, contexto, ni evaluaciones de calidad; no hay garantia de rendimiento mas alla de lo que declaren los proyectos originales.
- Los modelos se distribuyen sin garantia ("come with no warranty"), segun la propia model card.
- El repositorio tiene muy poca traccion (12 descargas, 0 likes) y no se indica mantenimiento continuo; conviene verificar los SHA-256 antes de usarlo en produccion.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; aplican los riesgos conocidos de Whisper, Parakeet y Gemma 4 segun sus respectivas documentaciones.

## Enlaces

- Repositorio: https://huggingface.co/norfila/voicenotes-models
- Silero VAD (GGML): https://huggingface.co/ggml-org/whisper-vad
- Silero VAD (codigo): https://github.com/snakers4/silero-vad
- Whisper GGML: https://huggingface.co/ggerganov/whisper.cpp
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- OpenAI Whisper: https://github.com/openai/whisper
- Parakeet TDT 0.6B v3 (GGML): https://huggingface.co/ggml-org/parakeet-GGUF
- Parakeet TDT 0.6B v3 (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Gemma 4 E2B LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Gemma 4 E4B LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
