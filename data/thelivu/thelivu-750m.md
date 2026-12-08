# Thelivu/Thelivu-750M

## Resumen

Thelivu-750M es un modelo de lenguaje de arquitectura encoder-decoder tipo Transformer, desarrollado por Saravanan Arjuna Ravi (publicado bajo el perfil de Hugging Face "Thelivu"). Se trata de un modelo base preentrenado desde cero sobre prosa en ingles, codigo fuente y texto de linea de comandos, disenado explicitamente como fundacion para adaptadores LoRA: en lugar de reentrenar el modelo completo para cada tarea, se acoplan adaptadores de bajo rango (rank 16) sobre las capas lineales, congelando los pesos base.

El modelo cuenta con 751.889.408 parametros (con embeddings de entrada y salida atados), 24 capas de encoder y 24 de decoder, anchura d_model de 1.024, 16 cabezas de atencion y feed-forward de 2.816 con GELU con compuerta. Emplea RMSNorm pre-norm y sesgo de posicion relativa con 32 buckets y distancia maxima de 128. La ventana de contexto es de 2.048 tokens tanto en entrada como en salida, con un vocabulario SentencePiece de 33.728 piezas y fallback a bytes.

Su relevancia actual reside en dos factores: por un lado, el entrenamiento con una mezcla de denoizadores UL2 (modos de continuacion, relleno de spans cortos y reconstruccion de spans largos) lo hace adecuado para tareas de transformacion de texto donde la copia literal de URLs, codigo, numeros y nombres es critica; por otro, la publicacion de un export ONNX int8 junto al checkpoint fp32 facilita la inferencia en dispositivo y en navegador, lo que encaja con su primer producto derivado, la extension de navegador EchoMeBetter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 751.889.408 (embeddings de entrada y salida atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrada y 2.048 tokens de salida |
| Tipos de cuantizacion | int8 (export ONNX); checkpoint en fp32; entrenado en bf16 mixed precision |
| Idiomas soportados | Ingles, codigo fuente y texto de linea de comandos |
| Licencia | Thelivu License, Version 1.0 (license: other) |
| Formato de pesos | safetensors, ONNX (int8), SentencePiece (spm.model), tokenizer.json |

## Arquitectura y entrenamiento

Thelivu-750M es un Transformer encoder-decoder clasico. El encoder es bidireccional y lee la totalidad de la entrada antes de que empiece la generacion; el decoder atiende al encoder mediante cross-attention en cada paso. Esta disposicion es la que permite que, en tareas de transformacion de texto, el modelo pueda copiar literalmente un span (URL, fragmento de codigo, numero o nombre propio) sin reescribirlo. La anchura es de 1.024 con 16 cabezas de 64 dimensiones, feed-forward de 2.816 con GELU con compuerta, RMSNorm pre-norm y sesgo de posicion relativa de 32 buckets con distancia maxima de 128. El vocabulario es SentencePiece de 33.728 piezas con fallback a bytes.

El preentrenamiento se realizo una sola vez, desde cero, sobre prosa en ingles, codigo fuente y texto de linea de comandos, con una mezcla de denoizadores UL2. Esto se traduce en tres modos de operacion controlados por token de modo: `[S]` para continuar texto, `[R]` para rellenar spans cortos y `[X]` para reconstruir spans largos, con centinelas `<extra_id_N>` que marcan los spans rellenados en los modos `[R]` y `[X]`. El checkpoint publicado corresponde al paso 90.000 de 90.000 (el mejor de la ejecucion). El modelo se entrena en bf16 mixed precision y se distribuye en fp32. No es un modelo instruido ni de chat: el comportamiento de tarea se anade mediante adaptadores LoRA, y un adaptador de rank 16 sobre cada capa lineal entrena 18.287.616 parametros, un 2,4% del total, manteniendo congelados los pesos base. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Generacion de texto y continuacion: modo `[S]`, util para completar prosa y secuencias.
- Relleno de spans cortos: modo `[R]`, con centinelas `<extra_id_N>` para marcar los huecos.
- Reconstruccion de spans largos: modo `[X]`, orientado a reescritura y reconstruccion de fragmentos extensos.
- Transformacion de texto con copia literal: al ser encoder-decoder bidireccional, preserva URLs, codigo, numeros y nombres exactamente como aparecen en la entrada.
- Capacidad multilingue: limitada al ingles (mas codigo y linea de comandos); no se declaran otros idiomas.
- Soporte de tool calling / function calling: no disponible; no es un modelo instruido.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria adaptadores especificos.
- Capacidad de adaptacion: disenado para acoplar adaptadores LoRA (rank 16 sobre capas lineales) sin reentrenar la base.
- Inferencia en dispositivo y navegador: export ONNX int8 incluido en el repositorio.

## Casos de uso

- Reescritura de texto en el navegador: a traves de adaptadores LoRA de reescritura y del export ONNX int8, el modelo puede ejecutarse en el dispositivo del usuario dentro de una extension de navegador (EchoMeBetter es el primer producto construido sobre el), sin enviar datos a un servidor.
- Relleno de plantillas y documentos: el modo `[R]` con centinelas `<extra_id_N>` permite completar huecos en formularios, contratos o plantillas manteniendo intactos los campos que no deben alterarse.
- Limpieza y normalizacion de codigo o comandos: al haber sido entrenado sobre codigo fuente y texto de linea de comandos, puede reconstruir fragmentos (`[X]`) preservando identificadores, rutas y flags exactos.
- Asistencia a la redaccion tecnica: el modo `[S]` de continuacion sirve para autocompletar documentacion, notas o descripciones, con la ventaja de que el encoder bidireccional dispone de todo el contexto previo.
- Investigacion sobre modelos pequenos con adaptadores: su tamano (752M) y su diseno para LoRA lo hacen adecuado como banco de pruebas para estudiar eficiencia de adaptadores, mezclas UL2 y destilacion de tareas.
- Prototipado rapido de tareas de seq2seq: al ser un modelo base con modos de denoizado definidos, permite experimentar con correccion gramatical, parafrasis o resumen mediante adaptadores ligeros antes de escalar a modelos mayores.
- Despliegue en entornos con recursos limitados: el checkpoint fp32 y el ONNX int8 permiten inferencia en CPU y en dispositivos sin GPU dedicada, util para aplicaciones de escritorio o edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3 GB solo para pesos (752M parametros x 4 bytes), mas overhead de activaciones y cache; en la practica, del orden de 4-6 GB.
- VRAM estimada en int8 (ONNX): aproximadamente 0,75-1 GB para pesos, adecuado para dispositivos de gama baja.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) para fp32; para int8 basta con CPU moderna o GPU integrada.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales con 6 GB o mas; en int8, incluso en entornos sin GPU.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), ONNX Runtime (export int8 incluido), text-generation-inference (segun tags del repositorio), llama.cpp/Ollama no aplicables directamente por ser encoder-decoder con tokenizer SentencePiece propio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Thelivu-750M | 751.889.408 | 2.048 in / 2.048 out | Encoder-decoder Transformer, UL2 | Thelivu License 1.0 | Base para LoRA, export ONNX int8 |
| T5-base | 220M | 512 | Encoder-decoder Transformer | Apache 2.0 | Referencia clasica de seq2seq; menor contexto |
| T5-large | 770M | 512 | Encoder-decoder Transformer | Apache 2.0 | Tamano comparable; contexto menor y sin modos UL2 explicitos |
| FLAN-T5-base | 220M | 512 | Encoder-decoder Transformer instruido | Apache 2.0 | Instruido; Thelivu es base y requiere adaptadores |

