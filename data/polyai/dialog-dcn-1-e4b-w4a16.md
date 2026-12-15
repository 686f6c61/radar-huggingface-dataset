# PolyAI/Dialog-DCN-1-E4B-W4A16

## Resumen

Dialog-DCN-1-E4B-W4A16 es la version cuantizada a 4 bits (GPTQ W4A16, grupo de 32) de Dialog-DCN-1-E4B, un modelo de decision sobre audio desarrollado por PolyAI. No es un modelo generativo al uso: responde preguntas de opcion multiple sobre audio (por ejemplo, una llamada telefonica) directamente a partir de la senal de voz, y puede hacerlo tanto sobre grabaciones como en streaming mientras la llamada esta en curso. Es la pieza de la familia Dialog-DCN-1 orientada a agentes de voz y clasificacion de audio.

El modelo deriva de Gemma 4 E4B (fine-tune) y hereda su arquitectura multimodal de texto e imagen, adaptada aqui a la tarea de decision sobre audio. La variante W4A16 reduce el peso en disco y en memoria frente al checkpoint bf16, con la recomendacion del autor de servirla en vLLM. La licencia Apache 2.0, tanto del modelo como de su base, la hace apta para uso comercial sin restricciones adicionales.

Su relevancia actual radica en cubrir un nicho poco poblado: modelos abiertos que deciden sobre audio en tiempo real con calidad de produccion, en lugar de limitarse a transcribir. El repo ocupa 10,2 GB y el modelo acumula 121 descargas y 1 like en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 E4B (fine-tune), con capas KV-shared (24 a 41) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ W4A16, 4 bits, group size 32 (compressed-tensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers; recomendado vLLM) |

## Arquitectura y entrenamiento

Dialog-DCN-1-E4B-W4A16 es un fine-tune cuantizado de Dialog-DCN-1-E4B, que a su vez parte de Gemma 4 E4B. La arquitectura subyacente es un transformer multimodal de texto e imagen con soporte de audio, en el que las capas 24 a 41 comparten pesos de KV (`k_proj`, `v_proj` y `k_norm`). Al cargar el checkpoint bf16 en Transformers aparece un aviso de 54 pesos no utilizados correspondientes a esas capas KV-shared; el autor indica que vLLM necesita esas copias para cargar el checkpoint y que Transformers no las usa, por lo que el aviso es seguro de ignorar.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La cuantizacion es GPTQ W4A16 con group size 32, empaquetada con compressed-tensors, y el autor recomienda servir la version de 4 bits en vLLM.

## Capacidades

- Decision sobre audio: responde preguntas de opcion multiple sobre una grabacion o sobre una llamada en streaming, devolviendo la opcion con mayor probabilidad.
- Procesamiento de audio en tiempo real: disenado para preguntar repetidamente mientras la llamada avanza, no solo sobre audio ya cerrado.
- Clasificacion de audio (`audio-classification` como pipeline tag).
- Soporte multimodal de texto e imagen heredado de Gemma 4 E4B (tag `image-text-to-text`).
- Orientado a agentes de voz y flujos de decision en telefonia.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Enrutamiento de llamadas en atencion al cliente: el modelo evalua el audio de la llamada entrante y decide a que cola o agente derivarla, sin esperar a una transcripcion completa, gracias a su diseno para streaming.
- Deteccion de intencion en agentes de voz: se le formulan preguntas de opcion multiple ("¿el cliente quiere cancelar, cambiar de plan o consultar una factura?") y devuelve la opcion mas probable en cada turno.
- Control de calidad en centros de contacto: clasificar grabaciones ya cerradas segun criterios definidos (motivo de llamada, resolucion, escalado) usando el modo de preguntas sobre grabacion.
- Verificacion de identidad y cumplimiento: decidir sobre fragmentos de audio si se ha completado un paso de verificacion o si aparece un aviso legal obligatorio.
- Moderacion y deteccion de riesgo en audio: clasificar llamadas segun categorias de riesgo o abuso definidas por el operador.
- Investigacion en evaluacion de audio: servir como modelo de referencia para benchmarks de decision sobre audio como EARS-bench, AudioDecisionBench, MMAU, MMSU y MMAR.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la familia Dialog-DCN-1 en bf16; la model card no desglosa resultados especificos para la variante W4A16. La metrica es exactitud (accuracy), mayor es mejor.

