# sahruljamil/chatbot-bpjs-indobert

## Resumen

Chatbot BPJS IndoBERT es un modelo de clasificación de intenciones (intent classification) en indonesio, obtenido mediante fine-tuning de `indobenchmark/indobert-base-p1` sobre un corpus sintético de preguntas administrativas relacionadas con el servicio de salud público indonesio BPJS Kesehatan. Lo desarrolla el usuario de Hugging Face `sahruljamil` como trabajo académico (Tugas Besar Pemrosesan Teks dan Suara Bahasa, Grupo 1, IF VII B, STT Cipasung).

El modelo tiene 124,5 millones de parámetros y una arquitectura BERT encoder-only (IndoBERT base). Su función es predecir una de 22 etiquetas de intent (por ejemplo `cek_status`, `bayar_iuran`, `rujukan`, `out_of_scope`) a partir de la pregunta del usuario; las respuestas del chatbot no las genera el modelo, sino que se recuperan de un fichero adjunto `intent_to_answer.json` que mapea intent a respuesta.

Es relevante como caso de estudio de clasificación de intenciones multilingüe y de comparación entre un transformer fine-tuneado y una línea base clásica TF-IDF + SVM. En la evaluación interna de 220 ejemplos, ambos modelos obtienen prácticamente los mismos resultados (accuracy 0,9545, F1 macro 0,9535), lo que cuestiona la necesidad de desplegar el transformer en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (IndoBERT base, `indobenchmark/indobert-base-p1`) |
| Parametros totales | 124.458.262 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de IndoBERT base; no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), tokenizer en `tokenizer.json` y `tokenizer_config.json` |
| Tarea | text-classification (intent classification) |
| Numero de etiquetas | 22 |
| Tamano del repositorio | 0,5 GB |
| Modelo base | `indobenchmark/indobert-base-p1` |

## Arquitectura y entrenamiento

El modelo es un BERT base encoder-only preentrenado en indonesio (IndoBERT base-p1) y fine-tuneado para clasificación de secuencias con 22 clases de salida. La entrada es texto con un preprocesamiento mínimo: se normalizan espacios sin alterar mayúsculas, signos de puntuación ni la forma original de las palabras.

El conjunto de datos es sintético y consta de 1.100 ejemplos de preguntas, con 50 ejemplos por intent para cada una de las 22 etiquetas. Los ejemplos se generaron a partir de 550 grupos de escenario con dos variantes de frase por escenario. La división se hizo por grupo de escenario para evitar fuga de datos entre entrenamiento y test: 880 ejemplos de entrenamiento y 220 de test. Para la búsqueda de hiperparámetros, los 880 ejemplos de entrenamiento se dividieron de nuevo por grupo de escenario en 704 de entrenamiento y 176 de validación. Se probaron tasas de aprendizaje de 2e-5 y 3e-5 hasta un máximo de seis épocas; la configuración seleccionada fue learning rate 3e-5 durante cinco épocas, con F1 macro de validación de 0,8839. El modelo final se reentrenó con los 880 ejemplos de entrenamiento. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa; se trata de un ajuste supervisado estándar de clasificación.

## Capacidades

- Clasificación de una pregunta en una de 22 etiquetas de intent: `antrean_online`, `bayar_iuran`, `cek_status`, `daftar_peserta`, `ganti_faskes`, `gawat_darurat`, `iuran`, `kartu_digital`, `kelas_rawat`, `layanan_ditanggung`, `mobile_jkn`, `out_of_scope`, `pengaduan`, `penutup`, `peserta_mandiri`, `peserta_pbi`, `prosedur_berobat`, `rawat_inap`, `rujukan`, `sapaan`, `tunggakan_denda`, `ubah_data`.
- No genera texto: emite una predicción de etiqueta; la respuesta se obtiene consultando `intent_to_answer.json`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multimodal: no incorpora visión ni audio.
- Solo procesa indonesio.

## Casos de uso

