# risorc/risorc-Bilge-9B-GGUF-stock

## Resumen

risorc-Bilge-9B-GGUF-stock es una cuantizacion comunitaria no oficial del modelo base Bilge-9B, desarrollado por TÜBİTAK BİLGEM (el centro de investigacion en informatica e informacion del consejo cientifico y tecnologico de Turquia). El modelo original es un transformer decoder-only de 9.031.693.312 parametros (aproximadamente 9B) orientado a generacion de texto en turco e ingles, entrenado como modelo base sin ajuste conversacional. Este repositorio concreto no entrena ni afina nada: solo convierte los pesos originales a formato GGUF y aplica cuantizacion con imatrix para su uso en llama.cpp, Ollama y LM Studio.

La particularidad de esta variante "stock" es que modifica un unico campo de metadatos del tokenizador (`tokenizer.ggml.pre`) para usar la regla estandar `llama-bpe` en lugar de la regla propia de Bilge (identica a la de Llama 3 pero sin el grupo de contracciones inglesas). Esto permite que los ficheros carguen en versiones sin modificar de llama.cpp, Ollama y LM Studio. El precio a pagar es que el 7,287% de las lineas con apostrofo se tokenizan de forma distinta al modelo original, lo que afecta a sufijos turcos como `Ankara'da` o `Ali'nin`. Los tensores son byte a byte identicos al repositorio con tokenizador exacto.

El modelo resulta relevante para quienes necesitan ejecutar un LLM de 9B especializado en turco en hardware de consumo o en CPU, con opciones de cuantizacion que van desde 18,07 GB (F16) hasta 2,26 GB (IQ1_S). La licencia es `bilge-community-1.0`, una licencia propia del proyecto Bilge que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base, sin plantilla de chat) |
| Parametros totales | 9.031.693.312 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q4_K_M, Q3_K_S, Q2_K, Q2_K_S, IQ3_S, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La arquitectura del modelo original es un transformer decoder-only de aproximadamente 9B parametros. El repositorio no documenta el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa; esos datos corresponden a la model card del modelo base BILGEM-AI/Bilge-9B-base y no se incluyen en la informacion disponible de esta ficha. El modelo es un modelo base (preentrenado) sin ajuste por instrucciones ni RLHF/DPO documentado: no mantiene conversaciones, no tiene plantilla de chat y su funcion es continuar texto.

El tokenizador original de Bilge usa la regla de Llama 3 sin el grupo de contracciones inglesas, lo que preserva mejor la segmentacion de sufijos turcos tras apostrofo. Esta variante "stock" sustituye esa regla por `llama-bpe`, que si incluye el grupo de contracciones, de modo que secuencias como `s`, `t`, `d`, `m`, `ll`, `re`, `ve` precedidas de apostrofo se separan como tokens independientes. La cuantizacion se realizo con imatrix y los pesos cuantizados son identicos a los del repositorio con tokenizador exacto; solo difiere el metadato del pre-tokenizador. La perplexity comparada entre tokenizador exacto y stock esta pendiente de publicacion.

## Capacidades

- Generacion de texto y continuacion de texto en turco e ingles (modelo base, sin dialogo conversacional).
- Razonamiento basico y respuesta a preguntas en formato de continuacion, segun los benchmarks publicados (ARC-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR).
- Razonamiento matematico elemental en turco (GSM8K-TR reportado para el modelo BF16 original con 57,54).
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues limitadas a turco e ingles.
- Capacidad especial: ninguna documentada (sin modo thinking, sin vision, sin audio).
- Compatible con llama.cpp, Ollama y LM Studio gracias al pre-tokenizador `llama-bpe` estandar.

## Casos de uso

