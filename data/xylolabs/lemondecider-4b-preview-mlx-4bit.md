# Xylolabs/LemonDecider-4B-preview-MLX-4bit

## Resumen

LemonDecider-4B-preview-MLX-4bit es una cuantizacion en 4 bits para Apple MLX del modelo inclusionAI/LemonDecider-4B-preview, un modelo de clasificacion de texto orientado a decisiones tipadas. En lugar de generar texto libre, el modelo responde preguntas estructuradas sobre un estado de entrada (texto o JSON) devolviendo probabilidades calibradas de eleccion entre opciones, una probabilidad si/no o una puntuacion ordinal, todo en un unico forward pass.

El modelo base emplea un backbone Qwen3.5-4B hibrido (atencion lineal combinada con atencion completa periodica) con una cabeza lineal de decision sobre el ultimo estado oculto, capaz de manejar hasta 255 opciones y un contexto de 262.144 tokens. La version cuantizada que nos ocupa reduce el peso a 2,53 GB con 4 bits (group_size=64, afin), omitiendo los tensores visuales no usados, y se distribuye con un runtime MLX autonomo que no requiere PyTorch.

Su relevancia actual radica en ofrecer una alternativa ligera y determinista a los pipelines de clasificacion basados en LLM generativos: elimina el bucle de chat, reduce la latencia y consume poca memoria en Apple Silicon, manteniendo una concordancia top-1 del 100 % frente al modelo en BF16 sobre 75 peticiones de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion lineal + atencion completa periodica) con cabeza lineal de decision |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el nombre indica 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | 4-bit MLX (group_size=64, afin); el autor publica tambien versiones de 6 y 8 bits |
| Idiomas soportados | No disponible en la ficha; la evaluacion de precision cubre EN, ZH y KO |
| Licencia | Apache 2.0 (pesos del backbone); protocolo de decision MIT |
| Formato de pesos | safetensors (MLX); runtime Python `lemondecider_mlx.py` |

## Arquitectura y entrenamiento

El modelo base LemonDecider-4B-preview se construye sobre el backbone Qwen3.5-4B, un transformer hibrido que alterna capas de atencion lineal con capas de atencion completa periodica. La atencion completa es no causal y se implementa con SDPA. Sobre el estado oculto del ultimo token no de relleno se aplica una cabeza lineal de lectura que produce, en un solo forward pass, distribuciones de probabilidad sobre hasta 255 opciones, una probabilidad de respuesta afirmativa (`noul`) o un nivel ordinal esperado.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base indica que las preguntas se renderizan con un protocolo propio y se responden de forma independiente; las entradas que superan el limite de contexto lanzan un error en lugar de truncarse silenciosamente. La cuantizacion MLX 4-bit aplica cuantizacion afin con group_size=64 y omite los tensores `backbone.visual.*` (0,67 GB) por ser un modelo solo de texto.

## Capacidades

- Clasificacion de texto en un unico forward pass, sin generacion de texto ni bucle de chat.
- Preguntas de tipo `choice`: devuelve probabilidades por opcion, la opcion seleccionada y una confianza en [0, 1]; admite entre 1 y 255 opciones.
- Preguntas de tipo `noul`: devuelve la probabilidad de respuesta afirmativa (si/no).
- Preguntas de tipo `score`: devuelve el nivel esperado (base cero) y su distribucion sobre una lista ordenada de 2 a 255 descripciones.
- Hasta 256 preguntas nombradas por peticion, cada una viendo el estado completo.
- Entrada de estado en formato texto, lista o JSON estructurado.
- Contexto de 262.144 tokens por pregunta.
- Soporte multilingue parcial documentado (evaluacion en ingles, chino y coreano); no se detalla la lista completa de idiomas.
- No soporta imagenes ni video.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada ticket en categorias (`choice`) y evalua su urgencia (`score`) en un solo paso, con hasta 262.144 tokens de contexto para incluir el historial completo.
- Moderacion de contenido: preguntas `noul` binarias ("¿el mensaje contiene lenguaje de odio?") con probabilidad calibrada permiten fijar umbrales de revision humana.
- Clasificacion de intenciones en asistentes conversacionales: sobre el estado JSON del dialogo, el modelo devuelve la intencion principal y la confianza sin generar texto intermedio.
- Extraccion de senales de calidad en revision de codigo: sobre un diff o un informe de resultados en JSON, se formulan preguntas `choice` y `score` para priorizar incidencias.
- Analisis de formularios y documentos estructurados: con el estado en JSON, se evalua cumplimiento de criterios y se asigna una puntuacion ordinal por criterio.
- Despliegue en portatiles Apple Silicon: el runtime MLX autonomo (sin PyTorch) permite ejecutar inferencia local en 8-16 GB de memoria unificada para clasificacion en lote de baja latencia.
- Evaluacion automatica de respuestas: preguntas `score` con criterios ordenados ("inaceptable", "aceptable", "buena") producen una puntuacion esperada continua util para rankings.

