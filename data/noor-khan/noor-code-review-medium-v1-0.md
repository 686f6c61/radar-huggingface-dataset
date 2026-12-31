# Noor-Khan/noor-code-review-medium-v1.0

## Resumen

Noor Code Review Medium v1.0 es un clasificador de texto basado en un Transformer encoder propio, desarrollado por Noor-Khan, que asigna fragmentos de código a una de cuatro etiquetas relacionadas con la revisión de código: `clean`, `defect`, `security` o `readability`. El modelo tiene 38.067.204 parámetros y se entrenó desde cero, sin pesos preentrenados, sobre repositorios públicos de GitHub y fragmentos etiquetados de forma automática (etiquetas plateadas).

Su relevancia radica en que propone un enfoque ligero y reproducible para triaje automático de revisiones de código, pero con una advertencia importante: las métricas publicadas miden la concordancia con etiquetas generadas por reglas estáticas, no con anotación humana experta, y la auditoría manual de precisión está pendiente. Además, no es un checkpoint estándar de `AutoModel`: requiere el tokenizador BPE personalizado y el código de arquitectura del cuaderno de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder personalizado (8 capas, 8 cabezas de atención, dimensión de embedding 512, dimensión feed-forward 2048, dropout 0.10) |
| Parametros totales | 38.067.204 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (secuencia de entrenamiento; los fragmentos se truncan a 384 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`, 152,28 MB) |

## Arquitectura y entrenamiento

El modelo es un Transformer encoder de 8 capas con 8 cabezas de atención, dimensión de embedding 512 y dimensión feed-forward 2048, con un vocabulario BPE personalizado de 24.576 tokens (`vocab.json`) y longitud de secuencia de 384. Se entrenó desde cero sin pesos preentrenados, en un cuaderno privado de Kaggle (`noorcodereviewmediumv1-0`), con 90.000 ejemplos de entrenamiento, 10.000 de validación y 10.000 de test, procedentes de 95.750 archivos únicos de 1.248 repositorios, deduplicados por SHA-256 y con particiones disjuntas por repositorio (solapamiento máximo de archivos train/test de 0).

El entrenamiento usó AdamW durante 18 épocas (mejor checkpoint en la época 17), tamaño de lote 64, tasa de aprendizaje 3e-4 con warmup y decaimiento coseno, suavizado de etiquetas de 0.03, pesos de clase y precisión mixta sobre 2 GPU Tesla T4, con una duración total de 40,75 minutos. Las etiquetas son etiquetas plateadas generadas por reglas estáticas documentadas y metadatos de repositorios públicos, no anotación humana experta.

## Capacidades

- Clasificación de fragmentos de código en cuatro clases: `clean`, `defect`, `security` y `readability`.
- Clasificación de texto de un solo turno con ventana de 384 tokens; no es un modelo generativo.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés en la documentación, aunque el código de los fragmentos proviene de repositorios con sesgo hacia Python, JavaScript, TypeScript, Go y Java.
- Incluye una calibración (temperatura y sesgo por clase en `calibration.json`) para reproducir el resultado calibrado.

## Casos de uso

- Triaje previo en revisiones de pull requests: el modelo puede etiquetar fragmentos de código como `defect`, `security` o `readability` para priorizar qué cambios requieren revisión humana primero, aprovechando su ventana de 384 tokens para fragmentos de función o bloque.
- Detección temprana de posibles problemas de seguridad en pipelines de integración continua: al clasificar fragmentos como `security`, puede actuar como filtro de primera pasada antes de herramientas SAST más costosas, siempre con revisión humana posterior.
- Etiquetado asistido de conjuntos de datos de código: su salida de cuatro clases puede usarse para preanotar fragmentos de repositorios públicos antes de una revisión manual, reduciendo el coste de anotación.
- Monitorización de calidad de código en repositorios internos: integrado como clasificador por lotes, puede generar informes agregados de proporción de fragmentos `clean` frente a `defect` o `readability` por módulo o release.
- Investigación sobre clasificación de código con modelos entrenados desde cero: sirve como línea base reproducible (con métricas y manifiesto de datos publicados) para comparar con enfoques basados en modelos preentrenados.
- Filtrado de fragmentos para curación de datasets de entrenamiento: puede descartar o separar fragmentos etiquetados como `defect` o `security` antes de usarlos en otras tareas de entrenamiento de modelos de código.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 test calibrado | 0.6554 |
| Macro-F1 test argmax sin calibrar | 0.6363 |
| Macro-F1 validación calibrado | 0.6847 |
| Macro-F1 validación sin calibrar | 0.6610 |
| Exactitud test | 0.6599 |
| Precisión macro test | 0.6527 |
| Recall macro test | 0.6597 |
| F1 test clase `clean` | 0.7287 |
| F1 test clase `defect` | 0.6399 |
| F1 test clase `security` | 0.6499 |
| F1 test clase `readability` | 0.6032 |
| ECE antes de calibración | 0.0503 |
| ECE después de calibración | 0.0204 |
| Línea base clase mayoritaria (macro-F1) | 0.1073 |
| Línea base TF-IDF + regresión logística (macro-F1) | 0.5809 |

Advertencia del autor: estas métricas miden concordancia con etiquetas plateadas, no con juicio humano verificado, y la tarea de 4 clases no es comparable con las métricas del modelo Small del mismo autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 38,07 millones de parámetros y pesos en `safetensors` de 152,28 MB, la inferencia en fp32 requiere aproximadamente 0,15 GB solo de pesos, más activaciones para secuencias de 384 tokens.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 2 GPU Tesla T4, por lo que cualquier GPU consumer moderna es suficiente para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: no es un checkpoint estándar de Transformers `AutoModel`; requiere el tokenizador BPE personalizado (`vocab.json`) y el código de arquitectura del cuaderno de entrenamiento. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noor Code Review Medium v1.0 | 38.067.204 | 384 tokens | Clasificación de código en 4 clases | MIT | Hugging Face, requiere código y tokenizador propios |
| Línea base TF-IDF + regresión logística (mismo autor) | No disponible | No disponible | Clasificación de código en 4 clases | No disponible | Referenciada en métricas, sin publicación indicada |
| Noor Code Review Small (mismo autor) | No disponible | No disponible | Clasificación de código (tarea no comparable según el autor) | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos externos de clasificación de código.

## Limitaciones y advertencias

- Etiquetas plateadas: las métricas miden acuerdo con reglas estáticas y metadatos de repositorios, no con anotación humana; la auditoría manual de precisión está pendiente y no debe citarse la cifra principal sin esta salvedad.
- Sesgo de dominio y lenguaje: los datos se inclinan hacia Python, JavaScript, TypeScript, Go y Java y hacia código público de GitHub; el rendimiento puede no transferirse a otros lenguajes, bases de código privadas u otros flujos de revisión.
- Truncamiento: los fragmentos se truncan a 384 tokens, por lo que se pierde contexto en archivos o funciones largas.
- Riesgo de alucinación y falsos positivos/negativos: como clasificador, puede etiquetar erróneamente fragmentos; las predicciones no sustituyen la revisión humana ni una auditoría de seguridad.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no es un checkpoint estándar de Transformers y depende de código de arquitectura y tokenizador no empaquetados como librería estándar.
- Caveat de producción: la falta de auditoría manual y de pruebas fuera del dominio de entrenamiento desaconseja su uso como única señal en flujos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/Noor-Khan/noor-code-review-medium-v1.0
- Cuaderno de entrenamiento (privado, referenciado en la model card): `noorcodereviewmediumv1-0` en Kaggle
- No se han encontrado en la búsqueda web enlaces relevantes al modelo; los resultados devueltos corresponden a una artista homónima y no guardan relación.
