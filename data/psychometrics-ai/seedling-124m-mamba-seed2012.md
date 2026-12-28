# psychometrics-ai/seedling-124m-mamba-seed2012

## Resumen

Seedling-124m-mamba-seed2012 es un modelo de lenguaje de 125,2 millones de parámetros desarrollado por psychometrics-ai, perteneciente a la suite Seedling: un conjunto de modelos de arquitecturas y semillas distintas entrenados con exactamente los mismos 20.000 millones de tokens, en el mismo orden y con el mismo tokenizador. El objetivo no es ofrecer un modelo competitivo de propósito general, sino servir de instrumento controlado para la investigación psicométrica de modelos de lenguaje: estudiar cómo varía el comportamiento durante el entrenamiento y cuánto de ese comportamiento depende de la semilla aleatoria de inicialización.

Este checkpoint concreto usa la arquitectura Mamba-2, un modelo de espacio de estados (SSM) sin capas de atención ni capas feed-forward separadas: 23 bloques, dimensión de embedding de 768 y pesos compartidos entre embedding de entrada y salida. La relevancia actual reside en su diseño de comparación: existe una familia paralela con semillas 1974, 2015 y 2026, y esta variante conserva 87 checkpoints intermedios (desde la inicialización hasta los 20.000 millones de tokens) accesibles como ramas del repositorio.

