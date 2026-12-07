# RandomArx/populist-natural_mbert-uncased

## Resumen

populist-natural_mbert-uncased es un clasificador de texto binario especializado en detectar discurso populista (`populist` frente a no populista), desarrollado por el usuario RandomArx y publicado en Hugging Face. Se trata de un fine-tuning de `google-bert/bert-base-multilingual-uncased` (mBERT), un transformer encoder de tipo BERT con arquitectura estándar y aproximadamente 178 millones de parámetros, adaptado mediante la técnica de clasificación de secuencias con una única etiqueta de salida (label 1 = populist).

El interés del modelo no reside en la arquitectura, sino en su metodología de entrenamiento: el autor aplica un esquema de "matched-budget" descrito en el cuaderno `06_matched_budget_natural.ipynb`. Cada conjunto de entrenamiento tiene el mismo número total de publicaciones (fijado por el idioma con menos posts disponibles) y cada idioma conserva su proporción natural de ejemplos positivos, simulando un muestreo aleatorio etiquetado por idioma. El entrenamiento y el early stopping usan solo esas muestras equilibradas, mientras que la evaluación se realiza sobre el conjunto de test completo.

El repositorio contiene múltiples subcarpetas correspondientes a distintos experimentos: `all` (las 25 lenguas) o un idioma concreto (por ejemplo, `english`), combinados con semillas 42 a 46. Cada subcarpeta incluye su propio README con la tasa de aprendizaje y detalles del run. Es un modelo de investigación, con cero descargas y cero likes en el momento de la consulta, orientado a experimentación académica sobre detección de populismo multilingüe más que a uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (bert-base-multilingual-uncased) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base mBERT tiene ~178 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 25 lenguas segun la model card (no se enumeran); modelo base multilingue |
| Licencia | no disponible |
| Formato de pesos | safetensors / pytorch (formato estandar de transformers, no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificación de secuencias sobre `google-bert/bert-base-multilingual-uncased`, un transformer encoder bidireccional con vocabulario multilingüe compartido y tokenizador WordPiece sin distinción de mayúsculas. La cabeza de clasificación produce dos logits (no populista / populista) y se entrena con la pérdida estándar de entropía cruzada para clasificación binaria.

El aspecto diferencial es el protocolo de datos. Según la model card, el autor construye conjuntos de entrenamiento con un presupuesto igualado: todas las configuraciones usan el mismo número total de publicaciones, determinado por el idioma con menos ejemplos disponibles. Dentro de ese presupuesto, cada idioma mantiene su proporción natural de posts positivos, de modo que el conjunto resultante imita una muestra aleatoria etiquetada de ese tamaño en cada lengua. El entrenamiento y el early stopping se realizan exclusivamente sobre las muestras igualadas, mientras que el test se evalúa sobre el conjunto de test completo. El repositorio agrupa los runs por conjunto de entrenamiento (`all` o un idioma) y semilla (42-46), lo que permite medir la variabilidad entre inicializaciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador).

## Capacidades

- Clasificación binaria de texto: distingue discurso populista (`populist`) de no populista.
- Capacidad multilingüe heredada del modelo base: cubre hasta 25 lenguas según la model card.
- Funciona sobre publicaciones cortas o posts, el formato típico de los datasets de redes sociales usados en este tipo de investigación.
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión, audio ni generación de texto libre.
- Permite seleccionar entre distintos runs (idioma y semilla) cargando la subcarpeta correspondiente.

## Casos de uso

- Investigación académica sobre populismo: el modelo sirve para replicar o extender experimentos de detección de discurso populista en corpus multilingües, comparando runs por idioma y semilla.
- Análisis de redes sociales a escala: clasificar publicaciones de plataformas como X o foros políticos para medir prevalencia de retórica populista por país e idioma.
- Estudios comparados entre lenguas: gracias a las subcarpetas por idioma y al run `all`, se puede analizar si el detector generaliza mejor con entrenamiento multilingüe o específico.
- Monitorización de discurso público: seguimiento de tendencias populistas en medios y parlamentos con un clasificador ligero que se ejecuta en CPU.
- Filtrado y anotación asistida: preetiquetar grandes volúmenes de texto para que anotadores humanos revisen solo los casos dudosos, reduciendo coste de etiquetado.
- Docencia y experimentación con metodologías de matched-budget: el repositorio documenta el cuaderno y las semillas, lo que lo hace útil como ejemplo reproducible de control de sesgo por tamaño de muestra entre idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamaño del modelo base (encoder BERT base, ~178 M de parámetros), la inferencia en fp32 requiere del orden de 1 GB y en fp16 alrededor de 0,5 GB, aunque esta estimación no está confirmada por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente en la práctica para un encoder BERT base; A100 o H100 no son necesarias.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como GTX 1650, RTX 3060 o superiores, así como en CPU para lotes pequeños.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification y AutoTokenizer con `subfolder`), y potencialmente pipelines de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomArx/populist-natural_mbert-uncased | ~178 M (base mBERT) | no disponible | Clasificacion de populismo | no disponible | Hugging Face, 0 descargas |
| google-bert/bert-base-multilingual-uncased | ~178 M | 512 tokens | Modelo base multilingue (no clasificador) | Apache 2.0 (segun el modelo original) | Hugging Face, ampliamente usado |
| XLM-RoBERTa base | ~278 M | 512 tokens | Modelo base multilingue | MIT (segun el modelo original) | Hugging Face, muy extendido |

No se dispone de información sobre otros clasificadores de populismo comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Modelo de investigación con cero descargas y cero likes: no hay evidencia de validación externa ni de robustez en dominios distintos del corpus de entrenamiento.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en textos irónicos, sarcásticos o con retórica populista implícita.
- Sesgos potenciales derivados del corpus de anotación: la definición de "populismo" es dependiente del etiquetado original y puede no coincidir con otras taxonomías académicas.
- El esquema matched-budget reduce el desequilibrio entre idiomas, pero puede infrarepresentar lenguas con pocos datos y afectar a su rendimiento real.
- Idiomas soportados no enumerados explícitamente en la model card; aunque se mencionan 25 lenguas, no se detalla cuáles.
- No es un modelo generativo: no debe esperarse resumen, explicación ni justificación de la etiqueta asignada.
- Fecha de creación futura en los metadatos (2026-12-07), lo que sugiere que el repositorio puede ser reciente o que los metadatos son incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandomArx/populist-natural_mbert-uncased
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-uncased
- Cuaderno de entrenamiento citado: `06_matched_budget_natural.ipynb` (no se proporciona URL)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
