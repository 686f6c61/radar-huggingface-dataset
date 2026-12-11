# veripazari/modernbert-tr-base-1k

## Resumen

ModernBERT-TR 1k es un modelo de lenguaje encoder de tipo masked language modeling (fill-mask) especializado en turco, desarrollado originalmente por el grupo de investigacion Cosmos de la Universidad Tecnica de Yildiz (ytu-ce-cosmos) y reeditado en el repositorio de VeriPazari como archivo de preservacion. Se trata de un encoder de 150 millones de parametros entrenado desde cero sobre 144.400 millones de tokens de texto turco, empleando la arquitectura ModernBERT con 22 capas, 768 dimensiones ocultas, 12 cabezas de atencion, RoPE, GLU y atencion local-global alternada.

El modelo resuelve el problema de disponer de un encoder fundacional moderno y eficiente para turco, un idioma con morfologia aglutinante compleja que requiere tokenizadores especificos. Frente a alternativas como BERTurk o Turkish-E5-large, ModernBERT-TR 1k obtiene mejor rendimiento en tareas de clasificacion y comprension del lenguaje con un coste computacional menor, lo que lo hace relevante para pipelines de NLP en produccion que necesitan un encoder rapido y preciso en lugar de un modelo generativo grande.

Su ventana de contexto es de 1024 tokens, esta publicado bajo licencia Apache 2.0 y se distribuye en formato safetensors con pesos compatibles con la libreria transformers. El modelo esta pensado principalmente como base para fine-tuning en tareas discriminativas (clasificacion, NLI, STS, recuperacion de informacion) y no como generador de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, atencion local-global alternada, RoPE, GLU) |
| Parametros totales | 149.378.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ModernBERT-TR 1k sigue la arquitectura ModernBERT: un encoder transformer de 22 capas con 768 dimensiones ocultas y 12 cabezas de atencion, que incorpora embeddings posicionales rotatorios (RoPE), capas GLU en lugar de las FFN clasicas, atencion local-global alternada y Flash Attention. El entrenamiento emplea secuencias empaquetadas (sequence packing) y precision mixta BF16. El tokenizador es un WordPiece de 50.000 tokens entrenado especificamente sobre datos turcos para adaptarse a la morfologia aglutinante del idioma.

El preentrenamiento se realizo desde cero sobre 144.400 millones de tokens, compuestos por FineWeb-2 Turkish (41.200 millones de tokens) y el corpus de BERTurk repetido cinco veces (31.000 millones de tokens por epoca, dos epocas). Se uso el objetivo de masked language modeling con una tasa de enmascaramiento del 30 % en entrenamiento y del 15 % en evaluacion. El optimizador fue StableAdamW con un learning rate maximo de 2e-4 y schedule coseno, con un batch de 256 secuencias (262.000 tokens por paso). El entrenamiento consumio 623 horas de GPU en 4 NVIDIA H100. No se menciona en la informacion disponible el uso de RLHF ni DPO, algo esperable en un encoder de este tipo.

## Capacidades

- Masked language modeling (fill-mask): predice tokens enmascarados en texto turco, util para completar frases y como tarea de preentrenamiento.
- Clasificacion de texto: base solida para fine-tuning en tareas de clasificacion (sentimiento, topicos, deteccion de spam, etc.).
- Inferencia de lenguaje natural (NLI) y similitud semantica textual (STS).
- Recuperacion de informacion (information retrieval) mediante embeddings o fine-tuning supervisado.
- Comprension academica de textos en turco.
- Capacidades multilingues: limitadas al turco; no se declara soporte para otros idiomas.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma nativa; es un encoder, no un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de sentimiento y analisis de opiniones en turco: fine-tuning sobre el encoder para etiquetar resenas o comentarios de usuarios, aprovechando su buen rendimiento en la sonda lineal congelada (60.2 de media en 11 tareas turcas).
- Moderacion de contenido: deteccion de discurso de odio, spam o contenido inapropiado en plataformas turcas, con un coste de inferencia bajo gracias a sus 150 millones de parametros.
- Busqueda semantica y recuperacion de informacion: generacion de embeddings para motores de busqueda en turco, donde el modelo lidera la categoria de information retrieval en TabiBench.
- Clasificacion de documentos y enrutamiento: categorizacion automatica de tickets de soporte, correos o articulos en turco para derivarlos al equipo adecuado.
- Similitud semantica y deduplicacion: deteccion de pares de frases o documentos casi duplicados en corpus turcos mediante embeddings o fine-tuning en STS.
- Inferencia de lenguaje natural para asistentes: verificacion de hipotesis a partir de premisas, util en sistemas de pregunta-respuesta extractiva o validacion de afirmaciones.
- Etiquetado de datos a gran escala: uso como modelo de anotacion automatica en pipelines de curado de datasets turcos, dado su bajo coste por token frente a modelos generativos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Parametros | Sonda lineal congelada (11 tareas turcas, avg F1) |
|---|---|---|
| ModernBERT-TR 1k | 150M | 60.2 |
| Turkish-E5-large | 560M | 53.2 |
| mmBERT | 307M | 54.9 |
| TabiBERT | ~150M | 49.1 |
| BERTurk | 111M | 35.3 |

