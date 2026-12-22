# Noor-Khan/noor-emotion-tiny-v1.0

## Resumen

Noor Emotion Tiny v1.0 es un clasificador de emociones en texto para ingles desarrollado por Noorullah Zamindar (Noor-Khan) como parte de su portafolio de modelos pequenos. Se trata de un encoder Transformer de 6.249.735 parametros entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados ni fine-tuning) sobre el conjunto GoEmotions en su version simplificada, con vocabulario construido unicamente a partir del split de entrenamiento.

El modelo asigna comentarios cortos de Reddit a una de siete clases: anger, disgust, fear, joy, sadness, surprise y neutral. Su relevancia es principalmente didactica y de referencia: demuestra que un transformer diminuto puede alcanzar una precision de 0,6512 y un macro-F1 de 0,5972 en un conjunto de test retenido, con un coste de entrenamiento de 260,1 segundos en una Tesla T4.

No es un modelo de proposito general ni un lector fiable de estados emocionales reales; el propio autor advierte explicitamente contra su uso en salud mental, seleccion de personal, moderacion o cualquier decision que afecte a personas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-norm, 4 bloques, d_model 256, 4 cabezas de atencion, MLP 1024, posiciones aprendidas, pooling con `<cls>` |
| Parametros totales | 6.249.735 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (incluyendo `<cls>`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de 4 bloques con normalizacion previa (pre-norm), dimension de modelo 256, 4 cabezas de atencion, capa MLP de 1024 y dropout de 0,2. Utiliza embeddings posicionales aprendidos y pooling mediante el token `<cls>`. El tokenizador es una expresion regular documentada sobre texto en minusculas, con un vocabulario de 12.000 tokens construido exclusivamente con el split de entrenamiento; las palabras no vistas se mapean a `<unk>` y el texto se trunca a 64 tokens con el padding enmascarado en la atencion.

El entrenamiento se realizo con AdamW, learning rate de 0,0005 con warmup y decaimiento coseno, batch de 64, 25 epocas, pesos de clase suaves basados en la inversa de la frecuencia (sqrt-inverse-frequency), label smoothing de 0,05, precision mixta, gradient clipping de 1,0 y semilla 42. El checkpoint publicado es el de mejor macro-F1 en validacion (epoca 2 de 25); el conjunto de test se uso una sola vez y no intervino en la seleccion.

Los datos provienen de GoEmotions `simplified` (Demszky et al., 2020, Apache-2.0): comentarios de Reddit en ingles con etiquetas humanas. Las 28 etiquetas finas se agruparon segun el esquema Ekman del paper mas neutral, descartando los comentarios con etiquetas mixtas. Tras el filtrado quedaron 39.555 ejemplos de entrenamiento, 4.946 de validacion y 4.968 de test.

## Capacidades

- Clasificacion de texto corto en ingles en siete clases de emocion: anger, disgust, fear, joy, sadness, surprise y neutral.
- Inferencia sobre frases de hasta 64 tokens; textos mas largos se truncan.
- Entrada en minusculas con tokenizacion por expresion regular y vocabulario cerrado de 12.000 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento, vision ni audio.
- No es un modelo generativo: no produce texto, solo etiquetas de clasificacion.

## Casos de uso

- Analisis exploratorio de sentimiento en foros y comunidades: el modelo puede etiquetar lotes de comentarios cortos en ingles para estudiar la distribucion de emociones en un corpus, con la advertencia de que la precision por clase es desigual (joy F1 0,7913 frente a anger F1 0,4528).
- Prototipado academico de pipelines de clasificacion: sirve como linea base reproducible para comparar tokenizadores, arquitecturas o esquemas de etiquetado en trabajos de investigacion sobre emociones en texto.
- Filtrado previo en datasets de investigacion: puede usarse para separar comentarios con emocion clara (joy, neutral) de los ambiguos antes de una anotacion humana, reduciendo el volumen a revisar.
- Educacion y demos de NLP: su tamano de 6,25 millones de parametros permite ejecutarlo en CPU y mostrar en clase el ciclo completo de entrenamiento desde cero, tokenizacion y evaluacion por clase.
- Analisis de reseñas o comentarios breves en ingles: para textos de una o dos frases, el modelo puede aportar una senal aproximada de emocion predominante que se combine con otras heuristicas.
- Deteccion de sorpresa o miedo en titulares cortos: las clases fear (F1 0,6707) y surprise (F1 0,5571) tienen un rendimiento razonable dentro del contexto de Reddit, util como senal auxiliar en sistemas de alerta temprana sobre contenidos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test retenido (usado una sola vez):

| Metrica | Valor |
|---|---|
| Test accuracy | 0,6512 |
| Test macro-F1 | 0,5972 |
| Validation accuracy / macro-F1 | 0,6555 / 0,5834 |
| Mejor epoca | 2 de 25 |
| Tiempo de entrenamiento | 260,1 s en Tesla T4 |

Rendimiento por clase en test:

| Clase | Precision | Recall | F1 | Soporte en test |
|---|---:|---:|---:|---:|
| anger | 0,4618 | 0,4441 | 0,4528 | 572 |
| disgust | 0,6071 | 0,4474 | 0,5152 | 76 |
| fear | 0,6437 | 0,7000 | 0,6707 | 80 |
| joy | 0,8252 | 0,7601 | 0,7913 | 1.863 |
| sadness | 0,6533 | 0,5194 | 0,5787 | 283 |
| surprise | 0,4877 | 0,6496 | 0,5571 | 488 |
| neutral | 0,6004 | 0,6295 | 0,6146 | 1.606 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 (6,25 millones de parametros equivalen a unos 25 MB de pesos mas buffers de activacion para secuencias de 64 tokens); en la practica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente. El entrenamiento de referencia se realizo en una Tesla T4.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, incluidas GPUs integradas.
- Opciones de despliegue: al ser un modelo de clasificacion con pesos safetensors, puede cargarse con la libreria `transformers` de Hugging Face o con PyTorch directamente; no se ha documentado soporte especifico para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponible. El entrenamiento completo de 25 epocas tardo 260,1 segundos en una Tesla T4, lo que da una idea del bajo coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noor Emotion Tiny v1.0 | 6.249.735 | 64 tokens | Clasificacion de emociones (7 clases, ingles) | MIT | Hugging Face |
| Modelos basados en BERT/RoBERTa fine-tuned sobre GoEmotions | no disponible en la informacion proporcionada | no disponible | Clasificacion de emociones | variable | Hugging Face |
| Clasificadores lineales (TF-IDF + regresion logistica) sobre GoEmotions | no disponible | no aplica | Clasificacion de emociones | variable | implementaciones abiertas |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa directa. La diferencia principal de Noor Emotion Tiny v1.0 es su entrenamiento desde cero con vocabulario propio, frente a los enfoques habituales que parten de checkpoints preentrenados.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no es un lector fiable de emociones humanas: aprende patrones de comentarios cortos de Reddit y no capta contexto, sarcasmo, cultura ni historia personal.
- Sesgos de datos: Reddit no representa al publico general; los comentarios se filtraron por longitud y contenido, las listas de palabras ofensivas condicionaron lo que quedo, y los anotadores eran hablantes nativos de ingles de India.
- Rendimiento desigual por clase: joy y neutral dominan el conjunto, de modo que la accuracy de 0,6512 sobreestima la calidad real; el macro-F1 de 0,5972 y la tabla por clase son las metricas honestas.
- Peor comportamiento esperado en escritura formal, otras variedades de ingles, documentos largos, code-switching y cualquier idioma distinto del ingles.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en clases minoritarias (disgust tiene solo 76 ejemplos en test).
- Restricciones de licencia: MIT permite uso comercial, pero el autor prohibe explicitamente su uso en salud mental, fines medicos, contratacion, decisiones escolares o laborales, moderacion, vigilancia o cualquier decision que afecte a personas.
- El contexto maximo de 64 tokens limita el analisis a frases muy cortas; textos mas largos se truncan sin aviso.
- El vocabulario cerrado de 12.000 tokens provoca que muchas palabras fuera de dominio se conviertan en `<unk>`.

## Enlaces

- Hugging Face: https://huggingface.co/Noor-Khan/noor-emotion-tiny-v1.0
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Paper de GoEmotions (Demszky et al., 2020): no disponible como enlace directo en la informacion proporcionada
- Repositorio de codigo: no disponible
- Demo: no disponible
