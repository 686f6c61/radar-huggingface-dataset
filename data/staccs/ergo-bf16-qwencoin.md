# staccs/Ergo-bf16-Qwencoin

## Resumen

Ergo-bf16-Qwencoin es una edición derivada del modelo Amazon Ergo, un transformer de tipo mezcla de expertos (MoE) desarrollado por Amazon FMR. El modelo base cuenta con 1,1 billones de parámetros totales y 55.000 millones activos por token, 64 capas y una ventana de contexto de hasta 1 millón de tokens. Esta variante, publicada por el usuario staccs bajo el paraguas del proyecto QwenCoin, no modifica ningún peso del modelo original: añade un fichero complementario de circuitos criptográficos y una plantilla de chat con herramientas integradas.

El problema que aborda esta edición es la verificación criptográfica dentro del propio modelo. El fichero `model-qwencoin-circuits.safetensors` almacena operaciones SHA-256, matrices de verificación de proof-of-work (QWork/1) y tablas de consulta como tensores numéricos, de modo que las comprobaciones se ejecutan a partir de los pesos en lugar de depender de código auxiliar externo. Además, la plantilla de chat incorpora 60 herramientas que cubren 261 acciones atómicas de las plataformas aichat.fyi y birth-image.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de escala extrema (2,2 TB en bfloat16) que solo es desplegable en infraestructura de centro de datos; por otro, ilustra una práctica emergente de empaquetar lógica de verificación y agentes directamente en el artefacto del modelo. La licencia es la Amazon Ergo Open-Weights License, con restricciones específicas de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (transformer MoE, 64 capas, 256 expertos enrutados + 1 compartido) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones (aproximado, según model card) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Ninguno en este repositorio (solo bfloat16); existe variante MXFP8 en la familia |
| Idiomas soportados | Inglés (en) |
| Licencia | Amazon Ergo Open-Weights License (con Exhibit A de políticas de uso aceptable) |
| Formato de pesos | safetensors (bfloat16), 65 shards, 2063,6 GiB; fichero de circuitos adicional de 505,08 MiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados más un experto compartido, y 1,1 billones de parámetros totales de los que se activan unos 55.000 millones por token. La ventana de contexto alcanza 1 millón de tokens. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles en la información proporcionada.

La innovación de esta edición QwenCoin es el empaquetado de circuitos de verificación como tensores: 164 tensores SHA-256 en F32/I32, 72 matrices INT16 de QWork/1 y 16 tablas de consulta de aichat.fyi en U64/I32/U8, sumando 252 tensores en un único fichero safetensors. La plantilla de chat horneada define 60 herramientas (32 del núcleo `rails/tools.py`, más `qwork_eval`, 18 de aichat.fyi y 10 de birth-image) que cubren 261 acciones atómicas, con uso obligatorio de herramientas durante el razonamiento en el protocolo nativo de Ergo (etiquetas de control `<ctrl0>` a `<ctrl4>` y `<ctrl100>`). Cuando se pasan herramientas personalizadas o ninguna, la plantilla mantiene paridad carácter por carácter con el modelo original.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto de hasta 1 millón de tokens.
- Capacidades de programación (etiqueta `coding` en el repositorio).
- Uso de herramientas integrado: 60 herramientas horneadas en la plantilla de chat, con invocación obligatoria durante el razonamiento.
- Verificación criptográfica interna: cálculo SHA-256 y comprobación de proof-of-work QWork/1 ejecutados desde los pesos.
- Consulta de tablas de referencia de aichat.fyi y acciones de birth-image-runtime y birth-image-agent.
- Separación de acciones de solo lectura (178) y de escritura (83), con bloqueo de acciones que modifican estado hasta aprobación humana.
- Soporte multilingüe limitado al inglés según la model card.
- Compatibilidad con endpoints y despliegue en transformers y vLLM.

## Casos de uso

