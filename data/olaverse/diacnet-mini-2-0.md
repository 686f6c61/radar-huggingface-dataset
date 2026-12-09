# olaverse/diacnet-mini-2.0

## Resumen

diacnet-mini-2.0 es un modelo encoder-decoder de nivel de byte (byte-level) desarrollado por olaverse, especializado en la restauración de diacríticos, marcas tonales y vocales árabes (tashkeel) en texto sin marcar. Parte de google/byt5-small y se ha afinado para operar en 11 idiomas con un único conjunto de pesos de aproximadamente 300 millones de parámetros.

El modelo resuelve un problema concreto: la mayoría del texto digital en lenguas como yoruba, igbo, hausa, vietnamita o árabe se escribe sin sus marcas diacríticas o tonales, lo que dificulta la lectura, la pronunciación correcta y el procesamiento posterior. diacnet-mini-2.0 reconstruye esas marcas a partir del contexto, con una innovación destacable: un helper de alineación que garantiza que el texto original nunca se modifica (solo se añaden marcas), lo que da un cumplimiento del 100 % por construcción.

Es relevante ahora porque cubre 11 idiomas con un solo modelo pequeño (1,2 GB en fp32), incluye detección automática de idioma, admite pistas de significado para palabras ambiguas y añade árabe con dos modos (con y sin terminaciones de caso). Todo ello bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-small (encoder-decoder byte-level, transformer); 12 capas de encoder + 4 de decoder, d_model 1472, 6 cabezas |
| Parametros totales | 299.637.760 (aprox. 300M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana formal; la model card indica entrada de hasta unos 300 caracteres por llamada (el helper divide textos más largos) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 safetensors; la model card sugiere bf16 en GPU) |
| Idiomas soportados | yo (yoruba), ig (igbo), ha (hausa), vi (vietnamita), pl (polaco), tr (turco), pt (portugués), es (español), fr (francés), it (italiano), ar (árabe); más etiqueta `<auto>` para detección automática |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 1,2 GB); repositorio de 2,4 GB |

## Arquitectura y entrenamiento

diacnet-mini-2.0 es un fine-tune de google/byt5-small, un transformer encoder-decoder que opera directamente sobre bytes UTF-8 en lugar de tokens subword. Esta elección es clave para el problema: al trabajar a nivel de byte, el modelo puede representar de forma nativa caracteres con marcas combinantes (tonos yoruba, diacríticos vietnamitas, vocales árabes) sin depender de un vocabulario subword que fragmentaría esas marcas. La arquitectura concreta es de 12 capas de encoder y 4 de decoder, con dimensión de modelo 1472 y 6 cabezas de atención.

El entrenamiento se realizó sobre los datasets olaverse/diacnet-1.1-train y olaverse/diacbench. La model card no detalla el número exacto de tokens ni la composición completa del dataset, ni si se empleó RLHF o DPO; indica que es un fine-tune supervisado de text-to-text. Las innovaciones técnicas destacables incluyen: el esquema de etiquetas de idioma (`<yor>`, `<ibo>`, `<ara>`, `<auto>`, etc.), el modo árabe sin terminaciones de caso (`<ara-nocase>`), las pistas de significado con sintaxis `[g: word=meaning]` para palabras cuya vocalización depende del sentido (mejora la precisión en vietnamita de 0,53 a 0,78) y la preservación de marcas ya presentes en la entrada (99,9–100 %). El helper de alineación basado en difflib garantiza que el texto de entrada no se altere, tomando únicamente las marcas del output.

## Capacidades

- Restauración de diacríticos y marcas tonales en 11 idiomas desde un único modelo de 300M.
- Diacritización completa de árabe (tashkeel) con modo con terminaciones de caso (`<ara>`) y sin ellas (`<ara-nocase>`).
- Detección automática de idioma mediante la etiqueta `<auto>`, con una tasa de error a 0,0012 del tag explícito.
- Preservación de marcas ya presentes en el texto de entrada (99,9–100 %) y relleno del resto.
- Soporte de pistas de significado (`[g: word=meaning]`) para desambiguar palabras cuya vocalización depende del contexto.
- Alineación de salida que impide modificar el texto original: solo se añaden marcas.
- Procesamiento por fragmentos para textos largos (helper que divide en bloques de unos 300 caracteres).
- Generación de texto text-to-text genérica (pipeline text-generation), aunque su uso principal es la diacritización.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Normalización de corpus en lenguas africanas: restaurar tonos en textos yoruba, igbo o hausa antes de entrenar modelos de TTS o ASR, donde la ausencia de marcas degrada la pronunciación. El modelo reduce la tasa de error en yoruba de 0,174 a 0,081 frente a diacnet-1.1.
- Publicación editorial en vietnamita: añadir automáticamente los diacríticos tonales a textos escritos sin ellos (por ejemplo, entradas de teclado rápida o mensajes de usuarios), usando pistas de significado para palabras ambiguas.
- Preprocesado de árabe para NLP: aplicar tashkeel a texto clásico o religioso antes de tareas de análisis morfológico, con la opción `<ara-nocase>` para evitar terminaciones de caso cuando no se necesitan.
- Accesibilidad y lectura asistida: mejorar la legibilidad de textos en lenguas con diacríticos para hablantes nativos y estudiantes, garantizando que el texto original no se altere gracias al helper de alineación.
- Enriquecimiento de datasets multilingües: procesar grandes volúmenes de texto en 11 idiomas con un único modelo de 300M desplegable en GPU consumer, usando `<auto>` para no tener que etiquetar el idioma de cada fragmento.
- Integración vía API sin GPU: la model card ofrece el endpoint `POST /v1/diacritize` en la API de Olaverse, útil para aplicaciones que no quieren gestionar infraestructura propia.
- Limpieza y corrección de texto: la salida cruda (sin alineación) corrige además erratas, lo que permite usarla en pipelines de normalización lingüística.