- Continuacion de texto en turco: el modelo puede usarse para autocompletar articulos, informes o documentacion tecnica en turco, ya que es un modelo base entrenado para predecir el siguiente token y no requiere plantilla de chat.
- Generacion aumentada por recuperacion (RAG) en turco: integrado en un pipeline que construya el prompt con contexto recuperado y pida una continuacion, apropiado por su tamano de 9B y su soporte de cuantizacion en 4 bits para GPUs de consumo.
- Evaluacion de modelos y tokenizadores: util para investigadores que quieran medir el impacto del tokenizador `llama-bpe` frente al tokenizador exacto de Bilge en tareas turcas con apostrofos.
- Despliegue en hardware limitado: las variantes IQ2 e IQ3 permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM o en CPU con 5-6 GB de RAM, adecuado para prototipos en portatiles o mini-PC.
- Generacion de datos sinteticos en turco: el modelo puede producir texto de dominio general para aumentar datasets de entrenamiento, con la advertencia de que al ser base y no ajustado puede generar contenido no filtrado.
- Investigacion linguistica sobre turco: analisis de la calidad de continuacion y de la segmentacion morfologica mediante las metricas de perplexity y benchmarks TR incluidas en la model card.
- Pruebas de compatibilidad de herramientas: sirve para validar que llama.cpp, Ollama o LM Studio cargan correctamente un GGUF con pre-tokenizador estandar antes de migrar a ficheros con tokenizadores personalizados.

## Benchmarks y rendimiento

Resultados publicados en la model card para los pesos originales (BF16) y las cuantizaciones medidas. Las celdas marcadas como pendientes no tienen dato.

| Fichero | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| F16 | 18,07 | 73,63 | 61,20 | 72,63 | pendiente | pendiente | 18,28 | 16,29 |
| Q4_K_M | 5,53 | 72,35 | 60,23 | 72,03 | pendiente | pendiente | 18,47 | 16,58 |
| IQ3_S | 4,14 | 72,35 | 57,85 | pendiente | pendiente | pendiente | pendiente | pendiente |
| Q3_K_S | 4,12 | 69,45 | 60,36 | 72,91 | pendiente | pendiente | 19,85 | 17,69 |
| IQ3_XS | 3,95 | 70,31 | 58,49 | 72,25 | pendiente | pendiente | 19,22 | 17,70 |
| IQ3_XXS | 3,68 | 68,17 | 57,01 | 72,47 | pendiente | pendiente | 20,11 | 18,14 |
| Q2_K | 3,57 | 69,88 | 56,31 | 72,20 | pendiente | pendiente | 20,68 | 18,52 |
| Q2_K_S | 3,35 | 67,15 | 55,21 | 71,71 | pendiente | pendiente | 21,27 | 19,19 |
| IQ2_M | 3,31 | 67,15 | 55,60 | 72,14 | pendiente | pendiente | 21,40 | 19,31 |
| IQ2_S | 3,10 | 58,53 | 54,31 | 70,46 | pendiente | pendiente | 23,12 | 20,60 |
| IQ2_XS | 2,93 | 57,08 | 54,70 | 69,15 | pendiente | pendiente | 23,75 | 21,35 |
| IQ2_XXS | 2,69 | 59,39 | 50,32 | 69,53 | pendiente | pendiente | 25,87 | 23,52 |
| IQ1_M | 2,42 | 34,47 | 45,50 | 65,78 | pendiente | pendiente | 37,10 | 38,59 |
| IQ1_S | 2,26 | 28,84 | 41,06 | 64,58 | pendiente | pendiente | 45,91 | 50,88 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible. La model card indica que las metricas de velocidad de generacion y de prompt (RTX 5090, EPYC de 32 hilos, Mac mini M4) estan pendientes.

## Requisitos de hardware

