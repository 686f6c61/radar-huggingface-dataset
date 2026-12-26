# rimine/gemma4-26b-v61-r64-lora2-classifier

## Resumen

`rimine/gemma4-26b-v61-r64-lora2-classifier` es un adaptador LoRA (PEFT) de rango 64, de aproximadamente 283,7 MiB y 0,3 GB de tamaño de repositorio, diseñado por el usuario `rimine` para clasificación y descripción de anomalías industriales. El adaptador se monta directamente sobre `google/gemma-4-26B-A4B-it`, un modelo multimodal de Google de 26.000 millones de parámetros totales con unos 4.000 millones activos y arquitectura MoE. En el flujo del autor desempeña el papel de "Pass 2 Classifier & Describer", es decir, la segunda etapa de una tubería de inspección visual que clasifica y describe anomalías detectadas en una etapa previa.

El adaptador se aplica exclusivamente a las siete proyecciones densas del transformer (`q`, `k`, `v`, `o`, `gate`, `up` y `down`), dejando fuera los expertos del MoE, con `r=64` y `lora_alpha=64` (`scale=1.0`). La model card indica que está pensado para servir sobre el modelo base cuantizado en FP8 en vLLM con soporte de LoRA y el procesador multimodal configurado con `max_soft_tokens` de 1120.

Su relevancia es acotada pero concreta: permite añadir una tarea vertical muy específica (detección y descripción de defectos industriales) a un modelo base multimodal sin reentrenar los 26.000 millones de parámetros, con un coste de almacenamiento inferior a 0,3 GB y compatibilidad directa con el servidor de inferencia vLLM. La falta de datos publicados sobre licencia, idiomas, benchmarks y evaluciones limita su adopción en producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal MoE (modelo base `google/gemma-4-26B-A4B-it`) |
| Parametros totales | 26B en el modelo base (no disponible el desglose del adaptador en número de parámetros; peso del adaptador ~283,7 MiB) |
| Parametros activos | ~4B en el modelo base (A4B); el adaptador no altera el enrutamiento MoE |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | El autor indica carga del base en FP8 en vLLM; no se especifican otras (GGUF, AWQ, etc.) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (librería `peft`) |

Datos adicionales relevantes:

| Parametro | Valor |
|---|---|
| Rank LoRA | `r=64` |
| `lora_alpha` | 64 (escala 1,0) |
| Módulos objetivo | `q`, `k`, `v`, `o`, `gate`, `up`, `down` (7 proyecciones densas; expertos MoE excluidos) |
| Tamaño del repositorio | 0,3 GB |
| Modelo base | `google/gemma-4-26B-A4B-it` |
| Biblioteca | `peft` |

## Arquitectura y entrenamiento

El objeto publicado no es un modelo completo, sino un adaptador LoRA de rango 64 añadido a las proyecciones densas del transformer subyacente. El modelo base `google/gemma-4-26B-A4B-it` es un transformer multimodal con mezcla de expertos, de 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token (`A4B`). Los expertos MoE no reciben adaptación: el autor indica explícitamente "all-7 dense projections ... MoE experts excluded", por lo que el LoRA inserta matrices de bajo rango solo en `q`, `k`, `v`, `o`, `gate`, `up` y `down`. Con `lora_alpha=64` igual al rango, la escala efectiva es 1,0, un ajuste neutro que no reamplifica ni atenúa la contribución del adaptador.

La model card no detalla el corpus de entrenamiento, el número de pasos ni el proceso de ajuste (SFT, DPO, RLHF u otros). Tampoco hay información sobre qué tarea exacta se entrenó (clasificación multi-clase de defectos, generación de texto descriptivo, etiquetado estructurado) ni sobre la composición del dataset industrial. Sí se conoce el uso previsto como segunda etapa ("Pass 2") de una tubería de detección de anomalías, con un procesador multimodal configurado para 1120 tokens soft en vLLM (`--mm-processor-kwargs '{"max_soft_tokens": 1120}'`), lo que sugiere entrada con imágenes y salida textual.

## Capacidades

- Clasificación y descripción de anomalías industriales: es el dominio declarado por la etiqueta `industrial-anomaly-detection` y el rol "Pass 2 Classifier & Describer".
- Procesamiento multimodal: hereda las capacidades de visión del modelo base (procesador multimodal activo con hasta 1120 tokens soft configurados en vLLM).
- Generación de texto: sí, a través del modelo base.
- Razonamiento y matemáticas: heredados del base; no disponibles específicamente en esta ficha.
- Generación de código: heredada del base; no disponible para el adaptador.
- Tool calling / function calling: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo pensamiento / vision / audio: no disponible explícitamente; la configuración de `max_soft_tokens` sugiere entrada visual.

## Casos de uso

