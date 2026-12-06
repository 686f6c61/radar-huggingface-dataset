# yhavinga/dmbert-317m-fineweb2-optout

## Resumen

dmbert-317m-fineweb2-optout es un codificador (encoder) de tipo ModernBERT para neerlandes, desarrollado por el usuario yhavinga. Se trata de un modelo base entrenado desde cero con modelado de lenguaje enmascarado (masked language modelling) sobre la porcion neerlandesa del corpus FineWeb-2, tras eliminar los documentos de sitios que habian reservado sus derechos de mineria de texto y datos (opt-out) y tras sustituir por marcadores de posicion diversos tipos de datos personales. El modelo resuelve la necesidad de disponer de un encoder neerlandes moderno, con atencion rotatoria y ventanas locales, entrenado sobre datos con filtrado de opt-out, algo relevante para proyectos que requieren cumplimiento estricto de reservas de derechos.

La arquitectura es un transformer encoder de tipo ModernBERT con 18 capas, tamano oculto de 1.152, 18 cabezas de atencion y tamano intermedio de 2.944, lo que suma 317.106.304 parametros reales (la cifra de ~354M que muestra el Hub se debe a que la matriz de embeddings compartida se almacena dos veces en el fichero). Se entreno con JAX/Flax sobre un Cloud TPU v4-32 durante aproximadamente 163.300 millones de tokens (1.306.000 pasos, unas 2,2 pasadas sobre el corpus), en secuencias de hasta 1.024 tokens. Es un modelo base, por lo que debe ajustarse finamente para clasificacion, etiquetado de tokens, pregunta-respuesta extractiva o recuperacion.

Su interes actual radica en que combina un tokenizador neerlandes especifico (32.000 tokens, tipo Llama), un entrenamiento a gran escala y un filtrado de opt-out documentado, lo que lo convierte en una alternativa trazable frente a encoders multilingues genericos para tareas en neerlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT: transformer encoder pre-norm, embeddings posicionales rotatorios (RoPE), GeGLU, sin terminos de sesgo en el encoder, atencion local y global alternada |
| Parametros totales | 317.106.304 (el Hub muestra ~354M por duplicacion de la matriz de embeddings compartida) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrenamiento; `max_position_embeddings` de 8.192 es el limite arquitectonico, no una longitud entrenada |
| Tipos de cuantizacion | no disponible (pesos en float32; el autor no documenta cuantizaciones) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT: un encoder transformer con pre-norm, embeddings posicionales rotatorios (RoPE) con base 160.000 en capas globales y 10.000 en capas locales, activacion GeGLU y ausencia de terminos de sesgo en el encoder. Consta de 18 capas con tamano oculto de 1.152, 18 cabezas de atencion (tamano de cabeza 64) y tamano intermedio de 2.944. La atencion es global en cada tercera capa (capas 0, 3, ..., 15) y de ventana deslizante de 128 tokens en el resto. La cabeza de masked-LM es una capa densa con GELU y LayerNorm, seguida de un decodificador compartido con sesgo.

El entrenamiento se realizo desde cero con modelado de lenguaje enmascarado sobre la porcion neerlandesa de FineWeb-2, tras eliminar los documentos de sitios con reserva de mineria de texto y datos (comprobada en noviembre de 2026) y tras reemplazar por marcadores de posicion varios tipos de datos personales. Se procesaron aproximadamente 163.300 millones de tokens en 1.306.000 pasos (unas 2,2 pasadas sobre el corpus), con secuencias de hasta 1.024 tokens, usando JAX/Flax sobre un Cloud TPU v4-32. No se documenta RLHF ni DPO, al tratarse de un modelo base de tipo encoder. El tokenizador es `yhavinga/dutch-llama-tokenizer`, un SentencePiece BPE tipo Llama con byte fallback y 32.000 tokens, ampliado con `<mask>` (id 32.000) y 127 tokens sin uso hasta 32.128 entradas, el tamano de la matriz de embeddings.

## Capacidades

- Generacion de texto enmascarado: relleno de huecos (fill-mask) en neerlandes, con resultados coherentes como `hoofdstad` con probabilidad 0,993 en el ejemplo de la model card.
- Clasificacion de secuencias: ajuste fino con `AutoModelForSequenceClassification` para analisis de sentimiento, deteccion de temas o filtrado de contenido.
- Etiquetado de tokens: ajuste fino para NER, POS tagging u otras tareas token a token.
- Pregunta-respuesta extractiva: ajuste fino sobre pares pregunta-contexto para extraer respuestas de un texto.
- Recuperacion (retrieval): uso como encoder para embeddings de frases tras ajuste fino o entrenamiento contrastivo.
- Capacidades multilingues: limitadas al neerlandes; no se documenta soporte de otros idiomas.
- Soporte de tool calling / function calling: no disponible (modelo encoder, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo de instrucciones).
- Capacidad especial: tokenizador neerlandes especifico con byte fallback y manejo documentado de la mascara a nivel de token.

## Casos de uso

