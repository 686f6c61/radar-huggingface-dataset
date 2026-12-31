# target4860/VisTrekCoder-9B

## Resumen

VisTrekCoder-9B es un modelo multimodal de generacion y edicion de codigo para artefactos visuales (graficos, dashboards, visualizaciones HTML/SVG), desarrollado por el usuario target4860 como un fine-tuning supervisado de Qwen3.5-9B. Recibe instrucciones en ingles, imagenes de referencia opcionales y el historial de peticiones previas junto con el ultimo codigo fuente, y devuelve un archivo fuente completo que puede revisarse en el turno siguiente.

El modelo resuelve el problema del coding agent visual multi-turno: mantener requisitos anteriores (colores, tooltips, orden) mientras se aplican ediciones sucesivas sobre el mismo artefacto. Con 9.409.813.744 parametros en BF16, arquitectura Qwen3.5 y soporte nativo en Transformers y vLLM, esta pensado para integrarse en pipelines de generacion de codigo asistida por imagen. Se publica bajo licencia Apache 2.0, con un dataset propio asociado (VisTrek-180K) y un benchmark propio (VisTrekBench); el modelo lleva apenas dias en el Hub (creado el 24 de diciembre de 2026, actualizado el 31 del mismo mes) con 55 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal, pipeline image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `max_model_len=16384`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | Apache 2.0 (datos de entrenamiento y benchmark con terminos propios) |
| Formato de pesos | safetensors, BF16, 4 shards, 18.82 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 con capacidad de entrada image-text-to-text. Los pesos se modificaron mediante supervised fine-tuning orientado a visual coding, con el dataset VisTrek-180K como datos de entrenamiento. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo etapas adicionales de RLHF o DPO.

La innovacion practica reside en el protocolo de interaccion: cada respuesta contiene un archivo fuente completo, de modo que el siguiente turno puede recibir el historial de peticiones y el codigo anterior para preservar requisitos previos. El modelo se usa con la plantilla de chat de Qwen (`im_start`/`im_end`) y acepta imagen de referencia mediante tokens especiales de vision (`vision_start`, `image_pad`, `vision_end`) en el contenido del usuario.

## Capacidades

- Generacion de codigo fuente completo para artefactos visuales (HTML, SVG y graficos interactivos).
- Edicion multi-turno de codigo preservando requisitos anteriores (colores, tooltips, orden).
- Codigo guiado por imagen: soporte de entrada multimodal con imagenes de referencia.
- Generacion de graficos con interactividad, tooltips y hover.
- Seguimiento de instrucciones en formato de agente unico (system prompt de visualization coding agent).
- Instrucciones en ingles.
- Compatible con endpoints y despliegue via vLLM.
- No se documentan capacidades de tool calling, razonamiento math o audio en la informacion disponible.

## Casos de uso

- Generacion automatizada de graficos interactivos: a partir de datos y una instruccion en lenguaje natural, el modelo produce un archivo HTML/SVG con grafico de barras, leyendas y tooltips listo para renderizar.
- Edicion iterativa de visualizaciones: el agente recibe el codigo anterior y la nueva peticion ("ordena descendente manteniendo colores y tooltips") y devuelve el archivo completo actualizado.
- Replicacion de disenos desde captura de pantalla: con una imagen de referencia se puede pedir un dashboard o componente visual que la imite, aprovechando la entrada multimodal.
- Integracion en pipelines de CI/CD para comunicacion visual: generacion de reportes HTML con graficos a partir de salidas de tests y metricas, con revision en cada iteracion.
- Prototipado rapido de dashboards en entornos de bajo codigo: el modelo devuelve un unico archivo autonomo facil de servir desde cualquier static hosting.
- Agente de visualizacion para notebooks y herramientas de analisis: el modelo puede actuar como backend de un asistente que produce y mantiene visualizaciones a lo largo de una conversacion.
- Generacion de graficos en documentacion tecnica: a partir de tablas de datos, producir SVG o HTML embebible con estilo consistente entre iteraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza dos tablas (Table 3, tareas text-centric, y Table 4, tareas vision-centric) del benchmark VisTrekBench como imagenes, pero los valores numericos no estan incluidos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo de pesos, mas overhead de KV cache y activaciones; se recomienda entre 24 y 32 GB de VRAM para `max_model_len=16384`.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; con cuantizacion adicional no documentada podria ajustarse a GPUs de 24 GB.
- GPU consumer: el repo publica solo BF16; sin cuantizacion oficial, en RTX 4090 (24 GB) el despliegue es ajustado y requiere reducir la longitud de contexto.
- Opciones de despliegue: vLLM (soportado con `tensor_parallel_size` configurable) y Transformers; no se menciona soporte oficial de GGUF, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se documenta `temperature=0` y `max_tokens=4096` en el ejemplo de vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| VisTrekCoder-9B | 9.409.813.744 | no disponible | Si (image-text-to-text) | Apache 2.0 | Fine-tune de Qwen3.5-9B para visual coding |
| Qwen3.5-9B (base) | no disponible | no disponible | Si | no disponible en la informacion | Modelo base; sin fine-tuning para generacion de archivos visuales completos |
| VisTrekCoder-4B | no disponible | no disponible | Si | no disponible en la informacion | Hermana menor del mismo autor |
| VisTrekCoder-27B | no disponible | no disponible | Si | no disponible en la informacion | Hermana mayor del mismo autor |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado solo en ingles; se desconoce su calidad en castellano.
- Riesgo de alucinacion en codigo generado: la model card advierte explicitamente de que los programas generados deben ejecutarse en un entorno aislado y comprobarse visualmente.
- La longitud de contexto no se documenta; deben tenerse en cuenta los tokens consumidos por el historial y el codigo previo en ediciones multi-turno.
- La licencia del codigo del modelo es Apache 2.0, pero los datos de entrenamiento y los materiales del benchmark tienen terminos propios que deben revisarse por separado.
- El checkpoint es reciente (pocos dias en el Hub) y cuenta con 55 descargas y 0 likes; no hay validacion comunitaria ni documentacion de cuantizaciones oficiales.
- El sistema recomienda siempre system prompt especifico y un formato de respuesta "solo archivo completo" para que el agente funcione de forma fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/target4860/VisTrekCoder-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/target4860/VisTrek-180K
- Benchmark: https://huggingface.co/datasets/target4860/VisTrekBench-Harbor
- Variante 4B: https://huggingface.co/target4860/VisTrekCoder-4B
- Variante 27B: https://huggingface.co/target4860/VisTrekCoder-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/target4860/VisTrekCoder-9B/blob/main/LICENSE
