# Pelarus/umay-100m

## Resumen

UMAY 100M es un modelo de lenguaje causal (decoder-only Transformer) de aproximadamente 100 millones de parámetros entrenado desde cero para turco por el autor Pelarus. No utiliza pesos preentrenados de terceros ni un vocabulario heredado: la arquitectura, el tokenizador BPE turco de 29.584 piezas y el bucle de entrenamiento se escribieron específicamente para el proyecto (según la model card, generados por el modelo Astra 6.3).

El checkpoint publicado corresponde al paso 62.500 de la primera época (960M tokens de un total previsto de 1.000M), con una pérdida de validación mixta de 3,196 nats/token. La primera época se completó en el paso 65.105 con una pérdida mixta de 3,185, aunque ese checkpoint final aún no estaba subido al repositorio en el momento de la consulta.

Su relevancia radica en ser un ejemplo reproducible de entrenamiento desde cero de un modelo pequeño y totalmente abierto (Apache-2.0) para un idioma con menor representación en los corpus habituales, ejecutable en una única GPU de consumo o en una NVIDIA L4 de Colab. Es un modelo base sin ajuste de instrucciones (SFT), pensado para investigación y experimentación más que para producción directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (8 capas, 14 cabezas, dimensión oculta 896, FFN 3.264, GELU, pre-LayerNorm, embeddings posicionales aprendidos) |
| Parametros totales | 100.000.000 (embeddings de entrada y salida compartidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publica fp32; el autor no documenta cuantizaciones) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 (los corpus de origen mantienen sus propias condiciones de atribución) |
| Formato de pesos | safetensors (fp32, ~400 MB), solo pesos; sin integración con `transformers` |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only estándar de 8 capas con 14 cabezas de atención, dimensión oculta de 896 y capa feed-forward de 3.264 unidades con activación GELU, normalización pre-LayerNorm y embeddings posicionales aprendidos. El tokenizador es un BPE propio de 29.584 piezas entrenado exclusivamente sobre texto turco, con el token de fin de documento fijado en el índice 0. Los embeddings de entrada y salida están atados (weight tying), lo que explica el recuento total de 100M parámetros.

El entrenamiento se realizó sobre 1.000M de tokens de entrenamiento y 4,8M de validación, con una distribución aproximada de: web 41% (FineWeb-2 en turco), conversación e instrucciones 20%, textos de conocimiento 19% (Wikipedia, DergiPark), novela 13%, relato 7% y cuentos, poesía y ensayo menos del 1% combinados. Se entrenó en una única NVIDIA L4 de Google Colab con AdamW, AMP en fp16, recorte de gradiente y tasa de aprendizaje con decaimiento inverso de raíz cuadrada, en pasos de 15 × 1.024 tokens, a 2,61 pasos/s (~40.000 tokens/s), completando cada época en unas 7 horas. La pérdida de validación mixta en el paso 62.500 fue 3,196 nats/token, con pérdidas por dominio entre 2,424 (conversación nueva) y 3,718 (texto adicional); la pérdida de entrenamiento (3,24) está próxima a la de validación, sin indicios claros de memorización, y la tasa de repetición de 4-gramas en muestras de conversación es del 15,4%.

## Capacidades

- Generación de texto en turco con contexto de 1.024 tokens.
- Continuación de texto y finalización de prompts libres (cuentos, artículos, diálogo).
- Capacidad conversacional básica mediante el formato `Kullanıcı: ...\nUMAY:`, aunque sin ajuste de instrucciones.
- Modelado de lenguaje general: conocimiento factual limitado procedente de Wikipedia y DergiPark.
- Generación de texto creativo en turco (relatos, poemas, ensayos, cuentos).
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No dispone de capacidades de visión, audio ni multimodalidad.
- Multilingüismo limitado: entrenado solo en turco; puede producir nombres o fragmentos en inglés por contaminación de datos traducidos (por ejemplo, TinyStories).

## Casos de uso

