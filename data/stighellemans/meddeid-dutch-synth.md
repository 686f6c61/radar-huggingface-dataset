# stighellemans/meddeid-dutch-synth

## Resumen
meddeid-dutch-synth es un modelo de desidentificación (anonimización) de texto clínico en neerlandés desarrollado por stighellemans y publicado bajo la librería MedDeID. Detecta menciones de información personal identificable (PII) en notas clínicas devolviendo intervalos de caracteres (spans) etiquetados, con el objetivo de facilitar el tratamiento de datos sanitarios dentro del perímetro de gobernanza del propio usuario. Está entrenado exclusivamente con notas sintéticas: no se ha utilizado ningún registro real de pacientes.

El modelo se apoya en el encoder RobBERT-2023 (variante neerlandesa de RoBERTa) con dos cabezas de clasificación, una para detección de spans BIO y otra para clasificación de entidades en 14 clases. Con 124.455.185 parámetros, procesa ventanas solapadas de 512 tokens con 64 tokens de solapamiento y se distribuye como bundle autocontenido con tokenizer, configuración y pesos en safetensors, además de una conversión a OpenVINO INT8 para inferencia en CPU.

Su relevancia actual radica en que ofrece una alternativa reproducible y de código abierto (AGPL-3.0) para un problema con fuerte carga regulatoria (RGPD, secreto médico), con resultados publicados en el manuscrito asociado (arXiv:2609.10049) que lo sitúan como referencia frente a DEDUCE, GLiNER PII o filtros de privacidad multilingües.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RobBERT-2023) con dos cabezas de clasificación (detección BIO de 3 clases y clasificación de entidades de 14 clases) |
| Parámetros totales | 124.455.185 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana, con solapamiento de 64 tokens |
| Tipos de cuantización | FP32 original (pesos safetensors) y OpenVINO INT8 (calibrado con 128 notas sintéticas) |
| Idiomas soportados | Neerlandés (nl) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, OpenVINO (directorio `openvino/int8/`) |
| Pipeline | token-classification |
| Librería | meddeid |
| Tamaño del repositorio | 0.6 GB |
| Revisión RobBERT fijada | 1164b2df6d3ceb1735900c839da8de9bad1a99f9 |
| Revisión de los pesos OpenVINO | af8a4c5f0613f23d908f0fdf6d114c018bcef8fc |

## Arquitectura y entrenamiento
El modelo parte del encoder neerlandés RobBERT-2023 y añade dos cabezas: una de etiquetado BIO de tres clases para delimitar los spans y otra de clasificación de entidades en 14 categorías. La inferencia se realiza sobre ventanas solapadas de 512 tokens con 64 tokens de solapamiento, lo que permite cubrir notas clínicas más largas que la ventana nominal sin cortar entidades en los bordes. La exportación autocontenida fija la revisión exacta del checkpoint base de RobBERT para garantizar reproducibilidad.

El entrenamiento se realizó íntegramente sobre un corpus sintético: 6,493 documentos publicados en `stighellemans/meddeid-dutch-synthetic-corpus`. La selección de época se hizo con una partición de desarrollo creada por el autor y, una vez fijada, el modelo final se reinicializó y se ajustó durante 17 épocas sobre la totalidad de los documentos del corpus. No se emplearon notas reales de pacientes en ninguna fase.

## Capacidades
- Detección de PII en texto clínico neerlandés devolviendo spans con offsets de caracteres, que es el contenedor canónico de predicción (`spans`).
- Clasificación de entidades en 14 categorías mediante etiquetado BIO de tres clases.
- Procesamiento de notas más largas que 512 tokens mediante ventanas solapadas con 64 tokens de solapamiento.
- Recuperación asistida por metadatos aportados por el llamador (metadata-assisted recovery), condicionada a la exactitud y completitud de esos metadatos.
- Inferencia local y sin conexión: el bundle permite despliegue en entornos air-gapped.
- Aceleración en CPU x86-64 mediante backend OpenVINO INT8 (Python 3.11 o superior); PyTorch es el backend por defecto.
- No suministra generación de texto, razonamiento libre, visión, audio ni tool calling: es un modelo de etiquetado de secuencias.

