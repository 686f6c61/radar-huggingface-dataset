# Xylolabs/Relic-Y2K-20B-Chat-GGUF

## Resumen

Relic-Y2K-20B-Chat-GGUF es la version cuantizada en formato GGUF del modelo Relic-Y2K-20B-Chat, desarrollado por General Reasoning y empaquetado por Xylolabs. Se trata de un transformer denso decoder-only de 20.356.438.400 parametros con una particularidad poco habitual: su conocimiento termina el 31 de diciembre de 1999, porque fue preentrenado exclusivamente con texto escrito antes del 1 de enero de 2000. Es el primer modelo abierto de la serie Relic de modelos "point-in-time".

La relevancia del modelo es metodologica: al desconocer el siglo XXI, sus predicciones y estimaciones cientificas pueden contrastarse con lo que realmente ocurrio sin esperar decadas. El repositorio ofrece cuatro cuantizaciones GGUF generadas con imatrix (Q8_0, Q5_K_M, Q4_K_M e IQ4_NL) con metricas de divergencia KL y acuerdo top-1 frente al modelo BF16 original.

El modelo base tiene una longitud de contexto de 131.072 tokens, 50 capas y un vocabulario de 131.072 tokens, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only |
| Parametros totales | 20.356.438.400 (20B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_NL (GGUF con imatrix) |
| Idiomas soportados | Ingles (etiqueta `en`); el modelo base se evalua tambien con texto en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en bfloat16) |

Detalles adicionales de arquitectura del modelo base: 50 capas, atencion con 64 cabezas de consulta y 8 cabezas clave-valor (GQA), dimension de cabeza 128, RMSNorm en q/k, RoPE base 1.000.000 en capas globales y 10.000 en capas de ventana deslizante. Cada quinta capa atiende de forma global; las otras cuatro usan una ventana deslizante de 1.024 tokens. Precision original: bfloat16.

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only con atencion hibrida: una capa global por cada cuatro capas de ventana deslizante de 1.024 tokens, lo que reduce el coste de atencion en contextos largos sin renunciar a la cobertura global. El contexto se extiende hasta 131.072 tokens.

El entrenamiento se realizo desde cero en tres etapas. La pre-entrenamiento uso un billon de tokens de texto filtrado por calidad escrito antes de 2000 (libros de dominio publico, web temprana, documentos gubernamentales, literatura cientifica y codigo fuente), con sobremuestreo de material mas reciente para enfatizar el lenguaje de los anos 90. La mid-training anadio 28.200 millones de tokens, de los cuales 6.200 millones son trazas agenticas generadas por modelos modernos resolviendo problemas matematicos y tareas de codigo anteriores a 2000 en sandboxes configurados como en 1999, filtradas para eliminar anacronismos. La post-training aplico reinforcement learning en 74 entornos, con recompensas basadas en tests unitarios, rubricas y un juez de IA, cubriendo matematicas filtradas por ano, codigo portado a Perl 5.005, C y Pascal, y tareas agenticas sobre un archivo de la web de 1999.

## Capacidades

- Generacion de texto conversacional en formato chat, con un prompt de sistema recomendado que situa al modelo el 31 de diciembre de 1999.
- Razonamiento en modo "thinking": el modelo genera etiquetas think antes de responder (el autor indica que piensa dentro de etiquetas think).
- Razonamiento matematico y cientifico limitado al conocimiento disponible hasta 1999.
- Generacion de codigo en lenguajes y practicas propias de finales de los 90 (Perl 5.005, C, Pascal).
- Capacidades agenticas y de razonamiento multi-paso, entrenadas especificamente en entornos de 1999.
- Capacidad multilingue limitada: etiqueta oficial en ingles, pero el modelo base se evalua con preguntas en coreano.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Evaluacion de predicciones cientificas y tecnologicas: el modelo puede generar estimaciones sobre el futuro desde la perspectiva de 1999 que luego se contrastan con hechos conocidos, util para estudios de calibracion y analisis de sesgos retrospectivos.
- Investigacion sobre contaminacion temporal: sirve como referencia libre de conocimiento posterior a 2000 para medir cuanto de un benchmark moderno se filtra por memorizacion.
- Simulacion historica y educacion: conversaciones en personaje sobre tecnologia, cultura y ciencia de finales de los anos 90, con un modelo que no puede filtrar informacion posterior.
- Generacion de codigo legado: reproduccion de patrones de programacion de la epoca (Perl 5.005, C, Pascal) para tareas de arqueologia de software o generacion de ejemplos historicos.
- Agentes en entornos historicos: tareas agenticas sobre un archivo de la web de 1999, utiles para investigacion de agentes en dominios restringidos.
- Analisis de divergencia de cuantizacion: los archivos GGUF publicados permiten estudiar el impacto de la cuantizacion en un modelo de 20B con capas de 4.480 valores, un caso interesante porque los tipos K-quant requieren multiplos de 256 y llama.cpp usa tipos vecinos (Q5_0 en Q4_K_M, Q5_1 en Q5_K_M).
- Despliegue local en consumer GPU: la variante IQ4_NL (11,79 GB) permite ejecutar el modelo en GPUs de gama alta para consumo con 16 GB o mas de VRAM.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente al modelo BF16 (divergencia KL y acuerdo top-1 en WikiText-2, chat en formato propio y texto coreano y de codigo reservados, con llama.cpp en una NVIDIA H200 y todas las capas en GPU). La columna "Answers" cuenta respuestas correctas a siete preguntas cortas, dos de ellas en coreano; el BF16 obtiene 6/7.