- Investigación sobre entrenamiento desde cero: sirve como referencia reproducible para estudiar el efecto de arquitectura, tokenizador y mezcla de datos en un idioma concreto, ya que todo el código y la configuración están publicados.
- Generación de texto en turco para prototipos: puede emplearse para completar frases, generar borradores de relatos o artículos breves en entornos de desarrollo donde no se requiere precisión factual.
- Experimentos de tokenización: el BPE turco de 29.584 piezas permite comparar estrategias de segmentación frente a tokenizadores multilingües en corpus turcos.
- Base para ajuste posterior (fine-tuning): al ser un modelo base de 100M parámetros y licencia Apache-2.0, es un punto de partida asequible para SFT o LoRA en tareas turcas específicas con recursos limitados.
- Docencia y formación: su tamaño reducido (400 MB en fp32) y su entrenamiento en una sola GPU de Colab lo hacen adecuado para enseñar el ciclo completo de preentrenamiento de un LM.
- Evaluación de riesgos en modelos pequeños: útil para medir tasas de repetición, alucinación y sesgo en modelos de baja capacidad entrenados con datos web mixtos.
- Generación de cuentos y textos cortos: el corpus incluye relatos, cuentos y poesía en turco, por lo que puede producir textos narrativos breves, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdidas de validación por dominio en el paso 62.500:

| Dominio | Pérdida (nats/token) |
|---|---:|
| Vikipedi | 3,176 |
| Eski Vikipedi | 3,304 |
| Sohbet | 2,989 |
| Ek sohbet | 2,914 |
| Yeni sohbet | 2,424 |
| Ek metin | 3,718 |
| Karma | 3,196 |

La pérdida mixta del checkpoint final (paso 65.105) fue 3,185 nats/token. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks turcos específicos.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los pesos ocupan ~400 MB; con cuantización a fp16/bf16 bajaría a ~200 MB (no publicada por el autor), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entrenó en una NVIDIA L4 de Colab y el script de inferencia admite `cpu` o `cuda`.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: el modelo no usa `transformers`; se ejecuta con los scripts `model.py` y `uret.py` incluidos en el repositorio, con dependencias `torch`, `tokenizers`, `safetensors` y `huggingface_hub`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; durante el entrenamiento en una L4 se registraron 2,61 pasos/s (~40.000 tokens/s) con lotes de 15 × 1.024 tokens.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la información proporcionada. A continuación se comparan características estructurales con alternativas de tamaño similar para turco o multilingües:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| UMAY 100M | 100M | 1.024 | turco | Apache-2.0 | safetensors (fp32), sin transformers |
| SmolLM2-135M | 135M | 2.048 | inglés principalmente | Apache-2.0 | safetensors, GGUF, integrado en transformers |
| Qwen2.5-0.5B | 500M | 32.768 | multilingüe | Apache-2.0 | safetensors, GGUF, integrado en transformers |
| Turkish GPT-2 (varios) | ~100M-1.5B | 1.024-2.048 | turco | variable | safetensors / GGUF |

La comparación de rendimiento no está disponible porque UMAY 100M no publica resultados de benchmarks. Frente a SmolLM2-135M y Qwen2.5-0.5B, UMAY tiene un contexto mucho más corto (1.024 frente a 2.048 y 32.768) y carece de integración con el ecosistema `transformers`, pero está especializado en turco y entrenado íntegramente desde cero.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones (SFT): las respuestas pueden ser incoherentes, con errores factuales frecuentes y bucles de repetición (tasa de 4-gramas repetidos del 15,4% en conversación).
- Contexto muy corto (1.024 tokens), insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Entrenado solo en turco; no debe esperarse un rendimiento fiable en otros idiomas.
- Parte del corpus es traducido o sintético: pueden aparecer nombres ingleses (por ejemplo, "Lily") en cuentos generados.
- Una de las fuentes de novela tiene etiqueta de contenido para adultos; los filtros por palabras clave no garantizan contenido seguro y los filtros de datos personales son limitados.
- Puede generar texto sesgado, incorrecto o inapropiado; el contenido producido no debe usarse sin verificación humana.
- La licencia Apache-2.0 cubre los pesos, pero los corpus de origen mantienen sus condiciones de atribución (Wikipedia CC BY-SA 3.0, artículos DergiPark CC BY 4.0, entre otros).
- El checkpoint publicado es intermedio (paso 62.500); el checkpoint final de la primera época (paso 65.105) aún no estaba disponible en el repositorio.
- No hay soporte documentado para cuantización, servidores de inferencia estándar ni herramientas de despliegue habituales.

## Enlaces

- Hugging Face: https://huggingface.co/Pelarus/umay-100m
- Repositorio de código y proceso de entrenamiento: https://github.com/Pelarus/umay-llm
