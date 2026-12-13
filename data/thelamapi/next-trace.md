# thelamapi/Next-Trace

## Resumen

Next Trace es un modelo de recuperación de evidencia (evidence retrieval) para tareas de question answering, desarrollado por el usuario thelamapi bajo la etiqueta next-lab. No es un modelo generativo ni un transformer de gran escala: es un reranker aprendido compuesto por 18 características léxicas y un perceptrón multicapa (MLP) de tres capas, acompañado de una cabeza de respuesta (answerability head) implementada como regresión logística sobre 9 características documentales. Su función es localizar la frase o frases de un documento en las que se sustenta la respuesta a una pregunta, o declarar explícitamente que el documento no contiene evidencia suficiente.

El modelo aborda un problema concreto: la abstención fiable en sistemas de QA extractivo. En lugar de generar texto, devuelve la posición de la evidencia y decide si debe responder o abstenerse, lo que lo hace útil como componente de verificación en pipelines RAG. Está entrenado sobre SQuAD 2.0 (inglés) y evaluado en XQuAD (inglés y turco), con soporte declarado para turco e inglés; el turco se trata en régimen zero-shot, sin texto turco en entrenamiento ni en el ajuste de umbrales.

La relevancia actual reside en su enfoque ligero: se ejecuta íntegramente en el navegador mediante un port a JavaScript, con paridad numérica verificada frente a la implementación de referencia (diferencia absoluta máxima de 1.665e-16 en 9 documentos). La licencia es CC BY-SA 4.0 y la librería declarada es numpy, lo que refleja que no depende de frameworks de deep learning pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reranker léxico: 18 características → MLP 18→32→32→1 (BCE) + cabeza de respuesta logística sobre 9 características documentales |
| Parametros totales | No disponible (MLP de 18→32→32→1 más regresión logística de 9 entradas; el autor no publica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa documentos completos por frases; sin ventana declarada) |
| Tipos de cuantizacion | No disponible (no aplica; pesos de red minúscula en numpy) |
| Idiomas soportados | Turco (tr) e inglés (en); el turco es zero-shot |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | No disponible (librería numpy; port a JavaScript para el Space) |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas. Primero, un módulo de segmentación y tokenización ligero: minúsculas con reglas específicas para turco, stems de 5 letras y listas de stop words en turco e inglés. Sobre cada frase se calculan 18 características que incluyen BM25 normalizado y por rango, masa IDF coincidente y ausente, mejor término clave ausente, Jaccard de 4-gramas de caracteres, solapamiento de bigramas, señales de tipo de pregunta (when/kaç frente a dígitos, who/kim frente a nombres en mayúscula), longitud, posición, puntuaciones de frases vecinas, fuerza del BM25 a nivel de documento, proporción de términos de la pregunta ausentes en todo el documento y números de la pregunta que faltan en la frase (por ejemplo, 2019 frente a 2020). Estas 18 características alimentan un MLP 18→32→32→1 entrenado con pérdida BCE.

La segunda etapa es una cabeza de respuesta: una regresión logística sobre 9 características del documento que decide si el documento es respondible. El MLP se entrenó sobre los artículos de entrenamiento de SQuAD 2.0 (split A, 126.503 preguntas) y la cabeza de respuesta sobre el split B. Los splits se hacen por título de artículo, y XQuAD y SQuAD dev son exclusivamente de test. Para generar ejemplos no respondibles durante el entrenamiento se formularon preguntas contra otro párrafo del mismo artículo. Los umbrales se fijaron en el split V: respondible con puntuación ≥ 0,60 y BM25 ≥ 2,79. No se reporta uso de RLHF ni DPO; el entrenamiento es supervisado con datos de SQuAD 2.0.

## Capacidades

- Selección de evidencia: identifica la frase o frases de un documento que sustentan la respuesta a una pregunta, en turco e inglés.
- Abstención explícita: declara que el documento no contiene evidencia suficiente cuando la cabeza de respuesta lo determina.
- Comparación con baseline BM25: el sistema integra y supera a BM25 en las métricas reportadas.
- Procesamiento de documentos completos por frases, sin ventana de contexto declarada.
- Ejecución en navegador: port línea a línea a JavaScript con paridad numérica verificada frente a la implementación de referencia.
- Soporte multilingüe limitado a turco e inglés, con turco zero-shot.
- No genera respuestas: solo localiza evidencia y decide sobre la respondibilidad.
- No se declara soporte de tool calling, function calling, agentes ni modos de razonamiento multi-paso.

## Casos de uso

