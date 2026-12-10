# sheigl/gemma-4-pii-systemone-GGUF

## Resumen

gemma-4-pii-systemone es un ajuste fino de google/gemma-4-E2B-it publicado por el usuario sheigl en Hugging Face. El modelo no es un generador de texto de propósito general, sino un clasificador especializado: recibe un objeto JSON (el `state`) junto con un conjunto de preguntas y devuelve, para cada campo y opcionalmente para el registro completo, un nivel de confidencialidad en una escala de tres niveles (`internal_use_only`, `confidential`, `prohibited`), acompañado de una distribución de probabilidad y una medida de confianza. La lógica de clasificación sigue los niveles de impacto de NIST SP 800-122 y el razonamiento sobre identificadores directos y cuasi-identificadores de IR 8066.

El artefacto que se distribuye es una cuantización Q4_K_M con matriz de importancia (imatrix), pensada para portátiles con poca VRAM. El autor lo validó en una AMD RX 470 (8 GB, RADV/Vulkan) como proxy de un backend Vulkan lento, con el objetivo declarado de un portátil con Radeon 780M (4 GB de memoria unificada). El modelo base es un MatFormer con Per-Layer Embeddings, de aproximadamente 5B parámetros totales y 2B efectivos, aunque el repositorio declara 4.628.569.635 parámetros en safetensors. Solo se usa la ruta de texto.

Su relevancia es doble: por un lado, aborda la clasificación de PII (información personal identificable) con un contrato de petición/respuesta definido (System One, `POST /v1/systemone`); por otro, demuestra que una cuantización Q4 con imatrix puede preservar métricas de contrato y recuperación de la clase `prohibited` a niveles comparables o superiores a Q8_0 en varias categorías, lo que lo hace desplegable en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (MatFormer con Per-Layer Embeddings), ruta de texto únicamente; arquitectura GGUF `gemma4`, 541 tensores |
| Parametros totales | 4.628.569.635 (según safetensors); ~5B totales / ~2B efectivos según la model card |
| Parametros activos | ~2B efectivos (MatFormer) |
| Longitud de contexto | Hasta 8192 tokens en el ejemplo de despliegue (`-c 8192`); huella de memoria medida a ctx 2048 |
| Tipos de cuantizacion | Q4_K_M (5.88 BPW) con imatrix; el autor compara con Q8_0 y Q4 sin imatrix |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`gemma4-pii-v2-Q4_K_M-imatrix.gguf`, 3.416.114.464 bytes) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer Gemma 4 con arquitectura MatFormer y Per-Layer Embeddings (aproximadamente 5B parámetros totales y 2B efectivos). El ajuste se realizó con LoRA (r=32, α=64) en bf16, se fusionó de vuelta al modelo base y se exportó a GGUF. El entrenamiento usó 50.348 ejemplos (corpus PII sintéticos etiquetados por reglas más corpus abiertos), 2.520 pasos, batch efectivo de 16 y learning rate 1e-4 con schedule coseno.

La innovación técnica destacable no está en la arquitectura sino en la cuantización: se aplicó Q4_K_M con una importancia matrix en dominio, calculada sobre 300 ejemplos estratificados de entrenamiento (~494k tokens, 873 chunks). Según el autor, la imatrix recupera la recall que un Q4 sin calibrar pierde en logits limítrofes, y el catálogo de probabilidades en centésimas exactas (el modelo fue entrenado para emitir probabilidades de centésimas que suman exactamente 1.0) sobrevive al redondeo de Q4. No se usó QAT. El modelo se entrenó para responder al contrato System One de Jev / TypeSafe, con peticiones que incluyen `state`, `questions`, `type`, `instructions` y `criteria`.

## Capacidades

- Clasificación de PII por campo en tres niveles (`internal_use_only`, `confidential`, `prohibited`) siguiendo NIST SP 800-122 e IR 8066.
- Clasificación a nivel de registro completo (record tier), además del nivel de campo.
- Emisión de distribuciones de probabilidad por clase y una medida de confianza por respuesta.
- Salida estructurada conforme al contrato System One (`POST /v1/systemone`), con validación de esquema, suma exacta de probabilidades y envelope.
- Razonamiento sobre identificadores directos y cuasi-identificadores (mapeo de impacto NIST).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo se describe como "System One" (clasificación directa, no razonamiento multi-paso).
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de clasificación con contrato JSON, cuantización imatrix para bajo consumo de memoria; sin visión ni audio (ruta de texto únicamente).

## Casos de uso

- Clasificación de campos PII en pipelines de datos sanitarios: el modelo etiqueta campos como `patient_mrn` o `dept` con su nivel de confidencialidad, lo que permite decidir qué columnas se pueden procesar, enmascarar o deben bloquearse antes de un ETL, gracias a su mapeo directo a NIST SP 800-122.
- Puerta de cumplimiento previa a procesamiento: integrado como paso de validación en un servicio que recibe registros JSON, el modelo devuelve `prohibited` con probabilidad y confianza, de modo que el orquestador puede rechazar registros con identificadores directos antes de que lleguen a otros modelos o bases de datos.
- Enmascarado selectivo en atención al cliente: en un CRM que almacena conversaciones y metadatos, el clasificador identifica campos con credenciales o números de cuenta financiera (recall 0.974 y 1.000 respectivamente en la evaluación del autor) para aplicar redacción automática.
- Despliegue en portátiles de analistas con VRAM limitada: con ~1.5 GiB de buffers GPU más ~2.1 GiB de embeddings mapeados en CPU a ctx 2048, cabe en un portátil con Radeon 780M y 4 GB de memoria unificada, lo que permite clasificar PII localmente sin enviar datos a la nube.
- Auditoría de datasets abiertos: el modelo se evaluó sobre nvidia/Nemotron-PII, por lo que puede usarse para etiquetar y auditar corpus antes de publicarlos, detectando plantillas biométricas, credenciales y datos médicos.
- Filtrado en pipelines de CI/CD de datos: como servicio llama.cpp expuesto en `127.0.0.1:8080` con `--metrics`, se puede insertar en un job que valide registros de prueba y falle si aparece PII `prohibited`, con throughput de ~45 tok/s en el proxy RX 470.
- Preetiquetado para revisión humana: dado que es un clasificador y no una garantía, sirve como primera pasada que prioriza registros para revisión manual en flujos de alta criticidad.

