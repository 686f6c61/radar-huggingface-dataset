# tsubu-ai/modernbert-ja-70m-economy-sentiment

## Resumen

modernbert-ja-70m-economy-sentiment es un clasificador de sentimiento economico y empresarial en japones, desarrollado por tsubu-ai. Se trata de un ajuste fino (fine-tuning) del modelo base sbintuitions/modernbert-ja-70m, un transformer de arquitectura ModernBERT con 70,2 millones de parametros, especializado en etiquetar textos breves sobre situacion comercial en cinco niveles: malo, algo malo, sin cambios, algo bueno y bueno.

El modelo resuelve un problema concreto: la clasificacion automatica de comentarios de coyuntura economica en japones, tomando como referencia los comentarios de la Encuesta de Vigilantes de la Economia (景気ウォッチャー調査) del Gabinete de Japon. Esta disenado para agregar sentimiento de negocio a partir de resenas, noticias, informes diarios o encuestas, sin necesidad de instalar analizadores morfologicos como MeCab.

Su relevancia actual radica en que ofrece una alternativa ligera (71 MB en cuantizacion int8) y de alto rendimiento en CPU para construir indices de difusion estilo diffusion index a partir de texto, con un rendimiento claramente superior al de modelos genericos de sentimiento en japones aplicados a texto economico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 70.152.581 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_length 192; truncamiento a 192 en el ejemplo ONNX) |
| Tipos de cuantizacion | ONNX int8 dinamica (onnxruntime); fp32 en safetensors y ONNX |
| Idiomas soportados | japones (ja) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde sbintuitions/modernbert-ja-70m y adaptado a clasificacion de secuencias con cinco clases de salida. No emplea analizador morfologico externo: el tokenizador es un PreTrainedTokenizerFast que procesa el texto japones directamente.

El ajuste fino se realizo sobre 60.000 comentarios muestreados (semilla 0) del tramo 2015-01 a 2024-08 del split de entrenamiento del dataset retarfi/economy-watchers-survey, fusionando los juicios "actual" y "futuro". Se eliminaron los textos que aparecian tambien en validacion o test. El entrenamiento consistio en 3 epocas, learning rate 5e-5, batch 32 y longitud maxima de 192 tokens. No se menciona en la informacion disponible el uso de RLHF ni DPO, algo esperable en un modelo discriminativo de este tamano.

## Capacidades

- Clasificacion de texto en japones en cinco niveles de sentimiento economico: bad, slightly_bad, unchanged, slightly_good, good.
- Agregacion a tres clases (negativo, neutro, positivo) sumando probabilidades.
- Calculo de una puntuacion 0-1 por texto mediante la esperanza de las cinco probabilidades, con pesos tipo diffusion index (×=0, ▲=0,25, □=0,5, ○=0,75, ◎=1).
- Procesamiento de texto japones sin dependencia de MeCab ni otros analizadores morfologicos.
- Inferencia en CPU y navegador mediante ONNX (incluida cuantizacion int8 dinamica).
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo puramente discriminativo.

## Casos de uso

- Monitorizacion de coyuntura economica: procesar lotes de comentarios de encuestas o informes y agregar la puntuacion 0-1 por mes para construir una serie tipo diffusion index, aprovechando que el modelo fue entrenado con la propia metodologia de la encuesta.
- Analisis de resenas y feedback de clientes: clasificar comentarios sobre ventas, pedidos o precios en cinco niveles para detectar deterioro o mejora de la percepcion comercial.
- Procesamiento de noticias economicas: etiquetar titulares y parrafos breves sobre empresas, precios o contratacion, integrandolo en un pipeline de analisis de mercado en tiempo casi real.
- Analisis de informes diarios internos: agregar el sentimiento de partes de situacion redactados por empleados o comerciales, sin necesidad de infraestructura de NLP compleja.
- Enriquecimiento de encuestas abiertas: convertir respuestas de texto libre en etiquetas cuantitativas y puntuaciones continuas para tabulacion automatica.
- Despliegue en el navegador o en dispositivos sin GPU: usar el ONNX int8 (71 MB, 7,3 ms por texto en CPU M1 Max) para clasificacion local en paneles o aplicaciones web ligeras.
- Filtrado y priorizacion de alertas: detectar automaticamente comentarios negativos sobre pedidos o contratacion para escalarlos a revision humana.

## Benchmarks y rendimiento

Evaluacion sobre 5.000 comentarios de test del split temporal del dataset (entrenamiento 2015-01 a 2024-08; test 2025-10 a 2026-10), con semilla 0:

