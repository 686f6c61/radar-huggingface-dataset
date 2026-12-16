# philipjohnbasile/Wisp-3.8-180B-Max-EXL3-Mac

## Resumen

Wisp 3.8 Max es un artefacto de cuantizacion y empaquetado publicado por Wisp Science Lab (bajo el usuario philipjohnbasile) que adapta el modelo Qwen3.8-Flash-Next de Qwen para su ejecucion en Apple Silicon con memoria unificada. No es un modelo entrenado desde cero: combina la conversion densa de Nace AI, las proyecciones enrutadas y la tabla de n-gramas de beamster, y anade una ruta de servicio Kapitsa empaquetada. El resultado se presenta como un modelo de codigo de 180B (segun la denominacion del autor) orientado a agentes de programacion que corre en un Mac.

La propuesta es relevante porque demuestra un flujo de cuantizacion EXL3 de 4 bits especifico para Metal y Apple Silicon, con un runtime propio (Kapitsa) y un modelo editor auxiliar (Wisp Coder Pro de 1.5B) que sirve completados de tipo fill-in-the-middle a traves de un proxy local. El autor reporta 82,55 tok/s de decodificacion nativa mediana y un pico de RSS de 49,89 GiB en un M5 Max de 128 GiB.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; varios datos tecnicos (parametros activos, contexto nativo del modelo base, idiomas) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (segun tags; arquitectura interna del base no detallada) |
| Parametros totales | 180B (denominacion del autor; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens configurados en la medicion reportada (contexto nativo del base no disponible) |
| Tipos de cuantizacion | EXL3 4-bit (cuantizacion de 4 bits); el paquete incluye ademas un editor de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (repo de 79,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, un modelo base de Qwen etiquetado como mixture-of-experts. Sobre ese base, el autor aplica una cadena de transformaciones: la conversion densa de Nace AI (Qwen3.8-Flash-Next-MLX-4bit), las proyecciones enrutadas y la tabla de n-gramas de beamster (Qwen3.8-Flash-Next-Sushi-2.6bpw), y finalmente una cuantizacion EXL3 de 4 bits empaquetada para Apple Silicon. No se documenta un entrenamiento adicional ni datos de entrenamiento, RLHF o DPO propios de esta release; se trata de un artefacto de cuantizacion y empaquetado.

Las innovaciones tecnicas destacadas son de inferencia y despliegue: el runtime Kapitsa con shaders de Metal, decodificacion especulativa nativa MTP de dos tokens, una tabla de n-gramas con lecturas acotadas, una cache adaptativa KFlash independiente de la cache de prefijo en disco (desactivada), y un proxy Ripple que sirve completados FIM desde un modelo editor Wisp Coder Pro de 1.5B con un drafter EAGLE3. El launcher coordina peticiones solapadas de chat del agente y de completado del editor.

## Capacidades

- Generacion de texto conversacional mediante endpoint compatible con Chat Completions en el puerto 8080.
- Agente de programacion: integracion documentada con Qwen Code 0.29.3 usando `OPENAI_WIRE_API=chat-completions`.
- Razonamiento con esfuerzo configurable (las mediciones se hicieron en esfuerzo medio de razonamiento).
- Completado de codigo fill-in-the-middle (FIM) a traves del proxy Ripple en el puerto 8240, servido por el editor Wisp Coder Pro de 1.5B.
- Decodificacion especulativa nativa MTP de dos tokens.
- Servicio local con verificacion de checksums SHA256 y configuracion inspeccionable (`serve.sh --print-config`).
- Soporte de tool calling y agentes multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Agente de programacion local en Mac: el modelo se conecta a Qwen Code 0.29.3 mediante una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, lo que permite usar un agente de codigo sin salida a la nube en equipos Apple Silicon de 128 GiB.
- Reparacion automatica de codigo en paneles de evaluacion: el autor midio 5 de 9 reparaciones superadas en un panel de desarrollo con esfuerzo medio y un limite de 180 segundos por tarea, un escenario reproducible para validar agentes de parcheo.
- Autocompletado en el editor (FIM): el endpoint `/v1/fim/completions` del proxy Ripple recibe el prefijo y el sufijo alrededor del cursor y devuelve completados, adecuado para integrarse en editores que hablen el protocolo OpenAI.
- Asistente de chat local para desarrollo: el endpoint de Chat Completions con `temperature=0` y `max_tokens` acotado sirve para consultas tecnicas puntuales sin depender de servicios externos.
- Despliegue aislado en entornos con requisitos de privacidad: al ejecutarse integramente en local con memoria unificada, el modelo evita el envio de codigo propietario a terceros.
- Evaluacion de cuantizacion EXL3 en Apple Silicon: el paquete sirve como referencia reproducible (checksums, configuracion de puertos, cache KFlash) para comparar latencia y consumo de memoria frente a otras cuantizaciones del mismo base.
- Servicio combinado agente + editor: el launcher demuestra peticiones solapadas de chat y completado con crecimiento de swap de 0 MiB en el M5 Max medido, util para estaciones de trabajo con un solo equipo.

## Benchmarks y rendimiento

| Medicion | Resultado | Alcance |
|---|---:|---|
| Decodificacion nativa | 82,55 tok/s | Mediana sobre 194 peticiones Kapitsa, medida tras el prefill |
| Tasa observada por el cliente | 68,16 tok/s | Mediana de nueve medianas por tarea, incluyendo prefill y el viaje HTTP |
| Pico de RSS del proceso | 49,891 GiB | Medido en un M5 Max fisico de 128 GiB |
| Crecimiento de swap observado | 0 MiB | Configuracion original solo-agente |
| Reparaciones de codigo superadas | 5 de 9 | Panel de desarrollo, esfuerzo medio, limite de 180 s por tarea, un slot, contexto de 65.536 tokens, MTP de dos tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor indica reservar unos 82 GB para la descarga mas espacio para macOS y la cache del runtime; el pico de RSS medido fue de 49,89 GiB en configuracion solo-agente.
- Equipo medido: Apple M5 Max con 40 nucleos de GPU y 128 GiB de memoria unificada, macOS 27.2.1.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el paquete esta orientado a Apple Silicon con Metal.
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA; en Mac requiere configuraciones de memoria unificada alta (el autor advierte que los Mac mas pequenos necesitan mediciones separadas).
- Despliegue: runtime Kapitsa empaquetado con `serve.sh`, shaders de Metal, Python 3.12 en Apple Silicon para el editor, y proxy Ripple para FIM; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 82,55 tok/s de decodificacion nativa mediana y 68,16 tok/s observados por el cliente; la primera ejecucion puede tardar mas mientras se compilan los shaders de Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp 3.8 Max (este) | 180B (sin verificar) | 65.536 configurados en la medicion | 82,55 tok/s nativos en M5 Max de 128 GiB | qwen-community-1.0 | Hugging Face, 823 descargas |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| nace-ai/Qwen3.8-Flash-Next-MLX-4bit | no disponible | no disponible | no disponible | no disponible | Hugging Face (base de la cadena de cuantizacion) |
| beamster/Qwen3.8-Flash-Next-Sushi-2.6bpw | no disponible | no disponible | no disponible | no disponible | Hugging Face (base de la cadena de cuantizacion) |

Los tres modelos comparables son los eslabones previos de la propia cadena de cuantizacion; no se dispone de datos de rendimiento ni de especificaciones detalladas de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros (180B) no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- Las mediciones de rendimiento corresponden a la configuracion original solo-agente; la configuracion emparejada con el editor requiere sus propias mediciones de velocidad, latencia y memoria.
- El autor advierte que los Mac mas pequenos y la latencia del editor bajo carga sostenida necesitan mediciones separadas.
- La cache adaptativa KFlash puede alterar los tiempos entre ejecuciones, ya que mantiene estado independiente de la cache de prefijo en disco desactivada.
- La primera ejecucion puede ser lenta por la compilacion de shaders de Metal.
- La licencia qwen-community-1.0 es una licencia comunitaria con condiciones propias; deben revisarse antes de uso comercial.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni idiomas soportados.
- El resultado de 5 de 9 reparaciones superadas en el panel de desarrollo indica que el modelo falla en una parte sustancial de tareas de codigo en ese escenario.
- El paquete depende de un runtime propietario del autor (Kapitsa) y de un proxy (Ripple); no se documenta compatibilidad con otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-3.8-180B-Max-EXL3-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base de cuantizacion MLX: https://huggingface.co/nace-ai/Qwen3.8-Flash-Next-MLX-4bit
- Base de cuantizacion Sushi: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-2.6bpw
- Wisp Science Lab: https://wisp.science/
- Pagina de modelos de Wisp: https://wisp.science/models/
- Coleccion Wisp family: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Qwen Code: https://github.com/QwenLM/qwen-code
- Documentacion de autenticacion de Qwen Code: https://github.com/QwenLM/qwen-code/blob/eec27c5d01c76665b6d712d5e3f3cf213d083672/docs/users/configuration/auth.md
