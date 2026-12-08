# Vontra/Nex-N2.5-mini-MLX-6bit

## Resumen

Nex-N2.5-mini-MLX-6bit es una conversión comunitaria a formato MLX del modelo Nex-N2.5-mini, desarrollado por Nex-AGI. La conversión la firma TensorFold, que publica el artefacto bajo su cuenta (el repositorio aparece listado como Vontra/Nex-N2.5-mini-MLX-6bit en Hugging Face). Se trata de un modelo de lenguaje y visión (image-text-to-text) con arquitectura de mezcla de expertos (MoE), identificada en la model card como qwen3_5_moe, orientado a inferencia nativa en Apple Silicon mediante la librería MLX y el runtime oMLX.

El checkpoint original en BF16 se ha cuantizado con cuantización afín de MLX-VLM a 6 bits de peso con tamaño de grupo 64. No todos los tensores se cuantizan: el conversor reporta una media de 6,622 bits por peso, y los módulos multimodales excluidos por el predicado por defecto del conversor conservan mayor precisión. El resultado ocupa 29,1 GB en el repositorio y declara 35.107.181.936 parámetros totales según los safetensors.

Su relevancia es práctica: permite ejecutar un modelo MoE multimodal de aproximadamente 35.000 millones de parámetros en equipos Apple Silicon con memoria unificada amplia, sin depender de CUDA ni de GPUs de centro de datos. La model card advierte de que las pruebas realizadas son verificaciones básicas y no una evaluación completa de código, visión o capacidades de agente, y de que no se ha validado la decodificación MTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_5_moe según tags), con módulos de visión |
| Parámetros totales | 35.107.181.936 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits afín MLX-VLM, group size 64; media efectiva de 6,622 bits por peso; módulos multimodales en mayor precisión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx, runtime oMLX) |

## Arquitectura y entrenamiento

El modelo base es Nex-N2.5-mini, de Nex-AGI, con arquitectura de mezcla de expertos y capacidades multimodales de texto e imagen. La model card de esta conversión identifica la arquitectura como qwen3_5_moe y confirma que el checkpoint BF16 inspeccionado declaraba una capa MTP (multi-token prediction), aunque no contenía tensores MTP coincidentes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de este artefacto concreto es la cuantización afín de MLX-VLM: pesos a 6 bits con grupo de 64, con exclusión selectiva de tensores multimodales que se mantienen en mayor precisión. El resultado es un checkpoint de 29,1 GB ejecutable en MLX. La decodificación MTP no está soportada ni probada en esta release y debe mantenerse desactivada.

## Capacidades

- Generación de texto conversacional en formato image-text-to-text.
- Comprensión de imágenes: la model card reporta una prueba de identificación de una imagen sintética roja.
- Aritmética exacta en casos simples: la comprobación registrada de 17 × 19 devolvió 323.
- Llamada a herramientas (tool calling): se verificó el formato de una llamada forzada a una herramienta meteorológica con argumento "Paris", aunque no se ejecutó.
- Salida estructurada en JSON: la prueba estructurada pasó.
- Generación de código: cuatro peticiones de código probadas, con una finalizada de forma natural y tres que alcanzaron el límite de 4096 tokens; los bloques completos se validaron sintácticamente, no se ejecutaron.
- Generación de texto largo: una historia alcanzó 1252 palabras frente a las 700-900 solicitadas.
- Modo de razonamiento configurable mediante el parámetro reasoning_effort, con el valor "none" usado en las pruebas del autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Desarrollo local en Mac: ejecutar un modelo multimodal de ~35.000 millones de parámetros en un Apple Silicon Studio con 256 GiB de memoria unificada mediante oMLX, sin GPU dedicada, para prototipado e investigación.
- Asistente de análisis de imágenes en escritorio: el modelo acepta entradas de imagen y texto, útil para tareas de descripción o identificación de contenido visual en flujos locales, aunque la calidad de visión amplia no está verificada.
- Automatización con herramientas: el soporte de tool calling con formato validado permite integrarlo en agentes que invocan APIs externas, siempre que se verifique la ejecución real de las llamadas en producción.
- Extracción de datos estructurados: la prueba de JSON estructurado superada lo hace candidato para pipelines que necesitan salidas parseables, como extracción de campos o clasificación con esquema fijo.
- Generación de código asistida en local: con aproximadamente 84-87 tokens de salida por segundo de extremo a extremo en las pruebas del autor, es viable para autocompletado y generación de fragmentos, con la advertencia de que la corrección del código no se ha evaluado.
- Experimentación con cuantización MLX: sirve como referencia para estudiar el impacto de la cuantización a 6 bits con grupo 64 en un MoE multimodal, comparando con el checkpoint BF16 original.
- Razonamiento aritmético simple: válido para tareas acotadas de cálculo con respuesta corta, dado el resultado correcto en la comprobación registrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye únicamente métricas de validación básica del autor:

