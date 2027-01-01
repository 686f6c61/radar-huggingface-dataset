# SLM-Records/SLM-Archive__NanoDex-1M

## Resumen
NanoDex-1M es un modelo de lenguaje de 1.062.272 parámetros entrenado desde cero sobre el conjunto de datos fineweb-edu por el usuario de Hugging Face @DedeProGames, y archivado por SLM-Records bajo el identificador SLM-Records/SLM-Archive__NanoDex-1M. Es un transformer decoder-only estándar (clase `LlamaForCausalLM`) escalado en anchura y profundidad para caber en un presupuesto de aproximadamente un millón de parámetros, con un vocabulario BPE personalizado de 2.048 tokens y una ventana de contexto de 512 tokens.

Su relevancia no es práctica sino educativa y experimental: el propietario original lo describe explícitamente como un artefacto de investigación a escala nano, pensado para hacer observable el proceso completo de preentrenamiento de un transformer desde cero (3.814 pasos, unos 999,8 millones de tokens, 43,8 minutos de tiempo de pared). No está destinado a asistencia conversacional ni a uso productivo; apenas aprende formas de palabras, colocaciones frecuentes y algo de sintaxis.

Es relevante ahora porque los registros de modelos de un millón de parámetros siguen siendo útiles como referencia de bajo coste para experimentos de dinámica de entrenamiento, pruebas de infraestructura ligera y análisis de escalado, y porque la ficha documenta con precisión los hiperparámetros y la receta de entrenamiento empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase `LlamaForCausalLM`), atención de consultas agrupadas, RMSNorm, MLP con SiLU, embeddings rotatorios, embeddings atados, sin biases |
| Parametros totales | 1.062.272 (según metadatos del Hub y model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas; al ser un repositorio de 0,0 GB no hay pesos cuantizados en el Hub) |
| Idiomas soportados | Inglés (en) |
| Licencia | ODC-BY (Open Data Commons Attribution) |
| Formato de pesos | safetensors (librería `transformers`) |

Detalles de configuración adicionales: tamaño oculto 128, 5 capas, 8 cabezas de atención (4 de clave/valor), tamaño de FFN 288 y vocabulario de 2.048 tokens (BPE entrenado sobre fineweb-edu).

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only denso convencional: 5 bloques con dimensión oculta 128, atención de consultas agrupadas con 8 cabezas y 4 grupos de clave/valor, normalización RMSNorm, activación SiLU en el MLP de tamaño 288, embeddings rotatorios, embeddings de entrada y salida atados y ausencia de sesgos. El vocabulario es un tokenizador BPE propio de 2.048 entradas, entrenado sobre el mismo corpus que el modelo, lo que mantiene la tabla de embeddings reducida y encaja en el presupuesto de parámetros.

El entrenamiento se realizó desde cero sobre HuggingFaceFW/fineweb-edu con la herramienta NanoDex Trainer (Space de Hugging Science). Se procesaron 999.817.216 tokens en 3.814 pasos con 262.144 tokens por paso, usando AdamW con betas (0,9, 0,95), weight decay 0,1 y clipping 1,0. La tasa de aprendizaje sigue un calentamiento del 2 % de los pasos y un decaimiento coseno hasta el 10 % del valor pico de 3e-03. La pérdida final fue 3,3092 (perplejidad 27,4) y el tiempo total de pared fue de 43,8 minutos. No se documenta ajuste fino posterior, RLHF, DPO ni decodificación especulativa.

## Capacidades
- Generación de texto a nivel de continuación local: produce secuencias en inglés con formas de palabras, colocaciones y sintaxis básica.
- Vocabulario reducido (2.048 tokens) con tokenizador BPE propio entrenado sobre fineweb-edu.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente, razonamiento multi-paso ni modos de pensamiento; la model card no menciona etiquetas think.
- Multilingüismo limitado al inglés: `language` declarado únicamente como `en`.
- Sin capacidades de visión, audio ni multimodalidad.
- No es un modelo ajustado por instrucciones: no se documentan técnicas de alineamiento.

