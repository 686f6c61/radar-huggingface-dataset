# SayWrite/model-mirror

## Resumen

SayWrite/model-mirror no es un modelo entrenado por su autor, sino un repositorio espejo que aloja copias inalteradas de los modelos que la aplicacion de escritorio SayWrite para macOS descarga durante su configuracion inicial. El repositorio agrupa pesos en formato GGUF de la familia Qwen 3.5 (variantes de 2B, 4B y 9B, cuantizadas a Q4_K_M por Unsloth) y conversiones Core ML de dos modelos de reconocimiento de voz: Parakeet TDT 0.6B v2 de NVIDIA y Whisper small.en de OpenAI.

La relevancia de este repositorio no reside en una arquitectura propia, sino en su funcion como mecanismo de distribucion resiliente: SayWrite intenta primero la ubicacion original en Hugging Face y recurre a este espejo en segundo lugar, verificando cada fichero contra un SHA-256 fijado en `SHA256SUMS`, de modo que nunca se utiliza un fichero que difiera del original. Los parametros totales reportados en safetensors (1.881.825.088, aproximadamente 1,88 mil millones) corresponden a una de las piezas alojadas, no a un modelo unico.

El repositorio tiene un tamano de 10,7 GB y una licencia agregada etiquetada como "other" con nombre "multiple", ya que cada componente conserva su licencia original (Apache-2.0 para Qwen 3.5, CC BY 4.0 para Parakeet, MIT para Whisper). No dispone de pipeline declarado ni de idiomas listados, y su uso esta pensado para la aplicacion cliente de SayWrite mas que para inferencia generica directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio espejo multi-modelo; componentes transformer (Qwen 3.5), CTC/TDT (Parakeet) y encoder-decoder (Whisper) |
| Parametros totales | 1.881.825.088 (dato de safetensors; corresponde a una de las piezas, no al conjunto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de Qwen 3.5); cuantizacion Core ML para los modelos de voz |
| Idiomas soportados | no disponible (Whisper small.en esta limitado a ingles) |
| Licencia | multiple (Apache-2.0 para Qwen 3.5, CC BY 4.0 para Parakeet, MIT para Whisper) |
| Formato de pesos | GGUF y Core ML; incluye fichero `SHA256SUMS` para verificacion |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Contiene tres tipos de artefactos: pesos GGUF Q4_K_M de Qwen 3.5 en tamanos 2B, 4B y 9B, producidos por Unsloth a partir de los modelos originales del equipo Qwen (Alibaba Cloud); una conversion Core ML del modelo de reconocimiento de voz Parakeet TDT 0.6B v2 de NVIDIA, realizada por FluidInference; y una conversion Core ML de Whisper small.en de OpenAI, realizada por Argmax, junto con los ficheros de tokenizer del repositorio original de OpenAI.

Cada componente se copia sin modificaciones desde una revision fijada (pinned revision) del repositorio de origen, y la integridad se garantiza mediante sumas SHA-256 recogidas en `SHA256SUMS`. No hay datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion disponible, porque esa informacion pertenece a los modelos originales y no se reproduce aqui.

## Capacidades

- Generacion de texto y asistencia de escritura mediante los pesos Qwen 3.5 (2B, 4B y 9B en Q4_K_M), orientados a la funcion de escritura de la app SayWrite.
- Reconocimiento automatico de voz en ingles con Whisper small.en (conversion Core ML para ejecucion en Apple Silicon).
- Transcripcion de voz con Parakeet TDT 0.6B v2 (NVIDIA), tambien convertido a Core ML.
- Verificacion de integridad de ficheros mediante SHA-256 fijado.
- Ejecucion local en macOS a traves de la aplicacion SayWrite (no se documenta soporte de tool calling, agentes ni modo thinking en este repositorio).
- Capacidades multilingues: no disponibles; Whisper small.en esta restringido a ingles.

## Casos de uso

