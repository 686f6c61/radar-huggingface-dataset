# Urdatorn/KainoBERTa-sphragis

## Resumen

KainoBERTa-sphragis es un modelo de lenguaje enmascarado (masked language model) para griego antiguo (codigo ISO `grc`), desarrollado por el autor independiente Urdatorn. Se trata de una reproduccion desde inicializacion aleatoria de la arquitectura roberta-base, sin heredar pesos de FacebookAI/roberta-base, entrenada sobre el corpus Urdatorn/AncientGreek-no-sphragis. Con 111.634.688 parametros, 12 capas, tamano oculto 768 y 12 cabezas de atencion, su funcion principal es el rellenado de mascaras (fill-mask) y sirve como control arquitectonico del modelo KainoBERT-sphragis dentro del leaderboard Sphragis.

El modelo es relevante por su rigor metodologico en la exclusion de datos de benchmark: el corpus elimina por identificador y por texto cada obra del benchmark, cada registro que contenga una ventana de seis palabras de una unidad de benchmark y cada linea exacta, con un reescaneo final que confirma cero ventanas y cero lineas coincidentes. Esta version sustituye a una KainoBERTa anterior retirada el 2026-09-25 por haber leido obras del benchmark en otras ediciones, en linea con el estandar del leaderboard de que ningun encoder publicado haya leido las obras del benchmark.

