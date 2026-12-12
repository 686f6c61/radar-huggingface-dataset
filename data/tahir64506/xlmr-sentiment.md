# Tahir64506/xlmr-sentiment

## Resumen

XLM-R sentiment es un modelo de clasificación de sentimiento derivado de XLM-RoBERTa base, ajustado por Tahir64506 (Iqra University, laboratorio NLP Lab OEL) para análisis de opiniones en reseñas de comercio electrónico paquistaní. Resuelve un problema concreto y poco cubierto: la clasificación de sentimiento en texto roman urdu y en texto code-mixed inglés-roman urdu, que domina las reseñas reales de plataformas como Daraz y que los modelos entrenados solo en inglés o solo en urdu nativo manejan mal.

El modelo es un encoder transformer de 278 millones de parámetros con clasificación en tres clases (negativo, neutro, positivo). Se entrenó sobre 20.469 reseñas de Daraz y reporta en su partición de test (semilla 42) una accuracy de 0,8505 y un macro-F1 de 0,7962 para la variante publicada, que es la que se entrenó con normalización ortográfica del roman urdu.

Es relevante ahora por dos motivos: cubre un dominio lingüístico escasamente atendido por los modelos multilingües generalistas, y su tamaño (278 M de parámetros) permite desplegarlo en CPU o en GPU de consumo con latencia baja, lo que lo hace viable para analítica de opiniones a escala en producción. Conviene tener en cuenta que el autor advierte de que la variante sin normalización obtuvo mejores métricas en el informe del proyecto (accuracy 0,8622, macro-F1 0,8093), pero esos pesos no son los publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), cabeza de clasificación de secuencia de 3 clases |
| Parametros totales | 278.045.955 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (XLM-RoBERTa base admite hasta 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantización dinámica estándar de PyTorch y conversión a ONNX, no documentada por el autor) |
| Idiomas soportados | Inglés (en) y urdu (ur), incluido roman urdu y texto code-mixed inglés-roman urdu |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 1,1 GB |
| Tarea | Análisis de sentimiento, 3 clases (negativo, neutro, positivo) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es XLM-RoBERTa base, un transformer encoder con atención bidireccional y tokenizador SentencePiece multilingüe, sobre el que se añade una cabeza lineal de clasificación con tres etiquetas. Al ser un encoder, no genera texto: produce una etiqueta de sentimiento por secuencia de entrada.

El ajuste fino se realizó sobre 20.469 reseñas de Daraz en inglés, roman urdu y mezcla de ambos. La variante publicada se entrenó con normalización ortográfica del roman urdu, de modo que el texto de inferencia debe normalizarse igual para reproducir el comportamiento reportado. La partición de test usó semilla 42. No se documentan en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo técnicas de regularización adicionales más allá del ajuste fino supervisado estándar. Tampoco se indica si se aplicó balanceo de clases, aunque el autor señala explícitamente que la clase neutra es la más débil, lo que sugiere desequilibrio o menor separabilidad de esa categoría.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) sobre texto corto y medio.
- Manejo de roman urdu, la transliteración latina del urdu usada de forma informal en redes y comercio electrónico.
- Manejo de texto code-mixed inglés-roman urdu dentro de la misma frase.
- Procesamiento de reseñas de producto de plataformas de comercio electrónico.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de visión ni audio.
- Capacidad multilingüe limitada a los dos idiomas declarados; el backbone XLM-R tiene cobertura más amplia, pero el ajuste fino solo se validó en inglés y urdu/roman urdu.

## Casos de uso

