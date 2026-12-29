# rubenfb23/bretema-minigolfo-s101

## Resumen

Brétema · Minigolfo · semilla 101 es un modelo de lenguaje de tipo transformer causal con 95.371.953 parámetros, desarrollado por rubenfb23 dentro del proyecto Minigolfo y entrenado desde cero sobre 500 millones de tokens. El modelo está orientado a la investigación sobre predicción de texto y se distribuye en formato safetensors junto con su código de inferencia (con `custom_code` y `trust_remote_code`) y su tokenizador oficial.

El modelo se publica con soporte para cuatro lenguas ibéricas: castellano (es), catalán (ca), gallego (gl) y euskera (eu). Su evaluación se ha realizado con lm-eval 0.4.13 sobre Transformers 4.57.6, con una ventana de 1.000 tokens y prefijo 1. El corte final de entrenamiento es `ck_100`, y los pesos publicados corresponden a la media móvil de cada corte.

Conviene tener presente que la ejecución se ha hecho con una sola semilla y que el modelo carece de ajuste conversacional, por lo que su uso previsto es la puntuación y predicción de secuencias causales en entornos de investigación, no como asistente conversacional en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (código de inferencia propio, etiqueta `custom_code`) |
| Parametros totales | 95.371.953 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto máximo; la evaluación se ha realizado con ventana de 1.000 tokens y prefijo 1 |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors; sin ficheros GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 95.371.953 parámetros entrenado desde cero con 500 millones de tokens, procedentes del conjunto de datos `rubenfb23/parametro-golfo-train`. Los pesos corresponden a la media móvil de cada corte de entrenamiento y el corte final es `ck_100`. Cada carpeta del repositorio incluye el modelo completo en safetensors, el código de inferencia correspondiente y el tokenizador oficial.

La interfaz de inferencia sirve para puntuar secuencias causales sin relleno o con relleno a la derecha, y la evaluación se ejecutó con lm-eval 0.4.13 sobre Transformers 4.57.6, con ventana de 1.000 tokens y prefijo 1. El entrenamiento y la ejecución se han limitado a una sola semilla. No se menciona el uso de RLHF, DPO u otras técnicas de ajuste por preferencias; el modelo carece de ajuste conversacional.

## Capacidades

- Predicción y puntuación de texto causal (cálculo de log-probabilidades de secuencias), con soporte para secuencias sin relleno o con relleno a la derecha.
- Soporte multilingüe limitado a las lenguas declaradas: castellano, catalán, gallego y euskera.
- Ejecución mediante la librería transformers con `trust_remote_code=True` y código de inferencia propio incluido en el repositorio.
- Evaluación reproducible mediante lm-eval 0.4.13 y Transformers 4.57.6.
- No dispone de ajuste conversacional ni de modo de razonamiento explícito documentado.
- No se documentan capacidades de visión, audio, tool calling ni uso como agente.

## Casos de uso

- Investigación en modelado del lenguaje y predicción de texto: el modelo permite calcular log-probabilidades de secuencias causales, lo que lo hace adecuado para estudios de perplejidad, ablaciones de tokenización o análisis de comportamiento lingüístico en las cuatro lenguas soportadas.
- Evaluación comparada de lenguas ibéricas: al cubrir es, ca, gl y eu, sirve para medir y comparar comportamiento del modelo entre lenguas románicas y el euskera en tareas de puntuación de texto.
- Experimentos de entrenamiento reproducible: la publicación de cortes (hasta `ck_100`) con medias móviles de los pesos permite estudiar la evolución del modelo durante el entrenamiento y validar recetas de entrenamiento desde cero.
- Filtrado o scoring de datos: el modelo puede puntuar la probabilidad de frases o documentos en castellano, catalán, gallego y euskera para procesos de limpieza, deduplicación o selección de corpus.
- Investigación sobre la adaptación a euskera y lenguas minoritarias: al estar entrenado en un entorno controlado y de pequeño tamaño (95M de parámetros), es útil para estudios de coste y rendimiento de modelos pequeños en lenguas de baja densidad de recursos.
- Pruebas de integración en pipelines de transformers con código remoto: permite validar el manejo de `custom_code` y despliegue aislado en entornos sin red, útil como banco de pruebas para protocolos de seguro de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 95.371.953 parámetros. En fp32 (4 bytes/parámetro) se situaría en torno a 0,38 GB de pesos; en fp16/bf16 en torno a 0,19 GB. Con activaciones y overhead de transformers, cabe holgadamente en cualquier GPU consumer reciente con 4 GB o más; los datos exactos de VRAM en funcionamiento no están publicados.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 4 GB de VRAM debería ser suficiente; no hay recomendaciones explícitas del autor.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 o superiores, así como en Apple Silicon con memoria unificada. No se publican mediciones concretas.
- Opciones de despliegue: transformers (con `trust_remote_code=True` y código de inferencia propio). No hay indicios de artefactos GGUF para llama.cpp u Ollama, ni de soporte explícito para vLLM o TGI con cuantización.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Brétema · Minigolfo · semilla 101 | 95,4 M | Evaluado con ventana de 1.000 tokens (máximo no disponible) | es, ca, gl, eu | No disponible | Hugging Face, custom_code | Entrenado desde cero con 500 M de tokens; sin ajuste conversacional |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de información suficiente para seleccionar modelos comparables en la ficha |

## Limitaciones y advertencias

- Sesgos conocidos: no hay análisis documentado de sesgos.
- Riesgo de alucinación: al ser un modelo pequeño (95 M de parámetros) y entrenado con 500 millones de tokens, es probable la generación de contenido incoherente o inventado; no dispone de ajuste conversacional ni de técnicas de alineación documentadas.
- Limitaciones de contexto e idioma: la evaluación se ha realizado con una ventana de 1.000 tokens; no se especifica la longitud máxima soportada. Los idiomas soportados se limitan a es, ca, gl y eu. El entrenamiento se hizo con una única semilla, lo que reduce la robustez estadística de las conclusiones.
- Restricciones de licencia para uso comercial: la licencia no está disponible; sin una declaración explícita no se puede asumir uso comercial permitido.
- Caveats para producción: el modelo requiere `trust_remote_code=True`, por lo que el autor recomienda revisar el código de la revisión elegida y ejecutarlo en un entorno aislado sin red. No se han publicado benchmarks oficiales, no cuenta con ajuste conversacional y no se ofrecen artefactos cuantizados.
- Otros: el repositorio indica 0 descargas y 0 likes; el pipeline no está indicado, lo que puede dificultar el descubrimiento y la integración automática.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rubenfb23/bretema-minigolfo-s101
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Implementación y receta: https://github.com/cervanteslabs/parametro-golfo/tree/c24562a64c5444b4e19c710d94b72d32a23df60c/bretema
- Datos y atribuciones: https://github.com/cervanteslabs/parametro-golfo/blob/c24562a64c5444b4e19c710d94b72d32a23df60c/README.md#licencia-y-contribuciones
