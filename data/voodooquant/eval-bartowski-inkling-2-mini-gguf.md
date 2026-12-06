# voodooquant/Eval-bartowski-Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Thinking Machines Lab. Esta ficha concreta, publicada por el usuario voodooquant bajo el identificador `voodooquant/Eval-bartowski-Inkling-2-Mini-GGUF`, no es una release oficial sino una copia de evaluacion que fija los pesos cuantizados publicados por bartowski (concretamente las variantes Q4_0 y Q4_K_M) para un experimento comparativo denominado PTQR. El repositorio preserva los nombres de fichero y el contenido de los checkpoints del publicador original.

El modelo cuenta con 26.070.385.152 parametros totales (aproximadamente 26.000 millones), lo que lo situa en la categoria de modelos de tamano medio-grande con capacidad de procesar imagen y texto. La licencia es Apache 2.0, lo que permite uso comercial, si bien se aplica adicionalmente la politica de uso aceptable del autor original.

La relevancia de esta ficha es limitada: se trata de un artefacto de evaluacion con cero descargas y cero likes, publicado y actualizado el mismo dia (5 de diciembre de 2026). Para uso en produccion conviene acudir a la release original de Thinking Machines Lab o a los GGUF de bartowski, no a esta copia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.385.152 (~26 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 y Q4_K_M (imatrix) en formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (mas politica de uso aceptable del autor original) |
| Formato de pesos | GGUF (safetensors como referencia de parametros) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. El pipeline declarado es image-text-to-text, lo que implica un componente de codificacion visual acoplado a un modelo de lenguaje, pero no se especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni el mecanismo de fusion multimodal empleado.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, thinking mode, etc.). La model card de esta copia se limita a describir el proceso de publicacion de los ficheros GGUF y a remitir a la release original de Thinking Machines Lab para obtener detalles tecnicos.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y el pipeline `image-text-to-text` indican soporte de dialogos multi-turno.
- Procesamiento de imagenes junto con texto: el pipeline declarado implica entrada conjunta de imagen y texto, con salida de texto.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el modelo puede servirse mediante la infraestructura de Inference Endpoints de Hugging Face.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o codigo: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Modos especiales (thinking, audio, vision adicional): no disponibles salvo la componente image-text-to-text ya citada.

## Casos de uso

- Descripcion automatica de imagenes en catalogos: el pipeline image-text-to-text permite generar descripciones textuales de productos a partir de fotografias, integrable en flujos de gestion de inventario.
- Asistentes conversacionales con entrada visual: atencion al cliente donde el usuario adjunta una captura o foto y el modelo responde en texto, aprovechando la etiqueta conversacional.
- Evaluacion comparativa de cuantizaciones: esta copia concreta sirve para reproducir el experimento PTQR comparando Q4_0 frente a Q4_K_M sobre los mismos pesos fijados.
- Despliegue en entornos con recursos limitados: al estar en GGUF Q4, puede ejecutarse con llama.cpp u Ollama en hardware de consumo, reduciendo el coste frente a los pesos completos.
- Prototipado rapido de aplicaciones multimodales: la compatibilidad con endpoints permite levantar un servicio de pruebas sin gestionar infraestructura propia.
- Investigacion sobre calidad de cuantizacion: util para medir la degradacion de un modelo de ~26 B al pasar de precision completa a Q4_0 o Q4_K_M en tareas de imagen-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~26 B parametros, en Q4_0 o Q4_K_M el peso de los ficheros ronda los 14-16 GB, por lo que se necesita al menos esa cantidad de VRAM o de memoria unificada, mas overhead de contexto y del codificador visual.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue comodo en precision de cuantizacion Q4 con contexto amplio; RTX 4090 (24 GB) puede alojar la cuantizacion Q4 si se limita el contexto.
- GPU de consumo: posible en RTX 3090/4090 (24 GB) y en equipos con memoria unificada de 32 GB o mas (Apple Silicon de gama alta); en GPUs de 16 GB quedaria muy justo o requeriria offloading a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; tambien Inference Endpoints por la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion fundamentada.

## Limitaciones y advertencias

- Se trata de una copia de evaluacion no oficial, con cero descargas y publicada por un usuario tercero; no debe considerarse la release canonica del modelo.
- El repositorio ocupa 444,8 GB, muy por encima del tamano de los dos ficheros GGUF citados, lo que sugiere contenido adicional no documentado; conviene revisar los ficheros antes de descargar.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue es incierto.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto.
- La licencia Apache 2.0 se complementa con la politica de uso aceptable de Thinking Machines Lab, que puede imponer restricciones adicionales al uso comercial.
- Al ser una cuantizacion Q4, cabe esperar cierta degradacion de calidad respecto a los pesos originales, aunque no se han publicado mediciones en esta ficha.
- No se especifica la longitud de contexto soportada, dato critico para planificar despliegues en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/voodooquant/Eval-bartowski-Inkling-2-Mini-GGUF
- Modelo base (GGUF de bartowski): https://huggingface.co/bartowski/Inkling-2-Mini-GGUF
- Model card del publicador (commit fijado): https://huggingface.co/bartowski/Inkling-2-Mini-GGUF/blob/ad66863fd3b7f3236c0b7a0862412c9e00f78a6e/README.md
- Ficheros originales en el commit fijado: https://huggingface.co/bartowski/Inkling-2-Mini-GGUF/tree/ad66863fd3b7f3236c0b7a0862412c9e00f78a6e
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- Modelo original de Thinking Machines Lab: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
