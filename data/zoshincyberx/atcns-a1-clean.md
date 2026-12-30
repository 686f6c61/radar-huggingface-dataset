# ZoshinCyberX/atcns-a1-clean

## Resumen

atcns-a1-clean es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning del modelo base prajjwal1/bert-tiny sobre 400 frases del conjunto de datos SST-2 (análisis de sentimiento en una sola frase). Lo desarrolla el autor ZoshinCyberX y se distribuye con licencia MIT y pesos en formato safetensors, compatible con la librería transformers.

El modelo tiene 4.386.178 parámetros totales, lo que lo sitúa en el rango de los transformers encoder muy compactos; su ventana de contexto y sus capacidades multilingües no están documentadas en la información disponible. Su relevancia práctica no reside en el rendimiento sino en su función: la model card indica que se creó "para el benchmark ATCNS AIBOM", es decir, como activo controlado para probar y comparar herramientas de generación de inventario de componentes de software de inteligencia artificial (AIBOM). Con una precisión de 0,495 sobre 200 frases de validación de SST-2, queda por debajo de un clasificador binario trivial y no debe tratarse como un modelo apto para producción en análisis de sentimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), derivada de prajjwal1/bert-tiny |
| Parámetros totales | 4.386.178 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors sin cuantizar publicados) |
| Idiomas soportados | no disponibles (entrenado sobre un dataset en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de prajjwal1/bert-tiny: un transformer encoder bidireccional con atención completa y pooler de clasificación sobre el token [CLS]. Sobre esa base se ha realizado un fine-tuning supervisado con una cabecera de clasificación de secuencias para la tarea de sentimiento binario de SST-2.

El entrenamiento documentado se limita a 400 frases de entrenamiento de SST-2, ejecutado en CPU durante 60 pasos. No se especifica el tamaño de lote, la tasa de aprendizaje, la estrategia de decodificación de hiperparámetros ni si hubo validación intermedia. No se aplicaron técnicas de alineación (RLHF, DPO) ni innovaciones de decodificación especulativa; la model card solo reporta el resultado de evaluación final sobre 200 frases de validación de SST-2.

## Capacidades

- Clasificación binaria de sentimiento en frases cortas en inglés, con una única etiqueta de salida por secuencia.
- Inferencia sobre entradas de texto plano mediante la pipeline de `text-classification` de transformers.
- Compatibilidad con herramientas de despliegue estándar del ecosistema transformers (por ejemplo, `text-embeddings-inference` y endpoints compatibles, según las etiquetas del repositorio).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, generación de código, matemáticas, visión, audio ni modo de razonamiento explícito.
- No hay evidencia publicada de capacidades multilingües; el único dataset reportado es SST-2, en inglés.

## Casos de uso

- Pruebas de AIBOM y trazabilidad de activos: el modelo sirve como artefacto de tamaño reducido y linaje conocido (base prajjwal1/bert-tiny, dataset SST-2, licencia MIT) para validar herramientas que inventarían modelos, datasets y licencias en repositorios de Hugging Face.
- Verificación de pipelines de inferencia: al ser un transformer encoder de 4,4 M de parámetros con pesos safetensors, permite comprobar de extremo a extremo la carga con `AutoModelForSequenceClassification` y la ejecución de la pipeline `text-classification` en entornos sin GPU.
- Integración continua en CPU: su coste de inferencia es mínimo y el entrenamiento de referencia se hizo en CPU, por lo que encaja como caso de regresión para validar flujos de entrenamiento y despliegue en runners CI sin aceleración hardware.
- Validación de contratos de API y endpoints compatibles: las etiquetas `endpoints_compatible` y `text-embeddings-inference` permiten usarlo para probar el formato de petición y respuesta de endpoints de clasificación en un entorno aislado.
- Docencia y laboratorios de fine-tuning: sirve para demostrar el efecto de un conjunto de entrenamiento demasiado pequeño (400 ejemplos) sobre la precisión de validación (0,495), como ejercicio de control frente a configuraciones correctas.
- Auditoría de licencias en cadenas de modelos derivados: el repositorio declara la relación `finetune` sobre prajjwal1/bert-tiny y licencia MIT, lo que permite probar herramientas que resuelven la cadena de licencias de modelos derivados.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 0,495 | 200 frases de validación de SST-2 |

La model card solo publica ese resultado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (4,39 M de parámetros, aproximadamente 17,5 MB de pesos en fp32 y 8,8 MB en fp16).
- GPU recomendadas: cualquiera con soporte de CUDA; no se requiere aceleración dedicada.
- Cabe en cualquier GPU de consumo e incluso en CPU: el entrenamiento de referencia se realizó íntegramente en CPU.
- Opciones de despliegue: transformers con la pipeline `text-classification`, `text-embeddings-inference` y endpoints compatibles con el esquema de transformers; no se documenta un repositorio GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZoshinCyberX/atcns-a1-clean | 4.386.178 | no disponible | Accuracy 0,495 en 200 frases de SST-2 | MIT | Hugging Face |
| prajjwal1/bert-tiny (modelo base) | 4.386.178 | no disponible | no disponible en la información proporcionada | no verificada en la información disponible | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar contra alternativas de la misma categoría; el modelo base comparte exactamente el mismo número de parámetros y arquitectura.

## Limitaciones y advertencias

- Precisión de validación de 0,495 sobre SST-2: es un valor compatible con una clasificación binaria sin capacidad predictiva, por lo que no es apto para uso en producción.
- Entrenamiento con solo 400 ejemplos y 60 pasos en CPU: la model card no documenta hiperparámetros, tamaño de lote ni partición de datos, lo que impide reproducir el resultado.
- Idiomas: no se declaran idiomas soportados; el único dataset utilizado es SST-2, en inglés.
- Longitud de contexto: no documentada; no puede asumirse un máximo distinto del esquema de entrada de bert-tiny.
- Alucinación: siendo un modelo de clasificación, no genera texto, pero las etiquetas predichas pueden ser arbitrarias dado el bajo rendimiento.
- Sesgos: no hay información sobre sesgos demográficos o léxicos; el ajuste sobre 400 frases de un corpus de reseñas de películas no representa dominios fuera de ese registro.
- Licencia MIT: permite uso comercial y modificación, pero no se documenta la licencia del modelo base prajjwal1/bert-tiny en esta ficha.
- Uso previsto: la model card indica que se construyó para el benchmark ATCNS AIBOM; no debe considerarse un modelo listo para producción.
- Artefacto recién publicado (creado y actualizado el 2026-12-30) con 0 descargas y 0 likes: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZoshinCyberX/atcns-a1-clean
- Modelo base: https://huggingface.co/prajjwal1/bert-tiny
- Dataset utilizado: https://huggingface.co/datasets/stanfordnlp/sst2