## Casos de uso
- Desidentificación previa a la investigación clínica: procesar notas neerlandesas localmente para obtener spans de PII antes de compartir un conjunto de datos con un comité de ética o un colaborador externo, evitando el envío de texto sensible a servicios en la nube.
- Anonimización en el propio centro sanitario: integrar `Deidentifier.from_pretrained` en un servicio interno que procese las notas dentro del perímetro de gobernanza de la institución, con validación previa sobre una muestra local representativa.
- Etiquetado asistido (human-in-the-loop): usar los spans predichos como propuesta inicial en flujos de anotación, revisados por personal autorizado con la documentación de MedDeID para anotación y validación.
- Procesamiento por lotes en servidores sin GPU: la conversión OpenVINO INT8 está pensada para máquinas x86-64 con Python 3.11+ sin acelerador gráfico, lo que permite desplegar el modelo en infraestructura administrativa estándar.
- Verificación antes de liberar datos sintéticos o derivados: emplear el modelo como filtro de control en pipelines que generan documentación clínica sintética, comprobando que no se filtran identificadores.
- Entornos aislados y exportación a TensorRT: el bundle completo se puede pre-cargar con `hf download` para instalaciones air-gapped y conversiones posteriores, sin dependencia de la red durante la inferencia.
- Auditoría comparativa de herramientas: al publicarse en el manuscrito una comparación frente a DEDUCE, GLiNER PII y filtros de privacidad multilingües, sirve como línea base reproducible para evaluar alternativas en un banco propio.

## Benchmarks y rendimiento
Resultados publicados en la model card, tomados del manuscrito asociado. "Core PII recall" mide la recuperación de las partes identificativas marcadas por las subanotaciones del benchmark; "Non-PII redaction" mide el texto no identificativo eliminado innecesariamente.

| Sistema | Core PII recall — hospital | Core PII recall — synthetic | Core PII recall — primary care | Non-PII redaction — hospital | Non-PII redaction — synthetic | Non-PII redaction — primary care |
|---|---:|---:|---:|---:|---:|---:|
| MedDeID Dutch UZA | 98.9% | 88.1% | 87.0% | 0.24% | 1.85% | 0.29% |
| MedDeID Dutch synthetic (este modelo) | 96.1% | 99.8% | 90.3% | 0.83% | 0.28% | 1.22% |
| Belgian DEDUCE | 88.0% | 64.9% | 74.9% | 0.63% | 1.60% | 0.90% |
| Qwen3-8B | 84.2% | 92.5% | 60.8% | 0.88% | 1.34% | 0.31% |
| deidentify | 86.4% | 69.4% | 68.6% | 0.56% | 1.37% | 5.73% |
| GLiNER Multilingual PII | 76.6% | 75.9% | 70.4% | 2.11% | 2.55% | 3.42% |
| DEDUCE | 75.9% | 42.5% | 57.2% | 0.50% | 0.82% | 0.54% |
| OpenAI privacy filter | 72.1% | 54.2% | 66.9% | 0.61% | 1.28% | 11.46% |
| OpenMed multilingual privacy filter | 49.1% | 48.1% | 37.1% | 0.96% | 1.62% | 8.25% |

