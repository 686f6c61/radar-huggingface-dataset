# TharunRompilli/newssumm-bart-base-multinews

## Resumen

NewsSumm++ BART-base es un ajuste fino de `facebook/bart-base` orientado a la sumarizacion multdocumento de noticias. Lo desarrolla TharunRompilli en el marco del proyecto NewsSumm++ (practicas de ML en la Suvidha Foundation) como un experimento a pequena escala que compara una perdida de entropia cruzada estandar frente a una perdida personalizada ponderada por entidades. El repositorio contiene unicamente la variante con perdida estandar, que obtuvo mejores resultados en la comparacion.

El modelo parte de la arquitectura BART-base (transformer encoder-decoder, 139,47 millones de parametros) y se ha entrenado sobre los primeros 100 ejemplos del split de entrenamiento de Multi-News, con entradas truncadas a 512 tokens y objetivos a 128 tokens. Se trata de un modelo de investigacion y aprendizaje, no de un sumarizador listo para produccion, y el propio autor lo advierte explicitamente.

Su relevancia es limitada pero ilustrativa: sirve como referencia de como un ajuste fino minimo sobre BART-base supera en ROUGE a baselines zero-shot como BART-large-cnn o DistilBART-cnn en el subconjunto de evaluacion, y documenta de forma transparente el efecto de una perdida ponderada por entidades. No obstante, con 100 ejemplos y una sola epoca, esta lejos de la convergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART) |
| Parametros totales | 139.470.681 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada, 128 tokens de salida (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BART-base estandar: un transformer encoder-decoder con atencion bidireccional en el encoder y autorregresiva en el decoder, preentrenado originalmente por Facebook AI con objetivos de denoising. El ajuste fino se realizo con un bucle personalizado en PyTorch (no con el `Trainer` de transformers), usando AdamW, learning rate 5e-5, batch size 4, una sola epoca y semilla 42, sobre GPU de Google Colab.

Los datos de entrenamiento son los primeros 100 ejemplos del split de entrenamiento de Multi-News. Cada muestra se construye uniendo los documentos de entrada en un unico texto (sustituyendo los separadores `|||||` por espacios) y truncando a 512 tokens; los resumenes objetivo se truncan a 128 tokens. La perdida es entropia cruzada estandar (peso de entidad 1.0). En paralelo se entreno una variante con perdida ponderada por entidades (peso 2.0 en tokens dentro de entidades nombradas), que no se ha subido al repositorio y que obtuvo peores resultados. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de resumenes extractivo-abstraidos de noticias en ingles a partir de multiples documentos concatenados.
- Sumarizacion multdocumento: el modelo espera los documentos unidos por espacios, tal como se entreno.
- Generacion de texto condicionada (text2text-generation) dentro del pipeline de transformers.
- Decodificacion con beam search (la evaluacion uso 4 beams, min length 50, max length 200).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue no disponible: solo ingles.

## Casos de uso

- Prototipado academico de sumarizacion multdocumento: util como punto de partida reproducible para comparar perdidas o estrategias de entrenamiento sobre Multi-News en entornos con recursos limitados (Colab, una sola GPU).
- Experimentacion docente: sirve para ilustrar el flujo completo de ajuste fino de un encoder-decoder pequeno con un bucle de PyTorch propio, evaluacion con ROUGE y BERTScore, y publicacion en el Hub.
- Baseline de referencia en investigacion: permite medir cuanto mejora un modelo mayor o un ajuste con mas datos frente a este ajuste minimo de BART-base sobre el mismo subconjunto de test.
- Generacion de resumenes exploratorios de baja exigencia: para agregar varias noticias cortas en ingles y obtener un parrafo orientativo, siempre con revision humana posterior.
- Pruebas de pipeline de transformers: validacion de integracion del pipeline `summarization` con modelos ligeros (139 M de parametros, repo de 0,6 GB) en entornos de CI o demos.
- Estudio del sesgo de perdidas ponderadas: el repositorio documenta el resultado de una perdida ponderada por entidades, util para quien investigue tecnicas de enfasis en entidades nombradas en sumarizacion.

## Benchmarks y rendimiento

Evaluacion sobre 50 muestras del split de test de Multi-News (subconjunto de 500 tras limpieza basica), generacion con beam search (4 beams, min 50, max 200 tokens), metricas ROUGE y BERTScore-F1:

| Modelo | ROUGE-1 | ROUGE-2 | ROUGE-L | BERTScore-F1 |
|---|---|---|---|---|
| BART-large-cnn (zero-shot) | 0,2347 | 0,0726 | 0,1444 | 0,8529 |
| DistilBART-cnn (zero-shot) | 0,2696 | 0,0902 | 0,1590 | 0,8500 |
| BART-base fine-tuned, perdida estandar (este modelo) | 0,3545 | 0,1223 | 0,1854 | 0,8578 |
| BART-base fine-tuned, perdida ponderada por entidades (no subido) | 0,3314 | 0,1136 | 0,1723 | 0,8549 |

Nota del autor: las puntuaciones de este modelo provienen de la re-ejecucion usada para guardar y subir el modelo; una ejecucion anterior del mismo codigo dio ROUGE-1 0,3554 y ROUGE-L 0,1857, por no determinismo de la GPU. Las filas de baseline y de perdida ponderada provienen de la ejecucion anterior.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos mas activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- En fp16: alrededor de 0,3 GB de pesos, holgado en GPUs de 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.); tambien funciona en CPU para volumentes bajos.
- Cabe en GPU consumer: si, sin problema, incluidas GPUs de gama baja y entornos Colab gratuitos.
- Opciones de despliegue: pipeline de transformers, TGI (Text Generation Inference) para text2text, y exportacion a ONNX; no se documenta soporte nativo de llama.cpp ni Ollama (orientados a modelos causales, no a BART).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-1 (Multi-News, 50 muestras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NewsSumm++ BART-base (este modelo) | 139 M | 512 tokens entrada | 0,3545 | Apache 2.0 | Hugging Face |
| BART-large-cnn (zero-shot) | ~406 M | 1024 tokens | 0,2347 | MIT | Hugging Face |
| DistilBART-cnn (zero-shot) | ~123 M | 1024 tokens | 0,2696 | MIT | Hugging Face |

La comparacion es la publicada por el autor sobre el mismo subconjunto de test; los baselines son zero-shot y no estan ajustados a Multi-News, por lo que la ventaja del ajuste fino es esperable. No se dispone de comparacion con modelos especificamente ajustados a Multi-News en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 100 ejemplos y una epoca: esta muy lejos de la convergencia y no es un sumarizador de produccion.
- Evaluado sobre solo 50 muestras de test y una unica semilla; las diferencias entre modelos no se han sometido a pruebas de significancia estadistica.
- ROUGE y BERTScore no capturan la precision factual; el modelo puede generar resumenes inexactos o con alucinaciones.
- Solo soporta ingles.
- Ventana de entrada limitada a 512 tokens: los documentos largos se truncan, lo que puede perder informacion relevante.
- No apto para uso factual ni para dominios sensibles, segun el propio autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda los sesgos del preentrenamiento de BART-base y de la pequena muestra de Multi-News.
- El modelo con perdida ponderada por entidades mencionado en la model card no esta disponible en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TharunRompilli/newssumm-bart-base-multinews
- Modelo base: https://huggingface.co/facebook/bart-base
- Dataset Multi-News: https://huggingface.co/datasets/alexfabbri/multi_news
- Paper de BART: https://arxiv.org/abs/1910.13461
- Paper de Multi-News: https://arxiv.org/abs/1906.01738
- Documentacion del pipeline de sumarizacion de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.SummarizationPipeline
