# shima-ai/Tamaki-3B-Preview-INT4

## Resumen

Tamaki-3B-Preview-INT4 es una compilación cuantizada en 4 bits con `bitsandbytes` NF4 del modelo shima-ai/Tamaki-3B-Preview, una variante derivada de Nanbeige/Nanbeige4.3-3B que aplica una atencion hibrida con compresion de la cache KV del ~77% (etiquetas hybrid-kv y sliding-window-attention). Lo publica el usuario shima-ai y se distribuye con licencia Apache 2.0 como research preview (v0.1).

El modelo base BF16 parte de Nanbeige4.3-3B y se entreno con unos 300M de tokens de destilacion off-policy. Segun la propia model card, ese checkpoint BF16 obtiene 61.62% en GPQA-Diamond y 40.00% en AIME 2026 (pass@1 a 131K de contexto), por debajo del Nanbeige4.3-3B original (89.40% y 95.08% respectivamente). La version INT4 reduce el peso en disco a 3.43 GiB frente a los 7.78 GiB del BF16, con una similitud coseno de logits de 0.995456 y coincidencia top-1 en la verificacion realizada; no se han re-evaluado los benchmarks completos sobre el checkpoint cuantizado.

Su relevancia practica reside en que permite ejecutar un modelo de 3B con atencion hibrida y contexto largo en GPU de consumo, manteniendo coincidencia de generacion greedy con el BF16 en la prueba documentada. Es un modelo conversacional con soporte de modo de pensamiento (etiquetas think) y entrenado para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion de ventana deslizante y cache KV comprimida (~77% de reduccion), derivado de Nanbeige/Nanbeige4.3-3B |
| Parametros totales | ~3B (segun nombre del modelo y base Nanbeige4.3-3B; recuento no verificado en la informacion disponible) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | 131K segun la evaluacion citada en la model card; valor maximo oficial no disponible |
| Tipos de cuantizacion | INT4 NF4 via bitsandbytes (double quant activado), embeddings y lm_head en BF16; existe variante FP8 y NVFP4 del mismo modelo base |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | model.safetensors con pesos uint8 empaquetados (3.43 GiB en disco) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Nanbeige4.3-3B y anade un esquema de atencion hibrida que combina atencion de ventana deslizante con una cache KV comprimida aproximadamente un 77%, gestionada mediante codigo personalizado (trust_remote_code=True). El checkpoint base Tamaki-3B-Preview se entreno con unos 300M de tokens de destilacion off-policy a partir del modelo Nanbeige original, lo que explica la brecha sustancial en tareas de razonamiento segun la propia divulgacion del autor.

La cuantizacion INT4 se aplica con bitsandbytes NF4 y doble cuantizacion, manteniendo dtype de computo bfloat16 y dejando embeddings y lm_head en BF16. La verificacion frente al BF16 documenta similitud coseno de logits de 0.995456, coincidencia top-1 verdadera, solapamiento top-5 de 4/5 y diferencia absoluta maxima de logits de 3.0781, con salida greedy identica en 16 tokens. El autor etiqueta el lanzamiento como research preview y advierte que el checkpoint cuantizado no se ha re-evaluado en benchmarks completos de razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Modo de pensamiento controlable mediante la plantilla de chat (parametro enable_thinking) y etiquetas think para cadenas de razonamiento.
- Razonamiento matematico y logico basico, con salidas en formato cuadrado (boxed) segun el ejemplo de uso de la model card.
- Contexto largo de hasta 131K tokens en la evaluacion reportada del checkpoint base, con cache KV comprimida que reduce el coste de memoria.
- Soporte de codigo personalizado de transformers (trust_remote_code) para la implementacion hibrida.
- No hay informacion disponible sobre tool calling, function calling, uso de agentes, vision, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional ligero en GPU de consumo: el modelo cabe en memoria con la cuantizacion NF4 y mantiene coincidencia de salida greedy con el BF16 en la prueba documentada, por lo que es adecuado para demos y prototipos de chat en ingles y chino.
- Evaluacion de investigacion sobre compresion de cache KV: la arquitectura de ventana deslizante con ~77% de compresion de cache permite estudiar el equilibrio entre longitud de contexto (hasta 131K) y memoria en un modelo de 3B.
- Procesamiento de documentos largos en ingles o chino: la ventana de hasta 131K tokens facilita resumenes y preguntas y respuestas sobre textos extensos en un unico paso, aunque con las limitaciones de razonamiento advertidas.
- Despliegue en entornos con memoria limitada: los 3.43 GiB en disco del checkpoint INT4 y la reduccion de cache KV permiten ejecutar inferencia en tarjetas de gama media o de gama de entrada con suficiente VRAM.
- Pruebas A/B del efecto de la cuantizacion: el checkpoint incluye documentacion de verificacion numerica frente a BF16, lo que sirve para validar pipelines de cuantizacion en proyectos propios.
- Base para ajuste fino ligero o research preview: con licencia Apache 2.0 y 3B de parametros, puede usarse como punto de partida para experimentos academicos, asumiendo las advertencias de calidad del checkpoint v0.1.
- Prototipos multilingues ingles-chino: el par de idiomas soportado permite pruebas de chatbots bilingues en entornos de investigacion.

