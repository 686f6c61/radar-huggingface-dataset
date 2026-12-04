# PhongTuThe/phobert-financial-sentiment

## Resumen

PhoBERT-financial-sentiment es un modelo de clasificación de texto en vietnamita especializado en el análisis de sentimiento de contenido financiero. Lo desarrolla PhongTuThe como un fine-tuning del modelo base `vinai/phobert-base`, la arquitectura RoBERTa adaptada al vietnamita desarrollada por VinAI Research. El modelo resuelve un problema concreto: clasificar textos financieros en vietnamita en tres categorías de sentimiento (negativo, neutro y positivo), una tarea relevante para el análisis de noticias económicas, opiniones de inversores y comunicación corporativa.

El modelo se presenta como parte de un experimento de aumento de datos mediante traducción: se ha entrenado sobre la partición de entrenamiento en vietnamita del dataset bilingüe `PhongTuThe/bilingual-financial-sentiment`, que fue generada mediante traducción automática con un LLM. El autor documenta de forma explícita el control de fuga de datos (leakage), separando entrenamiento, validación y test con hashes SHA-256 verificables.

Con 135 millones de parámetros y un tamaño de repositorio de 0,5 GB, es un modelo compacto, adecuado para despliegue en producción con requisitos de hardware modestos. Su licencia MIT facilita el uso comercial, aunque su alcance lingüístico se limita exclusivamente al vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder), base `vinai/phobert-base` |
| Parametros totales | 135.000.579 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (PhoBERT-base emplea 256 tokens de posiciones, aunque no se confirma en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `vinai/phobert-base`, un transformer encoder basado en RoBERTa entrenado especificamente para vietnamita. Sobre esa base se ha realizado un ajuste supervisado para clasificacion de sentimiento con tres etiquetas: `0: negative`, `1: neutral`, `2: positive`.

El entrenamiento utilizo exclusivamente la particion `train` del dataset `PhongTuThe/bilingual-financial-sentiment` (revision `e83c3315ce0053491e4a1e35d989cc0505828f32`), compuesta por 3842 ejemplos. La seleccion del mejor checkpoint se hizo sobre la particion `validation` (479 ejemplos) mediante macro-F1, mientras que la particion `test` se mantuvo reservada y nunca se cargo durante el entrenamiento ni la seleccion. El preprocesamiento incluye segmentacion de palabras con `pyvi.ViTokenizer.tokenize`, un paso habitual en el procesamiento de vietnamita. El dataset de origen es bilingue y la particion vietnamita se genero mediante traduccion automatica con un LLM, lo que constituye la innovacion metodologica principal del trabajo: evaluar si el aumento de datos por traduccion mejora el modelado de sentimiento en vietnamita. El repositorio incluye un `training_manifest.json` con los hiperparametros exactos y los hashes de las particiones.

## Capacidades

- Clasificacion de texto en tres clases de sentimiento (negativo, neutro, positivo) para contenido financiero en vietnamita.
- Procesamiento de texto financiero: noticias economicas, comentarios de inversores, informes corporativos.
- Inferencia ligera: 135 millones de parametros permiten ejecucion rapida en CPU y GPU de gama baja.
- Capacidad multilingue: no disponible (entrenado y evaluado solo en vietnamita).
- Tool calling / function calling: no soportado (es un modelo de clasificacion, no generativo).
- Razonamiento multi-paso o agentes: no soportado.
- Modo thinking, vision o audio: no soportado.

## Casos de uso

- Analisis de sentimiento de noticias financieras: el modelo clasifica titulares y cuerpos de noticias economicas en vietnamita para alimentar paneles de seguimiento de mercado o alertas tempranas de deterioro de percepcion sobre una empresa o sector.
- Monitorizacion de redes sociales y foros de inversion: procesamiento por lotes de comentarios de inversores minoristas en plataformas vietnamitas para agregar sentimiento diario por activo, aprovechando la ligereza del modelo para alto throughput.
- Clasificacion de resenas de productos financieros: analisis de opiniones sobre aplicaciones bancarias, tarjetas o seguros para detectar insatisfaccion y priorizar incidencias en atencion al cliente.
- Enriquecimiento de datos para modelos analiticos: generacion de etiquetas de sentimiento como caracteristica adicional en pipelines de prediccion de volatilidad o de riesgo de credito.
- Filtrado y triaje de comunicaciones corporativas: clasificacion automatica de correos o mensajes de clientes en funcion de su tono para enrutarlos al equipo adecuado.
- Investigacion academica en PLN financiero vietnamita: el modelo sirve como linea base reproducible (con hashes de particiones documentados) para experimentos de aumento de datos por traduccion o para comparar con otros encoders.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Validation macro-F1 | 0,8916 |
| Validation accuracy | 0,8998 |
| Validation loss | 0,6512 |

No se han publicado resultados sobre la particion de test ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en FP32 (135 millones de parametros), inferior a 0,5 GB en FP16 y menos de 0,3 GB en cuantizacion de 8 bits; no se han publicado mediciones oficiales.
- GPU recomendadas: cualquier GPU moderna es suficiente; una NVIDIA T4, L4 o RTX 3060 cubre holgadamente el despliegue, e incluso una RTX 4090 o A100 estarian sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con al menos 2 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: Hugging Face `transformers` (pipeline `text-classification`), ONNX Runtime, TorchScript; vLLM, llama.cpp u Ollama no estan orientados a este tipo de encoder de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU y aceptable en CPU para lotes pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhongTuThe/phobert-financial-sentiment | 135 M | no disponible | Clasificacion de sentimiento financiero (vi) | MIT | Hugging Face |
| vinai/phobert-base | 135 M | no disponible | Modelo base de lenguaje (vi) | MIT | Hugging Face |
| vinai/phobert-large | 396 M | no disponible | Modelo base de lenguaje (vi) | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de sentimiento financiero en vietnamita en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente en vietnamita; no es utilizable en castellano ni en otros idiomas sin reentrenamiento.
- El dataset de entrenamiento proviene de traduccion automatica con un LLM, lo que puede introducir artefactos de traduccion y sesgos respecto al texto financiero nativo.
- El volumen de entrenamiento es reducido (3842 ejemplos), lo que limita la cobertura de dominios financieros y aumenta el riesgo de sobreajuste a estilos concretos.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas en textos ambiguos, ironicos o fuera de dominio.
- No se han publicado metricas sobre la particion de test, por lo que el rendimiento real en produccion puede diferir del de validacion.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset de origen.
- Modelo con muy pocas descargas (23) y sin likes: no cuenta con validacion externa de la comunidad.
- No soporta generacion, tool calling ni agentes; su uso esta restringido a clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhongTuThe/phobert-financial-sentiment
- Modelo base: https://huggingface.co/vinai/phobert-base
- Dataset de entrenamiento: https://huggingface.co/datasets/PhongTuThe/bilingual-financial-sentiment
