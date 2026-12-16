# Tahir64506/biobert-urdu-symptoms

## Resumen

BioBERT Urdu Symptoms es un modelo de clasificación de texto derivado de `dmis-lab/biobert-base-cased-v1.2`, ajustado por Tahir64506 en el marco de un proyecto de clasificación de síntomas por voz en urdu de la Universidad Iqra. El modelo recibe una descripción de síntomas en inglés y predice una de 18 condiciones clínicas (desde bronquitis o neumonía hasta ataque de pánico o GERD). Forma parte de una cadena más amplia en la que el audio en urdu se transcribe con Whisper y se traduce al inglés con NLLB-200 antes de llegar al clasificador.

Con 108,3 millones de parámetros y una ventana de contexto de 128 tokens, es un modelo compacto de tipo encoder BERT, entrenado sobre frases en inglés generadas a partir de registros sintéticos de pacientes de DDXPlus. Su relevancia radica en que demuestra un pipeline completo de bajo coste para triaje preliminar multilingüe, aunque su naturaleza sintética y su alcance limitado a 18 condiciones lo sitúan en el terreno de la demostración académica, no del uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base model `dmis-lab/biobert-base-cased-v1.2`) |
| Parametros totales | 108.324.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (*fine-tuning*) de BioBERT base cased v1.2, un encoder transformer de 12 capas y 108 millones de parámetros preentrenado sobre literatura biomédica en inglés. La cabeza de clasificación se entrena para predecir 18 clases correspondientes a condiciones clínicas: exacerbación aguda de EPOC/infección, laringitis aguda, otitis media aguda, rinosinusitis aguda, sinusitis alérgica, anafilaxia, anemia, bronquitis, broncoespasmo/exacerbación asmática aguda, cefalea en racimo, GERD, gripe, ataque de pánico, neumonía, tuberculosis, infección del tracto respiratorio superior (URTI), faringitis viral y tos ferina.

Los datos de entrenamiento son frases en inglés construidas a partir de registros sintéticos de pacientes del dataset DDXPlus, con una partición de 65.300 ejemplos de entrenamiento, 8.163 de validación y 8.163 de test. El ajuste se realizó durante 3 épocas con tamaño de lote 32, tasa de aprendizaje 2e-5 y longitud máxima de 128 tokens. No se documentan técnicas de RLHF, DPO ni innovaciones de decodificación; se trata de un ajuste supervisado convencional sobre texto templado.

## Capacidades

- Clasificación de texto en inglés en 18 categorías de condiciones clínicas.
- Salida con probabilidades por clase (soporta `top_k` en el pipeline de transformers).
- Integración directa con el pipeline `text-classification` de Hugging Face.
- Compatible con Text Embeddings Inference y endpoints compatibles (según los tags del repositorio).
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.
- El soporte multilingüe es indirecto: el modelo solo procesa inglés; el urdu se gestiona en etapas externas (Whisper para ASR y NLLB-200 para traducción).

## Casos de uso

- Triaje preliminar en aplicaciones de salud digital: el modelo clasifica descripciones de síntomas en inglés y devuelve las tres condiciones más probables, útil como orientación inicial antes de derivar a un profesional.
- Investigación en pipelines de voz multilingüe: sirve como componente de clasificación en un sistema que convierte audio en urdu a texto y lo traduce al inglés, permitiendo evaluar el impacto de cada etapa (ASR, traducción, clasificación).
- Docencia y demostración de ajuste fino de BioBERT: el modelo ilustra un flujo completo de fine-tuning sobre datos sintéticos con métricas reproducibles.
- Prototipado de asistentes conversacionales de síntomas: al aceptar texto corto (hasta 128 tokens), encaja en diálogos breves de preguntas y respuestas sobre síntomas.
- Evaluación comparativa de modelos biomédicos: su rendimiento en el conjunto de test sintético (94,39% top-1) permite contrastar arquitecturas encoder en tareas de clasificación clínica controlada.
- Filtrado y enrutamiento en sistemas de atención: las predicciones top-3 (99,29% de acierto en test) pueden usarse para dirigir al paciente hacia el especialista o recurso adecuado en un entorno simulado.
- Análisis de sesgos y robustez en datos sintéticos: útil para estudiar cómo se degrada el rendimiento al pasar de texto templado a lenguaje natural real.

## Benchmarks y rendimiento

| Test | Accuracy (top-1) | Macro-F1 | Top-3 |
|---|---|---|---|
| Frases de test en inglés (8.163) | 94,39% | 94,54% | 99,29% |
| Sistema completo desde audio en urdu (150 clips generados por ordenador) | 62,00% | no disponible | 82,67% |

El autor advierte que la puntuación del sistema completo es optimista, ya que se introdujeron correcciones de texto tras revisar los mismos clips evaluados. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en FP32 para los 108 millones de parámetros, y menos de 0,3 GB en FP16 o int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU con latencia baja para textos cortos.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4090, GTX 1660 o incluso iGPU modernas.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (tag del repositorio), servidores de inferencia compatibles con endpoints de Hugging Face; también es convertible a ONNX o cuantizable con las herramientas estándar de Hugging Face.
- Latencia y throughput estimados: no disponible en la información proporcionada; por tamaño y longitud de entrada (128 tokens), se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tahir64506/biobert-urdu-symptoms | 108,3 M | 128 tokens | Clasificación de 18 síntomas | no disponible | Hugging Face |
| dmis-lab/biobert-base-cased-v1.2 | 108,3 M | 512 tokens | Modelo base biomédico | Apache 2.0 (según el repositorio original) | Hugging Face |
| dmis-lab/biobert-v1.1 | 108,3 M | 512 tokens | Modelo base biomédico | Apache 2.0 (según el repositorio original) | Hugging Face |
| Modelos de clasificación clínica basados en RoBERTa | ~125 M | 512 tokens | Clasificación de texto biomédico | variable | Hugging Face |

La comparativa se limita a modelos encoder de tamaño similar; no se dispone de resultados de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos y templados; el rendimiento con lenguaje natural de pacientes reales será previsiblemente inferior.
- Solo cubre 18 condiciones; cualquier otra enfermedad se fuerza a una de esas clases, generando predicciones incorrectas con alta confianza.
- El modelo puede mostrarse seguro incluso cuando se equivoca (calibración no documentada).
- El sistema completo desde audio en urdu obtiene 62,00% top-1 en 150 clips, y esa cifra es optimista por correcciones manuales posteriores.
- No es un dispositivo médico ni debe usarse para diagnóstico; el propio autor recomienda acudir a un profesional sanitario.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Solo procesa inglés; el soporte de urdu depende de etapas externas de ASR y traducción.
- Ventana de contexto de 128 tokens, insuficiente para descripciones largas de síntomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tahir64506/biobert-urdu-symptoms
- Modelo base: https://huggingface.co/dmis-lab/biobert-base-cased-v1.2
- Repositorio de BioBERT: https://github.com/dmis-lab/biobert
- Dataset DDXPlus (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Whisper (OpenAI): https://github.com/openai/whisper
- NLLB-200 (Meta): https://huggingface.co/facebook/nllb-200-distilled-600M
