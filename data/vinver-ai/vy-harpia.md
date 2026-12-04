# vinver-ai/vy-harpia

## Resumen

Vy Harpia es un modelo de lenguaje de tipo mixture of experts (MoE) de 180 000 millones de parametros desarrollado por Vinver, Inc. Se presenta como el miembro grande de la familia Vy y deriva del checkpoint Qwen3.8-Flash-Next-FP8 de Qwen, convertido al formato propietario `.vqw` del motor Vinver. Su propuesta central es servir un modelo de escala de centro de datos en una unica tarjeta grafica de 24 GB, apoyandose en memoria host y disco NVMe para los expertos que no caben en VRAM.

La innovacion que el autor destaca no es de calidad sino de ejecucion: el motor Vinver garantiza resultados deterministas bit a bit, es decir, los mismos tokens y los mismos logits para la misma peticion con independencia de la tarjeta, el driver o la ubicacion fisica de los expertos (VRAM, RAM o disco). Solo cambia el tiempo de respuesta, nunca los bits. El modelo se distribuye con una API compatible con OpenAI a traves de `vy-serve`.

Es relevante ahora porque propone una via distinta para el despliegue local de modelos masivos: en lugar de escalar en cluster con paralelismo tensorial, trocea el modelo por capas de experto y mide la maquina en el primer arranque para decidir el reparto. No obstante, el propio autor declara que no reclama ninguna cifra de calidad, y el modelo no ha sido entrenado: solo convertido. La ventana de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 48 capas (36 Gated DeltaNet + 12 atencion, una de cada cuatro), hidden 2560 con 4 flujos de hyper-connection, tabla de embeddings N-gram por capa |
| Parametros totales | 180 000 millones (180B) |
| Parametros activos | 10 expertos activos de 512 por token (parametros activos totales no disponibles) |
| Longitud de contexto | no disponible (el primer arranque sirve una ventana de 4096 tokens mientras mide la maquina) |
| Tipos de cuantizacion | Esqueleto en int8 (atencion, Gated DeltaNet, embedding); expertos en codebook de 4 bits con grupos de 64; tabla N-gram en F8E4M3 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | `.vqw` (formato propietario del motor Vinver), no compatible con `transformers` |
| Vocabulario | 248 320 tokens |
| Tamano del repositorio | 121,9 GB (modelo 69 GB en 4 shards + tabla N-gram 51 GB en 3 shards + tabla caliente 1,4 GB) |

## Arquitectura y entrenamiento

La arquitectura combina capas de atencion con capas Gated DeltaNet en una proporcion de una atencion por cada cuatro capas, sobre un hidden de 2560 dimensiones y cuatro flujos de hyper-connection. La capa MoE cuenta con 512 expertos de los que se activan 10 por token. Adicionalmente incorpora una tabla de embeddings N-gram por capa, almacenada en F8E4M3 y dividida en una parte fria (51 GB) y una parte caliente (1,4 GB) que se mantiene en memoria.

Los pesos no fueron entrenados por Vinver: el modelo es una conversion del checkpoint FP8 de Qwen3.8-Flash-Next-FP8 al formato `.vqw`, y el fichero `NOTICE` conserva el aviso de Qwen y declara las modificaciones. Por tanto, no hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset, RLHF, DPO ni ninguna otra etapa de alineamiento. La torre de vision del modelo base no se incluye: Vy Harpia procesa unicamente texto. La innovacion tecnica reside en el motor: reparto dinamico de expertos entre VRAM, RAM host y disco NVMe, medido en el primer arranque, con verificacion de sumas SHA-256 en la union de shards y determinismo bit a bit certificado por una bateria de pruebas sobre tarjetas y drivers concretos.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.8-Flash-Next-FP8.
- Procesamiento exclusivamente de texto: la torre de vision del base no esta incluida.
- API compatible con OpenAI a traves de `vy-serve`, lo que facilita la integracion con clientes existentes.
- Soporte de herramientas y salida estructurada, segun la model card, con paridad respecto a Vy Ruda.
- Determinismo bit a bit: misma salida y mismos logits para la misma peticion en hardware certificado.
- Ejecucion local privada: los datos no salen de la maquina donde se despliega.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un modelo de 180B en una sola estacion de trabajo: adecuado para equipos que necesitan capacidad de un modelo grande sin acceso a cluster, gracias al reparto de expertos entre una tarjeta de 24 GB, RAM host y NVMe.
- Inferencia reproducible en investigacion: el determinismo bit a bit permite repetir experimentos y comparar resultados entre maquinas y drivers certificados sin variacion en los logits.
- Procesamiento de datos sensibles en local: al ejecutarse donde se despliega, encaja en entornos con requisitos de privacidad que impiden enviar datos a APIs externas.
- Sustitucion de API en pipelines existentes: la compatibilidad con la API de OpenAI permite apuntar clientes ya escritos a `vy-serve` sin reescribir la capa de integracion.
- Generacion aumentada por recuperacion (RAG) en local: la tabla de embeddings N-gram por capa y la ventana servida en el primer arranque de 4096 tokens permiten montar un asistente documental sobre corpus propios.
- Experimentacion con arquitecturas hibridas: util para investigadores que quieran estudiar el comportamiento de una mezcla de Gated DeltaNet y atencion con 512 expertos en hardware de gama alta de consumo.
- Automatizacion con salida estructurada: la salida estructurada y el soporte de herramientas permiten integrarlo en flujos de extraccion de datos o clasificacion con formato fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ninguna cifra de calidad hasta disponer de una medicion que especifique que cuenta, la muestra y la direccion.

