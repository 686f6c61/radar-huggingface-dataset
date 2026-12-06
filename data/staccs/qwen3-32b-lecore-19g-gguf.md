# staccs/Qwen3-32B-lecore-19g-GGUF

## Resumen

Qwen3-32B-lecore-19g-GGUF es una cuantización de tipo GGUF del modelo Qwen3-32B de Alibaba Qwen, publicada por el usuario staccs bajo licencia Apache 2.0. Se trata de un modelo transformer denso de 32.762 millones de parámetros, pensado para su ejecución en llama.cpp, Ollama y LM Studio, con dos variantes de archivo: un Q4_K_M estándar de 19,76 GB y un "lecore-mix" de 18,64 GB que asigna un tipo de cuantización K-quant por tensor según una medición de daño KL.

El modelo base Qwen3-32B es un modelo de generación de texto de la familia Qwen3, con capacidades de razonamiento, código y matemáticas, y soporte de modo "thinking" mediante etiquetas think. Esta publicación no aporta ningún reentrenamiento ni ajuste fino: solo cuantización de los pesos bf16 originales. Según la propia model card, en este presupuesto de bits todos los tensores lineales acabaron en 4 bits, por lo que el archivo "lecore-mix" es en la práctica un Q4_K uniforme con capa de salida Q6_K.

La relevancia de esta ficha es doble: por un lado, documenta una opción práctica para ejecutar Qwen3-32B en hardware de consumo o en un Mac de 36 GB; por otro, advierte de que la model card incluye una gran cantidad de contenido promocional ajeno al modelo (referencias a "Qwencoin", "Leanify/1", "QWork/1", circuitos SHA-256 y un supuesto kernel Lean 4) que no está respaldado por los pesos ni por los benchmarks publicados y que debe tratarse con escepticismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (stock llama.cpp) y "lecore-mix" (mezcla K-quant por tensor; en la practica Q4_K uniforme con salida Q6_K) |
| Idiomas soportados | Ingles (segun la model card); el modelo base Qwen3 soporta mas idiomas, pero esta publicacion declara solo "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-32B, un transformer denso de 32.762 millones de parametros desarrollado por el equipo Qwen de Alibaba. Esta publicacion concreta no entrena ni ajusta el modelo: aplica cuantizacion post-entrenamiento sobre los pesos bf16 originales mediante las K-quants de llama.cpp. El archivo `lecore-mix` sigue una asignacion de bits por tensor derivada de una medicion de dano KL (denominada "leCore"), pero la propia model card reconoce que, con este presupuesto, todos los tensores lineales recibieron 4 bits y que algunos anchos no son multiplos de 256, por lo que llama.cpp puede recurrir a un tipo compatible para esos tensores.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base dentro de esta publicacion; esos datos corresponden a la model card oficial de Qwen3-32B, no a esta cuantizacion. La model card incluye ademas referencias a componentes supuestamente "residentes en los pesos" (SHA-256, QWork/1, un kernel Lean 4 "Leanify/1") que no se corresponden con artefactos verificables en el repositorio y que no deben considerarse parte de la arquitectura del modelo.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen3-32B.
- Razonamiento en modo "thinking" mediante etiquetas think, segun el modelo base.
- Generacion de codigo y resolucion de problemas matematicos (con reservas: los benchmarks publicados muestran una regresion notable en GSM8K para esta cuantizacion).
- Soporte multilingue limitado en esta publicacion: la model card declara unicamente ingles.
- Compatibilidad con llama.cpp, Ollama y LM Studio, ademas de endpoints compatibles segun los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion proporcionada.

## Casos de uso

