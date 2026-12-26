# PRoX2011/PRoX-AI

## Resumen

PRoX-AI es una familia de modelos de lenguaje de texto en inglés entrenados desde cero por el autor independiente PRoX2011, publicada en Hugging Face el 26 de diciembre de 2026. Incluye cuatro variantes organizadas en dos arquitecturas: Fluorite (151,0 M de parámetros, contexto de 1.024 tokens) y Quartz (304,1 M de parámetros, contexto de 8.192 tokens), cada una en versión de chat base y en versión "Wiki" con capacidad de búsqueda en Wikipedia.

El objetivo del proyecto es demostrar que es viable entrenar modelos conversacionales funcionales desde cero en una única GPU de consumo con 8 GB o más de VRAM, publicando pesos en PyTorch y en formato GGUF para su uso con llama.cpp. La arquitectura es un transformer tipo Llama con RMSNorm, embeddings con pesos compartidos y atención agrupada por consultas (GQA) de cuatro cabeceras KV.

Su relevancia actual es acotada: se trata de modelos muy pequeños y el propio autor describe la variante Fluorite base como "very dumb" (muy limitada), por lo que su interés es principalmente educativo y de investigación sobre entrenamiento reproducible a baja escala, no de producción. El repositorio ocupa 4,4 GB e incluye los cuatro checkpoints, el tokenizador y los GGUF en precisión f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only) con RMSNorm, embeddings con weight tying, RoPE y GQA |
| Parametros totales | 151,0 M (Fluorite) / 304,1 M (Quartz) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (Fluorite) / 8.192 tokens (Quartz) |
| Tipos de cuantizacion | GGUF f16 publicado; el autor no documenta otras cuantizaciones (GGUF admite cuantizaciones adicionales vía llama.cpp) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y GGUF (f16) |

Detalles arquitectónicos adicionales:

| Parametro | Fluorite | Quartz |
|---|---|---|
| Parametros | 151.026.432 | 304.137.216 |
| Contexto | 1.024 | 8.192 |
| Vocabulario | 32.768 | 32.768 |
| dim / n_layers | 768 / 20 | 1.024 / 24 |
| n_heads / n_kv_heads | 12 / 4 | 16 / 4 |
| hidden_dim | 2.048 | 2.816 |
| rope_theta | 10.000 | 500.000 |
| Tamaño .pt | 577 MB | 645 MB |
| Tamaño GGUF f16 | 289 MB | 581 MB |

## Arquitectura y entrenamiento

Los modelos emplean una arquitectura transformer decoder-only estándar de tipo Llama, con normalización RMSNorm, embeddings atados a la matriz de salida, atención agrupada por consultas (12 o 16 cabeceras de consulta frente a 4 cabeceras KV) y codificación posicional rotatoria (RoPE). La diferencia clave entre ambas familias está en la ventana de contexto y en el valor de rope_theta: 10.000 para Fluorite (1.024 tokens) y 500.000 para Quartz (8.192 tokens), lo que permite a Quartz extrapolar a secuencias más largas.

