# Othmanqw12/ai-point-tracker

## Resumen

`Othmanqw12/ai-point-tracker` no es un modelo entrenado por su autor, sino un repositorio de distribucion de pesos en formato ONNX que el plugin de After Effects "AI Point Tracker" descarga en su primer uso. El repositorio agrupa cuatro componentes de vision por computador de terceros: TAPNext++ (Google DeepMind) para seguimiento de puntos, RT-DETR R18 (variante `rtdetr_r18vd_coco_o365`) para deteccion de objetos y Florence-2-base-ft (Microsoft) para tareas vision-lenguaje. El autor solo realiza la exportacion y empaquetado; cada archivo conserva su licencia original.

El interes practico del repositorio es que ofrece una cadena completa de modelos ONNX listos para ejecucion en local, orientada a seguimiento de puntos y deteccion en postproduccion de video. No hay informacion sobre parametros, contexto ni datos de entrenamiento propios, porque no se trata de un modelo unico sino de un contenedor de artefactos. El tamano del repositorio es de 5,5 GB y no registra descargas en el momento de la consulta.

La relevancia es limitada fuera de su caso de uso: sirve como ejemplo de empaquetado de modelos ONNX para plugins de escritorio y de gestion de licencias heterogeneas (Apache-2.0 y MIT) dentro de un mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio con varios modelos: TAPNext++, RT-DETR R18, Florence-2-base-ft) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX; variantes `_coreml` para Mac) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (TAPNext++, RT-DETR) y MIT (Florence-2) |
| Formato de pesos | ONNX (`tapnextpp_256.onnx`, `tapnextpp_512.onnx`, variantes `_coreml`, `rtdetr_r18vd_coco_o365.onnx`, `vision_encoder.onnx`, `embed_tokens.onnx`, `encoder_model.onnx`, `decoder_model_merged.onnx`, `tokenizer.json`) |

## Arquitectura y entrenamiento

El repositorio no documenta arquitecturas ni procesos de entrenamiento propios. Los componentes incluidos son: TAPNext++ en dos resoluciones (256 y 512) para seguimiento de puntos, con variantes `_coreml` en las que `Exp(x)` se reescribe como `Pow(e, x)` sin alterar resultados, para compatibilidad con CoreML en Mac; RT-DETR R18, un detector de objetos transformer en tiempo real exportado desde `onnx-community/rtdetr_r18vd_coco_o365`; y Florence-2-base-ft, exportado por `onnx-community/Florence-2-base-ft` en cinco artefactos (vision encoder, embeddings de tokens, encoder, decoder fusionado y tokenizer).

No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Seguimiento de puntos en video mediante TAPNext++ a resoluciones 256 y 512.
- Deteccion de objetos con RT-DETR R18 sobre clases COCO y Objects365.
- Tareas vision-lenguaje con Florence-2-base-ft: captioning, deteccion con prompts de texto y grounding, segun el modelo original.
- Ejecucion en local mediante ONNX Runtime.
- Compatibilidad con CoreML en macOS para las variantes `_coreml` de TAPNext++.
- Integracion como backend de un plugin de After Effects ("AI Point Tracker").
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Seguimiento de puntos en postproduccion: TAPNext++ permite anclar elementos graficos a puntos de un clip de video a lo largo del tiempo, que es el proposito declarado del plugin que consume estos pesos.
- Rotoscopia asistida: el seguimiento de puntos a 256 o 512 de resolucion sirve como paso previo para mascaras y estabilizacion en edicion.
- Deteccion de objetos en metraje: RT-DETR R18 puede localizar personas, vehiculos y objetos COCO/Objects365 para etiquetado automatico o recorte.
- Descripcion y grounding de fotogramas: Florence-2-base-ft permite generar captions o localizar regiones descritas en texto, util para catalogar material de archivo.
- Prototipado de pipelines de vision en local: los ONNX se pueden cargar con ONNX Runtime o ejecutar en navegador con `onnxruntime-web`, sin depender de APIs externas.
- Distribucion de modelos en aplicaciones de escritorio: el repositorio ilustra un patron de descarga bajo demanda de pesos de terceros con licencias separadas.
- Validacion de exportaciones ONNX: util para comparar el comportamiento de los grafos originales frente a las variantes `_coreml`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 5,5 GB en disco, pero no se desglosa el tamano por archivo ni el consumo en memoria de cada grafo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; al ser modelos ONNX de vision, es probable que quepan en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), CoreML en macOS para las variantes `_coreml`, y potencialmente `onnxruntime-web`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-point-tracker (este repo) | Paquete ONNX de vision | No disponible | No disponible | Apache-2.0 / MIT | Hugging Face, 0 descargas |
| TAPNext++ (original, Google DeepMind) | Seguimiento de puntos | No disponible | No disponible | Apache-2.0 | Pesos originales fuera de este repo |
| RT-DETR R18 (`onnx-community/rtdetr_r18vd_coco_o365`) | Deteccion de objetos | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Florence-2-base-ft (Microsoft) | Vision-lenguaje | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo propio: cualquier evaluacion de calidad debe hacerse sobre los modelos originales de Google DeepMind, Microsoft y `onnx-community`.
- Licencias heterogeneas: TAPNext++ y RT-DETR son Apache-2.0, mientras que Florence-2 es MIT; es necesario respetar cada licencia por separado en uso comercial.
- No hay model card tecnica con parametros, contexto ni idiomas, lo que dificulta la evaluacion previa.
- El repositorio registra 0 descargas y 2 likes, sin senales de adopcion ni validacion por la comunidad.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma para los componentes incluidos.
- El uso esta ligado a un plugin de After Effects; fuera de ese contexto la utilidad es la de los modelos subyacentes.
- No se especifican requisitos de hardware ni latencias, lo que impide garantizar un rendimiento en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Othmanqw12/ai-point-tracker
- RT-DETR R18 en ONNX Community: https://huggingface.co/onnx-community/rtdetr_r18vd_coco_o365
- Florence-2-base-ft en ONNX Community: https://huggingface.co/onnx-community/Florence-2-base-ft
- Florence-2-base-ft original (Microsoft): https://huggingface.co/microsoft/Florence-2-base-ft
- TAPNext++ (Google DeepMind): no disponible en la informacion proporcionada