| Modelo | Parametros | TabiBench full fine-tuning (28 tareas, avg F1) |
|---|---|---|
| TabiBERT | ~150M | 77.58 |
| ModernBERT-TR 1k | 150M | 77.28 |
| BERTurk | 110M | 75.96 |

Segun la model card, ModernBERT-TR 1k supera en un 13,1 % relativo al siguiente mejor modelo en la sonda lineal congelada y en un 70,3 % relativo a BERTurk, y lidera en 5 de las 8 categorias de TabiBench (clasificacion de texto, STS, NLI, comprension academica y recuperacion de informacion), mientras que TabiBERT lidera en recuperacion de codigo y QA.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en BF16/FP16 (pesos de 150M de parametros); en FP32 alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se beneficia de Flash Attention en GPUs Ampere o superiores (A100, H100, RTX 30/40 series).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (AutoModelForMaskedLM), vLLM (soporte limitado para encoders), TGI, ONNX Runtime, y exportacion a GGUF para llama.cpp en caso de que se genere dicha conversion (no disponible en el repositorio).
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; por tamano y arquitectura se espera un throughput alto en GPU modernas con secuencias de 1024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (sonda lineal 11 tareas) |
|---|---|---|---|---|
| ModernBERT-TR 1k | 150M | 1024 | Apache 2.0 | 60.2 |
| Turkish-E5-large | 560M | no disponible | no disponible | 53.2 |
| mmBERT | 307M | no disponible | no disponible | 54.9 |
| TabiBERT | ~150M | no disponible | no disponible | 49.1 |
| BERTurk | 111M | no disponible | no disponible | 35.3 |

ModernBERT-TR 1k ofrece el mejor rendimiento medio en la sonda lineal congelada pese a ser mas pequeno que Turkish-E5-large y mmBERT. En fine-tuning completo sobre TabiBench queda ligeramente por detras de TabiBERT (77.28 frente a 77.58), aunque lidera en cinco de las ocho categorias. La licencia Apache 2.0 facilita su uso comercial en comparacion con modelos cuyas condiciones no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Es un encoder de masked language modeling, no un modelo generativo: no produce texto libre ni mantiene conversaciones.
- Ventana de contexto limitada a 1024 tokens, insuficiente para documentos largos sin truncado o fragmentacion.
- Solo soporta turco; su uso en otros idiomas producira resultados degradados.
- Riesgo de sesgos presente en los corpus de preentrenamiento (FineWeb-2 y BERTurk), que pueden reflejar estereotipos o desequilibrios sociales.
- Riesgo de alucinacion bajo en tareas discriminativas, pero las predicciones fill-mask pueden ser incorrectas o poco naturales en contextos ambiguos.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los datasets de origen (FineWeb-2 y BERTurk) para usos comerciales concretos.
- El repositorio de VeriPazari es una copia archivada del original de ytu-ce-cosmos; para incidencias o actualizaciones conviene consultar el repositorio original.

## Enlaces

- Modelo en Hugging Face (copia VeriPazari): https://huggingface.co/veripazari/modernbert-tr-base-1k
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base-1k
- Pagina web del proyecto: https://cosmos-ytu.github.io/modernbert-tr-1k/
- Codigo de entrenamiento: https://github.com/Cosmos-YTU/ModernBERT
- Codigo de evaluacion: https://github.com/mrbesher/encoder-fast-eval
- Paper (preprint): https://doi.org/10.21203/rs.3.rs-9500377/v1
- Arquitectura ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Corpus BERTurk: https://github.com/dbmdz/berts
- Plataforma VeriPazari: https://veripazari.com.tr