La tarea declarada es masked language modeling, con aplicaciones secundarias en atribucion de autoria (authorship-attribution) sobre textos griegos antiguos. El modelo esta pensado para investigacion en filologia clasica y evaluacion de modelos, no como asistente generativo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (transformer encoder), 12 capas, hidden size 768, 12 cabezas |
| Parametros totales | 111.634.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (bloques empaquetados de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | griego antiguo (`grc`) |
| Licencia | other (compilacion de corpus con licencias mixtas; consultar el campo `license` de cada registro fuente) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura transformer encoder tipo RoBERTa base, con 12 capas, hidden size 768 y 12 cabezas de atencion, inicializada desde cero (sin pesos heredados). El tokenizador es un BPE a nivel de byte de 32.768 tokens. El corpus se empaqueta en bloques de 1.024 tokens, con un 80% de texto con diacriticos politonicos y un 20% determinista procesado mediante `grc_utils.only_bases`. El enmascaramiento es dinamico al 30%.

El entrenamiento se divide en dos fases. La fase uno emplea 12 epochs con learning rate pico de 3e-4, 5% de warmup y decaimiento hasta 3e-5: 7.584 pasos, 3,98B tokens presentados y validation loss de 3,082. La fase dos continúa desde los pesos de la fase uno con learning rate 3e-5, sin warmup, detenida por early stopping tras seis evaluaciones sin mejora de 0,002 en validation loss: 21.750 pasos adicionales, 11,40B tokens presentados y mejor validation loss de 2,731 (perplejidad 15,4). En total se presentaron 15,38B tokens. Se uso AdamW fusionado, batch efectivo de 512 secuencias y weight decay. La fase de learning rate alto se fijo en doce epochs (frente a cuatro en KainoBERT) porque cuatro epochs dejaban la arquitectura roberta en su meseta inicial (validation loss 6,54).

## Capacidades

- Rellenado de mascaras (fill-mask) en griego antiguo con texto politonico y sin diacriticos.
- Modelado de lenguaje enmascarado para representaciones contextuales de tokens.
- Atribucion de autoria sobre textos griegos antiguos (tag declarado por el autor).
- Extraccion de embeddings contextuales para tareas downstream de filologia clasica.
- No dispone de generacion autoregresiva de texto, tool calling, function calling ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- Capacidad multilingue limitada al griego antiguo; no se documenta soporte de otros idiomas.

## Casos de uso

- Restauracion de lagunas en papiros y manuscritos: dado un pasaje con palabras perdidas, el modelo propone candidatos para las mascaras, util para edicion critica y para priorizar lecturas en aparato.
- Normalizacion y analisis morfologico asistido: uso de los embeddings contextuales como entrada a clasificadores de lema, caso o tiempo en pipelines de anotacion de corpus griegos.
- Atribucion de autoria: entrenamiento de clasificadores sobre las representaciones del modelo para discriminar entre autores o escuelas en textos de autoria discutida.
- Deteccion de variantes ortograficas y diacriticas: comparacion de representaciones entre texto politonico y texto sin diacriticos gracias al entrenamiento mixto 80/20.
- Filtrado y deduplicacion de corpus: uso del modelo para puntuar perplejidad de pasajes y detectar textos anomalos o mal digitalizados en colecciones de griego antiguo.
- Control experimental en evaluacion de modelos: sirve como referencia arquitectonica (roberta-base) frente a KainoBERT (ModernBERT-base) con el mismo corpus y receta, permitiendo aislar el efecto de la arquitectura en el leaderboard Sphragis.
- Recuperacion de informacion en bibliotecas digitales: indexacion semantica de pasajes griegos mediante embeddings contextuales para busqueda por similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento: validation loss de 3,082 en fase uno, mejor validation loss de 2,731 (perplejidad 15,4) en fase dos, y la existencia de una sonda de memorizacion de tokens enmascarados en el leaderboard Sphragis, cuyos resultados numericos no se detallan.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos; en fp16/bf16 alrededor de 0,22 GB. Con overhead de activaciones y tokenizador, menos de 2 GB en la mayoria de configuraciones.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 4 GB o mas.
- Tambien ejecutable en CPU para inferencia por lotes de tamano moderado, dado el reducido numero de parametros.
- GPU recomendadas para entrenamiento o fine-tuning: A100, H100 o RTX 4090; para fine-tuning ligero basta una RTX 3090.
- Opciones de despliegue: transformers (PyTorch) de forma nativa; exportacion a ONNX o a GGUF no documentada en la informacion disponible; vLLM, llama.cpp, Ollama y TGI no estan confirmados para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KainoBERTa-sphragis | 111,6M | 1.024 | grc | other | Hugging Face |
| KainoBERT-sphragis | no disponible en la informacion | no disponible | grc | no disponible | Hugging Face |
| FacebookAI/roberta-base | 125M | 512 | en | MIT | Hugging Face |

KainoBERT-sphragis comparte corpus, tokenizador y receta con KainoBERTa-sphragis, diferenciandose solo en la arquitectura (ModernBERT-base frente a roberta-base). La comparacion con roberta-base es relevante porque KainoBERTa reproduce su arquitectura sin heredar pesos, pero esta especializado en griego antiguo y no en ingles. No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo procesa griego antiguo; su uso en otros idiomas producira representaciones de baja calidad.
- Riesgo de alucinacion en la tarea fill-mask: las propuestas de tokens pueden ser plausibles linguisticamente pero incorrectas historicamente.
- La exclusion de datos de benchmark no puede descartar parafrasis, citas de menos de seis palabras ni escolios y comentarios que incorporen texto del benchmark con otras palabras.
- La exclusion elimino por completo las obras de los autores del benchmark, por lo que el modelo ha leido menos precisamente de los autores sobre los que se evalua.
- Licencia "other" sobre una compilacion de corpus con licencias mixtas: es obligatorio consultar el campo `license` de cada registro fuente antes de redistribuir o usar comercialmente.
- No es un modelo generativo: no debe emplearse para tareas de generacion de texto libre, dialogo ni agentes.
- Ventana de contexto de 1.024 tokens, insuficiente para pasajes largos sin segmentacion previa.
- Sin datos publicados de benchmarks ni de cuantizacion, lo que dificulta estimar su calidad relativa frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Urdatorn/KainoBERTa-sphragis
- Dataset de entrenamiento: https://huggingface.co/datasets/Urdatorn/AncientGreek-no-sphragis
- Modelo hermano KainoBERT-sphragis: https://huggingface.co/Urdatorn/KainoBERT-sphragis
- Leaderboard Sphragis: https://huggingface.co/spaces/Urdatorn/sphragis-leaderboard
- Codigo de entrenamiento: https://github.com/Urdatorn/sphragis_models