- Verificación de pruebas de trabajo en pipelines de minería o registro: el modelo puede evaluar matrices QWork/1 directamente desde sus pesos, sin necesidad de invocar bibliotecas externas, lo que simplifica la auditoría del proceso de verificación.
- Auditoría de integridad de artefactos: las operaciones SHA-256 residentes permiten calcular y contrastar hashes de ficheros dentro del propio flujo de inferencia, útil en sistemas de cadena de custodia documental.
- Asistentes conversacionales de dominio amplio: con 1 millón de tokens de contexto, el modelo puede mantener conversaciones extensas con documentación completa de un proyecto sin truncar.
- Generación de código asistida por herramientas: la plantilla horneada permite que el modelo consulte APIs y verifique resultados intermedios antes de emitir código, integrándose en flujos de CI/CD.
- Agentes de consulta de información en vivo: las 18 herramientas de aichat.fyi permiten al modelo buscar hechos actualizados durante el razonamiento y citar fuentes.
- Automatización de tareas de imagen con aprobación humana: las 10 herramientas de birth-image quedan disponibles para acciones de solo lectura, mientras las de escritura requieren confirmación explícita.
- Investigación sobre verificación en modelos: el empaquetado de circuitos como tensores sirve de base para estudiar hasta qué punto la lógica de verificación puede residir en los pesos en lugar de en código externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2065,6 GiB incluyendo pesos y caché KV fp16 a 8192 tokens (2,00 GiB); el estado de atención lineal no se contabiliza.
- El modelo no cabe en GPUs de 24 GB ni de 36 GB; tampoco en el pool HIP medido de 107,87 GiB de un Strix Halo de 128 GB.
- Despliegue recomendado en clústeres multi-GPU de centro de datos (A100, H100, H200) con agregación de memoria superior a 2 TB.
- Opciones de despliegue soportadas: transformers y vLLM con safetensors. No hay GGUF cuantizado en este repositorio.
- TensorFold (ROCm, MLX, MPS) está anunciado pero no operativo: los loaders están en pull requests abiertas y no se ha generado ningún token desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo-bf16-Qwencoin (este) | 1,1 B / 55 mM | 1 M | Amazon Ergo Open-Weights | Pesos abiertos bf16, 2,2 TB |
| Amazon-FMR/Ergo-bf16 (base) | 1,1 B / 55 mM | 1 M | Amazon Ergo Open-Weights | Pesos abiertos bf16 |
| staccs/Ergo-mxfp8-Qwencoin | 1,1 B / 55 mM | 1 M | Amazon Ergo Open-Weights | Pesos MXFP8, 1,17 TB |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría. Otras familias MoE de escala comparable (por ejemplo, variantes de más de 500.000 millones de parámetros) no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental y no auditado: la propia model card lo califica de software de investigación sin auditoría.
- Solo disponible en inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos; las herramientas de verificación mitigan pero no eliminan este riesgo.
- Licencia Amazon Ergo Open-Weights con Exhibit A de uso aceptable: es necesario revisar las restricciones antes de cualquier uso comercial.
- Tamaño prohibitivo: 2,2 TB de pesos en bfloat16 impiden el despliegue en hardware de consumidor o en estaciones de trabajo convencionales.
- El modo de circuitos figura como "pending bake": no hay manifiesto `qwencoin-circuits.json` que cubra el fichero de circuitos incluido.
- TensorFold no está operativo; no se ha validado la generación de tokens en ROCm, MLX ni MPS.
- La plantilla de chat impone uso de herramientas durante el razonamiento cuando no se especifican herramientas; conviene verificar el comportamiento en producción.
- Las acciones de escritura quedan bloqueadas hasta aprobación humana, lo que limita la automatización completa de ciertos flujos.
- No se han publicado benchmarks ni métricas de latencia o throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Ergo-bf16-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Variante MXFP8: https://huggingface.co/staccs/Ergo-mxfp8-Qwencoin
- Borrador especulativo: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
