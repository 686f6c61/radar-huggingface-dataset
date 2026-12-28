# NotHereNorThere/QwasiLinear-4B

## Resumen
QwasiLinear-4B es un experimento de investigación de NotHereNorThere que parte del checkpoint oficial Qwen/Qwen3.5-4B y sustituye la mayoría de sus capas de atención completa por capas nativas Gated DeltaNet (GDN) de Qwen3.5, reduciendo la mezcla final a 29 capas GDN y solo 3 de atención completa (capas 3, 19 y 31). El objetivo es demostrar una conversión híbrida que recorta drásticamente la caché KV —de 32 KiB/token a 12 KiB/token en BF16— manteniendo una calidad conversacional aceptable tras un ajuste fino supervisado (SFT) con ejemplos de chat generados por el propio modelo original.

El modelo se publica en BF16 y GGUF, con licencia Apache 2.0 y soporte únicamente en inglés. El autor lo describe explícitamente como una prueba de concepto: conserva la conversación multi-turno, pero repite contenido con frecuencia y el modo de razonamiento está roto. Para desarrolladores e investigadores resulta relevante como referencia práctica de cuánto se puede comprimir el coste de atención en un transformer moderno y cuáles son los compromisos de perplejidad y latencia resultantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 con capas Gated DeltaNet (29 GDN : 3 atención completa en capas 3, 19, 31) |
| Parametros totales | No disponible (etiqueta de modelo 4B; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; apenas cambia la ventana nominal de Qwen3.5-4B |
| Tipos de cuantizacion | BF16 en el checkpoint principal; pesos GGUF publicados por el autor |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo surge de modificar un checkpoint stock de Qwen3.5-4B sustituyendo las capas de atención completa 7, 11, 15, 23 y 27 por capas nativas Qwen3.5 Gated DeltaNet, un mecanismo de estado recurrente lineal que sustituye parte de la atención cuadrática. El resultado es una mezcla de 29 capas GDN y 3 de atención completa, manteniendo las capas 3, 19 y 31 como atención clásica para preservar ciertas capacidades de recuperación exacta. Los sesgos `in_proj_z` e `in_proj_b` de los módulos ajustados se plegaron en sus matrices de proyección para que el checkpoint cargue con el módulo stock `Qwen3_5GatedDeltaNet` (bias=False).

Tras la conversión, el autor aplicó un ajuste fino supervisado (SFT) sobre ejemplos de chat generados por el propio modelo profesor (stock Qwen3.5-4B), sin detalles sobre el número de tokens de entrenamiento. Los datos del autor reportan una NLL de finalización sobre held-out de 0,698 y una NLL en WikiText-103 de 2,6816 (+9,45 % de perplejidad frente al modelo stock), con una sonda de recuperación exacta de 3/3. No hay evidencia de RLHF ni DPO. La reducción de caché KV a 12 KiB/token BF16 frente a los 32 KiB/token del original (y 128 KiB/token si las 32 capas fueran atención completa) es el beneficio arquitectónico clave.

## Capacidades
- Generación de texto y conversación básica multi-turno; el autor indica que "mantiene una conversación, aunque repite mucho".
- Recuperación exacta limitada (sonda 3/3) gracias a las tres capas de atención completa remanentes.
- Sin modo de razonamiento funcional: el autor declara que "thinking está completamente roto".
- Capacidad multilingüe limitada al inglés.
- No se reporta soporte de tool calling, function calling ni uso de agentes.
- No se reportan capacidades de visión, audio ni modularidades adicionales.
- Los casos de uso expuestos en la model card (recetas SFT, conversión de capas) sugieren que el modelo está pensado para experimentación, no para despliegue.

## Casos de uso
- Investigación sobre arquitecturas híbridas: usar el checkpoint como referencia reproducible para medir el impacto de sustituir atención completa por GDN en modelos de ~4B, partiendo del código Qwen3.5 y del peso BF16 publicado.
- Experimentos de compresión de caché KV: desplegar el modelo con vLLM o llama.cpp para medir empíricamente latencia y memoria en escenarios de contexto medio con caché de 12 KiB/token en lugar de 32 KiB/token.
- Estudios de ajuste fino continuado: partir de QwasiLinear-4B para probar SFT adicional sobre dominios específicos y comparar la retención frente al Qwen3.5-4B stock.
- Benchmarks de perplejidad en corpora textuales: reproducir la NLL WikiText-103 reportada (2,6816) y comprobar la penalización de +9,45 % de PPL en configuraciones propias de evaluación.
- Evaluación de procesos de conversión de pesos: utilizar el checkpoint como caso de prueba para pipelines que pliegan sesgos en pesos `bias=False` y verifican la compatibilidad con librerías stock.
- Prototipado de chatbots en inglés con restricciones de memoria: aprovechar el menor footprint de caché para servir sesiones multi-turno en GPU con VRAM limitada, aceptando la repetición y la ausencia de thinking mode como limitaciones conocidas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL de finalización del profesor (split v2, held-out) | 0,698 |
| NLL WikiText-103 | 2,6816 |
| PPL relativa vs Qwen3.5-4B stock | +9,45 % |
| Sonda de recuperación exacta | 3/3 |
| Caché KV BF16 | 12 KiB/token (vs 32 KiB/token stock) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- El repositorio completo ocupa 21,1 GB e incluye pesos safetensors en BF16 y variantes GGUF; no se han detallado las cuantizaciones GGUF concretas.
- VRAM estimada: no determinada por el autor; para un checkpoint de etiqueta 4B con contexto moderado se requerirán varios GB, pero no hay cifras verificadas. La reducción a 12 KiB/token alivia la huella de caché frente al stock, pero no se aportan medidas de memoria total.
- GPU recomendadas: no disponibles; una GPU consumer con ≥ 8 GB podría bastar para BF16 si la magnitud real de pesos es coherente con la etiqueta 4B, pero esto no está confirmado por el autor.
- Despliegue: el checkpoint BF16 sigue el formato Qwen3.5 y es compatible con el stack Qwen (Carga con `Qwen3_5GatedDeltaNet` stock) y con runtimes de GGUF como llama.cpp u Ollama; también debería funcionar con vLLM si la versión soporta Qwen3.5 y la mezcla GDN.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwasiLinear-4B | ~4B (etiqueta) | no disponible | NLL WikiText-103 2,6816 (+9,45 % PPL); thinking roto | Apache 2.0 | HF (756 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible en esta ficha | Referencia de perplejidad; atención completa | Apache 2.0 | HF |
| Alternativas GDN/lineales de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo de investigación declarado explícitamente por el autor: no está validado para producción.
- Repetición alta de contenido en conversación, tanto en respuestas largas como en multi-turno.
- Modo de razonamiento roto: no usar en tareas que dependan de cadenas de pensamiento o técnicas de thinking; la card menciona etiquetas think como afectadas.
- Solo inglés; no hay capacidades multilingües anunciadas.
- Penalización de perplejidad del +9,45 % frente al modelo stock en WikiText-103, lo que sugiere peor calidad generativa fuera de los datos de SFT.
- Sin evaluación estándar (MMLU, HumanEval, GSM8K): no hay evidencia cuantitativa de capacidades de código, matemáticas o conocimiento factual.
- Los parámetros reales del checkpoint no están verificados y el tamaño del repo (21,1 GB) indica que el recuento de parámetros etiquetado como 4B podría no coincidir con los pesos publicados.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de garantías hacen desaconsejado su uso en entornos de producción sin validación adicional.
- No hay soporte documentado de tool calling, agentes ni multimodalidad; evaluar antes cualquier integración que lo requiera.
- Los pesos GGUF publicados no detallan las cuantizaciones ni el proceso de conversión aplicado; verificar la compatibilidad antes de usar en llama.cpp u Ollama.

## Enlaces
- Hugging Face: https://huggingface.co/NotHereNorThere/QwasiLinear-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset citado en la card: https://huggingface.co/datasets/Salesforce/wikitext
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
