# ProprietaryLegal/Qwen3.8-27B-CJK-Trim

## Resumen

Qwen3.8-27B-CJK-Trim es una version modificada de Qwen/Qwen3.8-27B publicada por PLI Labs, el brazo de investigacion abierta de Proprietary Legal Intelligence. El modelo conserva intactas las capas del transformer, el vision tower y todos los pesos no relacionados con el vocabulario, pero reduce el vocabulario del tokenizer de 248.077 a 181.544 entradas eliminando 66.533 tokens vinculados a caracteres CJK (hàn, hangul, hiragana, katakana y fragmentos de bytes que solo pueden completarse a CJK).

El objetivo es un modelo de vision-lenguaje en ingles con un tokenizer mas pequeno para trabajo en dominio legal: se eliminan cerca de 681 millones de parametros y 1,36 GB en BF16, aproximadamente el 2,5 % de los parametros. No hay entrenamiento adicional ni especializacion legal: el cambio es una cirugia de tokenizer y un remapeo de IDs de embedding y lm_head, con verificacion bit a bit de los 1.197 tensores no relacionados con el vocabulario.

Es relevante porque demuestra que se puede recortar el vocabulario de un modelo multimodal de 27B sin alterar el resto de pesos, manteniendo todos los tokens especiales, de chat, think, de herramientas y de imagen/video. A cambio, el modelo debe considerarse inadecuado para chino, japones o coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), base Qwen3.8-27B |
| Parametros totales | 27.099.853.552 (metadatos del Hub, incluye vision tower); estimacion solo texto: 26,675B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16; no se indica cuantizacion oficial) |
| Idiomas soportados | Ingles (tag oficial); se conservan cirilico, arabe, hebreo, tailandes, indic y otros scripts no CJK |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, 54,2 GB de repo) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura original de Qwen3.8-27B: capas transformer, vision tower y cabezas de embedding y lm_head con tablas no atadas (untied). El unico cambio estructural es el recorte del vocabulario: el tokenizer pasa de 248.077 entradas reales a 181.544 (de 248.320 a 181.760 filas con padding). Se eliminan 54.715 entradas de Han, 6.807 de Hangul, 2.487 de hiragana, 1.678 de katakana, cerca de 250 de puntuacion y formas CJK/fullwidth, y 601 fragmentos de bytes que solo pueden completarse a CJK.

No hubo entrenamiento, RLHF, DPO ni ajuste fino legal. El vocabulario se clasifico a partir del vocabulario byte-level decodificado; se eliminaron las entradas y merges correspondientes y se renumeraron las entradas conservadas en su orden original, reescribiendo tokenizer.json, vocab.json, merges.txt y tokenizer_config.json. Se comprobo que ningun merge retenido dependia de una entrada eliminada (0 entradas restauradas, 0 errores de cierre). Se conservaron todas las 256 entradas de byte unico para poder codificar cualquier texto UTF-8 y todos los tokens especiales, de control, de chat, think, de herramientas, de imagen, video y vision.

La exportacion se realizo en streaming sobre 18 shards: 16 son copias byte a byte del modelo base y solo se reescribieron los shards 3 y 18, que contienen model.language_model.embed_tokens.weight y lm_head.weight (cada una de forma [181760, 5120]). Las 7 claves de configuracion que difieren del base son las esperadas (vocab_size e IDs especiales), y cada ID especial sigue resolviendo a la misma cadena de token que en el base. El trabajo se ejecuto en una NVIDIA DGX Spark (GB10), con torch 2.11.0+cu130, transformers 5.18.0 y tokenizers 0.23.2, sobre la revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0 de Qwen/Qwen3.8-27B.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Comprension de imagen y video (pipeline image-text-to-text; token IDs de procesador de imagen y video verificados).
- Razonamiento guiado con etiquetas think (los tokens de thinking se conservan).
- Tool calling y function calling, incluidos los tokens de herramientas y de chat originales.
- Tokenizacion de textos en otros scripts no CJK (cirilico, arabe, hebreo, tailandes, indic).
- Manejo de simbolos relevantes en texto legal: §, ¶, comillas tipograficas, guiones en/em raya, letras latinas acentuadas, griego, simbolos matematicos y digitos.
- Codificacion de cualquier texto UTF-8 gracias a conservar las 256 entradas de byte unico (aunque el texto CJK se codificara con mas tokens y probablemente con peor calidad).

## Casos de uso