El modelo entrena sobre una mezcla al 50% de FineWeb y FineWeb-Edu y se publica bajo licencia MIT, lo que facilita su reutilización en experimentos académicos y de reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 (modelo de espacio de estados, SSM); 23 bloques con RMSNorm + mezclador SSM; sin capas de atención ni feed-forward; embedding de entrada y salida compartidos |
| Parametros totales | 125.236.600 (125,2 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

Detalles adicionales de arquitectura: dimensión de embedding 768, 24 cabezas de espacio de estados con dimensión de cabeza 64 y dimensión de estado 128.

## Arquitectura y entrenamiento

El modelo es un decoder-only basado en Mamba-2. Cada uno de los 23 bloques aplica RMSNorm seguido de un mezclador de espacio de estados Mamba-2. No hay mecanismo de atención ni capas de feed-forward independientes, y los embeddings de entrada y de salida comparten pesos. Al ser un SSM, mantiene un estado recurrente de dimensión fija por cabeza (128) en lugar de cachear claves y valores, lo que afecta al coste de inferencia en secuencias largas aunque el entrenamiento se limitó a 1.024 tokens.

El conjunto de entrenamiento mezcla FineWeb y FineWeb-Edu (Penedo et al., 2024) a partes iguales; ambos datasets se liberan con licencia ODC-By 1.0. El tokenizador, compartido por todos los modelos Seedling, es un BPE de nivel de bytes entrenado sobre OpenWebText (Gokaslan y Cohen, 2019). El entrenamiento total fue de 20.000 millones de tokens repartidos en 76.293 pasos de 262.144 tokens, con AdamW (weight decay 0,1; betas 0,9 y 0,95), calentamiento lineal del learning rate hasta 0,0006 en 200 pasos y decaimiento coseno hasta 0,00006. No se documenta RLHF, DPO ni ajuste por instrucciones.

La variante de semilla 2012 se entrenó en una NVIDIA H100 80GB HBM3 durante 38,72 horas registradas (37,90 horas solo de pasos de entrenamiento), con un coste estimado de 169,98 USD en GPU (166,37 USD en pasos). El repositorio conserva 87 checkpoints como ramas (desde `0` hasta `20B`), lo que permite trazar la evolución de métricas y comportamiento a lo largo del entrenamiento. El estado final del optimizador para continuar el entrenamiento está en un repositorio separado.

## Capacidades

- Generación de texto autorregresiva en inglés (texto libre corto y medio).
- Modelado de lenguaje y cálculo de probabilidades del siguiente token, útil para investigación psicométrica y evaluación sobre corpus.
- Finalización de secuencias y tareas de elección múltiple mediante probabilidad (next in a sequence, PIQA, ARC-Easy).
- Razonamiento matemático rudimentario en formato de opciones (38,3% en "graded maths, chosen" con 3 shots); sin capacidad matemática robusta.
- No dispone de tool calling ni function calling.
- No está entrenado como agente ni para razonamiento multi-paso.
- Monolingüe (inglés); no soporta de forma fiable otros idiomas.
- No incluye visión, audio ni modo de razonamiento explícito (no uso de etiquetas think).
- Permite cambiar de checkpoint pasando el nombre de rama como `revision`, lo que habilita análisis de la dinámica de entrenamiento.

## Casos de uso

- Investigación psicométrica de modelos de lenguaje: comparar 87 checkpoints del mismo run y frente a las otras semillas (1974, 2015, 2026) para medir cómo aparecen sesgos y habilidades, y cuánta varianza atribuir a la semilla. Es el propósito principal del modelo.
- Estudios de escalado y dinámica de entrenamiento: usar los checkpoints intermedios (0, steps 1-128, 10M a 20B) para trazar la evolución de la pérdida de validación (3,091 al final) y del comportamiento en tareas controladas.
- Comparación de arquitecturas: el modelo forma parte de una comparación controlada con otras arquitecturas (transformer, etc.) entrenadas sobre los mismos 20B tokens y el mismo tokenizador; sirve de brazo SSM de dicho estudio.
- Evaluación de tareas de razonamiento simple con modelos pequeños: aplicar las pruebas de números, secuencias y primes del propio conjunto de benchmarks para caracterizar límites de un 125M en tareas simbólicas.
- Clasificación y puntuación de texto en inglés por likelihood: usar el modelo para calcular perplejidad o log-probabilidades en corpus, útil en validación de datasets o en estudios de anomalía textual.
- Reproducción de experimentos académicos a bajo coste: con H100 de 80GB, el reentrenamiento completo estimado es de ~38 horas y ~170 USD, lo que hace viable la replicación.
- Base para experimentos de fine-tuning controlado (licencia MIT): servir como punto de partida en inglés para estudios donde se necesita un modelo SSM pequeño y reproducible.

## Benchmarks y rendimiento

Métricas del checkpoint final (`20B`), que es también el de menor pérdida de validación.

| Metrica | Valor |
|---|---|
| Perdida de validacion | 3,091 |
| Perplejidad de validacion | 21,994 |
| WikiText-2 bits per byte (zero-shot, 62 articulos) | 0,944 |
| Parametros | 125,2 M |

Exactitud por tarea (mayor es mejor; shots = ejemplos resueltos en el prompt):

| Tarea | Shots | Items | Exactitud |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matematicas graduadas, escritas | 3 | 60 | 20,0% |
| Matematicas graduadas, eleccion | 3 | 60 | 38,3% |
| Siguiente en una secuencia | 3 | 33 | 81,8% |
| Siguiente primo | 3 | 21 | 4,8% |
| Gramatica (BLiMP) | 0 | 3.350 | 81,4% |
| Ultima palabra (LAMBADA) | 0 | 500 | 30,2% |
| Final de historia (HellaSwag) | 0 | 500 | 43,0% |
| Sentido fisico (PIQA) | 0 | 500 | 67,6% |
| Ciencia (ARC-Easy) | 0 | 500 | 51,0% |

Notas metodológicas de la model card: BLiMP cubre 50 pares por subtest en 67 subtests; LAMBADA, HellaSwag, PIQA y ARC-Easy usan los 500 primeros items; HellaSwag solo cubre ActivityNet; HellaSwag y PIQA usan exactitud normalizada por longitud. La model card incluye una figura comparando este modelo con dos tamaños de GPT-2, SmolLM2 y Pythia en WikiText-2 y nueve pruebas de exactitud, pero no se proporcionan cifras numéricas de esa comparación en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Por tamaño de pesos (125,2 M parámetros), en fp32 ocupa ~0,5 GB, en fp16/bf16 ~0,25 GB y en cuantización de 8 bits ~0,13 GB, más overhead de estado SSM y activaciones (dimensión de estado 128, 24 cabezas).
- GPU recomendadas: el entrenamiento se hizo en 1 × NVIDIA H100 80GB HBM3 (38,72 horas, 4,39 USD/h). Para inferencia basta una GPU muy modesta o incluso CPU.
- Cabe en cualquier GPU de consumo: RTX 4090, RTX 3090 y tarjetas de gama media; también en GPUs integradas y CPU para generación corta.
- Opciones de despliegue: transformers (documentado en la model card con `AutoModelForCausalLM.from_pretrained`, pasando `revision` para elegir checkpoint). El tag del Hub es `endpoints_compatible`. Compatibilidad con llama.cpp, Ollama, vLLM o TGI no está documentada en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio en el Hub: 43,6 GB, debido a las 87 ramas de checkpoints más figuras y activos auxiliares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| psychometrics-ai/seedling-124m-mamba-seed2012 | 125,2 M | 1.024 tokens | MIT | Hub (87 checkpoints) | SSM Mamba-2, 20B tokens de entrenamiento |
| psychometrics-ai/seedling-124m-mamba-seed1974 | 125,2 M | 1.024 tokens | MIT | Hub (11 checkpoints) | Misma arquitectura y datos, semilla 1974 |
| psychometrics-ai/seedling-124m-mamba-seed2015 | 125,2 M | 1.024 tokens | MIT | Hub (87 checkpoints) | Misma arquitectura y datos, semilla 2015 |
| psychometrics-ai/seedling-124m-mamba-seed2026 | 125,2 M | 1.024 tokens | MIT | Hub (87 checkpoints) | Misma arquitectura y datos, semilla 2026 |

La model card menciona un diagrama comparativo con dos tamaños de GPT-2, SmolLM2 y Pythia, pero las cifras exactas no están disponibles en el texto proporcionado. Los modelos rivales de 124-135 M de parámetros suelen ofrecer contextos de 2.048 o 4.096 tokens y ventanas de contexto más largas, pero no se dispone de su comparativa numérica en la información consultada.

## Limitaciones y advertencias

- Modelo de investigación: no tiene ajuste por instrucciones ni RLHF/DPO; no debe esperarse una calidad de asistente conversacional.
- Contexto corto: entrenado con 1.024 tokens; las generaciones por encima de esa ventana son extrapolación no validada.
- Idiomas: solo inglés; no se ha entrenado en castellano ni en multilingüe, por lo que el rendimiento fuera del inglés será deficiente.
- Riesgo alto de alucinación: con 125 M de parámetros y 20B tokens, el conocimiento factual es muy limitado; los benchmarks muestran 0,0% en multiplicación y 4,8% en primos.
- Sesgos: hereda sesgos de FineWeb y FineWeb-Edu; al ser variantes por semilla, parte de las diferencias observadas entre las cuatro versiones puede ser varianza de inicialización no relacionada con calidad.
- Licencia MIT: permite uso comercial y modificación con atribución, pero los datasets de entrenamiento (FineWeb, FineWeb-Edu) se rigen por ODC-By 1.0, lo que exige atribución; revisar cumplimiento de ambas licencias en un despliegue.
- Sin datos publicados sobre cuantización, latencia, throughput ni compatibilidad con motores de inferencia distintos de transformers.
- El repositorio pesa 43,6 GB por las 87 ramas; descargar el modelo completo puede ser costoso si solo se necesita el checkpoint final.
- Descargas 328 y 0 likes en el momento de la ficha: adopción muy temprana, sin comunidad que haya reportado problemas.
- Los checkpoints intermedios pueden tener la misma arquitectura pero distinto estado del optimizador; para continuar entrenamiento debe usarse el repositorio `-training`, no las ramas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2012
- Variante semilla 1974: https://huggingface.co/psychometrics-ai/seedling-124m-mamba
- Variante semilla 2015: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2015
- Variante semilla 2026: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2026
- Estado de entrenamiento para continuar: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2012-training
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus OpenWebText (tokenizador): http://Skylion007.github.io/OpenWebTextCorpus
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2406.17557
