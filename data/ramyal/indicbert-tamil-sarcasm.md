# RamyaL/IndicBERT-Tamil-Sarcasm

## Resumen

IndicBERT-Tamil-Sarcasm es un modelo de clasificacion de texto derivado de IndicBERTv2-MLM-only (AI4Bharat), ajustado por RamyaL para detectar sarcasmo en titulares en tamil. La tarea es una clasificacion binaria: la salida indica si un titular es sarcastico (etiqueta 1) o no sarcastico (etiqueta 0). El modelo resuelve un problema concreto de PLN para una lengua con recursos limitados: la deteccion automatica de sarcasmo en tamil, algo poco cubierto por los modelos multilingues genericos.

El ajuste se realizo sobre una version traducida al tamil del News Headlines Dataset for Sarcasm Detection (28.503 registros), usando IndicTrans2 para la traduccion ingles-tamil. El modelo tiene 278.042.882 parametros y un tamano de repositorio de 1,1 GB en formato safetensors, con arquitectura transformer encoder de tipo BERT y cabeza de clasificacion secuencial.

Es relevante ahora porque demuestra un flujo de trabajo reproducible para adaptar modelos Indic a tareas de analisis de sentimiento y pragmatica en lenguas indias, aunque su alcance es acotado: solo tamil, solo titulares y solo clasificacion binaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (IndicBERTv2-MLM-only) con cabeza de clasificacion secuencial |
| Parametros totales | 278.042.882 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | Tamil (ta) |
| Licencia | No disponible en la ficha del modelo; el modelo base IndicBERTv2 se distribuye bajo licencia MIT segun la model card |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | ai4bharat/IndicBERTv2-MLM-only |
| Tamano del repositorio | 1,1 GB |
| Etiquetas | 0 = no sarcastico, 1 = sarcastico |

## Arquitectura y entrenamiento

El modelo parte de IndicBERTv2-MLM-only, un transformer encoder de tipo BERT entrenado por AI4Bharat con objetivo de modelado de lenguaje enmascarado (MLM) sobre corpus monolingues de lenguas indias. Sobre esa base se anadio una cabeza de clasificacion secuencial para una tarea binaria. El ajuste se realizo con Hugging Face Transformers durante 3 epocas.

Los datos de entrenamiento proceden del News Headlines Dataset for Sarcasm Detection de Rishabh Misra, traducido del ingles al tamil con IndicTrans2 (modelo indic-trans2-en-indic-dist-200M). El conjunto total tiene 28.503 registros, divididos mediante muestreo estratificado en 22.802 de entrenamiento, 2.850 de validacion y 2.851 de test. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion binaria de texto en tamil: distingue titulares sarcasticos de no sarcasticos.
- Inferencia de tipo encoder con salida de logits por clase, adecuada para pipelines de clasificacion por lotes.
- Integracion con la libreria transformers y con text-embeddings-inference / endpoints compatibles segun los tags del repositorio.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Cobertura multilingue limitada al tamil; no se declaran otras lenguas.

## Casos de uso

- Moderacion de comentarios en plataformas tamil: el modelo puede puntuar titulares y comentarios breves para marcar contenido potencialmente sarcastico o ironico antes de revision humana, aprovechando su entrenamiento especifico en pragmatica del tamil.
- Analisis de medios de comunicacion: clasificacion por lotes de titulares de prensa tamil para estudios de sesgo, tono editorial o presencia de sarcasmo a lo largo del tiempo.
- Investigacion en PLN para lenguas indias: linea base reproducible para experimentos de deteccion de sarcasmo en tamil, con un test set estratificado de 2.851 ejemplos.
- Filtrado de datasets: etiquetado automatico de corpus tamil para separar titulares literales de titulares ironicos antes de entrenar otros modelos.
- Sistemas de alerta temprana en redes sociales: deteccion de titulares o frases sarcasticas que puedan indicar criticas encubiertas o campanas de desinformacion.
- Demostraciones educativas: ejemplo practico de ajuste fino de IndicBERTv2 con traduccion automatica de un dataset en ingles, util en cursos de NLP aplicado.
- Analisis de sentimiento pragmatico: como caracteristica auxiliar en pipelines de analisis de opinion en tamil, donde el sarcasmo invierte la polaridad aparente del texto.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test retenido (2.851 registros):

| Metrica | Resultado en test |
|---|---:|
| Test Loss | 0,9671 |
| Accuracy | 88,25 % |
| Precision | 88,38 % |
| Recall | 88,10 % |
| F1-score | 88,19 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,1 GB solo para pesos, mas overhead de activaciones y tokenizador; en la practica, entre 1,5 y 2 GB para lotes pequenos.
- En fp16/bf16: alrededor de 0,6 GB de pesos, con un consumo total tipico inferior a 1,5 GB.
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para produccion de alto throughput: A100, H100 o L4; para desarrollo, cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference (segun los tags del repositorio), y servidores de inferencia compatibles con modelos BERT; no se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia de milisegundos por ejemplo en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicBERT-Tamil-Sarcasm | 278 M | No disponible | Clasificacion binaria de sarcasmo en tamil | No disponible (base MIT) | Hugging Face |
| IndicBERTv2-MLM-only | No disponible en la informacion | No disponible | Modelado de lenguaje enmascarado en lenguas indias | MIT | Hugging Face |
| Modelos BERT multilingues (p. ej. mBERT) | No disponible en la informacion | No disponible | Clasificacion y embeddings multilingues | No disponible en la informacion | Hugging Face |

No se dispone de comparativas publicadas de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se entreno sobre titulares de noticias traducidos del ingles al tamil; puede no generalizar igual de bien a otros registros del tamil (conversacion, redes sociales, texto literario).
- La calidad de la traduccion automatica con IndicTrans2 puede introducir ruido y afectar a la deteccion de sarcasmo.
- El sarcasmo depende de contexto cultural, tono y conocimiento compartido que el modelo puede no capturar.
- Solo realiza clasificacion binaria: no identifica tipos, grados ni matices de sarcasmo.
- Licencia del modelo no declarada en la ficha; antes de uso comercial conviene verificar los terminos del modelo base IndicBERTv2 (MIT) y del dataset de origen.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; se recomienda validacion humana en aplicaciones sensibles.
- Cobertura linguistica limitada al tamil; no se declara soporte para otras lenguas indias.
- No se documentan sesgos especificos, pero al derivar de un dataset de titulares en ingles traducidos puede heredar sesgos de dominio y de traduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RamyaL/IndicBERT-Tamil-Sarcasm
- Modelo base IndicBERTv2-MLM-only: https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only
- Modelo de traduccion IndicTrans2: https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
- Dataset original News Headlines Dataset for Sarcasm Detection: https://www.kaggle.com/datasets/rmisra/news-headlines-dataset-for-sarcasm-detection
- Referencia IndicTrans2 (Gala et al., 2023): https://doi.org/10.18653/v1/2023.acl-long.693 (referencia asociada a IndicBERTv2; consultar la model card para el enlace exacto)
- Referencia IndicBERTv2 (Doddapaneni et al., 2023): https://doi.org/10.18653/v1/2023.acl-long.693
- Referencia Misra & Arora (2023): https://doi.org/10.1016/j.aiopen.2023.01.001