- Procesamiento de documentos legales en ingles: redaccion y revision de escritos, mociones, declaraciones juradas, ordenes y contratos, aprovechando que el modelo conserva puntuacion tipografica, § y ¶ y no ha sufrido cambios en los pesos no relacionados con el vocabulario.
- Extraccion de informacion de expedientes escaneados: el vision tower intacto permite pasar paginas de PDF imagen a texto estructurado en pipelines de discovery.
- Asistentes juridicos con tool calling: integracion de busquedas de jurisprudencia, consulta de bases de datos de plazos o generacion de borradores mediante function calling con los tokens de herramientas originales.
- Clasificacion y enrutamiento de correspondencia: etiquetado de comunicaciones legales por tipo de documento y relevancia en un sistema con retrieval y revision por abogado.
- Reduccion de huella en despliegue local: los 1,36 GB y 681M de parametros ahorrados en BF16 permiten cargar el modelo en GPUs con menos VRAM o reducir costes de servido en vLLM/TGI.
- Conciliacion de calidad frente al base: los ejemplos en ingles del autor coinciden con Qwen3.8-27B en decodificacion greedy, lo que permite evaluar si el recorte es transparente antes de adoptarlo en produccion.
- Investigacion sobre tokenizer surgery: el codigo trim-code/, id-remap.json y provenance.json permiten reproducir y auditar el proceso sobre otros vocabularios.
- Uso en aplicaciones multilingues no CJK: al conservar cirilico, arabe, hebreo, tailandes e indic, puede operar en flujos en ingles con nombres propios o citas en esos scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo informa de verificaciones cualitativas y estructurales:

| Comprobacion | Resultado |
|---|---|
| Tensores no relacionados con vocabulario identicos bit a bit al base | 1.197 / 1.197 |
| Entradas de vocabulario restauradas por dependencias de merges | 0 |
| Errores de cierre de merges | 0 |
| Ejemplos en ingles en decodificacion greedy frente al base | coinciden (muestra no especificada) |
| Claves de config distintas del base | 7 (esperadas) |

El corpus de prueba del autor no se publica: unos 3.500 documentos legales en ingles (escritos, mociones, declaraciones, ordenes, acuerdos, correspondencia, tratados y legislacion).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo ocupa 54,2 GB, por lo que se necesita del orden de 56-60 GB de VRAM para cargar todos los shards; con cuantizacion de terceros a 8 bits bajaría a unos 28-30 GB y a 4 bits a unos 15-17 GB, aunque el autor no publica cuantizaciones.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 para BF16; en GPUs de consumidor solo cabe en configuraciones de VRAM muy alta (por ejemplo, RTX PRO 6000 de 96 GB o varias RTX 4090 de 24 GB con sharding), y las RTX 4090 individuales no alcanzan en BF16.
- Despliegue: transformers (libreria declarada), endpoints compatibles segun tags; vLLM, TGI, llama.cpp u Ollama no se mencionan en la informacion disponible y requeririan comprobar soporte de vocab_size reducido y vision.
- Latencia y throughput: no disponibles.
- Inventario de memoria general: los pesos reducidos son aproximadamente 1,36 GB menores que los del base en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-CJK-Trim | 27.099.853.552 (metadatos Hub) | 181.544 entradas | no disponible | Apache 2.0 | Recorte CJK sin entrenamiento |
| Qwen/Qwen3.8-27B (base) | no disponible en la informacion; estimacion texto 27,357B | 248.077 entradas | no disponible | Apache 2.0 | Modelo original con soporte CJK |
| Recorte ampliado a todos los scripts no latinos (descartado por el autor) | no publicado | 144.630 aprox. (103.447 eliminadas) | no disponible | Apache 2.0 | Habria ahorrado 2,12 GB pero eliminado otros idiomas |

No se dispone de datos de rendimiento comparativo (benchmarks) entre el modelo recortado y el base en la informacion proporcionada.

## Limitaciones y advertencias

- Uso desaconsejado para chino, japones o coreano: los caracteres CJK ya no tienen token dedicado y se codificaran en fragmentos, con probable perdida de calidad.
- No hay especializacion legal: el modelo no fue entrenado; el rendimiento en tareas juridicas debe validarse contra el base.
- La equivalencia verificada con el base cubre ejemplos en ingles en greedy; otros inputs o muestreo pueden divergir.
- El corpus de evaluacion es privado y no esta disponible para reproducir; la evidencia publicada se limita a comprobaciones estructurales y ejemplos no detallados.
- Como todo modelo generativo, hay riesgo de alucinacion, especialmente en citas normativas o jurisprudenciales: exige revision humana en cualquier flujo legal.
- Debe usarse el tokenizer incluido: cualquier carga con el tokenizer del base o con el chat template reindexado de forma incorrecta producira resultados erroneos.
- Riesgo de sesgos heredados del modelo base; no se documenta analisis de sesgo en la informacion disponible.
- Humanos: no se documentan cambios en el filtrado de seguridad ni en politicas de uso.
- Licencia Apache 2.0 permite uso comercial; deben respetarse las condiciones del base Qwen/Qwen3.8-27B si anaden requisitos o avisos.
- Las cuantizaciones comunitarias deben regenerarse a partir de este modelo; reutilizar GGUF del base rompera el vocabulario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/Qwen3.8-27B-CJK-Trim
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Codigo de la cirugia de tokenizer y exportacion: https://huggingface.co/ProprietaryLegal/Qwen3.8-27B-CJK-Trim/tree/main/trim-code
- Organizacion PLI Labs: https://proprietarylegal.ai/labs.html
- Sitio de Proprietary Legal Intelligence: https://proprietarylegal.ai
- Paper referenciado en los tags (arXiv 2512.03989): https://arxiv.org/abs/2512.03989