## Benchmarks y rendimiento

Datos publicados en la model card para el modelo base BF16 Tamaki-3B-Preview, comparados con Nanbeige4.3-3B original. No hay resultados publicados para el checkpoint INT4.

| Benchmark | Tamaki-3B-Preview (BF16) | Nanbeige4.3-3B |
|---|---|---|
| GPQA-Diamond | 61.62% | 89.40% |
| AIME 2026 (pass@1 @ 131K) | 40.00% | 95.08% |

| Verificacion INT4 vs BF16 | Valor |
|---|---|
| Similitud coseno de logits | 0.995456 |
| Coincidencia top-1 | True |
| Solapamiento top-5 | 4/5 |
| Diferencia absoluta maxima de logits | 3.0781 |

## Requisitos de hardware

- VRAM estimada: los pesos INT4 ocupan 3.43 GiB en disco; con embeddings y lm_head en BF16 y los buffers de ejecucion, la inferencia en bfloat16 cabe comodamente en tarjetas con 6-8 GB de VRAM o superiores. No se especifica un valor oficial de VRAM en la informacion disponible.
- GPU recomendadas: la verificacion se realizo en una RTX 5060 Ti con torch 2.11.0+cu128, transformers 5.18.0 y bitsandbytes 0.51.0. Por tamano, deberia funcionar en RTX 3060 8GB, RTX 4060 Ti, RTX 4070, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas segun el tamano del checkpoint INT4; para contexto cercano a 131K la memoria de cache KV comprimida y los buffers de atencion elevan el requisito, sin cifras oficiales disponibles.
- Opciones de despliegue: transformers con bitsandbytes (metodo documentado, requiere trust_remote_code=True); para inferencia nativa con la cache KV hibrida en llama.cpp, el autor ofrece un fork (shima-ai-labs/llama.cpp, rama feat/tamaki-hybrid-kv) con GGUFs anunciados como proximos. No hay informacion sobre vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamaki-3B-Preview-INT4 | ~3B | 131K (segun evaluacion) | Verificacion coseno 0.995456 vs BF16; benchmarks INT4 no publicados | Apache 2.0 | Hugging Face, transformers + bitsandbytes |
| Tamaki-3B-Preview (BF16) | ~3B | 131K (segun evaluacion) | GPQA-Diamond 61.62%, AIME 2026 40.00% | Apache 2.0 | Hugging Face, BF16 7.78 GiB |
| Nanbeige/Nanbeige4.3-3B | ~3B | no disponible | GPQA-Diamond 89.40%, AIME 2026 95.08% | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Discrepancia de rendimiento: el modelo base Tamaki-3B-Preview queda muy por debajo de Nanbeige4.3-3B en los benchmarks publicados (61.62% frente a 89.40% en GPQA-Diamond y 40.00% frente a 95.08% en AIME 2026), segun la propia divulgacion del autor.
- Research preview v0.1: los autores advierten que el entrenamiento de destilacion solo uso ~300M de tokens off-policy y que el checkpoint INT4 no se ha re-evaluado en benchmarks completos de razonamiento.
- Riesgo de alucinacion: en la propia prueba de verificacion la salida greedy repite la frase "The capital of France is Paris." tres veces, lo que sugiere problemas de repeticion con prompts simples.
- Sesgos: no hay informacion disponible sobre sesgos evaluados; por su origen a partir de Nanbeige y su entrenamiento en ingles y chino, pueden aparecer sesgos propios del dataset base.
- Idiomas: solo se documentan ingles y chino; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un research preview con resultados degradados frente al modelo base conviene validar antes de usarlo en produccion.
- Dependencias tecnicas: requiere bitsandbytes actualizado y trust_remote_code=True; la inferencia nativa con la cache KV hibrida en llama.cpp solo esta disponible en un fork del autor y los GGUFs aun no se distribuyen.
- Recuento de parametros no verificado: los ~3B provienen del nombre y del modelo base, no de un recuento confirmado; no deben inferirse requisitos de VRAM del recuento de parametros declarado.
- Contexto: la cifra de 131K procede de la evaluacion de AIME del checkpoint base; no se ha confirmado su funcionamiento a esa longitud en la version INT4.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/shima-ai/Tamaki-3B-Preview-INT4
- Modelo base BF16: https://huggingface.co/shima-ai/Tamaki-3B-Preview
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-Preview-FP8
- Variante NVFP4: https://huggingface.co/shima-ai/Tamaki-3B-Preview-NVFP4
- Modelo original Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Fork de llama.cpp con cache KV hibrida: https://github.com/shima-ai-labs/llama.cpp/tree/feat/tamaki-hybrid-kv
- Entidad patrocinadora citada: https://lium.io