Los pesos hospitalarios de MedDeID Dutch UZA no se distribuyen públicamente. No se han publicado en la información disponible resultados de benchmarks generales del tipo MMLU, HumanEval o GSM8K, que además no aplican a un modelo de etiquetado de secuencias.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 124,5 M de parámetros, los pesos en FP32 rondan los 0,5 GB, por lo que el pico de memoria debería situarse muy por debajo de 2 GB incluyendo activaciones y tokenizer.
- GPU recomendadas: no disponibles en la información proporcionada; al tratarse de un encoder pequeño, cualquier GPU con al menos unos pocos GB de memoria sería suficiente en la práctica, aunque el autor no lo documenta.
- GPU de consumo: cabe previsiblemente en cualquier GPU de consumo moderna; no se publican cifras específicas por modelo.
- CPU: escenario principal documentado. OpenVINO INT8 sobre x86-64 con Python 3.11 o superior acelera el procesamiento sin GPU; para convertir a INT8 se usaron 128 notas sintéticas de calibración.
- Opciones de despliegue: librería `meddeid` (`Deidentifier.from_pretrained`, CLI `meddeid deidentify`), backend PyTorch por defecto, backend OpenVINO opcional, carga offline desde directorio local con `hf download` y exportación a TensorRT mencionada para instalaciones air-gapped.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (core PII recall, rango entre los tres conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meddeid-dutch-synth | 124,5 M | 512 tokens (ventanas con solapamiento) | 90,3%–99,8% | AGPL-3.0 | Pública en Hugging Face |
| MedDeID Dutch UZA | no disponible | 512 tokens (asume misma arquitectura) | 87,0%–98,9% | no disponible | Pesos no distribuidos públicamente |
| DEDUCE | no disponible | no disponible | 42,5%–75,9% | no disponible en esta ficha | Repositorio GitHub |
| Belgian DEDUCE | no disponible | no disponible | 64,9%–88,0% | no disponible en esta ficha | Repositorio GitHub |
| GLiNER Multilingual PII | no disponible | no disponible | 70,4%–76,6% | no disponible en esta ficha | Pública en Hugging Face |
| OpenAI privacy filter | no disponible | no disponible | 54,2%–72,1% | no disponible en esta ficha | Pública en Hugging Face |
| Qwen3-8B | 8B (aprox., según nombre del modelo) | no disponible | 60,8%–92,5% | no disponible en esta ficha | Pública en Hugging Face |

## Limitaciones y advertencias
- Los datos de entrenamiento son sintéticos: no cubren todas las especialidades clínicas, instituciones, estilos de redacción, formatos de identificador ni errores de documentación.
- El modelo puede pasar por alto identificadores reales y también puede eliminar texto clínicamente relevante.
- Los resultados publicados son estimaciones puntuales sobre conjuntos concretos y no garantizan el rendimiento en otra institución; se exige validación local para cada caso de uso.
- El modelo no anonimiza el texto por sí mismo: no garantiza la eliminación de todos los identificadores y no debe declararse un resultado como anónimo sin una evaluación de riesgo independiente.
- No se debe enviar texto clínico a la Space de demostración pública; el uso previsto es el procesamiento local.
- La recuperación asistida por metadatos depende de la exactitud y completitud de los metadatos que aporte el llamador.
- No está validado para idiomas distintos del neerlandés.
- Uso fuera de alcance: emplearlo como sistema de decisión clínica.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de puesta a disposición del código fuente para obras derivadas y uso en red, lo que condiciona su adopción en productos comerciales cerrados.
- Las diferencias individuales entre notas pueden quedar ocultas por puntuaciones globales similares; el autor recomienda revisar qué identificadores se enmascaran en ejemplos locales representativos antes de cambiar de backend.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/stighellemans/meddeid-dutch-synth
- Documentación de MedDeID: https://stighellemans.github.io/meddeid/
- Repositorio MedDeID: https://github.com/stighellemans/meddeid
- Corpus sintético: https://huggingface.co/datasets/stighellemans/meddeid-dutch-synthetic-corpus
- Benchmark sintético: https://huggingface.co/datasets/stighellemans/meddeid-dutch-synthetic-benchmark
- Manuscrito asociado: https://arxiv.org/abs/2609.10049
- DOI: https://doi.org/10.57967/hf/10304
- Belgian DEDUCE: https://github.com/stighellemans/belgian-deduce
- DEDUCE: https://github.com/vmenger/deduce
- deidentify (Nedap): https://github.com/nedap/deidentify
- Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- GLiNER Multilingual PII: https://huggingface.co/urchade/gliner_multi_pii-v1
- OpenAI privacy filter: https://huggingface.co/openai/privacy-filter
- OpenMed multilingual privacy filter: https://huggingface.co/OpenMed/privacy-filter-multilingual