- VRAM minima para offload completo segun la model card: 19,6 GB (F16), 7,0 GB (Q4_K_M), 5,6 GB (IQ3_S y Q3_K_S), 5,5 GB (IQ3_XS), 5,2 GB (IQ3_XXS), 5,1 GB (Q2_K), 4,9 GB (Q2_K_S), 4,8 GB (IQ2_M), 4,6 GB (IQ2_S), 4,4 GB (IQ2_XS), 4,2 GB (IQ2_XXS), 3,9 GB (IQ1_M), 3,8 GB (IQ1_S).
- RAM minima para inferencia en CPU: 20,1 GB (F16), 7,5 GB (Q4_K_M), 6,1 GB (IQ3_S y Q3_K_S), 5,7 GB (IQ3_XXS), 5,6 GB (Q2_K), 5,4 GB (Q2_K_S), 5,3 GB (IQ2_M), 5,1 GB (IQ2_S), 4,9 GB (IQ2_XS), 4,7 GB (IQ2_XXS), 4,4 GB (IQ1_M), 4,3 GB (IQ1_S).
- GPU recomendadas: no especificadas en la informacion disponible. La model card menciona pruebas en RTX 5090, pero sin resultados de velocidad publicados.
- Cabe en GPU de consumo: si, las cuantizaciones Q4_K_M e inferiores caben en GPUs con 4-8 GB de VRAM; la F16 requiere una GPU de gama alta o workstation.
- Opciones de despliegue: llama.cpp (comando `llama-completion`), Ollama (con plantilla raw), LM Studio (preset raw/completion), y cualquier runtime compatible con GGUF.
- Latencia y throughput: pendientes de publicacion para todas las configuraciones (RTX 5090, EPYC de 32 hilos, Mac mini M4).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo frente a alternativas en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con modelos de tamano y proposito similares, marcando como no disponible cualquier dato no confirmado.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---:|---|---|---|---|
| risorc-Bilge-9B-GGUF-stock | 9,03B | no disponible | tr, en | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-9B-base (original) | 9,03B | no disponible | tr, en | bilge-community-1.0 | safetensors (original) |
| Modelos Llama 3.1 8B | 8,03B | 128K | multilingue | Llama 3.1 Community License | safetensors, GGUF |
| Qwen2.5 7B | 7,62B | 128K | multilingue (incluye turco parcial) | Apache 2.0 | safetensors, GGUF |

La comparacion de rendimiento frente a estas alternativas no esta disponible en la informacion proporcionada. La ventaja diferencial de Bilge-9B es su especializacion en turco y su origen institucional (TÜBİTAK BİLGEM), mientras que las alternativas citadas ofrecen contextos mas largos y licencias mas permisivas para uso comercial.

## Limitaciones y advertencias

- Es un modelo base: no mantiene conversaciones, no tiene plantilla de chat y no sigue instrucciones de forma fiable. Requiere prompts de continuacion.
- La cuantizacion "stock" altera la tokenizacion del 7,287% de las lineas con apostrofo (1.979 de 6.678 lineas), lo que puede degradar la calidad en textos turcos con sufijos tras apostrofo como `Ankara'da` o `Ali'nin`. Las lineas sin apostrofo se tokenizan igual.
- La perplexity comparada entre tokenizador exacto y stock esta pendiente, por lo que no se cuantifica la perdida real de calidad por este cambio.
- Las cuantizaciones por debajo de Q3 muestran degradacion notable: IQ1_S cae a 28,84 en ARC-TR y eleva la perplexity en turco a 45,91, frente a 18,27 del BF16.
- Riesgo de alucinacion: inherente a un modelo base de 9B; no se documentan filtros de seguridad ni evaluaciones de toxicidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto nativa no esta documentada en esta ficha.
- Idioma: solo turco e ingles; el rendimiento en otros idiomas no esta evaluado.
- Licencia `bilge-community-1.0`: es una licencia propia del proyecto Bilge (enlace a `bilge.gov.tr/license`), no una licencia OSI estandar. Es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- El repositorio es una cuantizacion no oficial: no esta creado, probado, respaldado ni soportado por TÜBİTAK ni por TÜBİTAK BİLGEM.
- El repositorio tiene 137 GB de tamano total y 0 descargas en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Una vez se fusione y publique el PR ggml-org/llama.cpp#34397, los ficheros con tokenizador exacto funcionaran en todos los runtimes y este repositorio quedara obsoleto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-GGUF-stock
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repositorio con tokenizador exacto: https://huggingface.co/risorc/risorc-Bilge-9B-GGUF
- Licencia Bilge: https://bilge.gov.tr/license
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34397
