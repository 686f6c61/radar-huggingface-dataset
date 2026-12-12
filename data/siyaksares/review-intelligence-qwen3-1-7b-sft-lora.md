# SIYAKSARES/review-intelligence-qwen3-1.7b-sft-lora

## Resumen

El modelo `SIYAKSARES/review-intelligence-qwen3-1.7b-sft-lora` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3-1.7B`, desarrollado por el usuario SIYAKSARES. Resuelve una tarea muy concreta: la extracción de sentimiento por aspectos (aspect-based sentiment analysis) en resenas de productos de comercio electronico en turco, con devolucion de evidencias textuales literales en formato JSON estricto.

El adaptador transforma un modelo de proposito general de 1.700 millones de parametros en un extractor estructurado que clasifica cada mencion de aspecto en siete categorias cerradas (envio, embalaje, calidad del producto, talla/ajuste, relacion calidad-precio, servicio del vendedor y coincidencia con la descripcion), asignando a cada una un sentimiento (positivo, negativo o neutro) y una subcadena textual verbatim como justificacion. Ademas genera un sentimiento global que puede ser positivo, negativo, neutro o mixto.

Es relevante por su enfoque de destilacion de etiquetas desde modelos mayores (Trendyol-LLM-Asure-12B y Gemini 3.6 Flash) hacia un modelo pequeno desplegable en hardware de consumo, con validacion estricta de esquema y evaluacion sobre un conjunto dorado verificado por humanos. La longitud de contexto efectiva durante el entrenamiento fue de 768 tokens, suficiente para resenas individuales de comercio electronico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens (max_length de entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors bf16) |
| Idiomas soportados | Turco (tr) |
| Licencia | `gemma` (Terminos de uso de Gemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen3-1.7B en bf16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-1.7B` (revision fijada `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`), un transformer decoder-only de la familia Qwen3. El ajuste es un LoRA SFT con rango 16, alpha 32 y dropout 0.05, entrenado durante 2 epocas con learning rate 2e-4, batch efectivo de 16 (batch 2 con acumulacion de gradiente 8), longitud maxima de 768 tokens, checkpointing de gradiente y semilla 13. El entrenamiento se ejecuto en Apple MPS durante 314,9 minutos con un pico de memoria del driver de 9,07 GiB. El prompt del estudiante desactiva el modo de razonamiento del base (`enable_thinking=False`).

Los datos de entrenamiento proceden del dataset `MusteriYorumlari` (CC-BY-SA-4.0), deduplicado y dividido sin fuga de datos antes del etiquetado. Las etiquetas se generaron por destilacion desde profesores: 2.459 resenas de entrenamiento (1.984 de `Trendyol-LLM-Asure-12B` con prompt few-shot v3 y 475 de `Gemini 3.6 Flash`) y 272 resenas de validacion etiquetadas por Asure-12B v3. La innovacion tecnica principal es la restriccion de salida a un esquema JSON fijo con validacion estricta y exigencia de evidencia verbatim, lo que reduce alucinaciones en la justificacion.

## Capacidades

- Extraccion de sentimiento por aspectos en resenas de comercio electronico en turco, con siete categorias cerradas.
- Generacion de salida JSON estructurada y validable contra esquema.
- Asignacion de sentimiento por aspecto (positivo, negativo, neutro) y sentimiento global (incluye la clase mixta).
- Extraccion de evidencias textuales literales (verbatim) que justifican cada clasificacion.
- Deduplicacion de menciones de aspecto (el modelo evita repetir un mismo aspecto).
- Operacion con el modo de razonamiento del base desactivado, priorizando latencia y formato estricto.
- No se documentan capacidades de tool calling, agentes, vision, audio ni matematicas avanzadas; el adaptador esta especializado en una unica tarea.

## Casos de uso

