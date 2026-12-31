# rubenfb23/bretema-v8c-minigolfo-s101

## Resumen

Brétema v8c · Minigolfo · semilla 101 es un modelo de lenguaje causal de tipo transformer y arquitectura de mezcla de expertos (MoE) desarrollado por rubenfb23 (proyecto cerebro/parametro-golfo, cervanteslabs). El modelo tiene 169.157.796 parámetros neuronales y 134.217.728 celdas discretas, y se ha entrenado desde cero con 500 millones de predicciones sobre 500.000 filas en orden, sin repeticiones.

La arquitectura consta de 16 capas de ancho 640 con diferencias causales por canal, una mezcla de expertos que selecciona dos de doce redes por token, memoria de entrada de dos tablas por pareja de tokens y recuperación de contexto anterior. Está orientado a investigación sobre predicción de texto en euskera, catalán, gallego y castellano (es, ca, gl, eu), y carece de ajuste conversacional.

Es relevante ahora porque publica la receta completa (código, tokenizador, datos y evaluación con lm-eval 0.4.13 sobre ventana de 1.000 tokens) y porque los pesos usan media móvil en los cinco cortes, lo que permite reproducir el entrenamiento. El repositorio ocupa 6,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MoE), 16 capas de ancho 640, diferencias causales por canal |
| Parametros totales | 169.157.796 parametros neuronales y 134.217.728 celdas discretas |
| Parametros activos | no disponible (la mezcla selecciona 2 de 12 redes por token) |
| Longitud de contexto | no disponible (la evaluacion usa ventana de 1.000 tokens con prefijo 1) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 16 capas y ancho 640 con diferencias causales por canal. Incorpora una mezcla de expertos que activa 2 de 12 redes por token. La memoria de entrada representa cada pareja de tokens mediante dos índices, uno por tabla, y la recuperación integra el contexto anterior. Cuatro tablas de transiciones de 3, 5, 8 y 12 tokens se ajustan por lote y se congelan en cada corte. El entrenamiento pondera progresivamente las fuentes y utiliza una sola semilla.

Se entrenó desde cero con 500 millones de predicciones usando las primeras 500.000 filas del dataset `rubenfb23/parametro-golfo-train` en orden y sin filas repetidas. Las fuentes del corpus son FineWeb-2 (ODC-BY) y FineWiki (CC BY-SA 4.0 y GFDL para Wiki). Los cinco cortes usan la media móvil de pesos; el corte final es `ck_100`. No se menciona RLHF ni DPO. La evaluación emplea lm-eval 0.4.13, Transformers 4.57.6, ventana de 1.000 tokens y prefijo 1.

## Capacidades

- Predicción y puntuación de secuencias causales, sin relleno o con relleno a la derecha.
- Generación de texto autorregresiva a partir del contexto anterior.
- Recuperación de contexto previo mediante las tablas de memoria y transiciones (3, 5, 8 y 12 tokens).
- Mezcla de expertos con selección de 2 de 12 redes por token.
- Multilingüismo limitado a es, ca, gl, eu.
- Soporte de código personalizado (`custom_code`) para carga con `trust_remote_code=True`.
- No incluye ajuste conversacional ni tool calling/function calling documentado.

## Casos de uso

- Investigación en predicción de texto: el modelo puntúa secuencias causales con la interfaz de `lm-eval` y permite medir el efecto de las tablas de transiciones y la mezcla de expertos.
- Estudio de memorización y reproducción: las tablas de memoria pueden favorecer la reproducción de continuaciones del corpus, útil para analizar fugas de datos de entrenamiento.
- Experimentación con arquitecturas MoE pequeñas: con 169 M de parámetros y 2 de 12 expertos activos, sirve como banco de pruebas para comparar estrategias de enrutado en un entorno controlado.
- Evaluación multilingüe en lenguas peninsulares: cubre es, ca, gl y eu en un único modelo, adecuado para estudios comparativos de perplejidad entre lenguas.
- Reproducción de entrenamiento: al publicar datos, tokenizador, código y los cinco cortes con media móvil, permite replicar la receta con una sola semilla.
- Análisis de diferencias causales por canal: la arquitectura incorpora diferencias causales por canal, lo que permite estudiar su contribución en tareas de predicción.
- No es adecuado para atención al cliente, generación de código en producción ni agentes, al carecer de ajuste conversacional y de datos de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica la configuración de evaluación (lm-eval 0.4.13, Transformers 4.57.6, ventana de 1.000 tokens, prefijo 1) sin cifras.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; con 169 M de parámetros neuronales, en fp16 el peso ocuparía aproximadamente 0,34 GB, en int8 unos 0,17 GB y en int4 unos 0,09 GB (estimación orientativa, no publicada).
- GPU recomendadas: no disponible; por tamaño, cabría en GPU de consumo como RTX 4090, aunque el repo de 6,1 GB puede incluir varios cortes y el código de inferencia.
- Cabe en GPU de consumo: sí, por el número de parámetros; no se especifica VRAM real en ejecución.
- Opciones de despliegue: Transformers con `trust_remote_code=True` en entorno aislado; vLLM, llama.cpp, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brétema v8c · Minigolfo · s101 | 169.157.796 neuronales + 134.217.728 celdas discretas | no disponible (eval. 1.000 tokens) | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: el modelo no tiene ajuste conversacional y está destinado a investigación sobre predicción de texto.
- Riesgo de memorización: las tablas de memoria pueden favorecer la reproducción de continuaciones del corpus de entrenamiento.
- Contexto e idioma: la evaluación usa ventana de 1.000 tokens; solo se declaran es, ca, gl y eu.
- Licencia: no disponible; hay que consultar las atribuciones de FineWeb-2 (ODC-BY) y FineWiki (CC BY-SA 4.0 y GFDL) en el repositorio de datos.
- Código personalizado: requiere `trust_remote_code=True`; la model card recomienda revisar el código de la revisión y ejecutar en un entorno aislado sin red.
- Entrenamiento con una sola semilla y 500.000 filas, lo que limita la generalización y la robustez de las conclusiones.
- Repositorio de 6,1 GB y sin registros de descargas ni likes en la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/rubenfb23/bretema-v8c-minigolfo-s101
- Implementación y receta: https://github.com/cervanteslabs/parametro-golfo/tree/671ccd1bd0a35a182a0495b336d31dc11eaa8dab/bretema
- Datos y atribuciones: https://github.com/cervanteslabs/parametro-golfo/blob/671ccd1bd0a35a182a0495b336d31dc11eaa8dab/README.md#licencia-y-contribuciones
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