- Distribucion fiable de pesos en una app de escritorio: SayWrite usa este espejo como fuente secundaria cuando la ubicacion original de Hugging Face falla, garantizando que el fichero descargado coincide con el original gracias a la verificacion SHA-256.
- Asistencia de escritura local en macOS: los GGUF de Qwen 3.5 (2B a 9B) permiten generar y reescribir texto en el dispositivo sin enviar datos a la nube, adecuado para un editor integrado.
- Dictado por voz en ingles: Whisper small.en en Core ML permite transcribir audio en tiempo real en equipos Apple Silicon con latencia baja.
- Transcripcion de reuniones o notas de voz: Parakeet TDT 0.6B v2 ofrece reconocimiento de voz eficiente en Core ML para flujos de productividad en macOS.
- Despliegue offline en entornos con conectividad restringida: al alojar los pesos en un espejo verificado, la app puede completar la instalacion sin depender de un unico punto de fallo.
- Auditoria de cadena de suministro de modelos: el repositorio sirve como referencia para comprobar que los ficheros usados por la aplicacion coinciden byte a byte con las revisiones fijadas de los modelos originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; para los GGUF Q4_K_M de Qwen 3.5, el consumo depende del tamano (2B, 4B o 9B) y del backend de inferencia.
- GPU recomendadas: no disponible; el enfoque del repositorio es la ejecucion local en macOS mediante Core ML y GGUF, no en GPUs de datacenter.
- Compatibilidad con GPU de consumo: los modelos de voz en Core ML estan pensados para Apple Silicon; los GGUF pueden ejecutarse en CPU/GPU consumer segun el backend.
- Opciones de despliegue: aplicacion SayWrite para macOS; los GGUF son compatibles con runners tipo llama.cpp/Ollama, y los artefactos Core ML con Core ML/WhisperKit, aunque no se documenta configuracion en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SayWrite/model-mirror | 1,88 mil millones (pieza reportada); conjunto multi-modelo | no disponible | multiple | Hugging Face (espejo) |
| Qwen 3.5 2B/4B/9B (original) | 2B, 4B, 9B | no disponible | Apache-2.0 | Hugging Face (unsloth/Qwen3.5-*-GGUF) |
| Parakeet TDT 0.6B v2 (original) | 0,6 mil millones | no disponible | CC BY 4.0 | Hugging Face (nvidia/parakeet-tdt-0.6b-v2) |
| Whisper small.en (original) | no disponible | no disponible | MIT | Hugging Face (openai/whisper-small.en) |

## Limitaciones y advertencias

- No es un modelo entrenado por SayWrite: no debe evaluarse como un modelo unico, sino como un contenedor de artefactos de terceros.
- Los parametros totales reportados (1.881.825.088) corresponden a una de las piezas y no representan el conjunto del repositorio.
- La licencia es "multiple": el uso comercial exige revisar cada licencia original (Apache-2.0, CC BY 4.0 y MIT) y cumplir sus condiciones de atribucion.
- Whisper small.en esta limitado al ingles; no se documentan capacidades multilingues.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto de los modelos subyacentes en este repositorio.
- El repositorio depende de la aplicacion SayWrite para su uso previsto; no se garantiza soporte para otros pipelines.
- SayWrite declara no estar afiliado ni respaldado por los creadores originales de los modelos.

## Enlaces

- Repositorio espejo: https://huggingface.co/SayWrite/model-mirror
- Fichero de licencias: https://huggingface.co/WhiskerWrite/model-mirror/blob/main/LICENSES.md
- Qwen 3.5 2B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Qwen 3.5 4B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Qwen 3.5 9B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Parakeet TDT 0.6B v2 (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Parakeet TDT 0.6B v2 Core ML (FluidInference): https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v2-coreml
- WhisperKit Core ML (Argmax): https://huggingface.co/argmaxinc/whisperkit-coreml
- Whisper small.en (OpenAI): https://huggingface.co/openai/whisper-small.en
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
