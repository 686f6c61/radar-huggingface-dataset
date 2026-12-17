# TharunRompilli/newssumm-bart-base-multinews

## Resumen

NewsSumm++ BART-base es un ajuste fino de `facebook/bart-base` para resumen extractivo-generativo de noticias multi-documento, desarrollado por TharunRompilli en el marco del proyecto NewsSumm++ (prácticas de ML en Suvidha Foundation). El modelo toma varios articulos sobre un mismo tema, concatenados en un unico texto, y produce un resumen corto en ingles.

Se trata de un experimento a pequena escala: se entreno sobre solo 100 muestras del split de entrenamiento de Multi-News durante una epoca, con el objetivo de comparar una funcion de perdida estandar de entropia cruzada frente a una perdida ponderada por entidades nombradas. La version publicada es la de perdida estandar, que obtuvo mejores metricas en la evaluacion.

Con 139,47 millones de parametros y una ventana de contexto efectiva de 512 tokens, el modelo es relevante unicamente como referencia educativa y como linea base reproducible para experimentos de resumen multi-documento, no como sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder seq2seq) |
| Parametros totales | 139.470.681 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens de entrada (truncado en entrenamiento); salida truncada a 128 tokens en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas como llama.cpp o bitsandbytes, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/bart-base`, un transformer encoder-decoder con atencion completa bidireccional en el encoder y autorregresiva en el decoder. No incorpora innovaciones arquitectonicas propias: es un ajuste fino estandar con `transformers`.

El entrenamiento se realizo con un bucle personalizado en PyTorch sobre las primeras 100 muestras del split de entrenamiento de Multi-News. Los documentos de cada muestra se unieron en un unico texto sustituyendo los separadores `|||||` por espacios, se truncaron a 512 tokens y los objetivos a 128 tokens. Se uso AdamW con learning rate 5e-5, batch size 4, una epoca y semilla 42, sobre GPU de Google Colab. La perdida fue entropia cruzada estandar (peso de entidad 1.0); una ejecucion paralela con peso 2.0 sobre tokens dentro de entidades nombradas no se publico y obtuvo metricas inferiores. No se documenta RLHF, DPO ni datos adicionales de preentrenamiento.

## Capacidades

- Generacion de texto en ingles orientada a resumen abstractivo.
- Resumen multi-documento cuando los articulos se concatenan en una sola entrada.
- Resumen de un solo documento (funciona, aunque no fue el objetivo del ajuste).
- Generacion condicionada con beam search configurable (el autor recomienda 4 haces, min_length 50, max_length 200).
- No soporta tool calling, function calling ni uso como agente.
- No soporta vision, audio ni modo de razonamiento explicito.
- Multilingue: no; solo ingles.

## Casos de uso

- Linea base academica para experimentos de resumen multi-documento: permite reproducir la comparativa entre perdida estandar y perdida ponderada por entidades con un coste computacional minimo (una sola GPU consumer o Colab).
- Docencia y practicas de ajuste fino seq2seq: el repositorio documenta hiperparametros, datos y evaluacion de forma completa, lo que lo convierte en un ejemplo didactico de pipeline de fine-tuning con BART.
- Prototipado rapido de resumenes de noticias en ingles: para volcados de articulos sobre un mismo evento, el modelo produce resumenes de 50-200 tokens con una calidad superior a BART-large-cnn zero-shot en las metricas reportadas.
- Evaluacion de metricas: util para probar pipelines de ROUGE y BERTScore-F1 sobre un modelo pequeno antes de escalar a modelos mayores.
- Generacion de borradores de resumenes para revision humana en entornos internos no criticos, donde el coste de un error factual es bajo.
- Investigacion sobre sesgo de entidades: al existir una variante con perdida ponderada por entidades (no publicada), sirve como punto de partida para estudiar si la ponderacion mejora la fidelidad factual en resumenes.

## Benchmarks y rendimiento

Evaluacion sobre 50 muestras del split de test de Multi-News, generacion con beam search (4 haces, min_length 50, max_length 200) y metricas ROUGE y BERTScore-F1:

| Modelo | ROUGE-1 | ROUGE-2 | ROUGE-L | BERTScore-F1 |
|---|---|---|---|---|
| BART-large-cnn (zero-shot) | 0,2347 | 0,0726 | 0,1444 | 0,8529 |
| DistilBART-cnn (zero-shot) | 0,2696 | 0,0902 | 0,1590 | 0,8500 |
| BART-base fine-tuned, perdida estandar (este modelo) | 0,3545 | 0,1223 | 0,1854 | 0,8578 |
| BART-base fine-tuned, perdida ponderada por entidades (no publicado) | 0,3314 | 0,1136 | 0,1723 | 0,8549 |

Nota del autor: las cifras de este modelo provienen de la re-ejecucion usada para guardar y subir el modelo; una ejecucion anterior del mismo codigo dio ROUGE-1 0,3554 y ROUGE-L 0,1857, por no determinismo de GPU. Las filas de baseline y de perdida ponderada provienen de la ejecucion anterior.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos mas activaciones; en fp16/bf16 alrededor de 0,3 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 4090, A100, H100). El entrenamiento original se hizo en Google Colab.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU con latencia aceptable para textos cortos.
- Opciones de despliegue: `transformers` con `pipeline("summarization")`, TorchServe o FastAPI con transformers; exportacion a ONNX posible aunque no documentada por el autor. No hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-1 (Multi-News test, 50 muestras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NewsSumm++ BART-base (este modelo) | 139,47 M | 512 tokens | 0,3545 | Apache 2.0 | Hugging Face |
| BART-large-cnn (zero-shot) | ~406 M | 1024 tokens | 0,2347 | MIT | Hugging Face |
| DistilBART-cnn (zero-shot) | ~306 M | 1024 tokens | 0,2696 | MIT | Hugging Face |

El ajuste fino sobre 100 muestras mejora ROUGE-1 en unos 8,5 puntos frente a DistilBART-cnn zero-shot y en unos 12 puntos frente a BART-large-cnn zero-shot, a pesar de tener menos parametros y un contexto menor. La comparativa no es completamente justa: los baselines no fueron ajustados en Multi-News, y la evaluacion se hizo sobre solo 50 muestras sin test de significancia estadistica.

## Limitaciones y advertencias

- Entrenado con solo 100 ejemplos durante 1 epoca: el modelo esta lejos de converger y su rendimiento puede mejorar sustancialmente con mas datos.
- Evaluado sobre 50 muestras de test con una unica semilla; las diferencias frente a otros modelos no se sometieron a pruebas de significancia estadistica.
- ROUGE y BERTScore no capturan la fidelidad factual; el modelo puede generar resumenes con informacion incorrecta.
- Ventana de contexto de 512 tokens: los documentos largos se truncan, lo que provoca perdida de informacion en entradas multi-documento extensas.
- Solo ingles; no hay soporte multilingue.
- El autor indica explicitamente que no es un modelo de produccion ni debe usarse para fines factuales o sensibles.
- No se documentan sesgos especificos, pero al derivar de BART-base hereda los sesgos del corpus de preentrenamiento de Facebook.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas desaconsejan ese uso en la practica.
- No hay pesos cuantizados publicados ni benchmarks de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TharunRompilli/newssumm-bart-base-multinews
- Modelo base: https://huggingface.co/facebook/bart-base
- Blog post del autor: https://github.com/Rvstharun/entity-weighted-loss-summarization
- Dataset Multi-News (referencia): https://huggingface.co/datasets/alexfabbri/multi_news
