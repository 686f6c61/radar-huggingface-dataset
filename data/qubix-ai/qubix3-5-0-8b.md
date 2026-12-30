# qubix-ai/qubix3.5-0.8b

## Resumen

Qubix 3.5 Vision es un paquete multimodal publicado por qubix-ai que combina el modelo de lenguaje Qwen3.5-0.8B en cuantizacion Q4_K_M con su proyector multimodal F16, orientado a la percepcion visual dentro de los flujos de escritorio de Qubix. No es un modelo entrenado desde cero: la model card lo describe explicitamente como un proyecto de empaquetado de Qwen, con la licencia Apache-2.0 heredada del modelo base.

El objetivo declarado es interpretar entradas visuales (capturas de pantalla) que la capa de escritorio de Qubix captura y le entrega al modelo; el modelo no ejecuta acciones sobre el escritorio por si mismo. La arquitectura subyacente es la de Qwen3.5-0.8B con su proyector de vision emparejado, ejecutada mediante llama.cpp con soporte multimodal de Qwen3.5 y expuesta como API compatible con OpenAI a traves de un lanzador `run.py`.

Su relevancia es limitada por el momento: el repositorio esta incompleto. Los ficheros GGUF (modelo Q4_K_M de 532.517.120 bytes y proyector F16 de 204.987.232 bytes) no estan subidos, y tanto la prueba de runtime en llama.cpp como la evaluacion de capturas y de entrada de video figuran como pendientes en la propia model card. Cualquier evaluacion practica hoy debe considerar el paquete como no funcional hasta que se publiquen los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-0.8B con proyector de vision F16); detalles internos no disponibles |
| Parametros totales | 0.8B (segun nombre del modelo base Qwen3.5-0.8B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 8192 tokens en el ejemplo del lanzador (`--ctx-size 8192`); contexto maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; F16 para el proyector multimodal |
| Idiomas soportados | No disponible en la model card del paquete; ver model card de Qwen3.5-0.8B |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qubix3.5-q4_k_m.gguf`, `mmproj-F16.gguf`); ficheros no subidos al repositorio |

## Arquitectura y entrenamiento

El paquete no documenta entrenamiento propio. Se trata de una conversion del modelo Qwen3.5-0.8B (procedente de `Qwen/Qwen3.5-0.8B` via `unsloth/Qwen3.5-0.8B-GGUF`) con su proyector multimodal emparejado en F16. La model card insiste en que modelo y proyector deben provenir de la misma conversion de Qwen3.5-0.8B: no se debe sustituir el proyector por el de otro modelo o de otro tamano. Los unicos metadatos GGUF previstos para modificar son `general.name` (Qubix 3.5), `general.author` (Qubix) y `general.organization` (Qubix), conservando intactos `general.basename`, tokenizador, IDs de token, tokens especiales, plantilla de chat, tensores y resto de metadatos.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento; dicha informacion corresponderia a la model card del modelo base de Qwen. La innovacion del paquete es de despliegue, no algoritmica: empaquetar modelo y proyector con un lanzador `run.py` que arranca `llama-server` con soporte multimodal, con opciones de contexto y capas en GPU (`--gpu-layers 99` o `--gpu-layers 0`) y servidor local en `127.0.0.1:8080`.

## Capacidades

- Generacion de texto e interpretacion de entradas de imagen mediante el proyector multimodal (`image-text-to-text`), segun la pipeline declarada.
- Conversacion multimodal con plantilla de chat de Qwen3.5 conservada en los metadatos GGUF.
- Control de contexto configurable en el lanzador (hasta 8192 tokens en los ejemplos documentados).
- Despliegue local via llama.cpp con API compatible con OpenAI.
- Soporte de video: no reclamado. La model card indica que la ruta de entrada de video/fotogramas queda pendiente de prueba directa, aunque la aplicacion Qubix puede muestrear capturas a fotogramas.
- Tool calling, function calling, agentes, razonamiento multi-paso y capacidades especiales de razonamiento: no disponibles en la informacion del paquete.

## Casos de uso

- Automatizacion de escritorio asistida por vision (uso previsto): la capa de escritorio de Qubix captura la pantalla y la pasa al modelo para interpretarla antes de ejecutar acciones; la aplicacion actua y verifica el resultado, ya que el modelo no mueve cursor ni ejecuta comandos.
- Asistencia a usuarios de aplicaciones de escritorio: el modelo responde a preguntas sobre el contenido de una captura de pantalla en un servidor local compatible con OpenAI, sin enviar la imagen a terceros.
- Analisis de capturas tecnicas o de errores: dado un screenshot de una terminal o de un dialogo de error, generar una explicacion textual en texto; aplicabilidad sujeta a que se publiquen los pesos y se valide la vision.
- Prototipado de agentes multimodales pequenos: el paquete sirve como punto de partida para integrar un VLM de 0.8B en un pipeline de acciones sobre escritorio, con el proyector F16 emparejado.
- Evaluacion comparativa de cuantizaciones Q4_K_M en tareas de percepcion visual: util en laboratorio para medir la perdida de calidad de la vision con cuantizacion agresiva frente a F16.
- Despliegue en estaciones sin GPU dedicada: el lanzador admite `--gpu-layers 0` para inferencia en CPU con llama.cpp, adecuado para pruebas locales; el rendimiento real no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella de almacenamiento declarada: 737.504.352 bytes por paquete GGUF (unos 737,5 MB decimales / 703,4 MiB), de los cuales 532.517.120 bytes son el modelo Q4_K_M y 204.987.232 el proyector F16.
- VRAM para inferencia: no disponible; con 0.7 GB de ficheros GGUF mas la activacion de vision, el paquete es del orden de un modelo de menos de 1 GB en pesos, pero no hay mediciones.
- GPU recomendadas: no disponibles. El lanzador permite descargar las 99 capas en GPU (`--gpu-layers 99`) o dejarlas en CPU (`--gpu-layers 0`).
- Compatibilidad con GPU de consumo: previsiblemente alta por tamano de pesos (tipo RTX 3060/4060), pero no confirmada por pruebas del autor.
- Software de despliegue: llama.cpp reciente con soporte multimodal de Qwen3.5; `llama-server` en PATH o indicado con `LLAMA_SERVER` / `--llama-server`. No se menciona soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; el lanzador no realiza ninguna prueba de inferencia ni garantiza que una build concreta de llama.cpp soporte el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qubix 3.5-0.8b | 0.8B | hasta 8192 en ejemplos | Si (proyector F16) | Apache-2.0 | Repositorio creado el 2026-12-30, pesos no subidos |
| Qwen/Qwen3.5-0.8B | 0.8B | no disponible | Modelo base con proyector emparejado | Apache-2.0 | Publicado en Hugging Face |
| unsloth/Qwen3.5-0.8B-GGUF | 0.8B | no disponible | Segun conversion upstream | Apache-2.0 | Publicado en Hugging Face |

La comparativa de rendimiento no esta disponible: el paquete no aporta cifras y los dos modelos referenciados son sus fuentes directas, no alternativas independientes.

## Limitaciones y advertencias

- Repositorio incompleto: ni `qubix3.5-q4_k_m.gguf` ni `mmproj-F16.gguf` estan subidos; `run.py` se detiene con un error claro hasta que se anadan ambos ficheros.
- Metadatos GGUF pendientes de actualizacion, prueba de runtime en llama.cpp pendiente, evaluacion de capturas pendiente, evaluacion de entrada de video pendiente e integracion en la aplicacion Qubix pendiente.
- El modelo no controla el escritorio: no mueve el cursor, no hace clic ni ejecuta comandos; cualquier agente que lo use debe implementar captura, accion y verificacion por separado.
- El soporte de imagen solo debe probarse con el par exacto modelo/proyector y la build exacta de llama.cpp distribuidas por Qubix; mezclar proyectores o builds invalida los resultados.
- Soporte de video no reclamado por el autor.
- Riesgo de alucinacion, sesgos e idiomas no documentados en la ficha del paquete; deben consultarse en la model card de Qwen3.5-0.8B.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero los terminos autoritativos son los del modelo upstream.
- Es un empaquetado de Qwen, no un modelo original; no debe presentarse como desarrollo propio de arquitectura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qubix-ai/qubix3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- GGUF upstream: https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
