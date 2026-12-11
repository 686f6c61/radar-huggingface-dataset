# oxalis-ink/gemma-4-e4b-qat-mobile-mlx

## Resumen

gemma-4-e4b-qat-mobile-mlx es una redistribucion del modelo multimodal Gemma 4 E4B en su variante cuantizada por entrenamiento (QAT) y orientada a dispositivos moviles, publicada por el usuario oxalis-ink. El modelo original lo desarrolla Google y esta disponible en google/gemma-4-E4B-it-qat-mobile-transformers; esta version concreta es un reempaquetado de los pesos cuantizados de Google al formato afín nativo de MLX, pensado para cargarse en dispositivos Apple mediante mlx-swift.

El interes de esta ficha reside en que no se trata de un modelo nuevo entrenado desde cero, sino de una conversion de formato bit-exacta: toma los pesos con cuantizacion simetrica firmada de Google (quant_method "gemma") y los reescribe como tensores uint32 de weight/scales/biases con group_size=128, conservando las escalas de activacion por tensor (input_activation_scale y output_activation_scale). Ademas, ata el lm_head a embed_tokens, elimina las torres de audio no utilizadas y consolida todo en un unico model.safetensors.

Con 7.632.344.106 parametros totales y un repositorio de 3,4 GB, el modelo esta pensado para inferencia en local en hardware Apple con cuantizacion de 4 bits. La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque conviene verificar la licencia del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 E4B; pesos reempaquetados en formato afín MLX |
| Parametros totales | 7.632.344.106 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (QAT); reempaquetado afín MLX con group_size=128 y escalas de activacion SRQ por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico model.safetensors), libreria MLX |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 E4B en su variante instruct y QAT para movil, un transformer multimodal que procesa entradas de imagen y texto. La cuantizacion no se aplica en post-entrenamiento, sino mediante quantisation-aware training (QAT), de modo que los pesos ya se entrenaron teniendo en cuenta el ruido de cuantizacion a 4 bits. Google exporta estos pesos con cuantizacion simetrica firmada (quant_method "gemma") y escalas de activacion por tensor.

Esta publicacion de oxalis-ink no reentrena el modelo: realiza una conversion de formato bit-exacta. Repaqueta los tensores cuantizados de Google en el esquema afín estandar de MLX (weight/scales/biases en uint32, group_size=128), preservando input_activation_scale y output_activation_scale. Tambien ata lm_head a embed_tokens, elimina audio_tower, embed_audio y las proyecciones KV compartidas no utilizadas, y consolida los pesos en un unico safetensors para carga en mlx-swift. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto conversacional en modo instruct (sufijo -it en el modelo base).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que permite responder preguntas sobre imagenes.
- Razonamiento y respuesta multi-turno, segun las capacidades del modelo base Gemma 4 E4B.
- Inferencia en dispositivo mediante MLX y mlx-swift, optimizada para hardware Apple.
- No se ha confirmado en la informacion disponible el soporte de tool calling, function calling, agentes o modo de razonamiento explicito.
- El modelo base incluye torre de audio, pero esta version la ha eliminado, por lo que no soporta entrada de audio.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente multimodal en apps iOS y macOS: el modelo puede cargarse con mlx-swift en un unico safetensors y responder a consultas sobre imagenes capturadas por la camara del dispositivo, sin enviar datos a la nube.
- Descripcion de imagenes y accesibilidad: integrado en una app de lectura de pantalla, el modelo puede generar descripciones en lenguaje natural de fotos o documentos escaneados para usuarios con discapacidad visual.
- Procesamiento de documentos en local: extraccion y resumen de informacion de capturas, recibos o formularios fotografiados, aprovechando la naturaleza image-text-to-text y la privacidad de la inferencia en dispositivo.
- Prototipado rapido en Mac: investigadores que quieran evaluar Gemma 4 E4B cuantizado en Apple Silicon pueden usar este repositorio con MLX sin necesidad de convertir pesos manualmente.
- Chat conversacional offline: aplicaciones de mensajeria o asistentes personales que funcionen sin conexion, gracias a la cuantizacion a 4 bits que reduce el peso a 3,4 GB.
- Educacion y demos interactivas: talleres o notebooks que muestren modelos multimodales en hardware de consumo Apple, con carga directa desde MLX.
- Base para fine-tuning ligero en dispositivo: al estar en formato MLX estandar, puede servir como punto de partida para adaptaciones con LoRA en entornos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 3,4 GB en cuantizacion de 4 bits; se recomienda al menos 6-8 GB de memoria unificada libre para cargar el modelo y el contexto.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores), dado que la libreria es MLX y el reempaquetado esta pensado para mlx-swift.
- GPU NVIDIA: no es el destino de este repositorio; para A100, H100 o RTX 4090 habria que usar la version original de Google en transformers o una conversion a GGUF/vLLM.
- Cabe en GPU de consumo Apple: si, en equipos con memoria unificada suficiente (por ejemplo, MacBook con 16 GB o mas).
- Opciones de despliegue: MLX y mlx-swift son las vias nativas; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oxalis-ink/gemma-4-e4b-qat-mobile-mlx | 7.632.344.106 | no disponible | 4 bits QAT, formato MLX | Apache 2.0 | Hugging Face, MLX |
| google/gemma-4-E4B-it-qat-mobile-transformers | no disponible | no disponible | 4 bits QAT, formato transformers | Apache 2.0 (segun model card) | Hugging Face |
| mlx-community/gemma-4-E4B-it-qat-mobile | no disponible | no disponible | 4 bits QAT, formato MLX | no disponible | Hugging Face, MLX |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- Al ser una conversion de formato, hereda todos los sesgos y limitaciones del modelo base Gemma 4 E4B; no se han documentado sesgos especificos en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta version.
- La torre de audio y las proyecciones KV compartidas se han eliminado, por lo que no debe esperarse soporte de audio ni el comportamiento exacto del modelo original en esos modulos.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene contrastarla con la licencia oficial de Gemma 4 de Google antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su correcto funcionamiento.
- Solo es utilizable en el ecosistema MLX; no es portable directamente a otros runtimes sin conversion adicional.
- No se dispone de informacion sobre longitud de contexto, idiomas soportados ni rendimiento en benchmarks, lo que dificulta evaluar su idoneidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oxalis-ink/gemma-4-e4b-qat-mobile-mlx
- Modelo base en transformers: https://huggingface.co/google/gemma-4-E4B-it-qat-mobile-transformers
- Version MLX de referencia: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-mobile
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