| Modelo | Overall | EARS-bench | AudioDecisionBench | MMAU | MMSU | MMAR |
|---|---|---|---|---|---|---|
| Dialog-DCN-1-30B-A3B | 0.786 | 0.911 | 0.817 | 0.727 | 0.814 | 0.662 |
| Dialog-DCN-1-7B | 0.754 | 0.890 | 0.813 | 0.695 | 0.760 | 0.614 |
| Dialog-DCN-1-1.7B | 0.711 | 0.881 | 0.784 | 0.642 | 0.693 | 0.556 |
| Dialog-DCN-1-E4B | 0.669 | 0.877 | 0.769 | 0.569 | 0.671 | 0.457 |

Notas de evaluacion: Overall es la media de los cinco benchmarks; AudioDecisionBench se puntua sobre sus 1.989 preguntas publicas y MMAU sobre su conjunto test-mini de 1.000 preguntas. La respuesta del modelo es la opcion con mayor probabilidad. El modelo E4B es el menos potente de la familia en estos benchmarks, con 0.669 de Overall.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repo ocupa 10,2 GB en disco, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada; el autor recomienda servir la version 4-bit en vLLM.
- Cabe en GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: vLLM (recomendado por el autor para los pesos 4-bit), Transformers; el proyecto incluye un servidor de streaming en el repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Overall (benchmarks del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dialog-DCN-1-E4B-W4A16 | E4B (4-bit GPTQ W4A16) | No disponible | 0.669 (bf16 E4B) | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-7B-W4A16 | 7B (4-bit) | No disponible | 0.754 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-30B-A3B-W4A16 | 30B-A3B (4-bit) | No disponible | 0.786 | Apache 2.0 | Hugging Face |
| Dialog-DCN-1-1.7B | 1.7B (solo bf16) | No disponible | 0.711 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada. Dentro de la propia familia, E4B es la variante con menor puntuacion global; la 1.7B, pese a ser mas pequena, obtiene mejor Overall (0.711 frente a 0.669), y la 7B y la 30B-A3B quedan por encima.

## Limitaciones y advertencias

- El modelo es de decision sobre audio, no un generador de texto libre: su salida es la opcion de mayor probabilidad entre las ofrecidas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma 4 E4B puede heredar los sesgos de su modelo base.
- Riesgo de alucinacion: no se documenta, pero al tratarse de una tarea de clasificacion el riesgo se manifiesta como decisiones erroneas mas que como texto inventado.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Licencia: Apache 2.0, sin restricciones adicionales para uso comercial; el modelo base tambien es Apache 2.0 y el fichero NOTICE lo identifica.
- Aviso al cargar en Transformers: aparecen 54 pesos no utilizados (capas KV-shared 24 a 41); es seguro ignorarlo, pero vLLM necesita esas copias para cargar el checkpoint.
- Los benchmarks publicados corresponden a la version bf16; no hay datos especificos de la variante W4A16, por lo que puede haber una degradacion de precision no cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B-W4A16
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-E4B
- Modelo base original (Gemma 4 E4B): https://huggingface.co/google/gemma-4-E4B-it
- Codigo y servidor de streaming: https://github.com/PolyAI-LDN/dialog-dcn-1
- Pagina del modelo: https://poly.ai/dialog-dcn-1
- Coleccion de la familia: https://huggingface.co/collections/PolyAI/dialog-dcn-1-6b17202d7673b011a1c72912
- Benchmark EARS-bench: https://huggingface.co/datasets/PolyAI/EARS-bench
- Dialog-DCN-1-7B: https://huggingface.co/PolyAI/Dialog-DCN-1-7B
- Dialog-DCN-1-7B-W4A16: https://huggingface.co/PolyAI/Dialog-DCN-1-7B-W4A16
- Dialog-DCN-1-30B-A3B: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B
- Dialog-DCN-1-30B-A3B-W4A16: https://huggingface.co/PolyAI/Dialog-DCN-1-30B-A3B-W4A16
- Dialog-DCN-1-1.7B: https://huggingface.co/PolyAI/Dialog-DCN-1-1.7B
