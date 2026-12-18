# SectileLabs/qwen4_35b_a3b_int

## Resumen

Qwen4-35B-A3B, GInfer INT es un paquete de inferencia en un unico fichero publicado por Sectile Labs que contiene una version cuantizada a enteros (INT) del modelo Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B. El paquete esta empaquetado en formato propietario `.ginfer` y solo puede ejecutarse en GInfer y GChat, el motor de inferencia de Sectile Labs para GPU NVIDIA.

La relevancia de este artefacto es acotada: no es un modelo nuevo ni una contribucion de investigacion, sino una conversion cuantizada con AutoRound a pesos enteros por grupos, acompanada de un drafter BF16 DFlash2 para decodificacion especulativa. El fichero ocupa 38,08 GB y esta pensado para GPUs Blackwell; en tarjetas con menos de 32 GB el motor mantiene parte de los expertos en memoria del sistema, con la penalizacion de latencia correspondiente.

Al tratarse de un formato cerrado y de una publicacion sin descargas ni validacion comunitaria, su interes practico se limita a usuarios del ecosistema GInfer. Para el resto de desarrolladores, el punto de partida razonable es el modelo base Qwen4-35B-A3B en pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura del modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (denominacion 35B) |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos enteros por grupos (groupwise integer weights), generados con AutoRound a partir del modelo BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ginfer` (fichero unico propietario, 38.080.692.224 bytes) |
| Drafter incluido | BF16 DFlash2 |
| Tensor-parallel size | 1 (una GPU) |
| SHA-256 del fichero | `4e8dd8d099dc3f2000853f442dd7e62c7bfced83aa6d0a78d93e40e8d0871689` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35B de parametros totales y unos 3B activos por token. La model card de este paquete no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO; toda esa informacion corresponderia al modelo base de Qwen, no a esta conversion.

La contribucion propia de Sectile Labs es la cuantizacion: parte del modelo en BF16 y lo convierte a pesos enteros por grupos mediante AutoRound. Ademas incluye un drafter BF16 DFlash2 (procedente de RadixArk/Qwen4-35B-A3B-Dflash2) para decodificacion especulativa, y menciona que las peticiones de imagen utilizan un drafter MTP integrado. El empaquetado en un unico fichero `.ginfer` con tensor-parallel size 1 simplifica el despliegue, pero ata la ejecucion al motor GInfer.

## Capacidades

- Generacion de texto en conversaciones multi-turno, segun la referencia a "chat slots" en la model card.
- Procesamiento de peticiones de imagen: la model card indica que se probaron peticiones de imagen en una RTX PRO 6000 Blackwell y que estas usan el drafter MTP integrado, lo que implica soporte multimodal de entrada.
- Decodificacion especulativa mediante drafter DFlash2 para texto, orientada a reducir latencia.
- Soporte de multiples sesiones concurrentes: se probaron ocho slots de chat simultaneos en una RTX 5090.
- Razonamiento, generacion de codigo, matematicas, tool calling y uso de agentes: no disponible en la informacion proporcionada para este paquete.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de chat multimodal en GPU Blackwell: el paquete permite servir texto e imagen desde un unico fichero `.ginfer` en GInfer o GChat, con decodificacion especulativa activada por defecto para texto y drafter MTP para imagen.
- Servicio de chat concurrente en estacion de trabajo: con ocho slots de chat en una RTX 5090 el motor gestiona sesiones simultaneas, aunque parte de los expertos se almacena en RAM del sistema y en disco, lo que sirve para prototipado y uso interno mas que para produccion con SLA estrictos.
- Evaluacion de cuantizacion INT sobre un MoE de 35B: util para comparar la calidad y la latencia de los pesos enteros por grupos de AutoRound frente al modelo base en BF16, siempre que se disponga de una GPU Blackwell.
- Inferencia en servidor con RTX PRO 6000 Blackwell (96 GB): con toda la huella en VRAM, es el escenario donde el paquete rinde sin paginacion de expertos a RAM o disco, adecuado para cargas de texto e imagen.
- Integracion en GChat: al estar soportado por GChat, el paquete se puede usar como backend de un asistente conversacional interno sin escribir capa de serving propia.
- Reproducibilidad y auditoria de artefactos: el SHA-256 publicado permite verificar la integridad del fichero de 38 GB antes de cargarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 38,08 GB, por lo que se necesita una GPU con al menos 32 GB para cargar la mayor parte de los pesos en VRAM; por debajo de 32 GB, GInfer mantiene algunos expertos en memoria del sistema y las respuestas se ralentizan.
- GPU recomendadas: cualquier GPU Blackwell. Se probo texto en GeForce RTX 5090 (32 GB) y en RTX PRO 6000 Blackwell (96 GB); las peticiones de imagen solo se probaron en la RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB), con la salvedad de que con ocho slots de chat parte de los expertos se almacena en RAM del sistema y en disco.
- Opciones de despliegue: exclusivamente GInfer y GChat. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un formato `.ginfer` propietario.
- Latencia y throughput: no disponible; la model card solo indica cualitativamente que la paginacion de expertos a RAM del sistema ralentiza las respuestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SectileLabs/qwen4_35b_a3b_int | 35B totales, ~3B activos | no disponible | Apache 2.0 | `.ginfer` (solo GInfer/GChat) | 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | pesos abiertos del upstream | modelo base de referencia |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter BF16 para el base | no disponible | Apache 2.0 | pesos BF16 | drafter upstream |

La comparativa se limita a los tres artefactos citados en la propia model card; no hay datos de rendimiento que permitan comparar calidad ni latencia frente a otras alternativas.

## Limitaciones y advertencias

- Dependencia total del motor GInfer y de GChat: el fichero `.ginfer` no es portable a otros runtimes de inferencia.
- Requiere GPU NVIDIA Blackwell; no hay soporte documentado para generaciones anteriores.
- En GPUs de menos de 32 GB, o con muchas sesiones concurrentes, parte de los expertos se descarga a RAM del sistema y a disco, con impacto directo en la latencia.
- Las peticiones de imagen solo se validaron en una RTX PRO 6000 Blackwell (96 GB); su comportamiento en tarjetas de 32 GB no esta documentado.
- Publicacion sin traccion: 0 descargas y 0 likes, sin validacion independiente de la calidad de la cuantizacion.
- No se documentan sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base y del drafter; las licencias upstream siguen aplicando a los pesos convertidos, por lo que conviene revisar `LICENSE` y `LICENSE-DFlash2` en el repositorio.
- Riesgo de deriva respecto al modelo base: al ser una cuantizacion INT por grupos, puede haber degradacion de calidad frente al BF16 original, no cuantificada en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SectileLabs/qwen4_35b_a3b_int
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Licencia del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/blob/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8/LICENSE
