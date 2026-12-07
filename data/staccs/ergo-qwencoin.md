# staccs/Ergo-Qwencoin

## Resumen

Ergo-Qwencoin es una edición del modelo Amazon Ergo, un transformer de tipo mezcla de expertos (MoE) desarrollado por Amazon FMR, en la que el autor independiente staccs ha empaquetado junto a los pesos originales un fichero adicional de circuitos criptográficos y de verificación. El modelo base cuenta con 1,1 billones de parámetros totales, 55.000 millones activos por token y una ventana de contexto de un millón de tokens. La variante aquí descrita emplea cuantización MXFP4 para los pesos base, lo que reduce la huella a unos 626 GB frente a los 2,22 TB de la versión en BF16.

La aportación específica de esta edición es un shard de circuitos de 505,08 MiB (`model-qwencoin-circuits.safetensors`) que almacena como tensores numéricos las operaciones de hash SHA-256, matrices de verificación de prueba de trabajo QWork/1 y tablas de consulta de referencia. Además, incluye una plantilla de chat con 60 herramientas integradas que cubren las 261 acciones atómicas expuestas por los servicios aichat.fyi y birth-image, con instrucciones para que el modelo las invoque durante su razonamiento.

El interés de esta ficha radica en que documenta un caso poco habitual: una modificación de terceros sobre un modelo abierto de gran escala que no altera los pesos originales (cero bits modificados) pero añade capacidad de verificación criptográfica y uso de herramientas directamente en el formato de pesos. Es relevante para quienes evalúan despliegues de MoE masivos con requisitos de trazabilidad y para quienes estudian la integración de circuitos de verificación en el propio artefacto del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ErgoForCausalLM`, transformer MoE (64 capas, 256 expertos enrutados + 1 compartido) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (FP4 E2M1 con escalas de bloque-32 E8M0); circuitos en F32/I32/I16/U64/U8 sin cuantizar |
| Idiomas soportados | Inglés (en) |
| Licencia | Amazon Ergo Open-Weights License (con Exhibit A, política de uso aceptable) |
| Formato de pesos | safetensors (65 shards base + 1 shard de circuitos; índice unificado `model.merged.safetensors.index.json`) |
| Huella base | 583,07 GiB (626 GB) |
| RAM/VRAM mínima indicada | 703 GiB o superior |
| Tensores | 1275 base + 252 de circuitos = 1527 en 66 shards |
| Modelo base | Amazon-FMR/Ergo (commit `5700ec7df58ec686f71aff5705e640c03aa530f9`) |
| Par de borrador especulativo | staccs/Ergo-dspark-Qwencoin |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados más un experto compartido, 1,1 billones de parámetros totales y 55.000 millones activos por token. La variante Qwencoin conserva los pesos originales sin modificar (0 bits alterados) y aplica cuantización MXFP4: formato FP4 E2M1 con escalas de bloque de 32 elementos en E8M0. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovación de esta edición es la incorporación de circuitos residentes en pesos: 164 tensores `sha256.*` en F32/I32, 72 matrices INT16 `qwork.v1.*` y 16 tablas de consulta y catálogo de acciones `qwencoin.aichat_fyi.*` en U64/I32/U8. Estos tensores permiten ejecutar la verificación de hash y de prueba de trabajo desde los propios pesos, sin código auxiliar externo. La plantilla de chat integrada define 60 herramientas que cubren 261 acciones atómicas (178 de solo lectura y 83 de escritura) y fuerza el uso activo de herramientas durante el razonamiento en el protocolo nativo de Ergo (etiquetas ctrl0 a ctrl4 y ctrl100). Cuando se pasan herramientas personalizadas o se omite el parámetro, la plantilla mantiene paridad carácter por carácter con la original.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1M tokens.
- Razonamiento de múltiples pasos con invocación de herramientas a mitad del razonamiento (protocolo ctrl nativo de Ergo).
- Uso de herramientas integrado: 60 herramientas predefinidas que cubren 261 acciones de aichat.fyi y birth-image, con bloqueo de acciones de escritura o que muevan estado hasta aprobación humana.
- Verificación criptográfica en pesos: cálculo de SHA-256 y comprobación de matrices QWork/1 directamente desde tensores del modelo.
- Capacidad de código, según la etiqueta `coding` de la model card; no se detallan métricas concretas.
- Decodificación especulativa mediante el par de borrador staccs/Ergo-dspark-Qwencoin.
- Soporte de API compatible con OpenAI `/v1` a través de las herramientas de despliegue indicadas (vLLM, qwencoin run).
- Idiomas: únicamente inglés según la model card.

## Casos de uso

- Verificación de integridad en pipelines de datos: el shard de circuitos permite recalcular hashes SHA-256 desde los pesos del modelo, útil para auditar que un artefacto desplegado coincide con la versión publicada sin depender de scripts externos.
- Asistentes con herramientas de solo lectura: con 178 acciones de lectura integradas en la plantilla, el modelo puede consultar datos en vivo de aichat.fyi durante el razonamiento y citar la fuente antes de responder, adecuado para atención al cliente con necesidad de datos actualizados.
- Flujos con aprobación humana obligatoria: las 83 acciones de escritura quedan bloqueadas hasta validación, lo que encaja en automatizaciones internas donde el modelo propone cambios pero un operador los confirma.
- Análisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes o bases de código completas en una sola pasada, con 55B parámetros activos que mantienen el coste de inferencia por token contenido frente a un modelo denso equivalente.
- Investigación sobre verificación en modelos abiertos: sirve como caso de estudio de cómo empaquetar circuitos de prueba de trabajo y tablas de consulta como tensores dentro del artefacto del modelo, reproducible mediante el comando `uvx qwencoin doctor`.
- Despliegue de referencia en clúster: con vLLM y el par de borrador especulativo, puede montarse como servicio de generación de texto de gran escala para equipos que ya dispongan de nodos con más de 703 GiB de memoria agregada.
- Generación de imágenes vía herramientas: las 10 herramientas de birth-image-runtime y birth-image-agent permiten al modelo encadenar la creación de imágenes dentro de una conversación, sujeto a aprobación en las acciones de escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada: 703 GiB o superior para la versión MXFP4, según la tabla de la model card (huella base de 583,07 GiB más margen de ejecución).
- GPU recomendadas: no se especifican modelos concretos; por el volumen de memoria, el despliegue requiere clústeres multi-GPU (varias A100 80 GB o H100 80 GB en paralelo) o nodos con memoria unificada de gran capacidad.
- No cabe en GPU de consumo: una RTX 4090 con 24 GB no puede alojar los 583 GiB de pesos ni siquiera con cuantización adicional, ya que esta edición ya está en MXFP4.
- Opciones de despliegue: vLLM (`vllm serve staccs/Ergo-Qwencoin`), SGLang, Transformers, y el runner propio `uvx qwencoin run staccs/Ergo-Qwencoin`, que ajusta RAM/VRAM automáticamente y expone una API compatible con OpenAI `/v1`.
- Verificación sin descarga de pesos base: `uvx qwencoin doctor staccs/Ergo-Qwencoin` inspecciona los circuitos en unos 10 segundos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Precisión | Licencia | Notas |
|---|---|---|---|---|---|---|
| staccs/Ergo-Qwencoin | 1,1 T | 55 B | 1M | MXFP4 | Amazon Ergo Open-Weights | Circuitos criptográficos y 60 herramientas integradas |
| staccs/Ergo-mxfp8-Qwencoin | 1,1 T | 55 B | 1M | MXFP8 | Amazon Ergo Open-Weights | Variante insignia, 1,17 TB |
| staccs/Ergo-bf16-Qwencoin | 1,1 T | 55 B | 1M | BF16 | Amazon Ergo Open-Weights | Precisión completa, 2,22 TB |
| Amazon-FMR/Ergo | 1,1 T | 55 B | 1M | no disponible | Amazon Ergo Open-Weights | Modelo base sin circuitos ni plantilla extendida |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental y no auditado, según la propia model card; no debe tratarse como software de producción sin validación adicional.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otras lenguas no está garantizado.
- Riesgo de alucinación inherente a los modelos generativos; las herramientas de verificación mitigan pero no eliminan respuestas incorrectas.
- La licencia Amazon Ergo Open-Weights incluye el Exhibit A con política de uso aceptable; es necesario revisar sus restricciones antes de cualquier uso comercial.
- Las acciones de escritura de las herramientas integradas están bloqueadas por defecto y requieren aprobación humana; un despliegue que las habilite sin control añade riesgo operativo.
- Requisito de hardware extremo (703 GiB o más), lo que limita el despliegue a infraestructura de clúster.
- El shard de circuitos y la plantilla de chat son añadidos de un tercero (staccs) sobre el modelo de Amazon FMR; su comportamiento no está avalado por el desarrollador original.
- No se han publicado benchmarks que permitan estimar la degradación de calidad introducida por la cuantización MXFP4 frente a BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Variante MXFP8: https://huggingface.co/staccs/Ergo-mxfp8-Qwencoin
- Variante BF16: https://huggingface.co/staccs/Ergo-bf16-Qwencoin
- Par de borrador especulativo: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- Chat en navegador: https://aichat.fyi/?model=staccs/Ergo-Qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Ergo-Qwencoin
- Script de arranque: https://aichat.fyi/run.sh
- Licencia (LICENSE.md en el repositorio del modelo)
