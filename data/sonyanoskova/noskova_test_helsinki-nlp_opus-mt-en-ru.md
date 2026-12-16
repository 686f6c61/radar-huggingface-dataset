# sonyanoskova/Noskova_Test_Helsinki-NLP_opus-mt-en-ru

## Resumen

Noskova_Test_Helsinki-NLP_opus-mt-en-ru es un ajuste fino (fine-tuning) del modelo de traduccion automatica Helsinki-NLP/opus-mt-en-ru, desarrollado por el usuario sonyanoskova como ejercicio academico (examen numero 8). El objetivo declarado es evaluar como cambian las traducciones de un conjunto de frases en ingles tras un ajuste fino sobre un corpus paralelo muy pequeno de 80 pares de frases extraidos de Tatoeba.

El modelo mantiene la arquitectura MarianMT original (transformer encoder-decoder para traduccion) con 76.210.230 parametros y un tamano de repositorio de 0,3 GB en formato safetensors. Se trata de un experimento de validacion mas que de un modelo listo para produccion: el ajuste fino se realizo durante 3 epocas con 15 pasos de entrenamiento sobre 80 pares, y el resultado fue un descenso del BLEU respecto al modelo base (de 45,3745 a 42,4585 en 20 frases de prueba).

Su relevancia es principalmente documental y educativa: ilustra el efecto de un ajuste fino con datos insuficientes sobre un modelo de traduccion preentrenado y sirve como caso de estudio de sobreajuste y degradacion de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder, seq2seq) |
| Parametros totales | 76.210.230 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud maxima de secuencia usada en evaluacion: 454 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ru |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Helsinki-NLP/opus-mt-en-ru, un modelo MarianMT de traduccion ingles-ruso. MarianMT emplea una arquitectura transformer encoder-decoder estandar para tareas de traduccion automatica neuronal (NMT), con tokenizacion tipo SentencePiece. El modelo base fue entrenado originalmente por el proyecto OPUS de Helsinki-NLP sobre corpus paralelos multilingues.

El ajuste fino se realizo en Google Colab con la libreria Transformers y la clase Seq2SeqTrainer. Los datos proceden del archivo tatoeba-eng-rus.tsv del corpus Tatoeba (15.878 pares ingles-ruso). Tras eliminar duplicados por frases en ingles y en ruso, se seleccionaron aleatoriamente 100 pares (random_state=20) y se dividieron con train_test_split(train_size=0.8, seed=20) en 80 pares de entrenamiento y 20 de validacion. Los hiperparametros fueron: 3 epocas, batch size de 16 en entrenamiento y evaluacion, learning rate de 0,00002, weight_decay de 0,01 y 15 pasos de entrenamiento en total. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Traduccion automatica de texto de ingles a ruso (pipeline translation).
- Generacion de texto seq2seq mediante el pipeline de Transformers.
- Inferencia con decodificacion por busqueda (beam search); en la evaluacion se uso num_beams=4.
- Soporte de procesamiento por lotes (padding en la tokenizacion y generacion).
- Capacidad multilingue limitada a los dos idiomas del modelo base: ingles (entrada) y ruso (salida).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion de frases cortas ingles-ruso en entornos de prueba y demostracion: el modelo puede generar traducciones mediante el pipeline de Transformers, aunque su calidad es inferior al modelo base en los datos de evaluacion.
- Experimentos academicos de ajuste fino: sirve como referencia para estudiar el efecto de un corpus de entrenamiento minimo (80 pares) sobre un modelo NMT preentrenado.
- Analisis de sobreajuste y degradacion de BLEU: util como caso practico para ilustrar como un ajuste fino con pocos datos puede reducir la calidad respecto al modelo original.
- Prototipado docente de pipelines de traduccion con Seq2SeqTrainer: permite reproducir el flujo completo de carga, tokenizacion, generacion y evaluacion con SacreBLEU.
- Evaluacion comparativa de variantes de MarianMT: puede usarse como punto de comparacion frente al modelo base Helsinki-NLP/opus-mt-en-ru en conjuntos de prueba reducidos.
- Integracion en notebooks de investigacion: el ejemplo de codigo de la model card permite cargar el modelo y tokenizador con MarianMTModel y MarianTokenizer para pruebas rapidas.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden a una evaluacion propia sobre 20 frases de validacion con beam search de 4 haces y longitud maxima de 454 tokens, con una unica referencia por frase:

| Modelo | BLEU (SacreBLEU) |
|---|---|
| Helsinki-NLP/opus-mt-en-ru (original) | 45,3745 |
| Noskova_Test_Helsinki-NLP_opus-mt-en-ru (ajustado) | 42,4585 |

El ajuste fino supuso un descenso de 2,916 puntos de BLEU en esa muestra. En 16 de las 20 frases las traducciones no cambiaron; en 4 cambiaron las formulaciones. La propia autora advierte que con 20 ejemplos no se puede juzgar la calidad en otros textos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 76,2 millones de parametros en safetensors (repo de 0,3 GB), la inferencia en precision completa requiere aproximadamente 0,3-0,6 GB de VRAM, y menos en cuantizacion de 8 o 4 bits.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, dado su tamano reducido (0,3 GB de pesos).
- Opciones de despliegue: Transformers (MarianMTModel y MarianTokenizer, segun el ejemplo de la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (muestra propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noskova_Test_Helsinki-NLP_opus-mt-en-ru | 76.210.230 | no disponible | 42,4585 | no disponible | Hugging Face (34 descargas) |
| Helsinki-NLP/opus-mt-en-ru (base) | no disponible en la informacion | no disponible | 45,3745 | no disponible | Hugging Face (modelo base referenciado) |

No se dispone de datos de otros modelos comparables (por ejemplo, otros modelos de traduccion en-ruso) en la informacion proporcionada; por tanto, la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El ajuste fino se realizo sobre solo 80 pares de entrenamiento y 15 pasos, lo que favorece el sobreajuste y explica el descenso de BLEU de 2,916 puntos frente al modelo base.
- La evaluacion se limita a 20 frases con una unica referencia por frase; no hay evidencia de generalizacion a otros dominios o textos mas largos.
- La model card documenta cambios de traduccion que alteran el matiz (por ejemplo, la perdida del valor condicional en "He would not dare to do such a thing"), lo que indica riesgo de errores semanticos.
- La licencia no esta disponible en los metadatos ni en la model card, por lo que no se puede confirmar el uso comercial.
- El modelo solo cubre la direccion ingles a ruso; no se documenta traduccion inversa ni otros idiomas.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, aunque al ser un modelo NMT de dominio general hereda los sesgos del corpus Tatoeba y del modelo base.
- El modelo tiene 34 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento.
- La fecha de creacion y actualizacion indicada en los metadatos es 2026-12-13, lo que debe tenerse en cuenta al evaluar la vigencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sonyanoskova/Noskova_Test_Helsinki-NLP_opus-mt-en-ru
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ru
- Perfil del autor: https://huggingface.co/sonyanoskova