La comparacion con T5 es la mas directa por arquitectura y orden de magnitud; Thelivu-750M ofrece mayor contexto (2.048 frente a 512) y modos UL2 explicitos, pero carece de la madurez de ecosistema y de la licencia permisiva de T5.

## Limitaciones y advertencias

- Es un modelo base, no instruido ni de chat: no sigue instrucciones sin un adaptador LoRA especifico.
- Bajo decodificacion greedy puede caer en bucles de repeticion; la model card recomienda mantener `no_repeat_ngram_size` configurado.
- Solo soporta ingles, codigo y texto de linea de comandos; no se declaran capacidades multilingues.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinacion inherente a los modelos generativos; la copia literal mitiga parte del problema en tareas de transformacion, pero no lo elimina.
- No apto para decisiones criticas de seguridad, medicas, legales o financieras, segun la propia model card.
- Licencia Thelivu License 1.0 (license: other): es necesario revisar los terminos antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Ecosistema y comunidad reducidos (287 descargas, 2 likes en el momento de la consulta), lo que implica menor soporte y menos validacion independiente.
- El checkpoint se distribuye en fp32; para produccion conviene usar el export int8 o convertir a bf16 para reducir memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Thelivu/Thelivu-750M
- Informe tecnico: https://saravanan-a-r.github.io/Thelivu/
- Repositorio GitHub: https://github.com/saravanan-a-r/Thelivu
- Licencia: https://huggingface.co/Thelivu/Thelivu-750M/blob/main/LICENSE
- Autor (LinkedIn): https://www.linkedin.com/in/saravanan-a-r/