- Verificación de respuestas en pipelines RAG: dado un documento recuperado y una pregunta, Next Trace marca la frase exacta que sustenta la respuesta, lo que permite validar la salida de un LLM generativo antes de mostrarla al usuario.
- Abstención en atención al cliente: si el documento de políticas no contiene la información solicitada, el modelo declara la ausencia de evidencia en lugar de forzar una respuesta, reduciendo respuestas incorrectas en dominios con documentación limitada.
- Búsqueda de evidencia en documentación técnica en turco: con rendimiento zero-shot medido en XQuAD-tr, puede desplegarse en corpus turcos sin entrenamiento específico, señalando la frase relevante para revisión humana.
- Moderación de contenido basada en fuentes: comprobar si una afirmación está respaldada por un documento de referencia y localizar la frase concreta que la sustenta o refuta.
- Evaluación de calidad de corpus de QA: usar la tasa de abstención y la precisión de evidencia para detectar preguntas no respondibles en conjuntos de datos de entrenamiento o validación.
- Demostración interactiva en navegador: el Space permite pegar cualquier documento y comparar el resultado con BM25 sin infraestructura de servidor, útil para prototipado y docencia.
- Filtrado previo en sistemas extractivos: como reranker de frases candidatas, reduce el conjunto de evidencia que pasa a etapas posteriores de un pipeline de QA.

## Benchmarks y rendimiento

Resultados reportados por el autor (BM25 + umbral → Next Trace):

| Conjunto de test | Preguntas | Trace accuracy | Evidence@1 en respondibles | Abstención correcta en no respondibles | Respondidas (respondibles) |
|---|---:|---:|---:|---:|---:|
| SQuAD2-dev (EN, no respondibles adversariales) | 11873 | 0,492 → 0,510 | 0,825 → 0,842 | 0,415 → 0,318 | 0,645 → 0,801 |
| XQuAD-tr (TR, zero-shot) | 2327 | 0,719 → 0,788 | 0,770 → 0,803 | 0,934 → 0,972 | 0,612 → 0,721 |
| XQuAD-en (EN) | 2319 | 0,732 → 0,820 | 0,803 → 0,824 | 0,953 → 0,965 | 0,606 → 0,790 |

En las preguntas no respondibles adversariales de SQuAD 2.0, la frase citada contenía la respuesta plausible pero incorrecta de los anotadores el 44,6 % de las veces con BM25 y el 51,6 % con Next Trace. El autor indica que los ejemplos de fallo de cada conjunto de test están en evaluation.json.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es un MLP de 18→32→32→1 más una regresión logística de 9 entradas, por lo que la huella de memoria es mínima y no requiere GPU para inferencia.
- GPU recomendadas: no aplica para inferencia; el autor reporta que el entrenamiento se realizó en una NVIDIA L4 con perfil completo.
- GPU de consumo: cabe sobradamente en cualquier GPU de consumo e incluso en CPU; el Space funciona íntegramente en el navegador.
- Opciones de despliegue: script inference.py con numpy, port a JavaScript para navegador y el Space de Hugging Face. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura.
- Latencia y throughput: no disponibles. La ejecución en navegador sugiere latencias bajas, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Next Trace | Reranker léxico + abstención | No disponible (MLP pequeño) | No disponible | tr, en | CC BY-SA 4.0 | Hugging Face + Space |
| BM25 (baseline) | Recuperación léxica | No aplica | No disponible | Cualquiera | Dominio público / variantes | Amplia |
| Modelos de QA extractivo tipo BERT | Transformer encoder | Cientos de millones | Típicamente 512 tokens | Multilingüe según variante | Variable | Amplia |

La comparación directa con modelos transformer de QA extractivo no está disponible en la información proporcionada; el autor solo compara contra BM25. No se dispone de datos de otros rerankers léxicos comparables en la documentación.

## Limitaciones y advertencias

- Selecciona frases de evidencia; no redacta la respuesta.
- Las características son léxicas: las paráfrasis sin solapamiento de palabras y las preguntas multi-hop son difíciles de resolver.
- Los documentos largos diluyen las estadísticas de BM25.
- El rendimiento en turco solo se ha medido sobre XQuAD traducido, no sobre corpus turcos nativos.
- En SQuAD2-dev, la abstención correcta en no respondibles empeora respecto a BM25 (0,415 → 0,318), aunque la tasa de respuesta en respondibles mejora (0,645 → 0,801); el equilibrio entre ambas métricas es un compromiso explícito.
- Licencia CC BY-SA 4.0: impone obligaciones de compartir bajo la misma licencia las obras derivadas, lo que debe evaluarse antes de uso comercial propietario.
- Los datos de entrenamiento (SQuAD 2.0 y XQuAD) son CC BY-SA 4.0, con las mismas obligaciones.
- No se declaran sesgos específicos más allá de los inherentes a los conjuntos de datos de origen.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de seleccionar una frase plausible pero incorrecta, como muestra el 51,6 % en no respondibles adversariales de SQuAD 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelamapi/Next-Trace
- Space de demostración: https://huggingface.co/spaces/thelamapi/Next-Trace
- SQuAD 2.0 (Rajpurkar et al., 2018): https://rajpurkar.github.io/SQuAD-explorer/
- XQuAD (Artetxe et al., 2020): https://github.com/facebookresearch/XLM