Según la model card, los modelos se entrenaron desde cero en una única GPU de consumo con 8 GB o más de VRAM, y los presupuestos por fase, splits de datos y comandos de reproducción están documentados en el repositorio de GitHub (documentos FLUORITE.md y QUARTZ.md). El corpus de preentrenamiento declarado incluye FineWeb-Edu, Wikipedia, SmolLM-Corpus y peS2o; las fases de ajuste conversacional emplean Soda, SmolTalk, UltraChat 200k, Dolly 15k, SciQ, No Robots, HelpSteer2, OASST2 y SQuAD v2. La model card no detalla el número total de tokens de entrenamiento ni si se aplicaron técnicas como RLHF o DPO, por lo que esos datos no están disponibles. Las variantes Wiki añaden una fase específica en la que el modelo emite etiquetas wiki con consultas de búsqueda y responde a partir de resultados inyectados en el turno siguiente.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat propia (`<|endoftext|><|system|>...<|end|><|user|>...<|end|><|assistant|>`).
- Respuesta a preguntas y tareas de chat multi-turno (Fluorite con 1.024 tokens; Quartz con 8.192 tokens).
- En las variantes Wiki, emisión de etiquetas wiki con una consulta de búsqueda y elaboración de respuestas a partir de resultados devueltos en etiquetas wiki_result, gestionado automáticamente por el script de chat del repositorio.
- Razonamiento básico y conocimiento factual limitado al procedente de los datasets de preentrenamiento y ajuste.
- No se documenta soporte de tool calling, función calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Educación y aprendizaje sobre entrenamiento de LLM: el repositorio incluye código de entrenamiento e inferencia reproducible en una GPU de 8 GB, por lo que sirve para estudiar el ciclo completo de preentrenamiento, SFT y empaquetado GGUF con presupuestos de cómputo realistas.
- Experimentación en investigación académica: modelos de 151 M y 304 M parámetros con licencia MIT adecuados para ablaciones controladas (por ejemplo, comparar contextos de 1.024 frente a 8.192 tokens) en entornos con recursos muy limitados.
- Prototipos de chat local en CPU o GPU de gama baja: el GGUF f16 de Fluorite (289 MB) se ejecuta con llama.cpp en equipos sin GPU dedicada, útil para pruebas de integración antes de pasar a modelos mayores.
- Demostración de RAG ligero con Wikipedia: las variantes Wiki implementan un esquema búsqueda-respuesta mediante etiquetas wiki y wiki_result, replicable como base para pipelines de recuperación aumentada en entornos educativos.
- Generación de texto corto y completado de plantillas en inglés: con 1.024 tokens de contexto, Fluorite puede emplearse para tareas acotadas de redacción o resumen de fragmentos breves.
- Evaluación comparativa de cuantizaciones: al disponer de pesos PyTorch y GGUF f16, se puede medir la degradación introducida al aplicar cuantizaciones adicionales con llama.cpp sobre modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos .pt ocupan 577 MB (Fluorite) y 645 MB (Quartz); los GGUF f16 ocupan 289 MB y 581 MB respectivamente, según la model card. El cálculo exacto de VRAM no se ha publicado, pero la inferencia en f16 de un modelo de 304 M de parámetros requiere del orden de 1 GB o menos de memoria, sin contar la caché KV, que crece con la ventana de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM sirve para entrenamiento, según el autor; para inferencia, cualquier GPU de consumo moderna (RTX 3060, RTX 4090, entre otras) es más que suficiente.
- Cabe en GPU de consumo sin problema; también en CPU mediante llama.cpp, dado el reducido tamaño de los GGUF.
- Opciones de despliegue: llama.cpp / llama-cli con los GGUF f16 (el autor muestra `llama-cli -m gguf/quartz-f16.gguf --temp 0.3 --repeat-penalty 1.1`); PyTorch con `src/chat.py` del repositorio. No se mencionan soporte para vLLM, TGI, Ollama ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PRoX-AI Fluorite | 151,0 M | 1.024 | MIT | Hugging Face, PyTorch y GGUF f16 |
| PRoX-AI Quartz | 304,1 M | 8.192 | MIT | Hugging Face, PyTorch y GGUF f16 |
| Alternativas de la misma categoría (modelos de ~150-300 M) | no disponible | no disponible | no disponible | no disponible |

No se han aportado datos de modelos comparables en la información disponible, por lo que no se establecen comparaciones de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El propio autor califica la variante Fluorite base como "very dumb" (muy limitada); la calidad esperable de generación es baja en comparación con modelos de mayor escala.
- Idioma: solo inglés; cualquier uso en castellano no está soportado.
- Contexto máximo de 1.024 tokens en Fluorite, lo que restringe severamente conversaciones largas y documentos extensos; Quartz amplía el límite a 8.192.
- Riesgo de alucinación elevado por el tamaño reducido del modelo y la ausencia de mecanismos de verificación, salvo en las variantes Wiki con búsqueda explícita.
- Sesgos: no se documentan análisis de sesgos; los modelos heredan los sesgos de los datasets de preentrenamiento y ajuste (FineWeb-Edu, Wikipedia, OASST2, HelpSteer2, entre otros).
- Licencia MIT para código y pesos, pero los datasets originales mantienen sus licencias: la model card advierte que el SFT base de Fluorite y el SFT Wiki incluyen datasets no comerciales como no_robots y sciq, lo que debe tenerse en cuenta al evaluar usos derivados.
- No hay evidencia publicada de benchmarks, latencias ni pruebas de producción; no se recomienda su despliegue en aplicaciones de cara al usuario sin evaluación previa.
- El recuento de parámetros no está verificado según la propia plataforma, por lo que las cifras de tamaño deben tomarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PRoX2011/PRoX-AI
- Repositorio de entrenamiento e inferencia: https://github.com/PRoX2011/PRoX-AI
- Documentación de Fluorite: https://github.com/PRoX2011/PRoX-AI/blob/main/docs/FLUORITE.md
- Documentación de Quartz: https://github.com/PRoX2011/PRoX-AI/blob/main/docs/QUARTZ.md
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset peS2o: https://huggingface.co/datasets/allenai/peS2o
- Dataset Soda: https://huggingface.co/datasets/allenai/soda
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset SciQ: https://huggingface.co/datasets/allenai/sciq
- Dataset No Robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
