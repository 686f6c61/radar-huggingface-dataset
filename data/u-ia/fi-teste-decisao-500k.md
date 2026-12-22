# U-IA/fi-teste-decisao-500k

## Resumen

Fi-teste-decisao-500k es un modelo de clasificación de texto experimental desarrollado por U-IA, publicado en Hugging Face bajo el identificador `U-IA/fi-teste-decisao-500k`. Forma parte de la colección "Testes" de U-IA, una serie de modelos minúsculos diseñados para validar la arquitectura de la familia Fi. Con apenas 492.983 parámetros, el modelo decide una de varias opciones cerradas sobre una frase corta, siguiendo un formato de prompt estructurado `TEXTO\nQ:TIPO\nR:`.

A pesar de su tamaño reducido, incorpora innovaciones arquitectónicas poco habituales en modelos de esta escala: 5 capas recorridas dos veces con los mismos pesos (loop de 10 pasajes), GQA 4:1, embeddings factorizados de rango 16, hyper-connections con dos flujos, canon conv, QK-norm, RoPE y FFN ReLU². El vocabulario es un BPE propio de solo 1.024 tokens.

El modelo está pensado exclusivamente para estudio de arquitectura y demostraciones técnicas, no como clasificador de producción. Su entrenamiento se realizó con 2,46 millones de tokens 100 % sintéticos generados por reglas propias, en 49 segundos sobre una GPU T4. La licencia es Apache 2.0 y soporta portugués e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con loop de capas (5 capas recorridas 2 veces), GQA 4:1, hyper-connections (2 flujos), canon conv, QK-norm, RoPE, FFN ReLU² |
| Parámetros totales | 492.983 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | pt, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer compacto con 5 capas que se recorren dos veces reutilizando los mismos pesos, lo que da un total de 10 pasajes efectivos. La anchura es d=144 con 4 cabezas de consulta y 1 de clave/valor (GQA 4:1). El embedding está factorizado con rango 16 y amarrado con la capa de salida. Incorpora hyper-connections con dos flujos, canon conv, QK-norm, RoPE y FFN con activación ReLU². El vocabulario es un BPE propio de 1.024 tokens. No utiliza engrama de n-gramas: según la model card, la versión con engrama alcanzó 96,9 % de acierto frente al 97,8 % de la versión sin engrama.

El entrenamiento se realizó sobre 2,46 millones de tokens 100 % sintéticos, generados mediante reglas propias que producen frases cortas con sujeto, acción y opinión. No se usaron datos de terceros. El entrenamiento completo duró 49 segundos en una GPU T4 (Kaggle). No se menciona uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Clasificación de texto en seis tipos cerrados: `topico` (esporte, comida, tecnologia, saúde), `sentimento` (positivo, negativo), `ferramenta` (calcular, relógio, clima, nenhuma), `idioma` (pt, en), `pergunta` (sim, não) y `numero` (sim, não).
- Decisión de opciones sobre frases cortas con un formato de prompt estructurado (`TEXTO\nQ:TIPO\nR:`).
- Inferencia en CPU en milisegundos gracias a su tamaño de 493 mil parámetros.
- Soporte bilingüe limitado a portugués e inglés, únicamente dentro de los patrones sintéticos de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Estudio de arquitecturas eficientes: el modelo sirve para analizar el comportamiento de técnicas como layer looping, hyper-connections o embeddings factorizados en un entorno reproducible y de entrenamiento en menos de un minuto.
- Demostración docente de clasificación de texto: permite ilustrar el flujo completo de un clasificador (tokenización BPE, inferencia, decisión sobre opciones cerradas) en una CPU convencional sin requisitos de hardware.
- Validación de pipelines de despliegue: su tamaño reducido lo hace útil para probar integraciones con servidores de inferencia, scripts de carga de safetensors o pruebas de latencia en entornos de CI.
- Prototipado de interfaces de decisión cerrada: puede emplearse como banco de pruebas para diseñar formatos de prompt estructurado (`TEXTO\nQ:TIPO\nR:`) antes de migrar a modelos mayores.
- Experimentación con datos sintéticos: el modelo y su código (`nucleo.py`, `exemplo.py`) permiten reproducir el pipeline de generación de datos por reglas y medir su efecto en el acierto.
- Benchmarking de calibración: con un ECE de 0,02 sobre datos sintéticos, sirve como caso de estudio para evaluar métricas de calibración en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 2.000 frases sintéticas nuevas:

| Medida | Valor |
|---|---|
| Acierto general | 97,8 % |
| Error de calibración (ECE) | 0,02 |
| Ferramenta | 98,7 % |
| Número | 100 % |
| Idioma | 99,7 % |
| Pregunta | 100 % |
| Sentimento | 100 % |
| Tópico | 89,2 % |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (492.983 parámetros), por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: ninguna en particular; el modelo se entrenó en una GPU T4 de Kaggle en 49 segundos.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU de cualquier equipo.
- Opciones de despliegue: carga directa con `torch` y `safetensors` según el ejemplo del repositorio (`pip install torch tokenizers safetensors numpy`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica ejecución en CPU en milisegundos; no se proporcionan cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. El modelo es experimental y de escala inferior a 500 mil parámetros, sin alternativas documentadas de la misma categoría en la model card.

## Limitaciones y advertencias

- Solo conoce el tipo de frases sintéticas con el que fue entrenado; fuera de esa distribución falla de forma sistemática. La model card advierte que la confianza alta no implica acierto: por ejemplo, `"estou com dor de cabeça" [topico]` se clasifica como `tecnologia` con 100 % de confianza.
- Vocabulario muy pequeño (1.024 tokens BPE): palabras y temas no vistos se convierten en ruido para el modelo.
- El rendimiento en tópico es el más bajo (89,2 %), lo que indica mayor dificultad en esa categoría incluso dentro de la distribución sintética.
- No es un producto ni sustituye a un clasificador real; la propia model card lo declara experimental y orientado a estudio de arquitectura y demos.
- No apto para decisiones reales en producción.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones técnicas hacen inviable su uso en producción.
- No se documenta longitud de contexto, tipos de cuantización ni detalles de tokenización más allá del tamaño del vocabulario.

## Enlaces

- Hugging Face: https://huggingface.co/U-IA/fi-teste-decisao-500k
