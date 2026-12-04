# Yaditi/indic-climate-stance-indicbertv2

## Resumen

IndicClimate Stance Classifier es un modelo de clasificación de texto derivado de `ai4bharat/IndicBERTv2-MLM-only` y ajustado por el autor Yaditi para la detección de postura (stance detection) en tres clases —Favour, Against y None— respecto a la afirmación "Climate change and global warming is a serious concern". El modelo está pensado para texto de redes sociales y medios de comunicación en hindi, bengalí e inglés, lo que lo sitúa en el nicho del NLP para lenguas indias aplicado al análisis de discurso climático.

Arquitectura BERT encoder-only con 278 millones de parámetros, licencia MIT y pesos en formato safetensors. Su relevancia radica en cubrir una tarea de clasificación de postura multilingüe en un dominio (cambio climático) con escasa cobertura para lenguas indic, y en publicar métricas desglosadas entre un conjunto de test principal y un subconjunto "real-only" no templado que revela una brecha de generalización importante.

El modelo se distribuye como checkpoint de Hugging Face con pipeline `text-classification` y tres etiquetas mapeadas: `0: Favour`, `1: Against`, `2: None`. No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso, y su uso previsto es la inferencia de clasificación sobre secuencias de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (IndicBERTv2, base `ai4bharat/IndicBERTv2-MLM-only`) |
| Parametros totales | 278.043.651 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; típica de BERT, 512 tokens, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | hindi (hi), bengalí (bn), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | clasificación de texto, 3 clases (Favour / Against / None) |
| Modelo base | ai4bharat/IndicBERTv2-MLM-only |
| Tamano del repo | 1.1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de IndicBERTv2 en su variante MLM-only, un transformer encoder-only preentrenado de forma multilingüe sobre lenguas indias. Sobre ese checkpoint se aplica un ajuste supervisado para una tarea de clasificación de secuencias con tres etiquetas de postura. La model card no detalla hiperparámetros de entrenamiento, número de épocas, tasa de aprendizaje, composición exacta del dataset ni si se aplicó balanceo de clases; esa información no está disponible.

El dato más relevante del entrenamiento es la diferencia de rendimiento entre el test principal (n=3.369, 89,88 % de accuracy y 0,9012 de Macro F1) y el subconjunto "real-only" no templado (n=1.059, Macro F1 de 0,5533, con 0,6405 en bengalí real y 0,7504 en hindi real). Esa brecha sugiere que el conjunto principal contiene datos sintéticos o templados que inflan las métricas, y que la generalización a texto real de redes sociales es sensiblemente menor. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal ni mecanismos híbridos).

## Capacidades

- Clasificación de postura en tres clases (Favour, Against, None) sobre una afirmación climática fija.
- Procesamiento de texto en hindi, bengalí e inglés dentro de un mismo modelo.
- Clasificación de secuencias cortas propias de redes sociales y titulares de medios.
- Salida de etiqueta discreta apta para agregación estadística (conteo de posturas por corpus).
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidad multilingüe limitada a los tres idiomas declarados; no se documenta cobertura de otras lenguas indic.

## Casos de uso

- Monitorización de discurso climático en redes sociales: clasificar publicaciones en hindi, bengalí e inglés como a favor, en contra o neutras para medir la polarización de una campaña o evento climático concreto.
- Análisis de medios de comunicación: procesar titulares y cuerpos de noticia de medios indios e internacionales para cuantificar el tono editorial sobre el cambio climático a lo largo del tiempo.
- Investigación en ciencias sociales y comunicación: etiquetar corpus multilingües para estudios sobre percepción pública del cambio climático en India y Bangladés, usando la salida discreta para análisis estadístico.
- Moderación y análisis de comunidades online: detectar discurso contrario a la acción climática en foros y plataformas, con revisión humana posterior dado el riesgo de falsos positivos en texto real.
- Enriquecimiento de datasets para entrenamiento: preetiquetar grandes volúmenes de texto indic y usar el modelo como anotador débil en pipelines de weak supervision.
- Seguimiento de campañas de comunicación institucional: evaluar cómo evoluciona la postura de la audiencia ante mensajes de organismos climáticos, comparando proporciones de Favour/Against/None antes y después de una campaña.
- Filtrado previo en pipelines de análisis de opinión: como primera etapa barata (278 M parámetros, encoder) antes de modelos generativos más costosos, reduciendo el volumen a revisar.

## Benchmarks y rendimiento

| Conjunto | Tamano | Accuracy | Macro F1 |
|---|---|---|---|
| Validación | no disponible | no disponible | 0,9048 |
| Test principal held-out | 3.369 | 89,88 % | 0,9012 |
| Subconjunto real-only no templado | 1.059 | no disponible | 0,5533 |
| Subconjunto real-only, bengalí | no disponible | no disponible | 0,6405 |
| Subconjunto real-only, hindi | no disponible | no disponible | 0,7504 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos benchmarks no aplican a un modelo de clasificación de postura.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278 M parámetros × 4 bytes) y en torno a 0,6 GB en fp16; el repo ocupa 1,1 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo y solo aportan throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: Hugging Face `transformers` con pipeline `text-classification`, TorchServe, o exportación a ONNX Runtime para inferencia en CPU; no se documentan pesos GGUF para llama.cpp ni Ollama (no aplica a encoders de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por tamaño, la inferencia en GPU es de milisegundos por secuencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicClimate Stance Classifier (este) | 278 M | no disponible | Stance 3 clases, hi/bn/en | MIT | Hugging Face |
| ai4bharat/IndicBERTv2-MLM-only (base) | ~278 M | no disponible | MLM multilingüe indic | no disponible en esta ficha | Hugging Face |
| MuRIL (Google) | ~236 M | 512 | Clasificación/MLM multilingüe indic | Apache 2.0 | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 | Clasificación/MLM multilingüe | MIT | Hugging Face |

La comparativa se limita a encoders multilingües de tamaño similar; no se dispone de métricas de otros clasificadores de stance climático en hindi/bengalí para comparar rendimiento directamente. Los datos de MuRIL y XLM-RoBERTa corresponden a sus especificaciones públicas habituales y no a una evaluación sobre esta tarea.

## Limitaciones y advertencias

- La caída de Macro F1 de 0,9012 en el test principal a 0,5533 en el subconjunto real-only no templado indica una generalización débil a texto real de redes sociales; no debe asumirse el rendimiento del test principal en producción.
- El modelo está ajustado a una única afirmación climática ("Climate change and global warming is a serious concern"); su uso con otras afirmaciones o dominios no está validado.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre texto de redes sociales y medios, puede heredar sesgos de dominio, idioma y geografía.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en bengalí real (F1 0,6405) y en texto irónico o implícito.
- Cobertura lingüística limitada a hi, bn y en; no se garantiza comportamiento en otras lenguas indic ni en variantes dialectales.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base IndicBERTv2 puede tener condiciones propias que conviene verificar antes de un despliegue comercial.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes); no hay evidencia de uso en producción ni de robustez fuera del conjunto de evaluación del autor.
- No es un modelo generativo: no debe emplearse para tareas de generación, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yaditi/indic-climate-stance-indicbertv2
- Modelo base: https://huggingface.co/ai4bharat/IndicBERTv2-MLM-only
- Repositorio del proyecto (CSET346 Milestone 3): https://github.com/vanditagoel/NLP_Proj
- Paper de IndicBERTv2: no disponible en la información proporcionada
- Demo: no disponible