## Benchmarks y rendimiento

La model card proporciona tasas de error (DER, diacritic error rate) en lugar de benchmarks estándar tipo MMLU o HumanEval, que no aplican a esta tarea.

| Comparación | Resultado |
|---|---|
| Yoruba vs diacnet-1.1 | DER 0,174 → 0,081 (2,1× menor); 9 % de frases exactas (antes 0,8 %) |
| vs diactag-2.0 | Mejor en polaco, portugués, español, francés e italiano; idéntico en hausa |
| Árabe clásico (`<ara>`) | DER 0,110 |
| Árabe sin terminaciones de caso (`<ara-nocase>`) | DER 0,082 |
| Detección automática `<auto>` | Diferencia de 0,0012 respecto al tag explícito |
| Pistas de significado en vietnamita | Precisión en palabras ambiguas 0,53 → 0,78 |
| Preservación de marcas existentes | 99,9–100 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no son aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 ocupan 1,2 GB; en bf16 aproximadamente 0,6 GB. Con overhead de inferencia, cabe holgadamente en GPUs de 4–8 GB.
- GPU recomendadas: cualquier GPU moderna con soporte bf16 (RTX 3060/4060 en adelante, A100, H100). La model card sugiere ejecutar en GPU con bf16 para lotes de entradas de longitud similar.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con al menos 4 GB de VRAM; también funciona en CPU en float32.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), text-generation-inference (según tags), endpoints compatibles; también la API de Olaverse sin GPU propia.
- Latencia y throughput: no disponibles de forma explícita; la model card recomienda batchear entradas de longitud similar con `padding="longest"` y `num_beams=1` para maximizar throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diacnet-mini-2.0 | 300M | 11 (yo, ig, ha, vi, pl, tr, pt, es, fr, it, ar) | Byte-level ByT5, diacritización multilingüe | Apache 2.0 | Hugging Face + API |
| diacnet-1.1 | no disponible | subconjunto (incluye yoruba) | Byte-level, versión previa | no disponible en la información | Hugging Face |
| diactag-2.0 | no disponible | 10 idiomas según comparación | Diacritización por etiquetado | no disponible en la información | Hugging Face |

diacnet-mini-2.0 supera a diactag-2.0 en 5 de 10 idiomas y a diacnet-1.1 en yoruba con una tasa de error 2,1 veces menor. No se dispone de datos de parámetros ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Ventana de entrada limitada a unos 300 caracteres por llamada; los textos más largos requieren el helper de fragmentación, lo que puede introducir inconsistencias en los límites entre fragmentos.
- El modelo está especializado en diacritización; no es un modelo generalista de generación, razonamiento o código, pese a la etiqueta text-generation.
- Riesgo de alucinación en la vocalización: puede asignar marcas incorrectas en palabras ambiguas o poco frecuentes; las pistas de significado mitigan pero no eliminan el problema (precisión de 0,78 en vietnamita ambiguo).
- Cobertura desigual entre idiomas: los resultados publicados se centran en yoruba y árabe; el rendimiento en turco, italiano o francés no se detalla con cifras.
- La salida cruda puede corregir erratas del texto original, lo que puede ser indeseable si se requiere fidelidad absoluta; el helper de alineación evita este efecto.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a dominios (redes sociales, texto médico, etc.).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (diacnet-1.1-train, diacbench) si se redistribuye el modelo.
- El modelo base byt5-small tiene una capacidad limitada; para vocabularios muy especializados o dominios técnicos puede requerir fine-tuning adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/diacnet-mini-2.0
- Modelo base: https://huggingface.co/google/byt5-small
- Versión previa: https://huggingface.co/olaverse/diacnet-1.1
- Modelo comparado: https://huggingface.co/olaverse/diactag-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/olaverse/diacnet-1.1-train
- Benchmark: https://huggingface.co/datasets/olaverse/diacbench
- Consola de desarrollador: https://console.olaverselab.com
- Documentación de la API: https://docs.olaverselab.com/api/diacritics/