- Clasificacion de documentos neerlandeses: ajuste fino con `AutoModelForSequenceClassification` para categorizar noticias, correos o tickets de soporte; el contexto de 1.024 tokens cubre la mayoria de documentos cortos y medios.
- Extraccion de entidades nombradas (NER): ajuste fino para etiquetado de tokens sobre textos neerlandeses, aprovechando el tokenizador especifico del idioma para preservar la morfologia.
- Pregunta-respuesta extractiva: ajuste fino sobre pares pregunta-contexto para construir un sistema de FAQ sobre documentacion neerlandesa, con la ventaja de que el tokenizador trunca por la izquierda y conserva el final del texto.
- Filtrado de contenido y moderacion: clasificacion binaria o multiclase de textos en neerlandes para detectar contenido inapropiado, con la ventaja de que el entrenamiento elimino documentos con reserva de mineria de texto.
- Recuperacion semantica: uso como encoder base para embeddings de frases tras entrenamiento contrastivo, en motores de busqueda o sistemas RAG en neerlandes.
- Investigacion sobre filtrado de opt-out: el modelo sirve como referencia para estudiar el impacto del filtrado de reservas de derechos en el rendimiento de encoders, comparandolo con la variante entrenada sobre CulturaX.
- Analisis de sentimiento en resenas: ajuste fino sobre resenas de productos o servicios en neerlandes, con secuencias de hasta 1.024 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion comparativa con los modelos relacionados (dmbert-317m-culturax, dmbert-230m-fineweb2-optout y dmbert-230m-culturax) y una prueba de memorizacion, pero no se proporcionan las cifras en el material disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 1,4 GB (tamano del repo); en fp16 o bf16 se reduce a unos 0,7 GB, y en int8 a unos 0,35 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp32; una RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1060 6 GB o superior) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline `fill-mask`), vLLM no aplica (modelo encoder), llama.cpp no aplica directamente, TGI no documentado; el autor usa JAX/Flax para entrenamiento y transformers para inferencia.
- Latencia y throughput estimados: no disponible; al ser un encoder de 317M parametros, la inferencia es rapida en GPU y viable en CPU para lotes pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dmbert-317m-fineweb2-optout | 317M | 1.024 (entrenamiento) | neerlandes | Apache 2.0 | Hugging Face |
| dmbert-317m-culturax | 317M | 1.024 (entrenamiento) | neerlandes | Apache 2.0 | Hugging Face |
| dmbert-230m-fineweb2-optout | 230M | 1.024 (entrenamiento) | neerlandes | Apache 2.0 | Hugging Face |
| dmbert-230m-culturax | 230M | 1.024 (entrenamiento) | neerlandes | Apache 2.0 | Hugging Face |

Los cuatro modelos comparten arquitectura, tokenizador y receta de entrenamiento; las diferencias principales son el tamano (317M frente a 230M) y el corpus de preentrenamiento (FineWeb-2 con filtrado de opt-out frente a CulturaX sin filtrar). No se dispone de datos de benchmarks para comparar el rendimiento relativo.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado para instrucciones ni para generacion de texto libre; requiere ajuste fino para tareas concretas.
- Solo soporta neerlandes; su uso en otros idiomas producira resultados deficientes.
- Longitud de contexto entrenada de 1.024 tokens; aunque `max_position_embeddings` sea 8.192, no se entreno con secuencias mas largas.
- El tokenizador trunca por la izquierda por defecto (`truncation_side="left"`), lo que puede descartar el inicio de textos largos si no se ajusta.
- El manejo de la mascara es sensible al espaciado: escribir `de<mask>van` produce los ids de preentrenamiento, mientras que `de <mask> van` introduce tokens `▁` adicionales no vistos en entrenamiento.
- Riesgo de alucinacion: no aplica directamente al ser un encoder, pero las predicciones de fill-mask pueden ser incorrectas o estereotipadas.
- Sesgos conocidos: no documentados; el filtrado de opt-out y la sustitucion de datos personales reducen ciertos riesgos, pero no se detalla el impacto sobre sesgos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento legal del filtrado de opt-out en todas las jurisdicciones.
- El recuento de parametros mostrado en el Hub (~354M) difiere del real (317M) por la duplicacion de la matriz de embeddings compartida; conviene tenerlo en cuenta para estimaciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhavinga/dmbert-317m-fineweb2-optout
- Modelo relacionado dmbert-317m-culturax: https://huggingface.co/yhavinga/dmbert-317m-culturax
- Modelo relacionado dmbert-230m-fineweb2-optout: https://huggingface.co/yhavinga/dmbert-230m-fineweb2-optout
- Modelo relacionado dmbert-230m-culturax: https://huggingface.co/yhavinga/dmbert-230m-culturax
- Tokenizador: https://huggingface.co/yhavinga/dutch-llama-tokenizer
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Paper adicional (arxiv:2405.18392): https://arxiv.org/abs/2405.18392
- Paper adicional (arxiv:1910.00896): https://arxiv.org/abs/1910.00896
