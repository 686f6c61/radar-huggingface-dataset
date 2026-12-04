# Torick63/zipa-small-crctc-500k-onnx-int8

## Resumen

ZIPA-small (CR-CTC, 500k steps) es un sistema de reconocimiento fonético que transcribe audio de voz a secuencias de caracteres del Alfabeto Fonético Internacional (IPA). Lo desarrollan los autores del proyecto ZIPA (publicado en ACL 2025) y esta ficha concreta es una copia redistribuida por Torick63 para su aplicación Torick's Language Trainer. El modelo resuelve el problema de la evaluación automática de pronunciación: en lugar de transcribir palabras, produce la secuencia de fonemas IPA que el hablante ha articulado, lo que permite comparar la pronunciación real del aprendiz con la esperada.

El repositorio contiene únicamente el artefacto cuantizado a INT8 en formato ONNX (`model.int8.onnx`) junto con el vocabulario (`tokens.txt`), copiados sin modificaciones del modelo original `anyspeech/zipa-small-crctc-500k` en el commit `dfe87c9`. La arquitectura subyacente es un encoder CTC (Connectionist Temporal Classification) con la innovación CR-CTC (Consistency-Regularized CTC), entrenado durante 500.000 pasos. El resultado es un modelo compacto (repo de 0,1 GB) pensado para inferencia en dispositivo.

Es relevante ahora porque ofrece reconocimiento fonético IPA ligero y desplegable en el navegador o en dispositivos de gama baja mediante ONNX Runtime, algo poco común en el ecosistema de reconocimiento de voz centrado en ASR ortográfico. Su licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder CTC con CR-CTC (Consistency-Regularized CTC), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio por frame de 40 ms; sin límite de contexto declarado) |
| Tipos de cuantizacion | INT8 (este repo); el repo original ofrece FP32, FP16 e INT8 |
| Idiomas soportados | no disponible explícitamente; la salida es IPA (127 caracteres), potencialmente independiente del idioma |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`model.int8.onnx`) + `tokens.txt` |
| Entrada | 80-bin Kaldi fbank, 16 kHz, ventana 25 ms / salto 10 ms, `snip_edges=False`; tensores `x` (1, frames, 80) y `x_lens` (1) |
| Salida | Log-posteriores CTC sobre 127 caracteres IPA, un frame cada 40 ms |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder acústico entrenado con CTC, una función de pérdida que alinea secuencias de audio con secuencias de etiquetas sin necesidad de alineamientos temporales explícitos. La variante CR-CTC (Consistency-Regularized CTC) añade una regularización de consistencia que, según la literatura del proyecto, mejora la robustez del reconocimiento fonético. El entrenamiento se realizó durante 500.000 pasos (de ahí el sufijo `500k`) sobre el checkpoint original en PyTorch, que posteriormente se exportó a ONNX en precisiones FP32, FP16 e INT8.

La innovación práctica de este artefacto es la exportación a ONNX INT8, que reduce el peso y acelera la inferencia en CPU, permitiendo ejecución en dispositivo (navegador o móvil) con ONNX Runtime. El preprocesado exige extracción de características Kaldi fbank de 80 bins a 16 kHz con `snip_edges=False`; cualquier desviación en este pipeline degrada la calidad de la transcripción. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste adicionales.

## Capacidades

- Reconocimiento fonético: transcribe audio de voz a secuencias de caracteres IPA (127 símbolos), un frame de salida cada 40 ms.
- Evaluación de pronunciación: permite comparar la secuencia IPA producida con la esperada para dar retroalimentación al aprendiz.
- Independencia ortográfica: al operar a nivel de fonema, no depende de un léxico de palabras concreto.
- Inferencia en dispositivo: el formato ONNX INT8 posibilita ejecución local sin GPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio generativo.
- Capacidades multilingües: no documentadas explícitamente; la salida IPA es en principio agnóstica al idioma, pero no hay evaluación publicada al respecto.

## Casos de uso

- Entrenador de pronunciación para aprendices de idiomas: la aplicación captura el audio del usuario, extrae fbank y compara la secuencia IPA resultante con la pronunciación de referencia para señalar fonemas mal articulados. Es el caso de uso original de esta copia (Torick's Language Trainer).
- Herramientas de fonética clínica o logopedia: transcripción fonética objetiva de muestras de habla para seguimiento de trastornos de articulación, con la ventaja de ejecutarse localmente y preservar la privacidad del paciente.
- Aplicaciones web de aprendizaje sin backend: al ser ONNX INT8, puede desplegarse en el navegador mediante onnxruntime-web, evitando enviar audio a servidores.
- Investigación en fonética computacional: generación de transcripciones IPA a gran escala para corpus lingüísticos o estudios de variación fonética.
- Sistemas de subtitulado fonético o karaoke de pronunciación: alineación aproximada de fonemas con el audio para resaltar la articulación en tiempo real.
- Filtrado y control de calidad de datasets de voz: detección de muestras con articulación anómala o ruido comparando la salida IPA con la esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el artefacto INT8 ocupa una fracción de los 0,1 GB del repo (el modelo en sí es de decenas de MB).
- GPU recomendadas: no necesarias; el modelo está pensado para CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo sobradamente, pero no aporta ventaja significativa frente a CPU para este tamaño.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles y navegadores.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), onnxruntime-web para navegador; también es posible servir con un wrapper Python. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo CTC de ASR).
- Latencia y throughput: no disponibles; dependen del hardware y de la duración del audio, con un frame de salida cada 40 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Salida | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZIPA-small CR-CTC 500k (este) | Encoder CTC ONNX INT8 | IPA (127 símbolos) | 0,1 GB repo | CC-BY-4.0 | Hugging Face |
| Wav2Vec2 / XLS-R (fonema) | Transformer CTC | Fonemas (según modelo) | Cientos de MB a GB | Varía (MIT/Apache) | Hugging Face |
| Whisper (tiny/base) | Transformer seq2seq | Texto ortográfico | ~39-74 M params | MIT | Hugging Face |

La comparación directa con alternativas es limitada porque la mayoría de sistemas ASR populares producen texto ortográfico, no IPA. ZIPA se distingue por su salida fonética y su formato ONNX INT8 listo para dispositivo; los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de precisión ni benchmarks en la información disponible; el rendimiento real es desconocido.
- El preprocesado es estricto: requiere fbank Kaldi de 80 bins a 16 kHz con `snip_edges=False`; un pipeline distinto produce transcripciones erróneas.
- Riesgo de alucinación o inserciones/supresiones de fonemas inherente a los modelos CTC, especialmente con ruido o acentos no vistos en entrenamiento.
- Sesgos de dominio y de acento desconocidos: no se documenta la composición del dataset de entrenamiento.
- Idiomas soportados no documentados; no hay garantía de cobertura fonética para todas las lenguas.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria a los autores originales (ZIPA, ACL 2025) y a esta redistribución.
- Es una copia sin modificaciones; cualquier incidencia debe reportarse contra el modelo original `anyspeech/zipa-small-crctc-500k`.
- No apto para tareas de ASR ortográfico, generación de texto ni agentes.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/Torick63/zipa-small-crctc-500k-onnx-int8
- Modelo original: https://huggingface.co/anyspeech/zipa-small-crctc-500k
- Repositorio GitHub del proyecto ZIPA: https://github.com/lingjzhu/zipa
- Documentación de inferencia: https://github.com/lingjzhu/zipa/tree/main/inference
- Paper ZIPA (ACL 2025): no disponible en la información proporcionada (citado en la model card original).