| Prueba | Resultado |
|---|---|
| Aritmética 17 × 19 | 323 (correcto) |
| Llamada a herramienta forzada (clima, "Paris") | Formato correcto, no ejecutada |
| Imagen sintética roja | Identificada correctamente |
| JSON estructurado | Superado |
| Peticiones de código | 1 de 4 completada; 3 alcanzaron el límite de 4096 tokens |
| Historia solicitada 700-900 palabras | 1252 palabras entregadas |
| Throughput de salida (4 peticiones de código) | ~84-87 tokens por segundo de extremo a extremo |

El throughput es de extremo a extremo, no un benchmark controlado de decodificación: el estado de caché no se controló y había una subida a Hugging Face en curso. No se midieron el pico de memoria por petición ni los límites de ajuste de contexto.

## Requisitos de hardware

- Memoria: el repositorio pesa 29,1 GB, por lo que se necesita memoria unificada suficiente para pesos, caché KV y contexto. Las pruebas se realizaron en un Apple Silicon Studio con 256 GiB de memoria unificada; el autor no reclama ninguna recomendación por tramos de memoria de Mac porque no se midió el pico de memoria ni los límites de contexto.
- GPU: no aplica CUDA; el artefacto está diseñado para Apple Silicon. No se han publicado requisitos para A100, H100 o RTX 4090 porque el formato MLX no es compatible con esos entornos sin conversión.
- GPU de consumo: no disponible para esta conversión; en Apple Silicon, la viabilidad depende de la memoria unificada del equipo.
- Despliegue: oMLX 0.6.4 (versión probada) con la librería MLX y MLX-VLM. La descarga se realiza con hf download. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: aproximadamente 84-87 tokens de salida por segundo de extremo a extremo en las pruebas del autor, con las salvedades indicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-N2.5-mini-MLX-6bit (esta ficha) | 35.107.181.936 | no disponible | MLX safetensors 6 bits | Apache-2.0 | Hugging Face, 39 descargas |
| nex-agi/Nex-N2.5-mini (BF16) | no disponible en la información | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face (modelo base) |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Las pruebas del autor son verificaciones básicas: no constituyen una evaluación completa de código, visión ni capacidades de agente.
- La corrección del código generado no se ha evaluado; solo se validó la sintaxis de bloques completos.
- La calidad de visión amplia, el contexto largo y las conversaciones multi-turno no están verificadas.
- La decodificación MTP no está soportada ni probada; debe mantenerse desactivada.
- El decodificado voraz (greedy) reprodujo un bucle de repetición en las pruebas con oQ2; se recomienda usar muestreo con temperatura 0,7, top_p 0,95 y top_k 40.
- El throughput reportado no es un benchmark controlado y puede no reproducirse.
- No se midieron el pico de memoria por petición ni los límites de ajuste de contexto.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera de los idiomas no especificados.
- Licencia Apache-2.0 declarada por el repositorio upstream; el entrenamiento, la arquitectura y el logotipo original pertenecen a Nex-AGI y a los contribuidores upstream. Esta es una conversión comunitaria independiente, no una release oficial de Nex-AGI.
- Las puntuaciones de benchmark upstream, si existen, no evalúan esta cuantización.
- El número de descargas (39) y de likes (1) indica una adopción muy temprana y poca validación externa.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/Vontra/Nex-N2.5-mini-MLX-6bit
- Modelo base: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Repositorio upstream de Nex-N2.5 (muestreo recomendado): https://github.com/nex-agi/Nex-N2.5
- Sitio de Nex-AGI: https://nex-agi.com/
- Perfil del conversor (TensorFold): https://huggingface.co/TensorFold
- Sitio de TensorFold: https://tensorfold.dev
