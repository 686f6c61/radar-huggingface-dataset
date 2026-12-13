# yoon-gu/hf-lang-101-ko-bert-small-wiki-nsmc

## Resumen

hf-lang-101-ko-bert-small-wiki-nsmc es un modelo BERT pequeño en coreano entrenado desde cero por el usuario yoon-gu como material didáctico para el capítulo 11 del libro "Hugging Face로 시작하는 언어모델" (edición de modelos de decisión). No es un modelo orientado a producción: el propio autor lo describe como un modelo de práctica con rendimiento bajo, pensado para ilustrar el proceso completo de preentrenamiento de un transformer tipo encoder en coreano.

Arquitectura BERT de 4 capas, dimensión oculta 256, 4 cabezas de atención y aproximadamente 11,48 millones de parámetros, con una longitud máxima de secuencia de 128 tokens. Utiliza el tokenizador de klue/bert-base con un vocabulario de 32.000 piezas y se entrenó con objetivo de modelado de lenguaje enmascarado (MLM) sobre texto de Wikipedia en coreano y reseñas de Naver (NSMC).

Su relevancia es exclusivamente educativa: sirve como ejemplo reproducible de un pipeline de preentrenamiento MLM de bajo coste (unos 24 minutos en una GPU T4) y como punto de partida para experimentos de ajuste fino en tareas coreanas sencillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), 4 capas, hidden 256, 4 cabezas de atencion |
| Parametros totales | 11.483.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (no se publican variantes cuantizadas) |
| Idiomas soportados | coreano (ko) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

Se trata de un transformer encoder de tipo BERT con 4 capas, dimensión oculta de 256 y 4 cabezas de atención, lo que da un total de 11,48 millones de parámetros. Usa el tokenizador de klue/bert-base (vocabulario de 32.000 tokens) y una longitud máxima de secuencia de 128 tokens. El objetivo de entrenamiento es MLM (masked language modeling), es decir, predicción de tokens enmascarados.

El corpus de preentrenamiento combina 500.000 párrafos de Wikipedia en coreano (wikimedia/wikipedia, versión 20231101.ko) y 145.466 reseñas de entrenamiento del conjunto NSMC (Naver Movie Sentiment), sin usar sus etiquetas de sentimiento y excluyendo las reseñas de test. El entrenamiento se realizó durante 2 épocas, con batch de 32 y learning rate 5e-4, en una GPU T4 durante aproximadamente 24 minutos. La pérdida MLM reportada sobre párrafos de test de Wikipedia es de 3,03. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Relleno de máscaras (fill-mask) en coreano: predice el token enmascarado en una frase.
- Extracción de representaciones contextuales de tokens para texto coreano (uso como encoder base).
- Punto de partida para ajuste fino en tareas de clasificación, NER o similitud de frases en coreano.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- Capacidad multilingüe limitada al coreano; el tokenizador es de klue/bert-base pero el modelo solo se entrenó con texto coreano.
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Docencia y reproducción de pipelines de preentrenamiento: sirve para mostrar paso a paso cómo se entrena un BERT pequeño desde cero con transformers, incluyendo tokenización, MLM y evaluación de pérdida.
- Experimentos de fill-mask en coreano: completar palabras enmascaradas en frases cortas para ilustrar el comportamiento de un modelo MLM de baja capacidad.
- Base para ajuste fino en clasificación de reseñas: aunque no se usaron las etiquetas NSMC, el modelo ha visto ese dominio y puede ajustarse para sentiment analysis con pocos recursos.
- Extracción de embeddings para búsqueda semántica ligera en coreano: al ser un encoder de 11M de parámetros, cabe en CPU y puede generar representaciones de frases cortas para prototipos.
- Pruebas de integración con la librería transformers: útil como modelo de juguete para validar pipelines, endpoints compatibles y flujos de despliegue sin coste de GPU.
- Comparación didáctica de arquitecturas: permite contrastar un BERT de 4 capas y 256 de dimensión oculta frente a modelos base como klue/bert-base para explicar el efecto del tamaño y los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de evaluación es la pérdida MLM sobre párrafos de test de Wikipedia: 3,03.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (11,5M de parámetros ocupan unos 46 MB de pesos); en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problema. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las generaciones recientes y en muchas integradas.
- Opciones de despliegue: transformers (pipeline fill-mask), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se publican pesos en ese formato. También es compatible con endpoints de inferencia estándar de Hugging Face.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, la inferencia en CPU es del orden de milisegundos por secuencia de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf-lang-101-ko-bert-small-wiki-nsmc | 11,48 M | 128 | ko | CC BY-SA 4.0 | Hugging Face |
| klue/bert-base | 110 M aprox. | 512 | ko | CC BY-SA 4.0 (según model card) | Hugging Face |
| monologg/kobert | 92 M aprox. | 512 | ko | Apache 2.0 (según model card) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a tamaño, contexto y licencia.

## Limitaciones y advertencias

- Modelo de práctica con rendimiento bajo, según declara el propio autor; no apto para producción.
- Ventana de contexto muy corta (128 tokens), insuficiente para documentos o conversaciones largas.
- Entrenado solo con coreano; no generaliza a otros idiomas.
- Riesgo elevado de alucinación y predicciones poco fiables en fill-mask fuera de los dominios vistos (Wikipedia y reseñas de cine).
- Posibles sesgos heredados de Wikipedia y de las reseñas NSMC (dominio cinematográfico, sesgo de género y temas enciclopédicos).
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para productos propietarios.
- No se publican pesos en formatos cuantizados ni variantes GGUF; el despliegue fuera de transformers requiere conversión manual.
- No hay datos de evaluación más allá de la pérdida MLM, por lo que no se puede estimar su calidad en tareas downstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoon-gu/hf-lang-101-ko-bert-small-wiki-nsmc
- Repositorio de código del libro: https://github.com/yoon-gu/hf-lang-101
- Notebook de preentrenamiento: https://github.com/yoon-gu/hf-lang-101 (carpeta decision/11_ko_bert_pretrain)
- Tokenizador base klue/bert-base: https://huggingface.co/klue/bert-base
- Dataset Wikipedia coreano: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset NSMC: no disponible enlace directo en la informacion proporcionada
