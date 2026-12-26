# spacetime9/QUARTZ-4B

## Resumen

QUARTZ-4B es un modelo conversacional multimodal de aproximadamente 4.660 millones de parametros publicado por el autor independiente Shubham Barmase (usuario spacetime9 en Hugging Face). Se construye sobre el backbone de Qwen/Qwen3.5-4B mediante la sustitucion completa de sus capas de atencion cuadratica por modulos QUARTZ, de modo que el modelo resultante no conserva ninguna de las 32 capas de atencion cuadratica original: las 8 capas de atencion completa se reemplazan por QUARTZ y las 24 restantes son capas lineales GatedDeltaNet nativas.

El modelo persigue la eliminacion del coste cuadratico y del crecimiento del KV-cache, ofreciendo un procesamiento de secuencias en tiempo lineal O(T) con estado recurrente de memoria constante O(1), ademas de una ventana local de 128 tokens con sink al token 0 para la precision en el razonamiento sintactico cercano. Conserva integramente la arquitectura multimodal de Qwen3.5: codificador vision, configuracion del procesador, plantilla de chat y vocabulario de 248.320 tokens.

Su interes radica en ser una demostracion practica de arquitectura post-transformer sobre un modelo de base comercial, con licencia Apache-2.0, aunque en el momento de redactar esta ficha no presenta descargas ni likes y la evaluacion de benchmarks esta pendiente de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido sobre Qwen/Qwen3.5-4B: 24 capas GatedDeltaNet (atencion lineal) + 8 modulos QUARTZ; 0/32 capas de atencion cuadratica |
| Parametros totales | 4.659.919.686 (~4,66B) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Contexto no fijado explicitamente; se describe memoria recurrente O(1) de longitud arbitraria; ventana local W_LOC = 128 + token-0 sink |
| Tipos de cuantizacion | No disponible (pesos publicados en float16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en float16, shardeado; incluye quartz.braid_gates |

## Arquitectura y entrenamiento

QUARTZ-4B parte de Qwen/Qwen3.5-4B (d_model = 2560, 32 capas) y substituye las 8 capas de atencion cuadratica en las posiciones [3, 7, 11, 15, 19, 23, 27, 31] por modulos QUARTZ, manteniendo las 24 capas GatedDeltaNet lineales nativas. La memoria de largo alcance se implementa mediante ChunkParallelPaletteV3, con K = 8 "memory jars" firmados, normalizacion de masa de escritura, decaimiento condicionado por contenido y lectura mediante tanh firmada. La compresion de tokens visuales se hace con Hamilton Quaternion Pixel Pooling (g = 4, correspondiente a rotores unitarios (r, i, j, k) con ordenacion intra-pixel que preserva la norma). Adicionalmente, el modelo incorpora 6 "Folded ZigZag Braids" de enrutamiento entre capas: L3→L11, L7→L15, L11→L19, L15→L23, L19→L27 y L23→L31.

La model card no documenta el regimen de entrenamiento: no se especifica el numero de tokens, la composicion del dataset, ni si se realizo ajuste fino supervisado, RLHF o DPO. La vision se conserva sin cambios respecto al modelo base, al igual que la plantilla de chat, el procesador y el vocabulario de 248.320 tokens en float16. Los pesos se distribuyen en safetensors shardeados (tamano del repo: 9,3 GB) con las puertas de braid incluidas nativamente.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidades multimodales de vision: el pipeline declarado es image-text-to-text y se preserva el codificador vision de Qwen3.5-4B.
- Procesamiento de secuencias largas con coste lineal O(T) y memoria recurrente constante O(1), sin KV-cache global creciente.
- Precision local mediante ventana deslizante de 128 tokens con atencion sink al token 0.
- Arquitectura compatible con transformers y endpoints_compatible.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso con agentes.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Analisis de documentos extensos: la memoria recurrente O(1) permite procesar documentos de longitud arbitraria sin el incremento de VRAM que implica un KV-cache cuadratico, lo que resulta adecuado para resumenes o extraccion sobre flujos largos.
- Procesamiento de imagen y texto conjunto: el pipeline image-text-to-text y el codificador vision heredado de Qwen3.5-4B permiten tareas de pregunta-respuesta visual y descripcion de imagenes.
- Streaming continuo de conversacion: el estado recurrente constante facilita mantener sesiones largas con uso de memoria estable, util en asistencia conversacional desplegada en servidores con VRAM acotada.
- Inferencia en modelos de ~4B para entornos con recursos limitados: el tamano de 4,66B y la ausencia de atencion cuadratica reducen el pico de memoria en comparacion con un transformer de atencion completa equivalente.
- Investigacion en arquitecturas post-transformer: el modelo sirve como referencia reproducible (Apache-2.0) para evaluar combinaciones de atencion lineal, quotas paleta y enrutamiento entre capas.
- Prototipado de aplicaciones multimodales compatibles con la API de transformers: al ser endpoints_compatible, puede integrarse en infraestructura existente que sirva modelos de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de EleutherAI lm-eval-harness (0-shot, conjuntos de test completos) y el escalado de contexto largo de 1K a 16K frente a Qwen/Qwen3.5-4B se anadiran al completar la evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 9-10 GB solo para pesos (4,66B x 2 bytes); con overhead de activaciones y vision, se recomendaria un margen adicional de 1-2 GB.
- GPU recomendadas para float16: cualquier GPU con >= 12 GB, como RTX 3060 12GB, RTX 4070 Ti, RTX 4090, A10, L4, A100 o H100.
- Cabe en GPU de consumo: si, en RTX 3060 12GB o superiores en float16; en GPU de 8 GB seria necesario cuantizar, aunque la model card no publica cuantizaciones oficiales.
- Opciones de despliegue: se declara compatibilidad con transformers y endpoints_compatible. No se documentan soportes especificos para vLLM, llama.cpp, Ollama ni TGI; al tratarse de una arquitectura personalizada con modulos QUARTZ y braids, la compatibilidad con esos motores no esta garantizada sin implementaciones ad hoc.
- Latencia y throughput: no disponibles. El modelo declara coste lineal O(T) y estado recurrente O(1), pero no se ofrecen mediciones empiricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QUARTZ-4B (este modelo) | ~4,66B | No fijado; memoria O(1), ventana local 128 | Hibrida: 24 GatedDeltaNet + 8 QUARTZ, multimodal | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B | ~4B | Segun modelo base (no disponible en la ficha) | Transformer con 8 capas de atencion cuadratica + 24 lineales | No disponible en la informacion | Hugging Face (modelo base) |
| Otras alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos sobre alternativas del mismo nicho en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo hereda el sesgo de la base Qwen3.5-4B y de los datos de ajuste, no especificados.
- Riesgo de alucinacion: no evaluado; no hay benchmarks publicados, por lo que no se puede estimar su fiabilidad factual.
- Cobertura de idiomas: solo ingles segun los metadatos, lo que lo hace inadecuado para produccion en castellano u otros idiomas sin evaluacion previa.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que el autor no detalla en la model card.
- Ausencia de benchmarks: el autor declara que las evaluaciones frente a Qwen/Qwen3.5-4B estan pendientes, por lo que no existe evidencia publicada de que la sustitucion de atencion cuadratica mantenga la calidad del modelo base.
- Compatibilidad de despliegue: la arquitectura QUARTZ con braids entre capas no es estandar, por lo que los motores optimizados (vLLM, llama.cpp, TGI) pueden no soportarla; no se publica codigo de inferencia fuera de la libreria transformers.
- Ventana local de 128 tokens: aunque el estado recurrente es global, la precision local se limita a 128 tokens, lo que puede afectar a tareas que requieran copia exacta o razonamiento sintactico por encima de esa ventana.
- Sin cuantizaciones publicadas y sin datos de descargas ni likes: el estado de validacion por la comunidad es nulo a la fecha de creacion.

## Enlaces

- Hugging Face: https://huggingface.co/spacetime9/QUARTZ-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del autor en Hugging Face: https://huggingface.co/spacetime9
- ORCID: https://orcid.org/0009-0006-3806-0932
- GitHub: https://github.com/shu195