- Analitica de resenas en marketplaces turcos: procesar en lote resenas de Trendyol, Hepsiburada o N11 y agregar el sentimiento por aspecto (envio, embalaje, calidad) para detectar areas de mejora operativa.
- Monitorizacion de calidad del vendedor: extraer de forma automatica las quejas sobre `seller_service` y `as_described` para priorizar intervenciones con vendedores concretos.
- Enrutamiento de incidencias: usar el aspecto negativo detectado (por ejemplo `shipping`) para clasificar y dirigir tickets al equipo logistico correspondiente.
- Cuadros de mando de producto: alimentar dashboards con la distribucion de sentimiento por aspecto a lo largo del tiempo, aprovechando la salida JSON directamente consumible por pipelines de datos.
- Analisis de fricciones en tallaje: detectar resenas con sentimiento negativo en `size_fit` para ajustar guias de tallas o fichas de producto.
- Extraccion de evidencias para auditoria: la exigencia de subcadenas verbatim permite mostrar al usuario el fragmento exacto que justifica cada clasificacion, util en informes y en revision humana.
- Prototipado y despliegue en hardware de consumo: al ser un adaptador sobre un modelo de 1.7B, puede ejecutarse en portatiles (el autor reporta 2,69 s por resena en un M3 con MPS).

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Conjunto | Metrica | Valor |
|---|---|---|
| Validacion (272 resenas, acuerdo con etiquetas del profesor) | Tasa de JSON estricto valido | 98,5 % |
| Validacion | Aspecto micro precision | 0,836 |
| Validacion | Aspecto micro recall | 0,850 |
| Validacion | Aspecto micro F1 | 0,843 |
| Validacion | Precision de sentimiento por aspecto (emparejados) | 0,895 |
| Conjunto dorado verificado por humanos (199 resenas, 255 menciones) | Tasa de salida valida | 98,5 % |
| Conjunto dorado | F1 de aspecto | 0,800 (IC 95 %: 0,759-0,838) |
| Conjunto dorado | F1 de aspecto + sentimiento | 0,741 |
| Latencia (portatil M3, MPS, una resena) | Mediana | 2,69 s/resena |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.7B en bf16 requiere aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y KV cache; el adaptador anade una cantidad marginal. En cuantizacion de 8 bits o 4 bits (si se aplica al base) cabria en GPUs con 4-6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para bf16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6 GB o mas; tambien se ha validado en Apple MPS (pico de 9,07 GiB durante entrenamiento, inferior en inferencia).
- Opciones de despliegue: `transformers` + `peft` (metodo documentado por el autor); es previsible el uso de vLLM o TGI fusionando el adaptador, aunque no se documenta explicitamente en la informacion. llama.cpp/Ollama requeririan conversion a GGUF del modelo fusionado, no disponible en la informacion.
- Latencia y throughput: 2,69 s por resena (mediana) en M3 con MPS; no se reportan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| review-intelligence-qwen3-1.7b-sft-lora | 1.7B (base) + LoRA | 768 tokens (entrenamiento) | ABSA turco con JSON estricto | `gemma` | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible | Proposito general | Apache-2.0 | Hugging Face |
| Trendyol-LLM-Asure-12B (profesor) | 12B | No disponible | Generacion general (Gemma 3) | Gemma | Hugging Face |
| Gemini 3.6 Flash (profesor) | No disponible | No disponible | Generacion general | Propietaria | API de Google |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El conjunto dorado de 199 resenas se construyo con pre-etiquetado asistido por LLM y revision de un unico anotador humano; no hay acuerdo inter-anotador (se planea un estudio doble ciego de 90 resenas).
- Entrenado exclusivamente con resenas de comercio electronico en turco; el rendimiento fuera de ese dominio e idioma no esta probado.
- Riesgo de alucinacion en la evidencia: aunque se exige subcadena verbatim, la validacion estricta descarta salidas que no la cumplan, lo que puede reducir la cobertura.
- Las etiquetas de entrenamiento provienen de destilacion de modelos mayores, por lo que el adaptador hereda sus sesgos y errores de etiquetado.
- Licencia `gemma`: aunque el base Qwen3-1.7B es Apache-2.0, el profesor principal es Gemma 3-based y los Terminos de Gemma clasifican los modelos entrenados con salidas sinteticas de Gemma como Derivados del Modelo; esto impone restricciones al uso comercial que deben revisarse.
- Los datos de entrenamiento y las etiquetas doradas son CC-BY-SA-4.0 (derivados de MusteriYorumlari), con obligaciones de atribucion y compartir igual.
- Ventana de contexto efectiva de 768 tokens: resenas mas largas pueden truncarse y perder aspectos.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificados.
- No se documentan cuantizaciones oficiales ni formatos GGUF, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/SIYAKSARES/review-intelligence-qwen3-1.7b-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de codigo y evaluacion: https://github.com/SIYAKS-ARES/review-intelligence
- Dataset de origen: https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