## Requisitos de hardware

- VRAM: tarjeta de 24 GB como minimo; el motor coloca en ella los expertos que la conversacion necesita y el resto en memoria host y disco.
- Memoria host: suficiente para alojar los expertos que no caben en la tarjeta; el volumen exacto depende de la medicion que hace el motor en el primer arranque.
- Disco: aproximadamente 125 GB en NVMe.
- GPU compatibles: AMD RDNA3 con RADV de Mesa, o NVIDIA con driver 580 o superior. No se listan modelos concretos como A100, H100 o RTX 4090.
- Sistema operativo: Linux x86-64.
- Despliegue: exclusivamente mediante `vy-serve` del motor Vinver; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor senala que la ubicacion de los expertos afecta solo al tiempo, no a los bits, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Vy Harpia | 180B (MoE, 10 de 512 activos) | no disponible | `.vqw` propietario | Qwen Community License 1.0 | `vy-serve`, una GPU de 24 GB + RAM + NVMe |
| Qwen3.8-Flash-Next-FP8 (base) | no disponible | no disponible | FP8, `transformers` | Qwen Community License 1.0 | Multi-GPU tipico para su escala |
| Vy Ruda (hermano menor, misma familia) | 27B | no disponible | `.vqw` | no disponible | Cualquier maquina, segun el autor |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkpoint de `transformers`: requiere el motor Vinver y su formato `.vqw`, lo que limita la portabilidad y ata el despliegue a un unico proveedor de software.
- Los pesos no han sido entrenados, solo convertidos desde el checkpoint FP8 de Qwen; cualquier sesgo o limitacion del modelo base se hereda sin mitigacion adicional documentada.
- Ausencia total de benchmarks publicados: no hay evidencia de calidad, y el autor lo reconoce explicitamente.
- Sin soporte de vision: la torre de vision del base no se incluye.
- Idiomas soportados no documentados.
- La ventana de contexto no se especifica; el primer arranque sirve 4096 tokens mientras mide la maquina, lo que sugiere un contexto efectivo inicial limitado.
- Riesgo de alucinacion: no cuantificado ni documentado en la informacion disponible.
- Requisitos de plataforma estrictos: Linux x86-64, drivers concretos (NVIDIA 580 o superior, AMD RDNA3 con RADV) y aproximadamente 125 GB de NVMe.
- La licencia Qwen Community License 1.0 impone condiciones de uso comercial que deben revisarse en el fichero `LICENSE` antes de un despliegue en produccion.
- El rendimiento depende de la memoria host y del disco: un equipo con poca RAM o un NVMe lento degradara la latencia de forma significativa.
- Modelo con cero descargas y cero interacciones en Hugging Face en el momento de la consulta: madurez y soporte comunitario no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vinver-ai/vy-harpia
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Licencia Qwen Community License 1.0: incluida en el repositorio como `LICENSE`
- Avisos y modificaciones: incluidos en el repositorio como `NOTICE`
- Sumas de verificacion: incluidas en el repositorio como `SHA256SUMS`