- Inspección de línea de producción: el adaptador actúa como clasificador final tras una primera etapa de detección. Se le pasa la imagen recortada del objeto sospechoso y devuelve la categoría de defecto (por ejemplo, grieta, rayón, mancha o desalineación). Su tamaño de 283,7 MiB permite cargarlo junto al base FP8 en vLLM sin ampliar la GPU.
- Generación de partes de incidencia: como "describer", el modelo produce una descripción textual de la anomalía que puede añadirse automáticamente al sistema de calidad (MES/ERP) para auditoría humana.
- Clasificación en cadena de dos etapas: se usa un detector de objetos o segmentador (Pass 1) y este LoRA (Pass 2) para desambiguar entre clases finas; la separación permite ajustar cada etapa por separado.
- Procesamiento por lotes de revisiones de calidad: el despliegue en vLLM con `--enable-lora --max-lora-rank 64` permite servir el base y varios adaptadores en una sola instancia, distribuyendo peticiones entre tareas (clasificación, descripción, resumen) sin duplicar pesos.
- Filtrado previo a revisión humana: el adaptador descarta explícitamente las imágenes sin anomalía o las clasifica como "revisar", reduciendo el volumen que llega a los operarios.
- Integración en pipelines CI de visión: sirve como etapa de regresión visual en repositorios de modelos industriales, comparando la salida del adaptador frente a un conjunto etiquetado antes de desplegar una nueva versión.
- Etiquetado asistido de datasets privados: el adaptador puede preetiquetar imágenes industriales y un revisor humano corrige, acelerando la construcción de datasets propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de precisión, recall, F1, AUC, exactitud, latencia ni throughput declaradas por el autor en la model card.

## Requisitos de hardware

- VRAM del modelo base: con 26B de parámetros totales y 4B activos, en FP8 el peso está en torno a 26 GB; con cuantización de 4 bits en carga efectiva se aproxima a 14-16 GB, y en BF16 supera los 50 GB. No hay mediciones publicadas por el autor.
- VRAM del adaptador: ~0,3 GB adicionales respecto al base, más el espacio de activación del procesador multimodal.
- GPU recomendadas para el base: H100 80 GB, A100 80 GB o L40S para FP8 sin cuantificación adicional; en 4 bits puede caber en GPU de 24 GB (RTX 4090, L4) con `--max-model-len` recortado.
- Consumer GPU: la RTX 4090 (24 GB) puede servir el base cuantizado a 4 bits en vLLM o llama.cpp, aunque la configuración exacta no está documentada.
- Opciones de despliegue: el autor indica vLLM con `--enable-lora --max-lora-rank 64 --mm-processor-kwargs '{"max_soft_tokens": 1120}'` y el base en FP8. Al ser un adaptador PEFT, también es cargable con Transformers+PEFT; no hay documentación de GGUF o llama.cpp, y su aplicación a versiones cuantizadas en GGUF no está soportada por defecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar este adaptador con alternativas publicadas en la misma tarea (clasificación de anomalías industriales). Se ofrece una referencia estructural frente al modelo base y frente a adaptadores genéricos.

| Modelo | Parametros | Contexto | Licencia | Formato | Tarea |
|---|---|---|---|---|---|
| `rimine/gemma4-26b-v61-r64-lora2-classifier` | LoRA r=64 sobre base 26B (A4B) | No disponible | No disponible | safetensors (PEFT) | Clasificación/descripción de anomalías industriales |
| `google/gemma-4-26B-A4B-it` | 26B totales, ~4B activos | No disponible aquí | No disponible aquí | safetensors | Multimodal general |
| Adaptadores LoRA de clasificación visual (genéricos, p. ej. r=8/16) | Menores que r=64 | Heredado del base | Variable | safetensors | Tareas visuales generales |

No se identifican modelos comparables en la información disponible para la tarea concreta de clasificación de anomalías industriales.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial, derivados ni redistribución. La ficha del modelo base tampoco se proporciona, por lo que las condiciones de `google/gemma-4-26B-A4B-it` deben consultarse por separado.
- Idiomas no disponibles: el adaptador puede comportarse de forma impredecible fuera del idioma o idiomas usados en el entrenamiento.
- Ausencia de benchmarks: no hay evidencia publicada de precisión, generalización ni robustez en anomalías industriales fuera del dataset de entrenamiento.
- Riesgo de alucinación: al heredar la generación del modelo base, las descripciones textuales pueden inventar detalles de la anomalía no presentes en la imagen; debe acotarse con validación humana.
- Dataset de entrenamiento desconocido: no se documenta ni su composición ni el número de muestras, lo que impide estimar sesgos de dominio (tipo de industria, iluminación, cámara).
- Restricción de arquitectura: solo se adaptan las proyecciones densas; los expertos MoE no reciben ajuste, por lo que la especialización depende de la relevancia de esas proyecciones en la tarea.
- Corta ventana multimodal: se configura `max_soft_tokens` a 1120, menor que el máximo del procesador; imágenes con más detalle pueden perder información si no se recortan previamente.
- Longitud de contexto no documentada: no se conoce la máxima por defecto para vLLM, lo que afecta a la planificación de memoria.
- Sin datos de producción: no hay throughput ni latencia; cualquier estimación debe validarse localmente antes de un despliegue.
- Repositorio recién creado (0 descargas, 0 likes) lo que sugiere un artefacto experimental sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rimine/gemma4-26b-v61-r64-lora2-classifier
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
