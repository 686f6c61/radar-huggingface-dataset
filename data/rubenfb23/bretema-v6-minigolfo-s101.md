# rubenfb23/bretema-v6-minigolfo-s101

## Resumen

Brétema v6 · Minigolfo · semilla 101 es un transformer causal pequeño desarrollado por el usuario rubenfb23 dentro del proyecto Párametro Golfo, alojado en el repositorio cervanteslabs/parametro-golfo. Cuenta con 93.013.156 parámetros neuronales y 134.217.728 celdas discretas, y se ha entrenado desde cero con 500 millones de predicciones. La arquitectura consta de 16 capas de ancho 640 con diferencias causales por canal, y una memoria de entrada que representa cada pareja de tokens mediante dos índices, uno por tabla.

El modelo está diseñado exclusivamente para investigación sobre predicción de texto causal, sin ajuste conversacional ni alineación. Su entrenamiento parte de una sola semilla y se ha evaluado con lm-eval 0.4.13, Transformers 4.57.6, ventana de 1.000 tokens y prefijo 1. El repositorio pesa 4.5 GB e incluye pesos en safetensors, código de inferencia, tokenizador oficial y cinco cortes basados en media móvil de pesos, siendo el corte final `ck_100`.

Es relevante como ejemplo de un modelo lingüístico pequeño entrenado íntegramente desde cero para las lenguas ibéricas (español, catalán, gallego y euskera) con una arquitectura experimental que combina transformers con tablas de transiciones discretas y un pipeline de evaluación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con diferencias causales por canal y memoria discreta por pareja de tokens (dos índices por tabla) |
| Parametros totales | 93.013.156 parámetros neuronales (más 134.217.728 celdas discretas) |
| Parametros activos | No disponible (no es MoE según la información) |
| Longitud de contexto | 1.000 tokens (ventana usada en evaluación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | No disponible (remite a las licencias de las fuentes del corpus) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 16 capas y ancho 640, con 93.013.156 parámetros neuronales. Incorpora diferencias causales por canal en las capas y una memoria de entrada que representa cada pareja de tokens mediante dos índices, uno por tabla. Además, se ajustan por lote cuatro tablas de transiciones de 3, 5, 8 y 12 tokens que se congelan en cada corte, lo que introduce un componente discreto memorizable en el mecanismo de recuperación. La recuperación incorpora el contexto anterior.

El entrenamiento se realizó desde cero con 500 millones de predicciones, ponderando progresivamente las fuentes del dataset. Se usó el dataset del proyecto rubenfb23/parametro-golfo-train, que incluye FineWeb-2 (ODC-BY) y FineWiki (CC BY-SA 4.0 y GFDL para Wiki). El proceso se ejecutó con una sola semilla. Los cinco cortes publicados usan media móvil de pesos, siendo `ck_100` el corte final. No se documenta RLHF, DPO ni ajuste conversacional.

## Capacidades

- Predicción de texto causal y puntuación de secuencias sin relleno o con relleno a la derecha.
- Soporte para las lenguas ibéricas: español, catalán, gallego y euskera.
- Inferencia en contextos de hasta 1.000 tokens.
- Evaluación reproducible mediante lm-eval 0.4.13 y Transformers 4.57.6.
- No dispone de ajuste conversacional.
- No hay evidencia de soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No hay evidencia de capacidades multimodales (visión, audio) ni de modo de razonamiento explícito.

## Casos de uso

- Investigación en predicción de texto: el modelo permite reproducir experimentos de modelado lingüístico causal con ventana de 1.000 tokens y comparar el efecto de las tablas de transiciones discretas frente a transformers convencionales.
- Evaluación de arquitecturas híbridas neuronales-discretas: su memoria por pareja de tokens y sus tablas de transiciones de 3, 5, 8 y 12 tokens lo hacen útil para estudiar cómo el componente discreto afecta a la generalización y a la memorización.
- Análisis de cobertura lingüística en lenguas ibéricas de bajos recursos: permite medir el comportamiento de un modelo entrenado desde cero en catalán, gallego y euskera junto con el español.
- Punto de partida para ajuste fino en tareas de clasificación o etiquetado de secuencias: como modelo base pequeño (93M parámetros), es viable para experimentos de fine-tuning en entornos académicos.
- Reproducción de benchmarks con lm-eval: la card documenta versiones exactas de las herramientas, lo que facilita replicar resultados en entornos de evaluación estandarizados.
- Estudio de memorización y alucinación: dado que la memoria discreta puede favorecer la reproducción de continuaciones del corpus, puede emplearse para investigar fenómenos de regurgitación en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 93M parámetros en safetensors, en fp16 rondaría aproximadamente 0.19 GB de pesos más overhead, pero no se documenta.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 93M parámetros, aunque no se indica ningún modelo concreto.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y código de inferencia propio incluido en el repo; no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Requiere ejecutar en entorno aislado sin red tras revisar el código `custom_code`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables, por lo que no se puede construir una comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Brétema v6 · Minigolfo · semilla 101 | 93.013.156 neuronales + 134.217.728 discretas | 1.000 tokens | No disponible | Hugging Face (rubenfb23/bretema-v6-minigolfo-s101) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Destinado solo a investigación sobre predicción de texto; carece de ajuste conversacional.
- Ejecución con una sola semilla, sin replicabilidad estadística documentada.
- La memoria discreta puede favorecer la reproducción literal de continuaciones del corpus de entrenamiento, con riesgo asociado de memorización.
- Ventana de contexto corta (1.000 tokens en evaluación).
- Requiere `trust_remote_code=True` para cargar el modelo, con el consiguiente riesgo de ejecución de código no auditado; la propia card recomienda revisar el código y ejecutar en entorno aislado sin red.
- Licencia no explicitada; las atribuciones de datos remiten a FineWeb-2 (ODC-BY) y FineWiki (CC BY-SA 4.0, GFDL para Wiki), por lo que el uso comercial debe verificarse conforme a esas fuentes.
- No hay benchmarks publicados que permitan estimar su rendimiento frente a alternativas.
- Sesgos lingüísticos y de dominio no documentados; el modelo no incorpora técnicas de alineación.

## Enlaces

- Hugging Face: https://huggingface.co/rubenfb23/bretema-v6-minigolfo-s101
- Implementación y receta: https://github.com/cervanteslabs/parametro-golfo/tree/bfa72738ff4e757014ec9d71cb11e12c90cc5b68/bretema
- Datos y atribuciones: https://github.com/cervanteslabs/parametro-golfo/blob/bfa72738ff4e757014ec9d71cb11e12c90cc5b68/README.md#licencia-y-contribuciones
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
