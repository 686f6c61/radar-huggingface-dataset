# psychometrics-ai/seedling-124m-mamba

## Resumen

Seedling-124m-mamba es un modelo de lenguaje de 125,2 millones de parámetros desarrollado por psychometrics-ai, diseñado como pieza de una comparación controlada de arquitecturas para investigación psicométrica. A diferencia de los transformers habituales, emplea exclusivamente capas Mamba-2 (state space model, SSM): no contiene capas de atención ni capas feed-forward separadas. Su contexto de entrenamiento es de 1.024 tokens y el modelo está entrenado solo en inglés.

El modelo forma parte de la suite Seedling, en la que todas las arquitecturas comparadas vieron exactamente los mismos 20.000 millones de tokens, en el mismo orden, con el mismo tokenizador y la misma semilla aleatoria (1974). El checkpoint final (`20B`) alcanza una pérdida de validación de 3,090, una perplejidad de 21,966 y 0,944 bits por byte en WikiText-2.

Su relevancia es metodológica: permite estudiar cómo emergen patrones de respuesta a ítems de tests psicológicos durante el preentrenamiento y cómo varían entre arquitecturas. Se distribuye bajo licencia MIT con 11 checkpoints intermedios accesibles como ramas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 (state space model puro, sin atencion ni FFN) |
| Parametros totales | 125,2 M (125.236.600 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red apila 23 bloques, cada uno con RMSNorm seguido de un mezclador de espacio de estados Mamba-2. Las dimensiones de embedding son 768, con 24 cabezas de espacio de estados, dimension de cabeza de 64 y dimension de estado de 128. Los embeddings de entrada y salida comparten pesos.

El preentrenamiento usó una mezcla al 50 % de FineWeb y FineWeb-Edu (ambos con licencia ODC-By 1.0) y un tokenizador BPE a nivel de byte entrenado sobre OpenWebText, compartido por todos los modelos de la suite. Se realizaron 76.293 pasos de 262.144 tokens cada uno (20.000 millones de tokens en total) con AdamW (weight decay 0,1; betas 0,9 y 0,95), subida lineal del learning rate hasta 0,0006 en 200 pasos y decaimiento coseno hasta 0,00006. El entrenamiento se ejecutó en 1 × NVIDIA H100 80GB HBM3 durante 38,09 horas, con un coste estimado de 168,38 USD (165,80 USD correspondientes solo a pasos de entrenamiento).

Se conservaron 11 checkpoints, desde la inicialización (`0`) hasta `20B` (con ramas intermedias `10M`, `30M`, `100M`, `300M`, `1B`, `3B`, `7B`, `10B` y `15B`). El estado final de entrenamiento para continuar el entrenamiento está en el repositorio `psychometrics-ai/seedling-124m-mamba-training`.

## Capacidades

- Generación de texto autoregresiva en inglés; es un modelo preentrenado sin ajuste por instrucciones.
- Razonamiento matemático elemental limitado (tablas de multiplicar, matemáticas graduadas).
- Reconocimiento de patrones secuenciales simples (tarea "Next in a sequence": 90,9 %).
- Conocimiento gramatical y de sentido común básico en inglés (BLiMP, PIQA, ARC-Easy).
- Capacidad de continuación de texto y finalización de historias de forma limitada.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión ni audio.
- Multilingüismo: no disponible; solo inglés.

## Casos de uso

- Investigación psicométrica comparada: evaluar cómo evolucionan las respuestas a ítems de tests psicológicos a lo largo de los 11 checkpoints, aprovechando que todos los modelos de la suite vieron los mismos datos en el mismo orden.
- Estudios de escalado controlado: comparar Mamba-2 con arquitecturas transformer de tamaño equivalente bajo idénticas condiciones de entrenamiento, tokenizador y semilla.
- Reproducción de experimentos en CPU: el modelo carga en Transformers 5.27.1 con `AutoModelForCausalLM` en CPU, lo que facilita validaciones deterministas y pruebas de regresión.
- Análisis de eficiencia de arquitecturas SSM: estudiar el coste computacional y la calidad de representación de Mamba-2 frente a transformers en un presupuesto fijo (38 horas de H100).
- Investigación sobre emergencia de capacidades: usar los checkpoints intermedios para trazar cuándo aparecen habilidades concretas (gramática, aritmética básica) a lo largo del entrenamiento.
- Base para experimentos de continuación de preentrenamiento: partir del estado guardado en `seedling-124m-mamba-training` para estudiar cambios de dominio o ajustes adicionales.

## Benchmarks y rendimiento

| Tarea | Shots | Ítems | Precisión |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0 % |
| Matemáticas graduadas, por escrito | 3 | 60 | 20,0 % |
| Matemáticas graduadas, con opciones | 3 | 60 | 45,0 % |
| Siguiente en una secuencia | 3 | 33 | 90,9 % |
| Siguiente primo | 3 | 21 | 28,6 % |
| Gramática (BLiMP) | 0 | 3.350 | 81,0 % |
| Última palabra (LAMBADA) | 0 | 500 | 33,4 % |
| Final de historia (HellaSwag) | 0 | 500 | 41,8 % |
| Sentido físico (PIQA) | 0 | 500 | 66,2 % |
| Ciencia (ARC-Easy) | 0 | 500 | 53,2 % |

En WikiText-2 (62 artículos, zero-shot), el checkpoint `20B` obtiene 0,944 bits por byte (menor es mejor). La precisión en HellaSwag y PIQA usa normalización por longitud; HellaSwag cubre solo ActivityNet. La model card incluye una figura comparativa frente a dos tamaños de GPT-2, SmolLM2 y Pythia, pero no se publican los valores numéricos de esa comparación en el texto.

## Requisitos de hardware

- Con 125,2 M de parámetros, el modelo requiere aproximadamente 0,5 GB de VRAM en fp32 y en torno a 0,25 GB en fp16/bf16, dependiendo del backend.
- Cabe sobradamente en cualquier GPU de consumo (RTX 3060, RTX 4090, GPUs integradas con soporte CUDA/CPU). La model card indica carga y ejecución en CPU verificada con Transformers 5.27.1.
- GPU de entrenamiento de referencia: 1 × NVIDIA H100 80GB HBM3 en 38,09 horas.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM` y `AutoTokenizer`), ejecución en CPU; no se ha verificado compatibilidad con llama.cpp, Ollama, vLLM o TGI, por lo que no está disponible la evidencia de esos backends.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| seedling-124m-mamba | 125,2 M | 1.024 tokens | Mamba-2 (SSM) | MIT | Hugging Face (repo público, 226 descargas) |
| GPT-2 (dos tamaños) | no disponible | no disponible | Transformer | no disponible | Referencia en la figure comparativa del autor |
| SmolLM2 (dos tamaños) | no disponible | no disponible | Transformer | no disponible | Referencia en la figure comparativa del autor |
| Pythia (dos tamaños) | no disponible | no disponible | Transformer | no disponible | Referencia en la figure comparativa del autor |

Los cuatro modelos de referencia aparecen en la figura de comparación de la model card (WikiText-2 y nueve pruebas de precisión), pero los valores numéricos de dicha figura no están disponibles en el texto de la card.

## Limitaciones y advertencias

- Es un modelo preentrenado sin ajuste por instrucciones: no sigue instrucciones ni mantiene instrucciones de sistema; puede generar texto impreciso o sesgado.
- Ventana de contexto de solo 1.024 tokens, insuficiente para tareas con documentos largos o conversaciones multi-turno extensas.
- Solo inglés; no se ha verificado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación alto dado su tamaño y ausencia de entrenamiento de instrucciones o RLHF.
- Los resultados de la suite parecen reflejar patrones de respuestas similares a los humanos, pero la model card advierte explícitamente de que eso no demuestra rasgos psicológicos humanos ni valida el modelo para evaluar personas.
- En psicometría solo debe usarse como objeto de estudio, no como instrumento de evaluación.
- Licencia MIT: permite uso comercial, pero carece de garantías; el modelo no fue sometido a pruebas de seguridad de producción.
- Cada arquitectura y tamaño tiene cuatro semillas de inicialización (1974, 2012, 2015 y 1968 — concretamente 1974, 2012, 2015 y 2026 segun la card); los resultados pueden variar entre semillas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-mamba
- Estado final de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-training
- Colección de la suite Seedling: https://huggingface.co/collections/psychometrics-ai/the-seedling-suite
- Código fuente y de entrenamiento: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/mamba
- Sitio del autor: https://psychometrics.ai/
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Paper de referencia (arXiv:2406.17557): https://arxiv.org/abs/2406.17557
