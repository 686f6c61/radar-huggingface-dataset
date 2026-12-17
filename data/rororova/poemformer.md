# rororova/poemformer

## Resumen

PoemFormer es un modelo de lenguaje causal (decoder-only) de aproximadamente 95 millones de parámetros, entrenado desde cero por el usuario rororova para generar poesía en inglés. Se trata de un proyecto experimental de aficionado, con arquitectura transformer personalizada que incorpora mecanismos específicos para modelar estructura poética: embeddings jerárquicos de línea y estrofa, un banco de memoria de rimas mediante atención cruzada y un sesgo de atención métrico.

El modelo emplea RoPE para codificación posicional, SwiGLU en el bloque feed-forward y un tokenizador SentencePiece BPE de 16.000 tokens que preserva el salto de línea como token independiente. Su contexto es de 256 tokens, suficiente para poemas cortos pero limitado para composiciones extensas.

Su relevancia es principalmente didáctica y de investigación: demuestra cómo añadir inductivos estructurales específicos de dominio (línea, estrofa, rima, métrica) sobre un backbone GPT estándar, y todo el pipeline de entrenamiento cabe en una única GPU T4 de Kaggle. No obstante, el propio autor advierte de que la calidad es modesta y no se han publicado benchmarks ni muestras curadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings jerárquicos (línea/estrofa), atención cruzada de rimas y sesgo de atención métrico |
| Parametros totales | ~95M (embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (checkpoint en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch state_dict (`weights_best.pt`, fp32); no compatible con `transformers` |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Capas / cabezas / d_model | 10 / 12 / 768 |
| FFN | SwiGLU, d_ff = 2048 |
| Tokenizador | SentencePiece BPE, vocabulario de 16.000 tokens |
| Codificación posicional | RoPE (base 10.000) |
| Líneas máximas (embedding) | 64 |
| Estrofas máximas (embedding) | 16 |
| Memoria de rimas | Últimos 8 tokens finales de línea |
| Sesgo métrico | Tensor aprendido de dimensiones (cabezas × 24 × 24) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

PoemFormer parte de un backbone GPT estándar (10 capas, 12 cabezas, d_model 768, SwiGLU con d_ff 2048, RoPE base 10.000) y le añade tres mecanismos específicos para poesía. Primero, un embedding jerárquico: cada token recibe, además de su embedding léxico, un embedding aprendido de número de línea (hasta 64) y otro de número de estrofa (hasta 16), calculados contando saltos de línea y dobles saltos de línea. Segundo, un banco de memoria de rimas: cada bloque incluye una capa de atención cruzada de media anchura que atiende a los embeddings de los últimos 8 tokens que cerraron una línea, permitiendo que el final de una línea consulte finales anteriores independientemente de la distancia. Tercero, un sesgo de atención métrico aprendido de forma (cabezas × 24 × 24), indexado por la posición del token dentro de su línea, que da a las cabezas una vía para aprender patrones de métrica.

El entrenamiento se realizó con predicción del siguiente token (entropía cruzada) sobre 200.000 textos poéticos recopilados de tres fuentes en este orden: `merve/poetry`, `suayptalha/Poetry-Foundation-Poems` y `biglam/gutenberg-poetry-corpus` (este último almacenado una línea por fila, agrupado en bloques de 32 líneas), con eliminación aproximada de duplicados. Cada poema se truncó a 256 tokens. Se usó AdamW (β = 0,9 y 0,95; weight decay 0,1), learning rate máximo 3e-4, 300 pasos de warmup y decaimiento coseno hasta el 10 % del pico, batch efectivo de 32 (8 × 4 pasos de acumulación), 4 épocas, precisión mixta fp16 y clipping de gradiente a 1,0. Todo el entrenamiento se ejecutó en una única NVIDIA T4 de Kaggle.

## Capacidades

- Generación de texto en inglés con formato de poema: versos, estrofas separadas por líneas en blanco y estructura de rima aprendida de forma laxa.
- Generación condicionada por prompt (por ejemplo, "The autumn wind" o "Roses are red") y generación incondicional con prompt vacío.
- Muestreo configurable con temperatura y top-p (valores por defecto: temperatura 0,9 y top-p 0,92).
- Generación de múltiples muestras por prompt mediante el parámetro `--num-samples`.
- Modelado explícito de estructura: numeración de líneas y estrofas, y memoria de finales de línea para favorecer la rima.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés.
- No es compatible con `transformers` / `AutoModel`; requiere el script `generate.py` incluido en el repositorio.

## Casos de uso

- Generación de borradores poéticos para inspiración creativa: el modelo produce texto con forma de poema a partir de un verso inicial, útil como punto de partida para escritores que luego editan. Su contexto de 256 tokens encaja con poemas breves.
- Prototipado de investigación sobre inductivos estructurales: el código de `poemformer.py` sirve como referencia para experimentar con embeddings jerárquicos, atención cruzada de rimas y sesgos métricos sobre un backbone GPT pequeño.
- Experimentos educativos de entrenamiento desde cero: el script `train.py` está diseñado para una única T4 o P100 de Kaggle, lo que permite reproducir el pipeline completo con fines formativos.
- Generación de datos sintéticos de formato poético: puede usarse para producir ejemplos etiquetados por estructura (línea, estrofa) que alimenten otros experimentos de procesamiento de lenguaje natural.
- Estudio de sesgos en corpus históricos: al entrenarse sobre poesía de dominio público mayoritariamente antigua, el modelo puede emplearse para analizar cómo se reproducen estilos y sesgos arcaicos en modelos pequeños.
- Demostración de despliegue mínimo en local: con ~95M de parámetros en fp32 (menos de 0,4 GB de pesos), se puede ejecutar en CPU o en cualquier GPU consumer para pruebas de inferencia sin infraestructura dedicada.
- Evaluación comparativa de tokenizadores con preservación de saltos de línea: el tokenizador SentencePiece BPE de 16.000 tokens que mantiene `\n` como token propio es reutilizable en tareas de modelado de texto estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se proporcionan números de benchmark ni muestras curadas, y que la calidad de salida es modesta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB en fp32 (el repositorio completo ocupa 0,4 GB y los pesos son ~95M de parámetros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el entrenamiento original se realizó en una NVIDIA T4 de Kaggle (también soportado en P100 según el script).
- Cabe en GPU consumer: sí, en cualquier RTX o GTX moderna, e incluso en CPU para pruebas puntuales.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama, ya que es un modelo PyTorch personalizado que no carga con `transformers`. El único método documentado es el script `generate.py` del repositorio (o importando `load_model` y `generate` desde Python).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de comparaciones publicadas por el autor. Como referencia estructural, se comparan alternativas de tamaño y propósito cercanos, aunque ninguna comparte los inductivos poéticos específicos de PoemFormer:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PoemFormer | ~95M | 256 tokens | Poesía en inglés, arquitectura personalizada | MIT | Hugging Face (repo PyTorch) |
| GPT-2 small | 124M | 1.024 tokens | Lenguaje general en inglés | MIT | Hugging Face, `transformers` |
| DistilGPT-2 | 82M | 1.024 tokens | Lenguaje general en inglés (destilado) | MIT | Hugging Face, `transformers` |
| GPT-Neo 125M | 125M | 2.048 tokens | Lenguaje general en inglés | MIT | Hugging Face, `transformers` |

Las alternativas generalistas ofrecen mayor contexto y compatibilidad con el ecosistema `transformers`, pero carecen de los mecanismos de línea, estrofa, rima y métrica de PoemFormer. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Calidad modesta reconocida por el autor: el texto generado tiene forma de poema pero a menudo carece de coherencia; la rima y la métrica se aprenden solo de forma laxa.
- Modelo pequeño entrenado desde cero en una única GPU, sin ajuste fino posterior (no se menciona RLHF ni DPO).
- Solo inglés; el estilo tiende a sonar arcaico porque la mayor parte del corpus es poesía de dominio público antigua.
- Contexto de 256 tokens: los poemas largos pierden el hilo de su comienzo.
- Durante la generación, el banco de memoria de rimas solo se llena con líneas que el propio modelo escribe; las líneas del prompt no se añaden a la memoria.
- Las salidas no han sido filtradas y pueden reproducir sesgos o contenidos presentes en los textos fuente.
- No es compatible con `transformers` / `AutoModel` y el widget de inferencia alojado está desactivado; requiere ejecutar `generate.py` con `--ckpt-dir checkpoints`.
- Licencia MIT: permite uso comercial, pero al ser un proyecto experimental sin garantías de calidad, no es recomendable para producción sin validación previa.
- No se han publicado benchmarks ni muestras curadas, por lo que no hay evidencia objetiva de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rororova/poemformer
- Dataset `merve/poetry`: https://huggingface.co/datasets/merve/poetry
- Dataset `suayptalha/Poetry-Foundation-Poems`: https://huggingface.co/datasets/suayptalha/Poetry-Foundation-Poems
- Dataset `biglam/gutenberg-poetry-corpus`: https://huggingface.co/datasets/biglam/gutenberg-poetry-corpus