## Benchmarks y rendimiento

El autor publica una comparativa de la cuantizacion MLX frente al modelo en PyTorch BF16 sobre 75 peticiones de decision retenidas en EN/ZH/KO mas `example.json`:

| Cuantizacion | Tamano | KL de decision | Concordancia top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 2,53 GB de pesos en 4-bit; el autor recomienda Apple Silicon con 8-16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con MLX >= 0.24; el modelo base tambien se ejecuta en CUDA (el CLI del paquete base acepta `--device cuda:0`).
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 8 GB o mas; no hay datos para GPU NVIDIA de consumo en la informacion disponible.
- Opciones de despliegue: runtime MLX autonomo incluido (`lemondecider_mlx.py`), que requiere `mlx`, `numpy`, `tokenizers` y `jinja2`; el paquete base usa `modeling_lemondecider.LemonDeciderForDecisionClassification` con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Concordancia / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LemonDecider-4B-preview-MLX-4bit | 4B (no verificado) | 262.144 tokens | 100 % top-1 frente a BF16 (75/75); KL 0,005883 | Apache 2.0 / MIT | Hugging Face, 117 descargas |
| LemonDecider-4B-preview-MLX-6bit | 4B (no verificado) | 262.144 tokens | 100 % top-1; KL 0,000278; 3,42 GB | Apache 2.0 / MIT | Hugging Face |
| LemonDecider-4B-preview-MLX-8bit | 4B (no verificado) | 262.144 tokens | 100 % top-1; KL 0,000076; 4,47 GB | Apache 2.0 / MIT | Hugging Face |
| inclusionAI/LemonDecider-4B-preview (BF16) | 4B (no verificado) | 262.144 tokens | Referencia BF16 | Apache 2.0 / MIT | Hugging Face |

No se dispone de comparativas con modelos de clasificacion alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No genera texto: solo responde preguntas tipadas; no es adecuado para tareas generativas o de chat.
- Solo texto y JSON: no procesa imagenes ni video (los tensores visuales se omiten en esta cuantizacion).
- Las peticiones que superan el limite de contexto lanzan un error; no hay truncado silencioso, lo que exige gestionar el error en produccion.
- La cuantizacion 4-bit introduce una divergencia de KL de 0,005883 frente a BF16, mayor que las versiones de 6 y 8 bits; si se requiere maxima fidelidad de probabilidades, conviene usar 6 u 8 bits.
- Los datos de evaluacion se limitan a 75 peticiones en EN/ZH/KO; no hay evaluacion publicada en castellano ni en otros idiomas.
- No se dispone de informacion sobre sesgos, tasa de alucinacion (el modelo no genera texto, pero si puede asignar probabilidades erroneas) ni datos de entrenamiento.
- Licencia Apache 2.0 para los pesos y MIT para el protocolo de decision; verificar el archivo NOTICE del modelo base para obligaciones adicionales.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir del nombre del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Version 8-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Version 6-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Repositorio del runtime: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit/blob/main/accuracy-by-size.csv
