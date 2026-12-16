# sarvan-2187/airlab-models

## Resumen

`sarvan-2187/airlab-models` es un repositorio de distribucion que aloja copias sin modificar de dos ficheros de modelos on-device empaquetados para MediaPipe LLM Inference: `gemma3-1b-it-int4-web.task` (Gemma 3 1B instruction tuned, cuantizado a int4, build web) y `gemma-4-E2B-it-web.task` (Gemma 4 E2B instruction tuned, build web). Lo mantiene el usuario `sarvan-2187` para la aplicacion AirLab (equipo WeLoveIQOO), que descarga los ficheros por HTTPS una sola vez y ejecuta la inferencia en el navegador mediante WebGPU, sin enviar datos a ningun servidor.

El repositorio no aporta entrenamiento, ajuste fino ni modificaciones: es un espejo de artefactos de terceros con una funcion logistica concreta (servir pesos a una app web). Su relevancia practica radica en que demuestra un patron de despliegue de LLM 100 % cliente con modelos de 1B a 2B parametros en formato `.task` para MediaPipe, lo que permite inferencia local en navegador con requisitos de hardware modestos.

El tamano total del repositorio es de 2,7 GB y la libreria declarada es `mediapipe`. Los metadatos de la model card no incluyen pipeline, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 1B y Gemma 4 E2B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1B (Gemma 3 1B) y E2B (Gemma 4 E2B, familia de parametros efectivos); cifra exacta de E2B no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 en `gemma3-1b-it-int4-web.task`; cuantizacion de `gemma-4-E2B-it-web.task` no disponible |
| Idiomas soportados | No disponibles en los metadatos del repositorio |
| Licencia | Gemma Terms of Use para el fichero de Gemma 3 1B; Apache License 2.0 para el fichero de Gemma 4 E2B (etiqueta agregada: `gemma-terms-and-apache-2.0`) |
| Formato de pesos | `.task` (MediaPipe LLM Inference bundle para web/WebGPU) |

## Arquitectura y entrenamiento

Los dos artefactos son builds web de modelos Gemma orientados a inferencia on-device con MediaPipe LLM Inference sobre WebGPU. El fichero `gemma3-1b-it-int4-web.task` corresponde a Gemma 3 1B instruction tuned en cuantizacion int4; el fichero `gemma-4-E2B-it-web.task` corresponde a Gemma 4 E2B instruction tuned. Ambos se redistribuyen sin cambios desde los repositorios de `litert-community` en Hugging Face.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada. Toda la arquitectura interna y el proceso de entrenamiento corresponden a los modelos Gemma originales de Google, no documentados en este repositorio.

## Capacidades

- Generacion de texto en instruction tuning (ambos ficheros son variantes `-it`).
- Ejecucion de inferencia en navegador mediante MediaPipe LLM Inference y WebGPU, sin backend remoto.
- Procesamiento local: la model card indica que la app descarga los ficheros una vez y no envia datos a un servidor.
- Capacidades especificas de razonamiento, codigo, matematicas, vision, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible en los metadatos del repositorio.

## Casos de uso

- Asistentes conversacionales en navegador con privacidad por diseno: la app descarga el fichero `.task` una vez y ejecuta la inferencia en WebGPU, de modo que las conversaciones del usuario no salen del dispositivo; adecuado para aplicaciones donde el tratamiento de datos personales en servidor no es viable.
- Demos y prototipos de LLM on-device sin infraestructura: un desarrollador puede enlazar estos ficheros desde una pagina web con MediaPipe LLM Inference y ofrecer un chat funcional sin desplegar GPU ni API.
- Aplicaciones educativas o de accesibilidad con requisitos de conectividad bajos: tras la primera descarga, el modelo funciona en el cliente, lo que reduce la dependencia de red en sesiones posteriores.
- Evaluacion comparativa de builds int4 frente a builds sin cuantizar de la misma familia: alojar `gemma3-1b-it-int4-web.task` y `gemma-4-E2B-it-web.task` permite medir latencia y calidad en el mismo entorno WebGPU.
- Integracion en apps moviles o de escritorio basadas en WebView: el formato `.task` de MediaPipe es consumible desde entornos web embebidos, lo que facilita reutilizar el mismo artefacto en distintas plataformas.
- Distribucion de artefactos para equipos: el repositorio actua como espejo estable de ficheros de `litert-community`, util para fijar versiones en pipelines de build de una aplicacion cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 2,7 GB para los dos ficheros, y el fichero de Gemma 3 1B esta cuantizado a int4, lo que reduce su huella frente a un build en punto flotante.
- GPU recomendadas: no disponibles en la informacion proporcionada; la ejecucion depende de soporte WebGPU en el navegador del cliente.
- Cabe en GPU consumer: si, en la medida en que el navegador exponga WebGPU; no se especifican modelos concretos de GPU en la documentacion disponible.
- Opciones de despliegue: MediaPipe LLM Inference sobre WebGPU (unico runtime documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos ficheros `.task`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma3-1b-it-int4-web.task` (este repo) | 1B | No disponible | `.task` (MediaPipe, int4, web) | Gemma Terms of Use | Hugging Face, copia sin modificar de `litert-community/Gemma3-1B-IT` |
| `gemma-4-E2B-it-web.task` (este repo) | E2B (efectivos) | No disponible | `.task` (MediaPipe, web) | Apache License 2.0 | Hugging Face, copia sin modificar de `litert-community/gemma-4-E2B-it-litert-lm` |
| `litert-community/Gemma3-1B-IT` | 1B | No disponible | Artefactos LiteRT/MediaPipe | Gemma Terms of Use | Repositorio origen |
| `litert-community/gemma-4-E2B-it-litert-lm` | E2B | No disponible | Artefactos LiteRT/MediaPipe | Apache License 2.0 | Repositorio origen |

Los unicos comparables directos identificables son los repositorios de origen de `litert-community`, de los que este repositorio es una copia sin cambios. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- El repositorio no es un modelo propio: redistribuye artefactos de Google sin modificaciones, por lo que cualquier limitacion de los modelos Gemma originales aplica integramente.
- Licencia dual y no uniforme: el fichero de Gemma 3 1B se rige por Gemma Terms of Use y la Gemma Prohibited Use Policy, con restricciones de uso comercial y de uso prohibido que deben revisarse antes de produccion; el fichero de Gemma 4 E2B se rige por Apache 2.0.
- La etiqueta agregada `gemma-terms-and-apache-2.0` no es una licencia estandar de Hugging Face; conviene verificar el cumplimiento por fichero y no por repositorio.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en los metadatos disponibles.
- La ejecucion depende de WebGPU en el navegador del cliente; entornos sin WebGPU no podran ejecutar estos `.task`.
- No se documentan benchmarks ni metricas de calidad, por lo que no es posible evaluar el impacto de la cuantizacion int4 en el fichero de Gemma 3 1B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en 2026-12-16; no hay historial de mantenimiento que garantice disponibilidad a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sarvan-2187/airlab-models
- Origen de Gemma 3 1B IT: https://huggingface.co/litert-community/Gemma3-1B-IT
- Origen de Gemma 4 E2B IT: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Apache License 2.0: https://www.apache.org/licenses/LICENSE-2.0
