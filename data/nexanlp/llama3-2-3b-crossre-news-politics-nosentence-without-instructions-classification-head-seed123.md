# NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tuning) de `meta-llama/Llama-3.2-3B-Instruct` orientado a una tarea de clasificación de relaciones (relation extraction) sobre el subconjunto News-Politics del dataset CrossRE (`fahmidiqbal/crossre_without_instructions_news-politics`). Lo publica el usuario NexaNLP con semilla 123 y sin el prefijo "Sentence:" en las entradas, lo que lo convierte en una variante experimental concreta de una familia de modelos de clasificación.

El modelo tiene 3.212.765.184 parámetros (3,2 mil millones) y se distribuye en formato safetensors con un repositorio de 6,4 GB. Sus pesos derivan de Llama 3.2 3B Instruct, una arquitectura transformer densa con ventana de contexto de 128 000 tokens en el modelo base. El repositorio incluye una carpeta `evaluation/` con diez condiciones de evaluación.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (semilla fija, dataset concreto, sin instrucciones) más que de un modelo listo para producción. Resulta útil como referencia para comparar estrategias de ajuste fino en extracción de relaciones y clasificación de textos políticos, pero carece de documentación detallada, licencia declarada y métricas publicadas en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct como base) |
| Parámetros totales | 3.212.765.184 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información del repositorio (el modelo base Llama 3.2 3B Instruct soporta 128 000 tokens) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en el repositorio (el modelo base está sujeto a la licencia de Llama 3.2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer denso de 3,2 mil millones de parámetros con atención por grupos (GQA) y tokenizador BPE de Llama 3. Sobre esa base se ha realizado un ajuste fino completo de todos los parámetros (full fine-tuning), no un ajuste con adaptadores, con la semilla 123 fija para favorecer la reproducibilidad.

El entrenamiento utiliza el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, una variante del corpus CrossRE (relation extraction) centrada en la categoría News-Politics y formulada sin instrucciones explícitas ni prefijo "Sentence:". El autor indica que la entrada corresponde al dataset actualizado sin instrucciones. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, la existencia de fases de RLHF o DPO posteriores ni hiperparámetros del ajuste. El repositorio guarda diez condiciones de evaluación en la carpeta `evaluation/`.

## Capacidades

- Clasificación de relaciones sobre textos del dominio News-Politics, con entradas sin instrucciones y sin prefijo "Sentence:".
- Generación de texto y razonamiento heredados del modelo base Llama 3.2 3B Instruct, aunque no se documenta su conservación tras el ajuste fino.
- Soporte multilingüe potencial heredado del modelo base (Llama 3.2 cubre ocho idiomas oficiales), no verificado en este ajuste.
- Capacidades de tool calling y function calling del modelo base, no verificadas tras el ajuste.
- Evaluación reproducible mediante la carpeta `evaluation/` con diez condiciones.

## Casos de uso

- Extracción de relaciones en artículos de prensa política: el modelo clasifica pares de entidades y sus relaciones en textos del dominio News-Politics, que es exactamente el dominio del dataset de ajuste.
- Reproducción de experimentos de investigación: la semilla fija (123) y el dataset concreto permiten replicar resultados y comparar variantes (con o sin instrucciones, con o sin prefijo "Sentence:").
- Línea base para comparativas de ajuste fino: sirve como referencia para medir el efecto de eliminar instrucciones y prefijos en tareas de clasificación de relaciones.
- Clasificación de corpus políticos en pipelines de análisis documental: puede etiquetar relaciones entre entidades en colecciones de noticias, siempre que el dominio coincida con el de entrenamiento.
- Estudio de transferencia y olvido catastrófico: al ser un ajuste fino completo sobre un modelo instruct, permite analizar cuánto se degradan las capacidades generativas originales.
- Prototipado de sistemas de extracción de información para medios: útil como componente de un pipeline mayor de análisis de actualidad política, con validación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona una carpeta `evaluation/` con diez condiciones de evaluación, pero no se incluyen las métricas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 8-10 GB en total).
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB más overhead.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): alrededor de 2-2,5 GB más overhead.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para fp16 sin problemas; RTX 3090/4080 también suficientes en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares en fp16; en GPUs de 6-8 GB mediante cuantización a 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan o adapten los pesos safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123 | 3,2 B | No disponible (base: 128 000) | No disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 000 | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Llama-3.2-3B (base) | 3,2 B | 128 000 | Llama 3.2 Community License | Hugging Face |

No hay datos de rendimiento comparativo disponibles para incluir en la tabla.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio; el autor remite a la licencia del modelo base (Llama 3.2 Community License), que impone restricciones de uso comercial y de redistribución.
- Modelo altamente especializado en un único subconjunto (News-Politics de CrossRE) y en un formato de entrada concreto (sin instrucciones ni prefijo "Sentence:"); su rendimiento fuera de ese dominio no está documentado.
- Sin métricas publicadas en la información disponible: no es posible evaluar su calidad frente a alternativas.
- Riesgo de alucinación y de degradación de capacidades generativas tras un ajuste fino completo sobre una tarea de clasificación, no cuantificado.
- Idiomas soportados no declarados; el ajuste puede haber reducido el multilingüismo del modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por la comunidad.
- Posible desalineación entre el pipeline declarado (no disponible) y el uso real como clasificador; conviene verificar el formato de entrada y salida antes de integrarlo.
- No se documentan sesgos específicos, pero el dominio político y el dataset de origen pueden introducir sesgos de anotación o de cobertura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Carpeta de evaluación: https://huggingface.co/NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed123/tree/main/evaluation
