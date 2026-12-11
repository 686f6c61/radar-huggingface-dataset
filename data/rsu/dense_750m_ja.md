# rsu/Dense_750M_ja

## Resumen

Dense_750M_ja es un modelo de lenguaje de tipo transformer denso entrenado desde cero por el desarrollador independiente rsu, especializado en japonés. Con aproximadamente 750 millones de parámetros (746.694.144 según los pesos en safetensors), adopta una arquitectura compatible con `LlamaForCausalLM` (RMSNorm, RoPE, GQA y SwiGLU) y una ventana de contexto de 1024 tokens. Su relevancia radica en que demuestra que es posible preentrenar un modelo de lenguaje funcional en japonés con 20.000 millones de tokens utilizando una única GPU de consumo (RTX 4060 Ti de 8 GB), lo que lo convierte en un caso de referencia para experimentación de bajo presupuesto.

El modelo es un modelo base de completado de texto, no ajustado por instrucciones, por lo que su uso previsto es la continuación de texto y el preentrenamiento posterior (fine-tuning) sobre tareas específicas. Emplea un tokenizador SentencePiece con un vocabulario de 28.000 tokens y se distribuye en BF16 mediante safetensors bajo licencia Apache 2.0.

Al tratarse de un modelo de 750M y contexto corto, su interés no está en competir con modelos frontera, sino en servir como base ligera, reproducible y de código abierto para investigación en japonés, ajuste fino económico y despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense Transformer (`LlamaForCausalLM`: RMSNorm, RoPE, GQA, SwiGLU) |
| Parametros totales | 746.694.144 (~750M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

Otras especificaciones declaradas por el autor: hidden size 1536, FFN hidden size 4608, 24 capas, 12 cabezas de consulta y 4 cabezas KV (GQA 3:1), vocabulario de 28.000 tokens (SentencePiece), 305.176 pasos de entrenamiento y pérdida de validación final de 2,5531 (perplejidad ~12,85 sobre un conjunto de validación fijo).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama: transformer decoder-only denso con normalización RMSNorm, embeddings posicionales rotatorios (RoPE), atención con grouped-query attention (12 cabezas de consulta frente a 4 cabezas KV, ratio 3:1) y capas feed-forward con activación SwiGLU. Consta de 24 capas con dimensión oculta de 1536 y dimensión intermedia de 4608, y fue entrenado en precisión BF16 durante 305.176 pasos sobre 20.000 millones de tokens.

El corpus de preentrenamiento (dataset `rsu/japanese-pretrain-20b`) se compone de un 55% de Japanese FineWeb-2 Edu limpiado, un 25% de Wikipedia en japonés, un 15% de código Python con licencias permisivas (codeparrot-clean, MIT/Apache-2.0/BSD/CC0) y un 5% de literatura japonesa de Aozora Bunko. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; el autor indica explícitamente que es un modelo base. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación y continuación de texto en japonés (modelo base de completado, no conversacional).
- Razonamiento y conocimiento lingüístico derivado del preentrenamiento sobre Wikipedia y FineWeb-2 en japonés.
- Generación de código Python, gracias al 15% de código permisivo en el corpus de entrenamiento.
- Comprensión de registro literario japonés por la inclusión de Aozora Bunko.
- Compatibilidad con el ecosistema `transformers` y `text-generation-inference` (etiqueta endpoints_compatible).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al japonés según la model card.

## Casos de uso

- Fine-tuning para clasificación o etiquetado de texto japonés: al ser un modelo base de 750M con licencia Apache 2.0, se puede ajustar sobre datasets etiquetados propios con coste reducido y desplegar en una sola GPU.
- Generación de texto literario o creativo en japonés: el 5% de Aozora Bunko en el corpus permite continuaciones con registro narrativo; se usaría con los parámetros recomendados (temperature 0.4, top_k 30, top_p 0.85, repetition_penalty 1.1).
- Autocompletado en editores o herramientas de escritura en japonés: con contexto de 1024 tokens encaja en escenarios de sugerencia de frases cortas y baja latencia en hardware de consumo.
- Generación asistida de código Python: el 15% de código permisivo permite usarlo como base para autocompletado de snippets, aunque sin garantías de corrección en producción.
- Investigación en preentrenamiento eficiente: sirve como referencia reproducible de entrenamiento desde cero en una RTX 4060 Ti de 8 GB, útil para estudiar curvas de pérdida y composición de corpus.
- Prototipado rápido de aplicaciones NLP en japonés: al ser ligero y compatible con `transformers` y TGI, permite validar pipelines antes de migrar a modelos mayores.
- Generación de datos sintéticos en japonés para aumento de datasets: puede producir texto de dominio general que luego se filtre y use en el entrenamiento de otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la pérdida de validación final de 2,5531 (perplejidad ~12,85) sobre un conjunto de validación fijo, sin comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,5 GB para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB.
- En cuantización de 8 bits o 4 bits (si se generan variantes, no publicadas): por debajo de 1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor entrenó en una RTX 4060 Ti de 8 GB, por lo que la inferencia cabe holgadamente en esa tarjeta.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4060 Ti, RTX 4090 y similares; también en GPUs de portátil con 6-8 GB.
- Opciones de despliegue: `transformers` (probado por el autor), `text-generation-inference` (etiqueta endpoints_compatible); no se documenta soporte verificado de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| rsu/Dense_750M_ja | ~750M | 1024 | ja | Apache 2.0 | Entrenado desde cero en 20B tokens con una GPU de consumo |
| Modelos Llama 3.2 1B | ~1,2B | 128k | multilingüe | Llama 3.2 Community License | Ajustado por instrucciones; mucho mayor contexto |
| Modelos Qwen2.5 0.5B | ~0,5B | 32k | multilingüe | Apache 2.0 | Base e instruct; contexto amplio y multilingüe |
| Modelos TinyLlama 1.1B | ~1,1B | 2048 | inglés predominante | Apache 2.0 | Entrenado sobre 3T tokens; no especializado en japonés |

La comparación con alternativas de la misma categoría (modelos de ~0,5-1,2B) muestra que Dense_750M_ja destaca por su especialización en japonés y su licencia permisiva, pero queda por detrás en longitud de contexto (1024 frente a decenas de miles) y en volumen de entrenamiento (20B frente a billones de tokens). No se dispone de benchmarks comparativos publicados para establecer diferencias de calidad.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Ventana de contexto muy corta (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado únicamente en japonés; el rendimiento en otros idiomas, incluido el castellano, será deficiente.
- Riesgo elevado de alucinación y de generar texto incoherente en dominios poco representados en el corpus.
- Sesgos potenciales heredados de FineWeb-2, Wikipedia y Aozora Bunko (sesgos de género, culturales y de representación).
- Perplejidad de validación de ~12,85, propia de un modelo pequeño; no debe usarse como fuente de verdad en producción sin verificación.
- No se documentan evaluaciones de seguridad, filtros de contenido ni mitigaciones de toxicidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar las licencias de los datasets de origen (en particular codeparrot-clean y FineWeb-2).
- No hay variantes cuantizadas publicadas ni soporte verificado en motores de inferencia distintos de `transformers` y TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rsu/Dense_750M_ja
- Dataset de preentrenamiento: https://huggingface.co/datasets/rsu/japanese-pretrain-20b
- Perfil del autor: https://huggingface.co/rsu
