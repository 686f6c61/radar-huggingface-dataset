# simon-clmtd/neural-transducer-inflection

## Resumen

Neural transducer inflection es un conjunto de modelos de transducción de cadenas neuronales especializados en generación de inflexión morfológica. Lo desarrolla simon-clmtd y se publica bajo el identificador simon-clmtd/neural-transducer-inflection en Hugging Face. El problema que resuelve es concreto: dado un lema y un conjunto de rasgos morfológicos (por ejemplo, tiempo, persona, número o caso), generar la forma flexionada correcta. Es una tarea clásica en procesamiento de lenguas morfológicamente ricas y un componente habitual en pipelines de análisis y generación morfológica.

El repositorio no contiene un único modelo, sino ocho bundles independientes que cubren cuatro idiomas (inglés, alemán, francés e italiano) con dos regímenes de datos cada uno: 100 y 1.000 ejemplos de entrenamiento. Esta separación permite evaluar el comportamiento en escenarios de pocos datos (low-resource) frente a un régimen algo más holgado. La arquitectura es un transductor de cadenas neuronal basado en transiciones, siguiendo el trabajo de Makarov y Clematide (2020), con un encoder BiLSTM de una capa y un decoder LSTM de una capa, ambos con dimensión oculta 200.

El modelo se entrena con imitation learning sobre el benchmark CoNLL-SIGMORPHON 2017 Shared Task 1, lo que lo vincula directamente a una evaluación estándar de la comunidad. Es relevante para investigadores que trabajan en morfología computacional, para el desarrollo de correctores y generadores morfológicos en lenguas europeas y como referencia reproducible de un transductor neuronal clásico en una época dominada por los modelos generativos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor de cadenas neuronal basado en transiciones (transition-based neural string transducer) |
| Parametros totales | no disponible (el repositorio no publica el recuento; el tamaño del repo es de 0,1 GB para los ocho bundles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de transducción a nivel de carácter, no de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, fr, it |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | PyTorch state dict (`best.model`), acompanado de `best.model.json`, `vocabulary.pkl`, `sed.pkl` y `bundle_manifest.json` |

## Arquitectura y entrenamiento

El modelo es un transductor de cadenas neuronal basado en transiciones, según la formulación de Makarov y Clematide (2020). El encoder es una BiLSTM de una sola capa con dimensión oculta 200 y dropout de salida bloqueado de 0,3; el decoder es una LSTM de una sola capa con dimensión oculta 200. El entrenamiento usa el optimizador AdamW con tasa de aprendizaje 0,001 y un scheduler ReduceLROnPlateau, con semilla fija 42 para reproducibilidad. Cada bundle incluye además parámetros de Stochastic Edit Distance (`sed.pkl` y su metadata), que forman parte del mecanismo de transducción.

El entrenamiento se realiza con imitation learning sobre el benchmark CoNLL-SIGMORPHON 2017 Shared Task 1. El repositorio separa explícitamente dos regímenes de datos por idioma (100 y 1.000 ejemplos), lo que permite estudiar la degradación del rendimiento en escenarios de pocos datos. Los vocabularios de caracteres y rasgos provienen de UniMorph, y cada bundle incorpora un `bundle_manifest.json` con hashes de verificación y puntuaciones de precisión de benchmark. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de la referencia al shared task.

## Capacidades

- Generación de formas flexionadas a partir de un lema y un conjunto de rasgos morfológicos (tiempo, persona, número, caso, género, etc.).
- Cobertura de cuatro lenguas: inglés, alemán, francés e italiano.
- Dos regímenes de datos por lengua: 100 y 1.000 ejemplos, útiles para evaluar generalización con pocos datos.
- Transducción a nivel de carácter, adecuada para lenguas con alternancias morfofonológicas.
- Reproducibilidad garantizada por semilla fija y manifiestos con hashes de verificación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada a los cuatro idiomas indicados; no cubre otras lenguas.

## Casos de uso

- Generación morfológica en pipelines de PLN: dado un lema y una etiqueta UniMorph, el modelo produce la forma superficial correcta, integrándose como módulo en analizadores y generadores morfológicos.
- Corrección y enriquecimiento de léxicos: generar formas flexionadas faltantes en diccionarios o bases de datos léxicas para inglés, alemán, francés e italiano.
- Sistemas de traducción automática con lenguas ricas en morfología: el generador morfológico puede posprocesar salidas para restaurar flexiones correctas en la lengua destino.
- Investigación en escenarios low-resource: los bundles de 100 ejemplos permiten estudiar la curva de aprendizaje y comparar estrategias de aumento de datos.
- Enseñanza de lenguas asistida por ordenador: generación de paradigmas verbales y nominales para ejercicios y materiales didácticos.
- Evaluación reproducible de transductores neuronales: el repositorio sirve como referencia para comparar arquitecturas de transducción en CoNLL-SIGMORPHON 2017 Shared Task 1.
- Normalización y lematización inversa: dado un token flexionado, combinado con un analizador, permite validar o generar alternativas morfológicas coherentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona puntuaciones de precisión de benchmark en los ficheros `bundle_manifest.json` de cada bundle, pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con dimensión oculta 200 en encoder y decoder y pesos en formato PyTorch state dict, cada bundle cabe holgadamente en cualquier GPU consumer; el tamaño total del repositorio es de 0,1 GB para los ocho bundles.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060 o superior resulta más que adecuada. Para servir varios bundles en paralelo, una GPU de 8-16 GB es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: el paquete `trans` (neural_transducer) es el entorno natural de ejecución; al ser un state dict de PyTorch, requiere cargar el modelo con la implementación correspondiente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje generativos.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, se espera latencia de milisegundos por transducción en CPU y GPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Neural transducer inflection (este modelo) | no disponible | no aplica | cc-by-sa-4.0 | Hugging Face, ocho bundles |
| Makarov & Clematide (2020) transductor original | no disponible | no aplica | no disponible | Publicación académica |
| SIGMORPHON 2017 baseline systems | no disponible | no aplica | no disponible | Repositorios del shared task |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas. La comparación cualitativa se limita a la referencia arquitectónica (Makarov y Clematide, 2020) y a los sistemas del shared task CoNLL-SIGMORPHON 2017.

## Limitaciones y advertencias

- Cobertura lingüística limitada a inglés, alemán, francés e italiano; no se contemplan otras lenguas.
- El modelo está especializado en inflexión morfológica y no es un modelo de lenguaje general: no genera texto libre ni mantiene conversaciones.
- Los bundles de 100 ejemplos pueden presentar un rendimiento notablemente inferior a los de 1.000, especialmente en paradigmas irregulares.
- Riesgo de formas generadas incorrectas en paradigmas con alternancias morfofonológicas complejas o en lemas no vistos durante el entrenamiento.
- La licencia cc-by-sa-4.0 exige atribución y compartir igual: las obras derivadas deben distribuirse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- No se documentan sesgos específicos, pero al entrenarse sobre un shared task concreto puede heredar los sesgos de cobertura del dataset CoNLL-SIGMORPHON 2017.
- No se publican cifras de rendimiento en la información disponible, por lo que la evaluación previa a producción debe realizarse con los manifiestos incluidos en cada bundle.
- El formato de pesos es un state dict de PyTorch que requiere la implementación del paquete `trans`; no hay conversión a GGUF ni a otros formatos de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simon-clmtd/neural-transducer-inflection
- Demo interactiva: https://huggingface.co/spaces/simon-clmtd/morphological-inflection
- Referencia arquitectónica: Makarov & Clematide (2020), transductor de cadenas neuronal basado en transiciones (publicación académica; enlace no disponible en la información proporcionada)
- Benchmark: CoNLL-SIGMORPHON 2017 Shared Task 1 (enlace no disponible en la información proporcionada)
