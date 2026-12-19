# tung491/gemma-4-26b-a4b-it-g4m5

## Resumen

`tung491/gemma-4-26b-a4b-it-g4m5` es un repositorio de pesos reempaquetados de Gemma 4 26B A4B instruction-tuned, el modelo de Google, adaptados al formato nativo del motor de inferencia zeroe, orientado a Apple M5 con Metal 4. No se trata de un modelo nuevo ni de un fine-tune con entrenamiento adicional: el autor indica explicitamente que no se han reentrenado pesos, sino que se han convertido desde la version 4-bit de MLX de la comunidad (`mlx-community/gemma-4-26b-a4b-it-4bit`) al formato propietario de zeroe.

La arquitectura subyacente es un transformer Mixture-of-Experts (MoE) con 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token, de ahi el sufijo A4B. El paquete ocupa 15,4 GB en el repositorio y contiene dos ficheros: `model.g4m5` (pesos empaquetados, version 1 del formato) y `model.g4tok` (tokenizer empaquetado). Es relevante para quienes despliegan modelos en hardware Apple con el runtime zeroe y necesitan pesos ya convertidos sin pasar por el proceso de conversion local.

La licencia declarada es Apache 2.0, heredada del modelo original, y el repositorio no esta afiliado ni respaldado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Gemma 4 26B A4B |
| Parametros totales | 26 mil millones (segun nombre del modelo base) |
| Parametros activos | Aproximadamente 4 mil millones (sufijo A4B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (procedente de la conversion MLX 4-bit); formato empaquetado g4m5 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.g4m5` (pesos empaquetados zeroe, version de formato 1) y `model.g4tok` (tokenizer empaquetado) |

Datos adicionales del repositorio: tamano total 15,4 GB; `model.g4m5` ocupa 15.350.136.832 bytes; `model.g4tok` ocupa 23.551.448 bytes. Fecha de creacion: 2026-12-19. Descargas y likes: 0 en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, un modelo instruction-tuned de Google con arquitectura MoE de 26B parametros totales y unos 4B activos. Este repositorio no modifica la arquitectura ni realiza entrenamiento adicional: el autor documenta que los ficheros se obtuvieron reempaquetando la conversion 4-bit de MLX (`mlx-community/gemma-4-26b-a4b-it-4bit`, revision `0d77464eeb233a2da68ebf9d7dc4edaac7db956d`), que a su vez deriva de `google/gemma-4-26B-A4B-it` (revision `20da991ab4afab98e8f910c4a2e8f4fbefc404ad`).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO en el modelo original, ya que la model card de este repositorio no lo detalla. La innovacion tecnica del paquete es exclusivamente de formato: pesos y tokenizer reempaquetados para el motor zeroe en Apple M5 con Metal 4, con version de formato 1 y hashes SHA-256 publicados para verificacion de integridad.

## Capacidades

- Generacion de texto y razonamiento en modo instruction-tuned, heredadas del modelo base Gemma 4 26B A4B-it.
- Capacidad de codigo y matematicas, presumiblemente presente en el modelo base, aunque la model card del paquete no lo detalla.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no enumera idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion nativa en el motor zeroe sobre Apple M5 con Metal 4, con pesos ya empaquetados y tokenizer incluido.

## Casos de uso

- Despliegue local en Apple Silicon con zeroe: el paquete esta listo para cargarse directamente en el motor zeroe sin conversion previa, lo que elimina el paso de reempaquetado desde MLX o safetensors y reduce el riesgo de errores de conversion.
- Inferencia en portatiles y equipos de escritorio con Apple M5: el formato 4-bit y el empaquetado especifico para Metal 4 permiten ejecutar un MoE de 26B con unos 4B activos en memoria unificada de un equipo de consumo, con un fichero de 15,4 GB.
- Prototipado de asistentes de texto en local: el modelo instruction-tuned sirve para generar respuestas y tareas de chat sin conectividad ni coste de API, aprovechando la ventana de contexto del modelo base (no disponible en esta ficha).
- Verificacion de integridad en pipelines de distribucion: los hashes SHA-256 publicados para `model.g4m5` y `model.g4tok` permiten automatizar comprobaciones de integridad al descargar el modelo en entornos de produccion.
- Evaluacion comparativa de runtimes: al ser una conversion fiel sin reentrenamiento, permite medir el rendimiento de zeroe frente a MLX o llama.cpp con el mismo modelo base y aislar el efecto del motor de inferencia.
- Reproducibilidad de experimentos: las revisiones exactas del modelo base y de la conversion MLX estan documentadas, lo que facilita reproducir el proceso de empaquetado o auditar el origen de los pesos.
- Base para fine-tunes posteriores en el ecosistema zeroe: al estar empaquetado en el formato nativo, sirve como punto de partida para quien quiera adaptar el modelo dentro de ese runtime, aunque requerira herramientas de conversion inversa no documentadas aqui.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni de latencia o throughput en zeroe.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el fichero de pesos ocupa 15.350.136.832 bytes (aproximadamente 14,3 GiB), por lo que se necesita al menos esa cantidad de memoria unificada mas el espacio para el contexto KV y el tokenizer (23,5 MB). En la practica, un equipo con 24 GB o mas de memoria unificada es el minimo razonable.
- GPU recomendadas: Apple M5 con Metal 4, segun la model card; es el unico hardware explicitamente soportado por el formato g4m5.
- Compatibilidad con GPU de consumo: no aplica a GPU NVIDIA o AMD, ya que el formato es propietario de zeroe para Apple Silicon. No hay informacion sobre soporte en chips Apple anteriores (M1-M4).
- Opciones de despliegue: motor zeroe (unico runtime documentado para el formato g4m5). Para otros runtimes habria que usar el modelo base o la conversion MLX original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tung491/gemma-4-26b-a4b-it-g4m5` | 26B totales / ~4B activos | No disponible | g4m5 + g4tok (zeroe) | Apache 2.0 | Hugging Face, 0 descargas |
| `mlx-community/gemma-4-26b-a4b-it-4bit` | 26B totales / ~4B activos | No disponible | MLX 4-bit | Apache 2.0 (heredada) | Hugging Face, comunidad MLX |
| `google/gemma-4-26B-A4B-it` | 26B totales / ~4B activos | No disponible | Safetensors (original) | Apache 2.0 | Hugging Face, modelo oficial |

Los tres modelos comparten arquitectura, parametros y licencia; la diferencia es el formato de pesos y el runtime objetivo. El paquete de `tung491` es el unico orientado a zeroe en Apple M5; la version MLX es la fuente intermedia de la conversion y el modelo de Google es el origen. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- No es un modelo nuevo: no hay entrenamiento ni fine-tuning adicional, solo reempaquetado. Cualquier limitacion del modelo base Gemma 4 26B A4B-it se traslada integra.
- Dependencia de un runtime propietario: el formato g4m5 solo es utilizable con el motor zeroe en Apple M5 con Metal 4; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia (2026-12-19), sin senales de mantenimiento ni comunidad.
- Version de formato 1: el propio autor etiqueta el formato como version 1, lo que sugiere que puede cambiar en futuras revisiones de zeroe y romper compatibilidad.
- Cuantizacion 4-bit heredada: la perdida de precision frente al modelo original en safetensors no esta cuantificada en la model card.
- Sesgos y alucinaciones: no hay informacion especifica en la model card; deben asumirse los riesgos habituales de los modelos de lenguaje instruction-tuned.
- Idiomas y contexto: no disponibles en la informacion proporcionada, lo que impide confirmar el soporte multilingue o la ventana maxima sin consultar la documentacion del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero el autor aclara que el repositorio no esta afiliado ni respaldado por Google y que "Gemma" es una marca registrada de Google LLC; conviene revisar las condiciones de marca al redistribuir.
- Trazabilidad: el origen esta documentado con revisiones concretas y hashes SHA-256, pero no se incluyen instrucciones de conversion ni scripts para reproducir el empaquetado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tung491/gemma-4-26b-a4b-it-g4m5
- Modelo base oficial: https://huggingface.co/google/gemma-4-26B-A4B-it
- Conversion MLX 4-bit de origen: https://huggingface.co/mlx-community/gemma-4-26b-a4b-it-4bit
- Revision del modelo base citada: `20da991ab4afab98e8f910c4a2e8f4fbefc404ad`
- Revision de la conversion MLX citada: `0d77464eeb233a2da68ebf9d7dc4edaac7db956d`
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
