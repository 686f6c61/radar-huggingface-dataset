# Noor-Khan/noor-news-small-v1.0

## Resumen

Noor News Small v1.0 es un codificador Transformer entrenado desde cero (inicialización aleatoria, sin pesos preentrenados ni ajuste fino posterior) por Noorullah Zamindar para clasificar titulares y descripciones breves de noticias en inglés entre 42 categorías editoriales de HuffPost. El modelo tiene 27.988.394 parámetros y un vocabulario de 30.000 tokens construido exclusivamente a partir de su propio conjunto de entrenamiento.

Se trata de un modelo pequeño y experimental cuya relevancia es metodológica: documenta de forma transparente el proceso completo de entrenamiento desde cero sobre un dataset público (News Category Dataset v3), con métricas de test reservadas para una única evaluación. Su rendimiento real es modesto (exactitud de 0,6255 y macro-F1 de 0,5200 en test), muy lejos de los modelos preentrenados de tamaño comparable, y el propio autor advierte explícitamente de que no debe usarse para decisiones editoriales, moderación, ranking o recomendación.

El modelo se distribuye en formato safetensors, con licencia MIT, y admite únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-norm, 6 bloques, d_model 448, 7 cabezas de atención, MLP 1792, posiciones aprendidas, pooling con etiqueta cls |
| Parametros totales | 27.988.394 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens (incluyendo etiqueta cls) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Transformer encoder de 6 bloques con normalización previa, anchura d_model = 448, 7 cabezas de atención, capa MLP de 1792 unidades, posiciones aprendidas y clasificación mediante pooling con token cls. El tokenizador es una expresión regular documentada sobre texto en minúsculas, con vocabulario de 30.000 palabras construido solo con el split de entrenamiento, truncado a 96 tokens y con padding enmascarado en la atención mediante padding dinámico por lote.

El entrenamiento se realizó con AdamW, tasa de aprendizaje 0,0004 con warmup y decaimiento coseno, lote de 128, hasta 10 épocas con parada temprana (paciencia 3) monitorizando macro-F1 de validación, pesos de clase por frecuencia inversa con raíz cuadrada, label smoothing de 0,1, token dropout de 0,05, precisión mixta, recorte de gradiente en 1,0 y semilla 42. El mejor checkpoint (época 3 de 6) se obtuvo en 832,4 segundos sobre una Tesla T4. No hubo RLHF ni DPO. Los datos proceden del News Category Dataset v3 (Rishabh Misra, arXiv:2209.11429, CC BY 4.0): titulares y descripciones breves de HuffPost de 2012 a 2022 en 42 categorías. Tras eliminar 494 duplicados exactos, se hizo un split estratificado determinista 80/10/10 con semilla 42 (167.214 de entrenamiento, 20.907 de validación y 20.907 de test).

## Capacidades

- Clasificación de titulares y descripciones breves de noticias en inglés en una de 42 categorías editoriales de HuffPost.
- Entrada compuesta de titular más descripción corta, con truncado a 96 tokens.
- Clasificación multietiqueta no: asigna una única categoría por ejemplo.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling ni uso como agente.
- Capacidad multilingüe limitada al inglés; cualquier otro idioma degrada el rendimiento.

## Casos de uso

- Etiquetado exploratorio de corpus de noticias: útil para prototipar rápidamente esquemas de clasificación sobre titulares de estilo HuffPost y detectar solapamientos entre categorías antes de diseñar una taxonomía propia.
- Investigación educativa sobre entrenamiento desde cero: sirve como caso reproducible y documentado (tokenizador, hiperparámetros, splits y métricas) para estudiar cómo se comporta un Transformer encoder pequeño sin preentrenamiento.
- Filtrado de duplicados y preclasificación en pipelines de datos: con un modelo de 28 millones de parámetros, la inferencia es barata y puede aplicarse a millones de titulares para agrupar por sección antes de un modelo mayor.
- Análisis de taxonomías editoriales: el autor proporciona la matriz de confusión y F1 por clase para estudiar qué categorías se confunden entre sí (por ejemplo, ARTS y ARTS & CULTURE, o PARENTING y PARENTS) y revisar el diseño de una taxonomía.
- Evaluación comparativa de baselines: como referencia de lo que consigue un encoder pequeño sin preentrenamiento frente a modelos preentrenados en la misma tarea, útil para justificar presupuestos de entrenamiento.
- Experimentación docente con tokenizadores de vocabulario cerrado: el truncado a 96 tokens y el token de desconocido para palabras no vistas permiten explicar conceptos de vocabulario, truncado y sensibilidad a la cobertura léxica.

## Benchmarks y rendimiento

Resultados en test reservado, usado una única vez (según el autor):

| Métrica | Valor |
|---|---|
| Exactitud en test | 0,6255 |
| Macro-F1 en test | 0,5200 |
| Exactitud / macro-F1 en validación | 0,6253 / 0,5218 |
| Mejor época | 3 de 6 ejecutadas (máximo 10, parada temprana) |
| Tiempo de entrenamiento | 832,4 s en Tesla T4 |

F1 por clase (extracto de las categorías con mayor soporte):

