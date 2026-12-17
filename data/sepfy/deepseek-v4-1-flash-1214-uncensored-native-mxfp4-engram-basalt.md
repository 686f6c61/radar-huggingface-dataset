# sepfy/DeepSeek-V4.1-Flash-1214-Uncensored-Native-MXFP4-Engram-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-Native-MXFP4-Engram-Basalt es un empaquetado en un unico archivo del formato Basalt v3, preparado por sepfy, de un checkpoint sin censura derivado de DeepSeek-V4.1-Flash-1214 (DeepSeek-AI, licencia MIT). No es un fine-tune nuevo: es una conversion y reempaquetado del checkpoint OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored en la revision `9b1a13fd6656c47aab4b6e0031e504b1db046ad6`, con una re-cuantizacion MXFP4 aplicada a las dos tablas Engram (capas 1 y 14).

El artefacto esta disenado exclusivamente para Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell. El pack ocupa 412.441.139.297 bytes (unos 412,4 GB) y contiene 40 capas con 384 expertos cada una en formato MXFP4 (288.777.830.400 bytes) mas una tabla Engram de 768.022.850 filas en MXFP4 (104.451.107.600 bytes, aproximadamente 97,3 GiB que se mantienen en RAM del host). No existe `config.json` ni shards de safetensors, y no es un GGUF.

Su relevancia es acotada pero tecnica: documenta una ruta de despliegue de un modelo DeepSeek de gran escala en un motor especifico con cuantizacion nativa MXFP4, contexto configurado de 512K y cache KV en fp8, con verificacion criptografica del pack y delimitacion explicita de lo que se ha verificado y lo que no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el pack expone 40 capas x 384 expertos, indicativo de arquitectura MoE, sin detalle adicional en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens configurados en Basalt (512K); el autor indica que no es un maximo nativo del pack |
| Tipos de cuantizacion | MXFP4 nativo en expertos y en las tablas Engram (tipo 39, 136 bytes por fila); cache KV en fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT (licencia upstream reproducida en `LICENSE`, 1.084 bytes) |
| Formato de pesos | Basalt v3 single-file pack (`.basalt`); no es Transformers ni GGUF |
| Tamano del pack | 412.441.139.297 bytes |
| SHA256 del pack | `fa9c0a59557033b541be04f72dcc0b2f7cfeefa68db1eff8b108f4d4befa9816` |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Fuente fijada | OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored @ `9b1a13fd6656c47aab4b6e0031e504b1db046ad6` |
| Motor requerido | Basalt v0.8.0 (commit `bb70ebecd4fa0a0413aceaa42922f36b3fe810b7`) |
| Libreria declarada | basalt |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de lo que expone el pack: 40 capas con 384 expertos por capa en tipo 39 (MXFP4), lo que corresponde a un diseno de mezcla de expertos de gran granularidad. Las tablas Engram se ubican en las capas 1 y 14, con 768.022.850 filas en MXFP4 y 104.451.107.600 bytes totales; el autor indica que esa tabla se mantiene en RAM del host mediante `ple-io` en modo `ram`.

No hay datos sobre tokens de entrenamiento, composicion del dataset, ni sobre si hubo RLHF o DPO en el modelo base. Tampoco se documenta el proceso de "uncensoring" aplicado por OpenUncensored en el checkpoint de origen. La unica intervencion propia de este repositorio es la conversion con el conversor de Basalt en el commit `c2fe821ba4e809c6837d26b201d79ccbff75e67e`, junto con un parche local opt-in de re-cuantizacion MXFP4 para las dos tablas Engram. El autor declara explicitamente que el conversor no se presenta como sin modificar ni como stock, y que no se reclama paridad de bytes con la fuente fijada para el pack completo.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto configurado de hasta 524.288 tokens en Basalt.
- Servicio concurrente: la configuracion verificada usa `max-running` de 4, con cache de conversacion de 32.768 MiB y 32 slots.
- Cache KV en fp8, lo que reduce el consumo de memoria frente a fp16 en contextos largos.
- Capacidades derivadas del modelo base DeepSeek-V4.1-Flash-1214: no disponibles en detalle en la informacion proporcionada (no se documentan tool calling, agentes, vision, audio ni modo de razonamiento).
- Comportamiento sin censura heredado del checkpoint OpenUncensored de origen: el autor no detalla el alcance ni las metricas de ese ajuste.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- Inferencia local en hardware Blackwell: el pack esta pensado para cargarse con Basalt v0.8.0 en GPUs NVIDIA Blackwell; la configuracion verificada usa dos GPUs en modo `peer` con `gpu` `0,1`, lo que permite ejecutar un modelo de este tamano sin depender de servicios en la nube.
- Procesamiento de documentos largos: con 524.288 tokens de contexto configurado y cache KV en fp8, el modelo puede abordar analisis de corpus extensos, contratos o bases de codigo en una sola ventana, siempre que el presupuesto de memoria lo permita.
- Servicio de chat concurrente de baja concurrencia: `max-running` de 4 con 32 slots de cache de conversacion encaja en entornos de equipo o laboratorio donde se prioriza el contexto largo sobre el throughput agregado.
- Investigacion sobre cuantizacion MXFP4: el pack sirve como caso de estudio reproducible de re-cuantizacion nativa MXFP4 de tablas Engram y expertos, con hashes y tamanos de seccion verificables.
- Evaluacion de modelos sin censura en entornos controlados: util para estudiar el efecto del ajuste de OpenUncensored sobre el modelo base, comparando respuestas frente al checkpoint original.
- Integracion en pipelines internos de generacion de texto: mediante el servidor HTTP de Basalt (`host` 127.0.0.1, puerto 8000, `health-loading` 503), se puede exponer como endpoint local para tareas de generacion y resumen.
- Verificacion de integridad en cadena de suministro de modelos: el pack incluye SHA256 del archivo, digests de cabecera de 12 secciones y SHA256 de la licencia, lo que permite auditar la procedencia en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se reclama ningun benchmark de rendimiento ni cifras de latencia o throughput.