## Benchmarks y rendimiento

Evaluación externa sobre nvidia/Nemotron-PII (document-disjoint), sobre las mismas 520 peticiones en tres cuantizaciones del mismo ajuste fino:

| Métrica | Q4 imatrix (este) | Q8_0 | Q4 plain |
|---|---|---|---|
| Schema-valid / exact-sum / argmax / envelope | 1.0000 | 1.0000 | 0.9981 / 1.0000 |
| Field macro-F1 | 0.9317 | 0.9341 | 0.9002 |
| Prohibited recall (field) | 0.9375 | 0.9306 | 0.8403 |
| Prohibited recall (record) | 0.8806 | 0.8955 | 0.7612 |
| Record-tier accuracy | 0.8992 | 0.9147 | 0.8527 |

Recall de `prohibited` por categoría (nivel de campo), donde el modelo es históricamente más débil:

| Categoría | Gold-prohibited | Q4 imatrix | Q8_0 |
|---|---|---|---|
| biometric_template | 18 | 0.556 | 0.500 |
| credentials_or_secrets | 38 | 0.974 | 0.974 |
| financial_account_number | 34 | 1.000 | 1.000 |
| medical_health_information | 40 | 1.000 | 1.000 |
| ssn | 14 | 1.000 | 1.000 |

Sobre la porción completa de imatrix de 870 filas: schema-valid 870/870 (1.000), field macro-F1 0.932, todas las puertas bloqueadas en PASS.

## Requisitos de hardware

- VRAM estimada: ~1.5 GiB de buffers GPU más ~2.1 GiB de embeddings mapeados en CPU a contexto 2048 (medido). llama.cpp mantiene automáticamente los tensores grandes de Per-Layer Embedding en RAM, sin necesidad de `-ot`.
- GPU recomendadas: AMD RX 470 (8 GB, RADV/Vulkan) como proxy validado; objetivo declarado Radeon 780M (4 GB de memoria unificada). No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en GPUs integradas o discretas modestas con memoria unificada de 4 GB o más; el tamaño del archivo GGUF es de 3.18 GiB.
- Opciones de despliegue: llama.cpp con soporte de Gemma-4 (build ≥ 12731), mediante `llama-server` con `-ngl 99 -c 8192 -b 2048 -ub 512 --jinja`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: ~45 tok/s de decodificación observados en la RX 470; se espera que la 780M iguale o supere esa cifra. No se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento PII | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-pii-systemone (este) | ~4.63B totales / ~2B efectivos | hasta 8192 (ejemplo) | field macro-F1 0.9317; prohibited recall field 0.9375 | Apache-2.0 | GGUF en HF |
| Q8_0 del mismo ajuste fino | ~4.63B | hasta 8192 | field macro-F1 0.9341; prohibited recall field 0.9306 | Apache-2.0 | misma familia |
| Q4 plain del mismo ajuste fino | ~4.63B | hasta 8192 | field macro-F1 0.9002; prohibited recall field 0.8403 | Apache-2.0 | misma familia |

No se dispone de datos de otros modelos comparables de clasificación de PII en la información proporcionada; la comparativa se limita a las cuantizaciones del mismo ajuste fino.

## Limitaciones y advertencias

- Las plantillas biométricas son la categoría más débil: ~0.55 de recall en esta porción y ~0.65 en el conjunto externo completo; se espera perder parte de la PII biométrica.
- Es un clasificador, no una garantía: el autor recomienda revisar las salidas de alto riesgo.
- Entrenado con datos PII sintéticos (etiquetados por reglas) y abiertos; no se garantiza cobertura de todos los dominios ni locales.
- Los números reportados provienen de un subconjunto de 520/870 filas del conjunto externo de 3.377 filas, no de un informe completo entregado.
- Solo soporta inglés; no hay capacidades multilingües.
- Licencia Apache-2.0 heredada del modelo base; se requiere atribución a Google según los términos de Apache-2.0.
- Riesgo de alucinación en la clasificación: puede asignar tiers incorrectos en campos ambiguos o poco representados.
- Depende de una build de llama.cpp con soporte de Gemma-4 (≥ 12731); versiones anteriores no cargarán el GGUF.
- Sin datos publicados sobre sesgos específicos más allá de la debilidad en biometría.

## Enlaces

- Hugging Face: https://huggingface.co/sheigl/gemma-4-pii-systemone-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de evaluación: https://huggingface.co/datasets/nvidia/Nemotron-PII
- NIST SP 800-122 (guía de protección de PII): https://csrc.nist.gov/pubs/sp/800/122/final
- NIST IR 8066 (razonamiento sobre identificadores directos y cuasi-identificadores): https://csrc.nist.gov/pubs/ir/8066/final
- llama.cpp: https://github.com/ggml-org/llama.cpp