- Ejecucion local en un Mac de 36 GB: el archivo `lecore-mix` de 18,64 GB es, segun la model card, el que cabe en ese hardware, lo que permite usar Qwen3-32B en un equipo Apple Silicon sin GPU dedicada.
- Prototipado rapido con Ollama: el modelo se puede lanzar con `ollama run hf.co/staccs/Qwen3-32B-lecore-19g-GGUF:Q4_K_M`, lo que facilita probar el modelo en entornos de desarrollo sin configurar servidores de inferencia.
- Integracion en LM Studio: al estar disponible en el navegador de modelos, se puede usar para pruebas de generacion de texto y comparacion cualitativa con otras cuantizaciones del mismo modelo base.
- Generacion de texto asistida en local para tareas de redaccion y resumen en ingles, aprovechando la ventana de contexto del modelo base (no documentada en esta publicacion).
- Evaluacion de tecnicas de cuantizacion: el par de archivos (Q4_K_M stock frente a lecore-mix) permite comparar en la practica el efecto de una asignacion de bits por tensor frente a una cuantizacion uniforme.
- Despliegue en pipelines de llama.cpp: la CLI `llama-cli -hf staccs/Qwen3-32B-lecore-19g-GGUF` permite integrar el modelo en scripts de generacion por lotes sin infraestructura adicional.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la exportacion MLX del mismo autor, no a estos archivos GGUF. La model card indica explicitamente que los archivos GGUF no fueron evaluados. Las cifras son subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K) con un margen de ruido estimado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore MLX export (no estos GGUF) | 85,3% | 27,0% | 34,0% |
| stock 3-bit affine, group 64 (simulado) | 80,9% | 83,0% | 78,0% |

La diferencia de GSM8K entre ambas filas es muy grande y la propia model card reconoce que GSM8K "regresiono" en la exportacion MLX. No se han publicado resultados de benchmarks de los archivos GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19-20 GB para el archivo Q4_K_M (19,76 GB) y 18-19 GB para el lecore-mix (18,64 GB), mas overhead de contexto KV.
- GPU recomendadas: A100 40 GB, H100, RTX 4090 (24 GB) para el archivo completo; en GPUs de 16 GB no cabe sin offloading.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) y en Mac con 36 GB de memoria unificada (segun la model card, el lecore-mix es el que cabe en ese Mac).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; los tags del repositorio mencionan endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-lecore-19g-GGUF (esta publicacion) | 32,76 B | no disponible | Q4_K_M / lecore-mix | Apache 2.0 | Hugging Face, 668 descargas |
| Qwen3-32B-lecore-GGUF (mismo autor) | 32,76 B | no disponible | GGUF, 32,88 GB | Apache 2.0 | Hugging Face |
| Qwen3-32B-lecore-mlx (mismo autor) | 32,76 B | no disponible | MLX, 13,01 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-32B (modelo base) | 32,76 B | no disponible | bf16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, salvo los benchmarks de la exportacion MLX recogidos arriba.

## Limitaciones y advertencias

- La model card contiene una gran cantidad de contenido promocional y afirmaciones no verificables (Qwencoin, QWork/1, circuitos SHA-256 residentes en los pesos, kernel Lean 4 "Leanify/1") que no se corresponden con artefactos del repositorio ni con los benchmarks publicados; no deben tomarse como capacidades reales del modelo.
- Los benchmarks publicados corresponden a la exportacion MLX, no a estos archivos GGUF, y se ejecutaron sobre subconjuntos pequenos con ruido de ±2-4 puntos.
- La regresion en GSM8K de la exportacion MLX (27,0% strict frente a 83,0% del 3-bit simulado) es una senal de alarma sobre la calidad de la cuantizacion en tareas matematicas; no hay datos equivalentes para los GGUF.
- El lecore-mix es en la practica un Q4_K uniforme con salida Q6_K, por lo que la ventaja frente al Q4_K_M stock es marginal en tamano (18,64 frente a 19,76 GB).
- La model card declara solo ingles como idioma soportado, aunque el modelo base Qwen3 es multilingue; el comportamiento en otros idiomas no esta documentado para esta cuantizacion.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre la calidad de los pesos cuantizados.
- No se documenta soporte de tool calling ni de agentes en esta publicacion, a pesar de que el modelo base podria soportarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-32B/blob/main/LICENSE
- Exportacion MLX con benchmarks: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-mlx
- GGUF alternativo: https://huggingface.co/staccs/Qwen3-32B-lecore-GGUF
- Gates HRR: https://huggingface.co/staccs/Qwen3-32B-lecore-hrr
- Exportacion MLX de 13,01 GB: https://huggingface.co/staccs/Qwen3-32B-lecore-mlx