## Requisitos de hardware

- GPU: NVIDIA Blackwell exclusivamente; el pack esta disenado para el motor Basalt, que segun la model card es un motor de inferencia local para GPUs NVIDIA Blackwell.
- Configuracion verificada: dos GPUs en modo `peer` (`gpu` `0,1`), contexto maximo configurado de 524.288, `max-running` de 4, cache KV en fp8 y `ple-io` en `ram`.
- Memoria de host: la tabla Engram en MXFP4 ocupa aproximadamente 97,3 GiB y se mantiene en RAM del host, por lo que se requiere un servidor con al menos esa cantidad de memoria mas margen para el resto del sistema.
- VRAM: no disponible en la informacion proporcionada. El pack completo ocupa 412,4 GB, de los cuales 288.777.830.400 bytes corresponden a los expertos nativos; el reparto exacto entre VRAM y RAM no se detalla.
- Cache de conversacion: presupuesto de 32.768 MiB, con 32 slots, minimo libre de 16.384 MiB, minimo de 2.048 tokens por conversacion y politica de expulsion LRU.
- No cabe en GPU de consumo: el tamano del pack y la tabla Engram en RAM descartan su ejecucion en tarjetas consumer.
- Despliegue: exclusivamente Basalt v0.8.0 (commit `bb70ebecd4fa0a0413aceaa42922f36b3fe810b7`). El autor indica que no debe cargarse con Transformers, vLLM, SGLang ni llama.cpp.
- Latencia y throughput: no disponibles; el autor no reclama ninguna cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-Native-MXFP4-Engram-Basalt (este) | no disponible (40 capas x 384 expertos) | 524.288 configurados en Basalt | Basalt v3 single-file, 412,4 GB | MIT | Hugging Face, 0 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | MIT | Hugging Face (modelo base) |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | MIT (upstream en la revision fijada) | Hugging Face, revision `9b1a13fd...` |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a procedencia, formato y licencia.

## Limitaciones y advertencias

- Formato no estandar: no es un checkpoint de Transformers ni un GGUF; requiere Basalt v0.8.0 y no funciona con vLLM, SGLang, llama.cpp ni Ollama.
- Hardware restringido: solo GPUs NVIDIA Blackwell, y la tabla Engram exige aproximadamente 97,3 GiB de RAM del host.
- Sin benchmarks: no hay datos publicados de rendimiento, latencia ni calidad, lo que impide validar el modelo frente a alternativas antes de desplegarlo.
- Paridad no garantizada: el autor no reclama paridad de bytes con la fuente fijada para el pack completo ni paridad de comportamiento con el conversor stock, ya que se aplico un parche local de re-cuantizacion MXFP4 en las tablas Engram.
- Modelo sin censura: el checkpoint de origen ha sido ajustado para eliminar filtros de seguridad; no se documenta el alcance de ese ajuste ni sus efectos, y su uso en produccion orientada al publico exige controles adicionales.
- Sesgos y alucinacion: no hay informacion disponible sobre sesgos conocidos ni tasas de alucinacion del modelo base ni del ajuste sin censura.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: los 524.288 tokens son un valor configurado en Basalt, no un maximo nativo del pack; superarlo no esta soportado por la configuracion verificada.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin censura recae en el desplegador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sepfy/DeepSeek-V4.1-Flash-1214-Uncensored-Native-MXFP4-Engram-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fuente fijada (OpenUncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/tree/9b1a13fd6656c47aab4b6e0031e504b1db046ad6
- Organizacion DeepSeek-AI: https://huggingface.co/deepseek-ai
- Organizacion OpenUncensored: https://huggingface.co/OpenUncensored
- Sitio de OpenUncensored: https://openuncensored.com
- Motor Basalt: https://github.com/jesdga95/basalt
- Conversor de Basalt (commit usado): https://github.com/jesdga95/basalt/tree/c2fe821ba4e809c6837d26b201d79ccbff75e67e
- Basalt v0.8.0 (commit de release probado): https://github.com/jesdga95/basalt/tree/bb70ebecd4fa0a0413aceaa42922f36b3fe810b7