| Cuantizacion | Tamano | KL media | Top-1 | Answers |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 21,64 GB | 0,0005 | 98,83% | 6/7 |
| Xylolabs Q5_K_M | 16,16 GB | 0,0023 | 97,65% | 6/7 |
| Xylolabs Q4_K_M | 14,98 GB | 0,0069 | 96,33% | 5/7 |
| Xylolabs IQ4_NL | 11,79 GB | 0,0110 | 94,64% | 5/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB para IQ4_NL (11,79 GB de pesos), 15 GB para Q4_K_M (14,98 GB), 16,2 GB para Q5_K_M (16,16 GB) y 21,7 GB para Q8_0 (21,64 GB), mas overhead de contexto KV.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones), A100 40/80 GB, H100; para cuantizaciones bajas, GPUs consumer de 16-24 GB como RTX 4090 o RTX 4080.
- Cabe en GPU consumer: si, IQ4_NL y Q4_K_M en GPUs de 16 GB o mas; Q5_K_M y Q8_0 requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server), requiere build b13433 o posterior; al ser GGUF, tambien compatible con otros runners de llama.cpp como Ollama o LM Studio, aunque no se documentan explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Comando de ejemplo del autor: `llama-server -hf Xylolabs/Relic-Y2K-20B-Chat-GGUF:Q4_K_M -c 8192`.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. La propuesta de valor (corte de conocimiento en 1999) no tiene equivalentes abiertos documentados en los datos facilitados; como referencia de tamano, el modelo base de 20B dense con contexto de 131K es comparable en escala a otros transformers densos de 20B, pero no se dispone de datos de rendimiento de esos modelos para establecer una comparativa numerica.

## Limitaciones y advertencias

- Conocimiento deliberadamente limitado: el modelo no sabe nada ocurrido despues del 31 de diciembre de 1999; cualquier pregunta sobre eventos posteriores producira respuestas desactualizadas o inventadas.
- Riesgo de alucinacion en temas posteriores a 1999 y en cualquier area no cubierta por el corpus pre-2000.
- Sesgos derivados del corpus: la web temprana y la literatura de la epoca tienen sesgos de cobertura geografica, idioma y perspectiva.
- Soporte multilingue limitado: la etiqueta oficial es solo ingles, aunque el modelo se evalua con texto coreano.
- El prompt de sistema recomendado ("You are a helpful AI assistant called ChatY2K. Today's date is Friday, December 31, 1999.") es importante para obtener el comportamiento esperado.
- Las cuantizaciones Q4_K_M y Q5_K_M son mas grandes de lo que su nombre sugiere porque las capas de 4.480 valores obligan a llama.cpp a usar tipos vecinos (Q5_0 y Q5_1 respectivamente).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base incluye un aviso (NOTICE) que debe revisarse.
- Requiere llama.cpp b13433 o posterior; versiones anteriores pueden no cargar los archivos correctamente.
- No se documentan capacidades de tool calling ni de vision, por lo que no es adecuado para pipelines que dependan de ellas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Anuncio de la serie Relic: https://gr.inc/releases/relic
- Demo ChatY2K: https://chaty2k.com
- API de General Reasoning: https://platform.gr.inc
- Repositorio Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Relic-Y2K-20B-Chat-GGUF/blob/main/NOTICE