- Analítica de opiniones en marketplaces paquistaníes: clasificar automáticamente reseñas de Daraz u otras plataformas en negativas, neutras y positivas para alimentar cuadros de mando de satisfacción, aprovechando que el modelo está entrenado específicamente en ese registro lingüístico.
- Monitorización de reputación de vendedores: procesar lotes de reseñas y agregar la proporción de sentimiento negativo por vendedor o categoría de producto para detectar caídas de calidad.
- Enrutado de reclamaciones: usar la etiqueta negativa como señal para derivar reseñas a un equipo de atención al cliente, con el modelo actuando como primer filtro de bajo coste en CPU.
- Análisis de opiniones en redes sociales de Pakistán: clasificar comentarios en roman urdu, un formato que los modelos solo-inglés o solo-urdu nativo tratan deficientemente.
- Investigación académica en PLN de bajo recurso: servir como línea base reproducible para experimentos de sentimiento en roman urdu y code-mixing, dado que el autor publica el código del proyecto.
- Preetiquetado para anotación humana: generar etiquetas automáticas sobre grandes volúmenes de reseñas y reservar la revisión manual para los casos de baja confianza, reduciendo el coste de anotación.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, sobre la partición de test con semilla 42:

| Metrica | Variante publicada (con normalizacion) | Variante no publicada (sin normalizacion) |
|---|---|---|
| Accuracy | 0,8505 | 0,8622 |
| Macro-F1 | 0,7962 | 0,8093 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos de referencia. Las métricas por clase no se detallan, aunque el autor indica que la clase neutra es la más débil y que el rendimiento en roman urdu es inferior al de inglés.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los pesos (278 M de parámetros), más memoria de activaciones y tokenización; en la práctica, menos de 3 GB con lotes pequeños.
- En fp16 o bf16: alrededor de 0,6 GB de pesos, con huella total por debajo de 2 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Funciona en CPU con latencia aceptable para clasificación por lotes; el autor no publica cifras de latencia ni throughput.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, o exportación a TorchScript. No se documenta soporte específico para vLLM, llama.cpp u Ollama, que están orientados a modelos generativos y no a encoders de clasificación.
- Para servir en producción se recomienda un servidor tipo FastAPI con batching dinámico, dado el bajo coste computacional del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| XLM-R sentiment (este modelo) | 278 M | No disponible | en, ur (roman urdu, code-mixed) | CC BY 4.0 | Ajustado a reseñas de Daraz; accuracy 0,8505 y macro-F1 0,7962 en test |
| XLM-RoBERTa base (FacebookAI) | 278 M | 512 tokens | 100 idiomas | MIT | Modelo base sin ajuste de sentimiento; requiere fine-tuning para esta tarea |
| Modelos de sentimiento solo-inglés (p. ej. derivados de RoBERTa) | Variable | Variable | en | Variable | No cubren roman urdu ni code-mixing, por lo que su rendimiento en este dominio sería inferior |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y cobertura lingüística.

## Limitaciones y advertencias

- La clase neutra es la más débil según el propio autor, lo que implica mayor tasa de error en reseñas ambiguas o poco expresivas.
- El rendimiento en roman urdu es inferior al de inglés; conviene validar por idioma antes de desplegar en producción.
- El modelo publicado requiere normalización ortográfica del roman urdu en la entrada; sin ella, el comportamiento puede degradarse respecto a las métricas reportadas.
- Los pesos con mejores métricas del informe (accuracy 0,8622) no están publicados, por lo que no es posible reproducir esos resultados con este repositorio.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas por dominio: el modelo se entrenó solo en reseñas de Daraz y puede generalizar mal a otros dominios o registros.
- Sesgos potenciales derivados del dataset: 20.469 reseñas de una única plataforma y país, sin documentación de balance por categoría, vendedor o género.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar al autor y el repositorio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, sin validación externa ni revisión por pares; tratar las métricas como no replicadas de forma independiente.
- Sin pipeline declarado en Hugging Face, por lo que la integración requiere cargar el modelo manualmente con transformers y especificar la cabeza de clasificación.
- Fecha de creación del repositorio (2026-12-11) posterior a la fecha actual de referencia habitual; verificar la vigencia del artefacto antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tahir64506/xlmr-sentiment
- Código del proyecto: https://github.com/Tahir64506/nlp-review-analyzer
- Proyecto académico: NLP Lab OEL (AIN472-L), Iqra University (sin URL pública disponible)