| Modelo | Parametros | 5 clases acc / macro-F1 | 3 clases acc / macro-F1 |
|---|---|---|---|
| tsubu-ai/modernbert-ja-70m-economy-sentiment (este) | 70,2M | 0,677 / 0,513 | 0,743 / 0,751 |
| tsubu-ai/modernbert-ja-130m-economy-sentiment | 132,4M | 0,679 / 0,504 | 0,745 / 0,753 |
| koheiduck/bert-japanese-finetuned-sentiment | 110,6M | no disponible | 0,578 / 0,591 |
| christian-phu/bert-finetuned-japanese-sentiment | 111,2M | no disponible | 0,547 / 0,541 |
| Siempre "unchanged" | no disponible | 0,468 / no disponible | 0,468 / no disponible |

Rendimiento por variante de inferencia (mismos 5.000 comentarios; latencia en CPU Apple M1 Max, batch 1, mediana de 3 rondas):

| Variante | Fichero | 5 clases acc / macro-F1 | 3 clases acc / macro-F1 | ms/texto CPU |
|---|---|---|---|---|
| PyTorch fp32 | model.safetensors (281 MB) | 0,677 / 0,513 | 0,743 / 0,751 | 30,5 |
| ONNX fp32 | onnx/model.onnx (281 MB) | 0,677 / 0,513 | 0,743 / 0,751 | 11,6 |
| ONNX int8 | onnx/model_quantized.onnx (71 MB) | 0,681 / 0,503 | 0,743 / 0,750 | 7,3 |

## Requisitos de hardware

- VRAM estimada: el modelo fp32 ocupa aproximadamente 281 MB de pesos; la inferencia en GPU requiere menos de 1 GB de VRAM en la practica.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU sin problemas.
- Cabe holgadamente en GPU consumer e incluso en CPU y navegador: la variante ONNX int8 pesa 71 MB.
- Opciones de despliegue: transformers (pipeline de text-classification), onnxruntime, text-embeddings-inference, Transformers.js (no probado por el autor, segun la model card).
- Latencia: 7,3 ms por texto en CPU M1 Max con ONNX int8, 11,6 ms con ONNX fp32 y 30,5 ms con PyTorch fp32 (batch 1). No se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 3 clases acc / macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsubu-ai/modernbert-ja-70m-economy-sentiment | 70,2M | no disponible | 0,743 / 0,751 | cc-by-4.0 | Hugging Face |
| tsubu-ai/modernbert-ja-130m-economy-sentiment | 132,4M | no disponible | 0,745 / 0,753 | no disponible | Hugging Face |
| koheiduck/bert-japanese-finetuned-sentiment | 110,6M | no disponible | 0,578 / 0,591 | no disponible | Hugging Face |
| christian-phu/bert-finetuned-japanese-sentiment | 111,2M | no disponible | 0,547 / 0,541 | no disponible | Hugging Face |

El modelo de 130M de la misma familia obtiene resultados practicamente identicos con casi el doble de parametros, mientras que los modelos genericos de sentimiento en japones rinden muy por debajo en texto economico (uso fuera de dominio).

## Limitaciones y advertencias

- La precision en cinco niveles tiene un techo bajo: la etiqueta refleja el juicio global del encuestado y la misma frase puede clasificarse en niveles vecinos por distintas personas.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de calibracion: las probabilidades pueden no estar bien calibradas fuera del dominio de la encuesta.
- Solo soporta japones; no hay capacidades multilingues.
- Entrenado con comentarios de la Encuesta de Vigilantes de la Economia; el rendimiento puede degradarse en otros dominios o registros.
- Longitud de contexto limitada en la practica: el entrenamiento uso max_length 192 y el ejemplo ONNX trunca a 192 tokens.
- Licencia cc-by-4.0: permite uso comercial con atribucion; conviene revisar las condiciones exactas antes de produccion.
- Los modelos comparativos genericos se evaluaron fuera de dominio, por lo que la comparacion debe interpretarse con cautela.
- La integracion con Transformers.js no fue probada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsubu-ai/modernbert-ja-70m-economy-sentiment
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Dataset de entrenamiento: https://huggingface.co/datasets/retarfi/economy-watchers-survey
- Paper de referencia (arxiv:2407.14727): https://arxiv.org/abs/2407.14727
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Modelo hermano de 130M: https://huggingface.co/tsubu-ai/modernbert-ja-130m-economy-sentiment