| Clase | Precisión | Recuerdo | F1 | Soporte en test |
|---|---:|---:|---:|---:|
| POLITICS | 0,8418 | 0,7195 | 0,7759 | 3.558 |
| WELLNESS | 0,7028 | 0,7291 | 0,7157 | 1.794 |
| ENTERTAINMENT | 0,7416 | 0,6647 | 0,7011 | 1.736 |
| STYLE & BEAUTY | 0,8266 | 0,8419 | 0,8342 | 968 |
| TRAVEL | 0,7121 | 0,8020 | 0,7544 | 990 |
| WEDDINGS | 0,7217 | 0,8740 | 0,7906 | 365 |
| DIVORCE | 0,8483 | 0,7193 | 0,7785 | 342 |
| U.S. NEWS | 0,3500 | 0,1522 | 0,2121 | 138 |
| EDUCATION | 0,2975 | 0,3564 | 0,3243 | 101 |
| CULTURE & ARTS | 0,3484 | 0,5047 | 0,4122 | 107 |

El autor advierte de que la exactitud global resulta engañosa porque POLITICS y WELLNESS son mucho más frecuentes que EDUCATION o CULTURE & ARTS, y que la lectura honesta es macro-F1 y la tabla por clase. No se publica comparativa directa con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB con pesos fp32 (el repositorio ocupa aproximadamente 0,1 GB); en fp16 rondaría decenas de megabytes.
- Cabe en cualquier GPU de consumo, incluida la GPU integrada de un portátil moderno o incluso ejecución en CPU; una Tesla T4 fue suficiente para entrenarlo en poco más de 13 minutos.
- GPU recomendadas: no se requiere GPU dedicada; cualquier A100, H100, RTX 4090, RTX serie 30/20, T4 o incluso CPU moderna son suficientes.
- Opciones de despliegue: PyTorch nativo, exportación a ONNX o TorchScript, vLLM/TGI no aportan ventajas por el tamaño reducido; llama.cpp y Ollama no aplican salvo conversión a GGUF.
- Latencia y throughput estimados: no disponibles de forma oficial; con 28 millones de parámetros y secuencias de 96 tokens la inferencia es del orden de milisegundos por lote en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Noor News Small v1.0 | 27,99 M | 96 tokens | MIT | Hugging Face |
| DistilBERT base (arquitectura comparable para clasificación) | ~66 M | 512 tokens | Apache 2.0 | Hugging Face |
| BERT base | ~110 M | 512 tokens | Apache 2.0 | Hugging Face |
| Modelos "Tiny" del mismo autor (Noor Emotion Tiny v1.0) | ~4,5 veces menor que Noor News Small | no disponible | no disponible | Hugging Face |

El punto diferenciador de Noor News Small es que se entrenó desde cero, sin preentrenamiento, lo que explica la brecha previsible de rendimiento frente a encoders preentrenados de tamaño similar. No se dispone de resultados de benchmarks comparativos directos en la documentación proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que no es una herramienta editorial y que no debe usarse para publicación real, moderación, ranking, recomendación ni decisiones consecuentes.
- Rendimiento modesto: exactitud 0,6255 y macro-F1 0,5200; categorías como U.S. NEWS (F1 0,2121) o GOOD NEWS (F1 0,2996) presentan un rendimiento muy bajo.
- La taxonomía de HuffPost contiene categorías solapadas (ARTS frente a ARTS & CULTURE, PARENTING frente a PARENTS, STYLE frente a STYLE & BEAUTY, WORLDPOST frente a THE WORLDPOST) que generan confusión estructural incluso en etiquetado humano.
- Split aleatorio, no temporal: la métrica de test mide titulares de la misma época y no generaliza a noticias posteriores a 2022 ni a noticias de última hora.
- Entrenado solo con datos de un medio estadounidense (HuffPost, 2012-2022); el rendimiento será peor en otros medios, otras variedades de inglés, artículos completos y cualquier idioma distinto del inglés.
- Ventana de 96 tokens: insuficiente para clasificar artículos completos o descripciones largas; el truncado descarta información.
- Vocabulario cerrado de 30.000 palabras construido solo con el split de entrenamiento: cualquier palabra fuera de ese vocabulario se mapea a etiqueta de desconocido, penalizando vocabulario especializado, nombres propios y neologismos.
- Riesgo de alucinación bajo en sentido generativo, pero alto riesgo de error de etiquetado en categorías minoritarias o ambiguas.
- Sesgos derivados del corpus: la sobrerrepresentación de POLITICS y WELLNESS y la infrarrepresentación de EDUCATION o CULTURE & ARTS condicionan las predicciones.
- Licencia MIT en el modelo, pero los datos originales tienen licencia CC BY 4.0 y proceden de HuffPost; conviene revisar atribución y condiciones de uso de los datos antes de aplicaciones comerciales.
- Repositorio con cero descargas y cero "likes"; no hay evidencia de uso en producción ni de mantenimiento más allá de la creación en diciembre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/Noor-Khan/noor-news-small-v1.0
- Paper citado del dataset: https://arxiv.org/abs/2209.11429
- Resultados de búsqueda web no relacionados con el modelo (canción "Noor", Noor Education, canal de YouTube de Noor) y por tanto no incluidos.
