# RanaGaber/back-ged-syntax-binary-qalb14-15

## Resumen

Back-GED Syntax Binary (checkpoint `qalb14-15`) es un modelo de clasificación de tokens basado en BERT entrenado para detectar, palabra a palabra, errores gramaticales probables en texto árabe ya corregido. Lo desarrolla la usuaria de Hugging Face RanaGaber como parte del proyecto Back-GED (grammatical-error-detection en árabe) y se apoya en el encoder `CAMeL-Lab/bert-base-arabic-camelbert-msa` de CAMeL Lab (Universidad de Nueva York en Abu Dabi), un BERT base preentrenado sobre árabe estándar moderno.

El modelo no genera texto: etiqueta cada token con una de dos clases (I, UC) según el tipo de error que un estudiante podría cometer en esa posición, incorporando rasgos sintácticos del análisis morfosintáctico de CamelParser como embeddings adicionales sumados a los del token. Con 108,6 millones de parámetros y un repositorio de 0,4 GB, es un modelo pequeño y desplegable en CPU, orientado a investigación en corrección gramatical de árabe como lengua extranjera y a sistemas de retroalimentación lingüística.

Su relevancia es de nicho pero específica: cubre una tarea poco atendida (predicción de errores de aprendices de árabe sobre texto correcto) con una arquitectura ligera y un pipeline estándar de `token-classification` en Transformers, lo que facilita su integración en herramientas educativas o de evaluación de redacción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer) con tablas de embedding adicionales para 14 rasgos sintacticos de CamelParser |
| Parametros totales | 108.621.314 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del BERT base, sin especificar en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,4 GB) |
| Modelo base | CAMeL-Lab/bert-base-arabic-camelbert-msa |
| Tarea / pipeline | token-classification |
| Etiquetas | I, UC (granularidad binary, 2 clases) |
| Codigo personalizado | si (`trust_remote_code=True` requerido) |
| Descargas / likes | 33 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de `bert-base-arabic-camelbert-msa`: un transformer encoder de tipo BERT base (12 capas, dimensión oculta 768, 12 cabezas de atención), preentrenado por CAMeL Lab sobre árabe estándar moderno. Sobre esa base se añade una cabeza de clasificación de tokens y, de forma destacable, 14 tablas de embedding adicionales —una por cada rasgo sintáctico— cuyos vectores se suman a los embeddings de token antes de entrar en el encoder. Los rasgos provienen de CamelParser: DEPREL, POS, PER, GEN, NUM, STT, CAS, ASP, VOX, MOD, PRC0, HEAD_POS, HEAD_REL y HEAD_DIST.

La tarea entrenada es la predicción, para cada palabra de un texto árabe ya corregido, de si un aprendiz probablemente fallaría en esa palabra y de qué modo, con etiquetas ARETA en granularidad binaria (I, UC). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se empleó ajuste fino supervisado con datos anotados de errores de aprendices. Tampoco se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa. El sufijo `qalb14-15` sugiere un checkpoint intermedio de una serie de experimentos, pero no se especifica su significado.

## Capacidades

- Clasificación de tokens (token-classification) sobre texto árabe: asigna una etiqueta (I o UC) a cada palabra.
- Detección de errores gramaticales probables en texto corregido (tarea Back-GED), orientada a predecir dónde fallaría un aprendiz.
- Incorporación de rasgos sintácticos externos (POS, DEPREL, caso, género, número, etc.) como embeddings adicionales, lo que permite condicionar la predicción en la estructura sintáctica de la oración.
- Pipeline estándar de Hugging Face `transformers` con `AutoModelForTokenClassification` y `AutoTokenizer`, con soporte de `trust_remote_code`.
- No es un modelo generativo: no produce texto, no hace razonamiento de múltiples pasos, no soporta tool calling ni function calling, y no tiene capacidades multimodales ni de visión o audio.
- Capacidad multilingüe limitada al árabe estándar moderno (idioma `ar`).

## Casos de uso

- Corrección asistida de redacciones de aprendices de árabe: el modelo señala palabra a palabra las posiciones donde un estudiante probablemente cometería un error gramatical, permitiendo generar retroalimentación localizada en lugar de una corrección global.
- Plataformas de aprendizaje de árabe como lengua extranjera: integrar la salida de token-classification en un panel que resalte palabras de riesgo en el texto de un alumno, con explicaciones apoyadas en los rasgos sintácticos (caso, concordancia, dependencias) que el modelo consume.
- Evaluación automática de ejercicios de gramática: dado un texto corregido de referencia, el modelo predice qué palabras son propensas a error y con qué etiqueta, útil para construir ítems de evaluación o para priorizar qué puntos explicar en clase.
- Investigación en adquisición de segundas lenguas: el modelo sirve como línea base cuantitativa para estudiar patrones de error de aprendices de árabe a nivel de palabra, con la ventaja de ser pequeño y reproducible.
- Análisis de corpus de redacciones: procesar lotes de textos corregidos con el pipeline de token-classification para obtener estadísticas de riesgo de error por posición y rasgo sintáctico, sin necesidad de GPU.
- Sistemas de ayuda a la escritura en árabe: como componente de un corrector que, además de detectar errores reales, anticipa errores probables y sugiere precauciones al redactar.
- Prototipado rápido en entornos con recursos limitados: al ser un BERT base de ~109 M de parámetros y 0,4 GB, se puede desplegar en CPU o en una GPU de consumo para experimentos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,43 GB solo para los pesos (108,6 M de parámetros), más overhead de activaciones; en fp16/bf16 bajaría a unos 0,22 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso modelos antiguos con 4 GB), GTX 1650 o superiores, y en GPUs integradas para lotes pequeños.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification` y `trust_remote_code=True`; exportación a ONNX o TorchScript posible; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no son aplicables o no están verificados para este modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia en GPU de consumo debería ser de milisegundos por secuencia corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RanaGaber/back-ged-syntax-binary-qalb14-15 | 108,6 M | no disponible | Token classification (GED árabe) | no disponible | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-msa | ~110 M (BERT base) | 512 (típico BERT) | Encoder base árabe (MLM) | no disponible en esta ficha | Hugging Face |
| Modelos GED árabe basados en AraBERT | ~110 M (BERT base) | 512 (típico BERT) | Detección de errores gramaticales | varía | Hugging Face / literatura |

La comparativa con alternativas específicas de GED árabe no está disponible en la información proporcionada; el modelo base CAMeL-BERT MSA es el referente directo por arquitectura y dominio.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que contactar con el autor antes de usarlo en producción.
- Modelo de nicho con 33 descargas y 0 likes: no hay validación comunitaria ni benchmarks publicados que respalden su calidad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar el código antes de desplegarlo.
- Entrenado solo para árabe estándar moderno; no cubre dialectos árabes ni otros idiomas.
- No es generativo: no puede explicar sus predicciones ni generar correcciones; solo etiqueta tokens.
- La salida es probabilística y puede producir falsos positivos o negativos; no debe usarse como única fuente de verdad en evaluación académica.
- Depende de rasgos sintácticos de CamelParser en la entrada; si el pipeline de rasgos no está disponible o difiere del usado en entrenamiento, el rendimiento puede degradarse.
- El sufijo `qalb14-15` sugiere un checkpoint intermedio; no se documenta si es la versión final recomendada.
- Riesgo de sesgo hacia el corpus de aprendices con el que se entrenó; no se detalla su composición ni su tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RanaGaber/back-ged-syntax-binary-qalb14-15
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-msa
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