- Enrutamiento de consultas en un chatbot de atención administrativa de BPJS Kesehatan: el modelo clasifica la pregunta del usuario en un intent y el sistema devuelve la respuesta fija asociada, lo que evita generar respuestas abiertas en un dominio regulado.
- Filtrado de consultas fuera de ámbito: la etiqueta `out_of_scope` permite derivar a un canal humano o mostrar un mensaje de rechazo cuando la pregunta no trata de trámites administrativos del seguro.
- Triage hacia formularios o flujos concretos: las etiquetas como `cek_status`, `bayar_iuran`, `ganti_faskes` o `daftar_peserta` permiten mostrar el formulario o la página de trámite correcta sin intervención manual.
- Identificación de cierres y saludos (`penutup`, `sapaan`) para gestionar el fin de conversación y los turnos de cortesía en un diálogo encadenado.
- Comparación de enfoques de bajo coste frente a modelos clásicos: dado que TF-IDF + SVM iguala aproximadamente al transformer en la evaluación interna, este repo sirve para documentar y reproducir un estudio comparativo reproducible.
- Base para reentrenamiento en dominios administrativos similares: el pipeline de tokenización, etiquetas y flujo de entrenamiento por grupos de escenario es reutilizable al adaptar el modelo a otro catálogo de intents o idioma indonesio.
- Señal de derivación en producción: los intents de mayor riesgo (`gawat_darurat`, `rawat_inap`, `rujukan`) pueden usarse como disparador para mostrar un aviso administrativo y orientar al usuario hacia el canal de urgencias real, sin interpretar la salida como consejo clínico.

## Benchmarks y rendimiento

Evaluación única sobre 220 ejemplos de test, comparando con TF-IDF + SVM:

| Modelo | Accuracy | Precision macro | Recall macro | F1 macro | Errores |
| --- | ---: | ---: | ---: | ---: | ---: |
| TF-IDF + SVM | 0,9545 | 0,9614 | 0,9545 | 0,9542 | 10 de 220 |
| IndoBERT (este modelo) | 0,9545 | 0,9643 | 0,9545 | 0,9535 | 10 de 220 |

La validación interna del transformer durante la búsqueda de hiperparámetros alcanzó F1 macro 0,8839 con 176 ejemplos de validación. Los errores del modelo se concentran en intents adyacentes: `cek_status` confundida con `iuran` o `ganti_faskes`, `peserta_pbi` con `iuran`, `rawat_inap` con `gawat_darurat` y `rujukan` con `prosedur_berobat`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no realiza generación ni razonamiento generalista.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (124,5 M parámetros), más overhead de framework; en fp16 o bf16 ronda los 250 MB.
- CPU inferencia viable para lotes pequeños, dado el tamaño de la tarea (clasificación de secuencia corta).
- GPU recomendadas: no requiere GPU de centro de datos; cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente (RTX 3050, RTX 3060, RTX 4090). A100 o H100 no son necesarias.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Hugging Face Text Embeddings Inference (etiqueta `text-embeddings-inference`) y cualquier endpoint compatible con `transformers`. No hay GGUF publicado en el repositorio, por lo que llama.cpp u Ollama no son opciones directas sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño y la tarea, se espera baja latencia en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en este test | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Chatbot BPJS IndoBERT | 124,5 M | no disponible | Accuracy 0,9545 / F1 macro 0,9535 | no disponible | HF: `sahruljamil/chatbot-bpjs-indobert` |
| TF-IDF + SVM (línea base del mismo repo) | no disponible (muy reducido) | no disponible | Accuracy 0,9545 / F1 macro 0,9542 | no disponible | Documentado en la model card |
| `indobenchmark/indobert-base-p1` (modelo base) | ~124 M | no disponible | No evaluado para esta tarea | no disponible | HF público (modelo base) |

No se dispone de comparativas con otros modelos de clasificación de intents en indonesio en la información proporcionada.

## Limitaciones y advertencias

- El dataset es sintético y basado en escenarios con variaciones de frase estructuradas; la accuracy de 0,9545 es una métrica de test interno y no evidencia el rendimiento frente a preguntas reales de usuarios de BPJS.
- Las preguntas reales pueden contener erratas, abreviaturas, mezcla de idiomas, contexto adicional y formulaciones no cubiertas por el dataset, lo que degradará la precisión fuera de la distribución de entrenamiento.
- El intent `out_of_scope` solo cubre los temas fuera de alcance incluidos en el dataset; preguntas muy distintas pueden clasificarse erróneamente como un intent válido.
- El modelo no genera respuestas: no debe usarse como un chatbot generativo autónomo; las respuestas administrativas deben verificarse contra la normativa y canales oficiales de BPJS Kesehatan.
- El modelo no es una herramienta de consulta médica: no ofrece diagnósticos, recomendaciones de medicamentos ni decisiones clínicas.
- La licencia no está declarada en la información disponible, por lo que el uso comercial queda sin marco claro hasta que el autor la especifique.
- Uso prácticamente limitado al indonesio; no se ha validado en otros idiomas.
- Tamaño de test reducido (220 ejemplos) y sin validación externa; la diferencia frente a TF-IDF + SVM está dentro del margen del test.

## Enlaces

- Hugging Face: https://huggingface.co/sahruljamil/chatbot-bpjs-indobert
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
