# YTan2000/NemoChonk-Nano-95B-A7B-TQ

## Resumen

NemoChonk-Nano-95B-A7B-TQ es una version cuantizada y comprimida del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario YTan2000. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 7B parametros activos por token (segun la nomenclatura A7B), orientado a generacion de texto conversacional.

El modelo esta empaquetado en un unico fichero GGUF de 38,0 GB (35,4 GiB) con tipos de tensor propietarios TurboQuant, disenado para ejecutarse en una sola GPU NVIDIA de consumo mediante el runtime tqLLM (version 3.6.0 o superior) en Linux. No es compatible con llama.cpp estandar, Ollama ni LM Studio.

Su relevancia radica en que permite ejecutar un modelo MoE de ~95B parametros totales en hardware de gama alta de consumo (probado en una RTX 3090 con limite de VRAM de 8 y 10 GB, con contexto de 32K), a costa de una compresion que puede alterar las respuestas respecto al modelo original. La licencia es la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles internos no disponibles) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (segun nomenclatura A7B; cifra exacta no disponible) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo; maximo no confirmado) |
| Tipos de cuantizacion | TurboQuant (tipos de tensor propietarios de tqLLM); un unico fichero TQ_Compact |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (con tipos de tensor TurboQuant, requiere tqLLM) |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de Mistral con 95.192.439.439 parametros totales y aproximadamente 7B activos por token. La model card de esta version cuantizada no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es la compresion mediante TurboQuant, un esquema de cuantizacion propietario implementado en el runtime tqLLM. El fichero resultante ocupa 38,0 GB (35,4 GiB) y permite limitar el uso de VRAM con el parametro `--vram-budget`, dejando en RAM del sistema las partes que no caben en la GPU. La model card indica explicitamente que no se incluye MTP drafting (decodificacion especulativa con Multi-Token Prediction) y que el servidor atiende una peticion cada vez con este modelo.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Entrada solo de texto: la model card indica "Text only".
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, aunque no se documentan de forma especifica en esta version.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en los metadatos).
- API compatible con OpenAI Chat en `http://localhost:8080/v1` mediante `tqserve`.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo es solo texto.

## Casos de uso

- Inferencia local en una GPU de consumo: ejecutar un MoE de ~95B parametros totales en una RTX 3090 con `--vram-budget` de 8-10 GB y contexto de 32K, usando tqLLM como runtime.
- Asistente conversacional self-hosted: desplegar `tqserve` en un equipo Linux con GPU NVIDIA y exponer la API OpenAI-compatible para integrarla en aplicaciones de chat existentes sin cambiar el codigo cliente.
- Prototipado de aplicaciones con contexto largo: aprovechar la ventana de 32K tokens para tareas de resumen de documentos extensos o analisis de conversaciones largas en entornos de desarrollo con un solo equipo.
- Evaluacion comparativa de cuantizacion: usar esta version TQ_Compact frente al modelo original `NemoChonk-Nano-95B-A7B-Preview` para medir el impacto de la compresion TurboQuant en calidad de respuesta.
- Entornos con VRAM limitada y RAM abundante: el modo `--vram-budget` permite ejecutar el modelo cuando la GPU no puede alojarlo completo, descargando el exceso a memoria del sistema.
- Procesamiento por lotes de baja concurrencia: el servidor atiende una peticion a la vez, adecuado para tareas secuenciales de generacion de texto donde no se requiere alto throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 38,0 GB (35,4 GiB); con `--vram-budget` se ha probado en 8 GB y 10 GB de VRAM, dejando el resto en RAM del sistema.
- GPU recomendadas: NVIDIA RTX 3090 (unica GPU en la que el autor declara haberlo probado). Para alojar el modelo completo en VRAM harian falta GPUs de 40-48 GB o superiores (A100 40/80 GB, H100), aunque no se documenta.
- Cabe en GPU de consumo: si, en RTX 3090 con limite de VRAM de 8-10 GB y contexto de 32K, segun las pruebas del autor.
- Opciones de despliegue: exclusivamente tqLLM 3.6.0 o superior (`tqserve`) en Linux con GPU NVIDIA. No es compatible con llama.cpp estandar, Ollama ni LM Studio.
- Instalacion: `curl -fsSL https://tqllm.com/install.sh | bash`, `pip install -U tqllm` o `docker pull ytan2000/tqllm:latest`.
- Latencia y throughput: no disponibles. El servidor atiende una peticion cada vez con este modelo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Formato / runtime | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-TQ (este) | 95.192.439.439 | ~7B | 32K (usado en ejemplos) | GGUF TurboQuant / tqLLM | Mistral 5 Ecosystem Open-Weight |
| NemoChonk-Nano-95B-A7B-Preview (original) | 95.192.439.439 | ~7B | no disponible | pesos originales de Mistral | Mistral 5 Ecosystem Open-Weight |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada. La unica comparativa documentada es frente al modelo original de Mistral, del que esta version es una cuantizacion comprimida: el autor recomienda usar el original si cabe en el hardware, ya que la compresion puede alterar las respuestas.

## Limitaciones y advertencias

- La compresion TurboQuant puede producir respuestas distintas a las del modelo original; la model card lo advierte explicitamente.
- Requiere tqLLM 3.6.0 o superior en Linux con GPU NVIDIA; no funciona en llama.cpp estandar, Ollama ni LM Studio.
- El servidor atiende una sola peticion a la vez, lo que limita el throughput en produccion.
- No incluye MTP drafting, por lo que no hay decodificacion especulativa en esta version.
- Entrada solo de texto; sin capacidades de vision ni audio.
- Idiomas soportados no declarados en los metadatos.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible, aunque son inherentes a los modelos de lenguaje.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License; hay que leerla antes de cualquier uso comercial.
- Solo hay pruebas publicadas en una RTX 3090 con Linux; el rendimiento en otras GPU no esta verificado.
- El modelo tiene 358 descargas y 0 likes en el Hub, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/NemoChonk-Nano-95B-A7B-TQ
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime tqLLM: https://github.com/turbo-tan/tqllm
- Instalador tqLLM: https://tqllm.com/install.sh
- Imagen Docker: ytan2000/tqllm:latest
- Licencia: LICENSE.md en el repositorio del modelo