## Casos de uso
- Pruebas de infraestructura de extremo a extremo: sirve para validar pipelines de `transformers`, text-generation-inference o endpoints compatibles con un modelo real de tamaño mínimo y sin coste de GPU relevante.
- Experimentos de escalado y dinámica de entrenamiento: reproduce la receta completa (999,8 millones de tokens en 43,8 minutos) para estudiar curvas de pérdida, ajuste de hiperparámetros o reproducibilidad en entornos académicos.
- Material docente sobre preentrenamiento desde cero: permite mostrar en clase, con una duración de minutos y resultados observables, cómo se pasa de datos crudos a un modelo de lenguaje generador.
- Evaluación de tokenizadores BPE: su vocabulario de 2.048 tokens entrenado sobre fineweb-edu es útil para comparar tasas de compresión y efectos del tamaño de vocabulario en modelos diminutos.
- Pruebas unitarias y de integración de sistemas de publicación de modelos: útil para verificar flujos de subida, archivado y descarga de repositorios safetensors sin consumir recursos de cómputo.
- Baseline de referencia en investigación de eficiencia: como punto de partida de 1M de parámetros para comparar arquitecturas, inicializaciones o esquemas de optimización alternativos.
- Demostraciones de generación de texto en local sin GPU: puede ejecutarse en CPU en entornos restringidos para ilustrar la inferencia autoregresiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida final de 3,3092 y perplejidad de 27,4 tras 999.817.216 tokens y 3.814 pasos.

## Requisitos de hardware
- VRAM estimada para inferencia: del orden de unos 4 MB en fp32 para los 1.062.272 parámetros (aproximadamente 8 MB en fp16 o bf16), más el pequeño estado de la caché KV; cifra estimada a partir del recuento de parámetros, no publicada por el autor.
- GPU recomendadas: no se requieren GPU; el modelo puede ejecutarse en CPU y en cualquier acelerador, incluidos los de gama de entrada. No hay recomendación oficial de GPU.
- Compatibilidad con GPU de consumo: cabe en cualquier GPU de consumo moderna y también en CPU; no se documentan requisitos mínimos.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference y endpoints compatibles según los tags del Hub; no se documenta compatibilidad explícita con llama.cpp, Ollama ni TGI más allá de la etiqueta `text-generation-inference`.
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de entrenamiento (43,8 minutos para 999,8 millones de tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| NanoDex-1M (este) | 1.062.272 | 512 | ODC-BY | Preentrenado desde cero sobre fineweb-edu; sin benchmarks publicados |
| Modelos comparables de escala ~1M | No disponible | No disponible | No disponible | No se dispone de información de modelos equivalentes en la documentación proporcionada |

La documentación proporcionada no incluye referencias a modelos comparables de la misma categoría ni benchmarks que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias
- El propio autor advierte de que es un artefacto de investigación a escala nano: el modelo aprende formas de palabras, colocaciones comunes y algo de sintaxis, y no es un asistente útil ni factual.
- Riesgo muy alto de alucinación y de generación incoherente más allá de unos pocos tokens; la perplejidad final de 27,4 indica un modelado del lenguaje muy débil.
- Ventana de contexto limitada a 512 tokens, insuficiente para la mayoría de tareas de producción.
- Solo inglés; no hay soporte multilingüe documentado.
- No está ajustado por instrucciones: no se espera que siga órdenes ni mantenga un formato de conversación.
- Vocabulario de 2.048 tokens: genera texto con granularidad léxica gruesa y eficiencia de compresión baja frente a tokenizadores estándar de 32k-128k.
- Licencia ODC-BY: permite reutilización con atribución, pero es una licencia de datos, no de modelo; conviene revisar los términos aplicables antes de un uso comercial o de redistribución.
- No se ha publicado código de evaluación ni resultados de benchmarks que permitan verificar calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja un uso público prácticamente nulo.
- No usar en producción: la propia model card desaconseja su uso como asistente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/SLM-Archive__NanoDex-1M
- Modelo original: https://huggingface.co/DedeProGames/NanoDex-1M
- Perfil del autor: https://huggingface.co/DedeProGames
- NanoDex Trainer (Space): https://huggingface.co/spaces/hugging-science/nanodex-trainer
- Conjunto de datos: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
