# staccs/Ergo-mxfp8-Qwencoin

## Resumen

Ergo-mxfp8-Qwencoin es una edición derivada del modelo Ergo de Amazon FMR, un transformer de tipo Mixture-of-Experts (MoE) con 1,1 billones de parámetros totales y 55.000 millones activos por token, publicado por el usuario staccs en Hugging Face. La modificación principal no altera los pesos base del modelo original (0 bits modificados), sino que añade un shard adicional de safetensors con circuitos numéricos residentes en pesos: tablas de verificación SHA-256, matrices de proof-of-work QWork/1 y tablas de consulta de aichat.fyi.

El modelo mantiene la arquitectura ErgoForCausalLM del modelo base, con 64 capas, 256 expertos enrutados más uno compartido y una ventana de contexto de 1 millón de tokens. La relevancia de esta edición reside en su enfoque experimental: empaqueta lógica de verificación criptográfica y un catálogo de 60 herramientas directamente en el chat template, de modo que el asistente puede ejecutar comprobaciones durante su razonamiento sin depender de código auxiliar externo.

Se distribuye en precisión MXFP8 (FP8 E4M3 con escalas de bloque E8M0) y requiere infraestructura de gama alta: el repositorio ocupa 1172,8 GB y el autor indica un mínimo de 1308 GiB de RAM o VRAM para servirlo. La licencia es la Amazon Ergo Open-Weights License, con el anexo A de política de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM, transformer MoE (64 capas, 256 expertos enrutados + 1 compartido) |
| Parametros totales | 1.139.373.801.216 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP8 (FP8 E4M3 + escalas E8M0 de bloque 32); circuitos en F32/I32/I16/U64/U8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (con Exhibit A, AUP) |
| Formato de pesos | safetensors (65 shards base + 1 shard de circuitos; indice merged con 66 shards) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados y un experto compartido, que activa 55.000 millones de parámetros por token sobre un total de 1,1 billones. La versión base de Amazon FMR se distribuye en MXFP8, y esta edición preserva esos pesos sin modificar, añadiendo un shard de circuitos de 505,08 MiB con 252 tensores: 164 tensores SHA-256 en F32/I32, 72 matrices QWork/1 en INT16 y 16 tablas de consulta y catálogo de acciones de aichat.fyi en U64/I32/U8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card no los detalla. La innovación destacable es la integración de circuitos de verificación residentes en pesos y un chat template con 60 herramientas que cubren 261 acciones atómicas (178 de solo lectura y 83 de escritura), con uso obligatorio de herramientas durante el razonamiento en el protocolo nativo ctrl0 a ctrl4 y ctrl100. El autor declara paridad carácter por carácter con el modelo base cuando se pasan herramientas personalizadas o una lista vacía.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con uso de herramientas a mitad del razonamiento (protocolo ctrl0 a ctrl4 y ctrl100).
- Codificación, según la etiqueta coding de la model card.
- Llamada a funciones mediante un chat template con 60 herramientas predefinidas.
- Verificación criptográfica SHA-256 y proof-of-work QWork/1 ejecutada desde los propios pesos.
- Consulta de tablas de referencia de aichat.fyi y del catálogo de acciones de birth-image.
- Bloqueo de acciones que muevan fondos o cambien estado hasta aprobación humana.
- Soporte de decodificación especulativa mediante el modelo borrador staccs/Ergo-dspark-Qwencoin.
- Compatibilidad con endpoints y API OpenAI /v1 según las etiquetas del repositorio.
- Capacidades multimodales, de audio o de visión: no disponibles.

## Casos de uso

- Verificación de integridad en pipelines de datos: el modelo puede ejecutar comprobaciones SHA-256 directamente desde sus pesos, lo que permite auditar artefactos sin cargar librerías criptográficas externas en el entorno de inferencia.
- Asistentes con razonamiento instrumentado: el chat template fuerza el uso de herramientas durante el razonamiento, útil para construir agentes que deban consultar fuentes en vivo antes de responder.
- Atención al cliente multi-turno: la ventana de 1 millón de tokens permite mantener historiales extensos y contexto documental completo en una sola conversación.
- Generación de código en producción: la etiqueta coding y el soporte de function calling permiten integrarlo en pipelines de CI/CD para revisión y generación de parches, con la cautela de su enorme huella de memoria.
- Investigación sobre seguridad de agentes: el catálogo de 261 acciones con separación entre lectura y escritura y el bloqueo de operaciones sensibles lo convierten en un banco de pruebas para estudiar permisos y aprobación humana.
- Prototipado de proof-of-work y protocolos de consenso: las matrices QWork/1 en INT16 permiten experimentar con verificación de trabajo integrada en el modelo.
- Evaluación de técnicas de cuantización extrema: al conservar los pesos base intactos junto a circuitos sin cuantizar, sirve para comparar el efecto de MXFP8 frente a BF16 o MXFP4 en la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM mínima indicada por el autor: 1308 GiB o más para servir los safetensors.
- Huella base de pesos: 1087,07 GiB, más el shard de circuitos de 505,08 MiB.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, se requiere un clúster multi-GPU de clase H100 o superior. No cabe en ninguna GPU de consumo.
- Opciones de despliegue: vLLM (`vllm serve`), SGLang, Transformers, y el runner propietario `uvx qwencoin run` con API OpenAI /v1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Ergo-mxfp8-Qwencoin | 1,1 B / 55 B | 1 M | MXFP8 | Amazon Ergo Open-Weights | Hugging Face, 110 descargas |
| staccs/Ergo-Qwencoin | 1,1 B / 55 B | 1 M | MXFP4 | Amazon Ergo Open-Weights | Hugging Face (626 GB) |
| staccs/Ergo-bf16-Qwencoin | 1,1 B / 55 B | 1 M | BF16 | Amazon Ergo Open-Weights | Hugging Face |
| Amazon-FMR/Ergo-mxfp8 | 1,1 B / 55 B | 1 M | MXFP8 | Amazon Ergo Open-Weights | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental y no auditado, según advierte el propio autor; no debe tratarse como software listo para producción sin evaluación propia.
- Solo soporta inglés, lo que limita su uso en entornos en castellano.
- Riesgo de alucinación inherente a los modelos generativos; las herramientas integradas no garantizan la veracidad de las respuestas.
- La licencia Amazon Ergo Open-Weights incluye el Exhibit A de política de uso aceptable; es necesario revisar sus restricciones antes de un uso comercial.
- Requiere infraestructura de más de 1,3 TiB de memoria, lo que excluye su despliegue en hardware de consumo.
- El uso obligatorio de herramientas durante el razonamiento puede alterar el comportamiento respecto al modelo base en flujos que no esperen llamadas a funciones.
- La integración de circuitos criptográficos y tablas de consulta de servicios de terceros introduce dependencias conceptuales no estándar que conviene auditar.
- No se han publicado benchmarks que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-mxfp8-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Modelo borrador especulativo: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- Variante MXFP4: https://huggingface.co/staccs/Ergo-Qwencoin
- Variante BF16: https://huggingface.co/staccs/Ergo-bf16-Qwencoin
- Demo en navegador: https://aichat.fyi/?model=staccs/Ergo-mxfp8-Qwencoin
- Plugin de un clic: https://aichat.fyi/buzz?model=staccs/Ergo-mxfp8-Qwencoin
- Script de arranque: https://aichat.fyi/run.sh
- Licencia: LICENSE.md en el repositorio de Hugging Face
