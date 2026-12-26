# Senithkay/Deskcut-Small-q4f16_1-MLC

## Resumen

Deskcut Small (q4f16_1, MLC) es un modelo de generacion de texto de 350 millones de parametros desarrollado por el usuario Senithkay, derivado por fine-tuning de LiquidAI/LFM2.5-350M. Su proposito es muy concreto: convertir peticiones en lenguaje natural de edicion de video (del tipo "corta en 4:00 y anade una transicion de cubo ahi") en una lista estructurada de ediciones en formato JSON. No es un modelo de chat general, sino un componente especializado con un unico formato de prompt.

El modelo se distribuye ya convertido a formato MLC con cuantizacion `q4f16_1` (0,2 GB de repositorio) para ejecutarse directamente en el navegador mediante WebLLM, lo que lo hace relevante como ejemplo de inferencia local en cliente para tareas de asistencia dentro de aplicaciones web. El modelo base es un transformer de Liquid AI, aunque la informacion disponible no detalla su arquitectura interna ni su longitud de contexto.

La licencia LFM Open License v1.0 limita el uso comercial en su seccion 5, y el propio autor advierte de que el modelo no esta respaldado por Liquid AI y de que comete errores, por lo que Deskcut valida las respuestas y muestra cada edicion antes de aplicarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LiquidAI/LFM2.5-350M; detalles internos no disponibles) |
| Parametros totales | 350M (segun el modelo base LFM2.5-350M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16_1 (MLC) |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (other), con limitacion de uso comercial en la seccion 5 |
| Formato de pesos | MLC / WebLLM (q4f16_1) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M y fue fine-tuneado con peticiones sinteticas de edicion (synthetic editing requests) para especializarse en la tarea de traducir ordenes de edicion de video en JSON. Posteriormente se convirtio a formato MLC con la configuracion `q4f16_1` para su ejecucion en navegador con WebLLM.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas como RLHF o DPO. Tampoco hay datos sobre innovaciones tecnicas especificas mas alla de la cuantizacion heredada del pipeline MLC.

## Capacidades

- Traduccion de peticiones de edicion de video en ingles a una lista de ediciones en JSON.
- Un unico formato de prompt, orientado a peticiones cortas.
- Inferencia en el navegador via WebLLM, aprovechando WebGPU con la extension `shader-f16`.
- No es un modelo de chat general ni soporta conversacion multi-turno libre.
- No interpreta el contenido audiovisual del video: las peticiones que dependen de contenido se etiquetan para que las resuelva un modelo mayor.
- No disponible informacion sobre tool calling, razonamiento multi-paso o multilingueismo (solo ingles).

## Casos de uso

- **Asistente integrado en la web de edicion (Deskcut)**: recibir una orden escrita por el usuario y devolver las ediciones en JSON para que la aplicacion las aplique; su tamano de 0,2 GB permite ejecutarlo en cliente sin servidor.
- **Edicion rapida sin conexion en el navegador**: al ejecutarse con WebLLM y WebGPU, funciona como asistente local en aplicaciones web de edicion de video sin enviar datos a un backend.
- **Prototipado de asistentes especializados en dominios concretos**: servir de ejemplo de fine-tuning de un modelo de 350M para traducir peticiones naturales a una DSL JSON, reproducible en navegador.
- **Integracion en pipelines con validacion previa**: como el autor indica que comete errores, Deskcut valida la salida y muestra cada edicion antes de aplicarla; este patron es reutilizable en cualquier flujo que necesite confirmacion.
- **Preprocesado de solicitudes que requieren un modelo mayor**: el modelo clasifica y etiqueta las peticiones dependientes de contenido audiovisual para delegarlas en un modelo de mayor capacidad.
- **Demostraciones de inferencia on-device** con WebGPU en entornos educativos o de investigacion sobre despliegue web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso del repositorio: 0,2 GB en cuantizacion q4f16_1, lo que facilita ejecucion en dispositivos de consumo.
- Requiere WebGPU con soporte de `shader-f16`.
- GPU recomendadas: no disponibles de forma especifica; al ejecutarse en navegador depende de la GPU del cliente con WebGPU activo.
- Compatible con la libreria WebLLM para `LFM2.5-350M-q4f16_1` (version `v0_2_87`).
- Opciones de despliegue: WebLLM / MLC-LLM en navegador; otros formatos (GGUF, vLLM, Ollama) no disponibles en esta distribucion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso principal |
|---|---|---|---|---|
| Deskcut Small (q4f16_1, MLC) | 350M | no disponible | LFM Open License v1.0 (limitacion comercial) | Edicion de video a JSON en navegador |
| LiquidAI/LFM2.5-350M | 350M | no disponible | LFM Open License v1.0 | Modelo base de proposito general |
| Otros modelos de 350M especializados | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta pensado para un unico formato de prompt y peticiones cortas, principalmente en ingles; no es un modelo de chat general.
- No entiende el contenido del video; las peticiones que dependen de ello solo se etiquetan.
- El autor advierte de que comete errores; por eso Deskcut valida las respuestas y muestra las ediciones antes de aplicarlas.
- La licencia LFM Open License v1.0 incluye una limitacion de uso comercial en la seccion 5; revisar antes de uso en produccion.
- No es un modelo de Liquid AI ni cuenta con su respaldo.
- No hay informacion sobre sesgos conocidos ni sobre riesgo de alucinacion especifica aparte del aviso del autor.
- Requiere WebGPU con `shader-f16`; sin este soporte no funciona.

## Enlaces

- Hugging Face: https://huggingface.co/Senithkay/Deskcut-Small-q4f16_1-MLC
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- WebLLM: https://webllm.mlc.ai/
- Aplicacion Deskcut: https://video.fourzerofo.com/
