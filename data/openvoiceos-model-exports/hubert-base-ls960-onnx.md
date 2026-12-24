# OpenVoiceOS-Model-Exports/hubert-base-ls960-onnx

## Resumen

`hubert-base-ls960-onnx` es una exportación a ONNX del codificador de voz auto-supervisado HuBERT base de Meta AI (`facebook/hubert-base-ls960`), publicada por OpenVoiceOS-Model-Exports. El modelo original, presentado por Hsu et al. en 2021, aprende representaciones de audio mediante predicción enmascarada de unidades ocultas y se usa como extractor de características acústicas, no como modelo generativo.

Esta exportación concreta no incluye la red completa: contiene un grafo de 235.853.751 bytes (opset 17) con las primeras 7 de las 12 capas transformer, y devuelve directamente `hidden_states[7]` del `HubertModel` original, es decir, un tensor de forma `[1, frames, 768]` en float32 con una trama cada 20 ms. Está pensada para consumirla con ONNX Runtime en flujos de evaluación de voz, concretamente como extractor de características para TTSDS2 (métrica de calidad de texto a voz) y para el cálculo de velocidad de habla mediante k-means sobre las tramas.

Su relevancia actual es de infraestructura: evita la dependencia de PyTorch y de la librería `transformers` en pipelines de evaluación o de agentes de voz, con una paridad numérica verificada frente a la referencia PyTorch (diferencia máxima de 3.0e-5 en los estados ocultos) y un consumo de memoria de unos 650 MB y 1,6-1,8 s por clip de 10 s en un hilo de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer auto-supervisado para voz (HuBERT base, 12 capas en el original); grafo ONNX con las 7 primeras capas |
| Parametros totales | No disponible de forma explicita; el fichero ONNX ocupa 235.853.751 bytes (repo de 0,2 GB), el original HuBERT base es de ~95 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de texto; entrada `input_values` de forma `[1, samples]` a 16 kHz mono, minimo 400 muestras (~25 ms); una trama de salida cada 20 ms |
| Tipos de cuantizacion | no disponible (el grafo exportado es float32; el tag `base_model:quantized` aparece en los metadatos, pero no se documenta un esquema de cuantizacion) |
| Idiomas soportados | no disponible (modelo de representacion acustica independiente del idioma; las pruebas de paridad usan clips en ingles y portugues) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, opset 17, fichero unico autocontenido (`hubert_base_ls960_layer7.onnx`) |

## Arquitectura y entrenamiento

HuBERT (Hidden-Unit BERT) es un codificador transformer para audio que se entrena de forma auto-supervisada mediante predicción de unidades discretas enmascaradas, inspirado en el preentrenamiento de tipo BERT aplicado a representaciones acústicas. En el modelo base original se procesa audio a 16 kHz y produce una secuencia de estados ocultos de dimension 768 con una trama cada 20 ms. El checkpoint `ls960` se asocia al entrenamiento con datos de LibriSpeech de 960 horas.

La exportación mantiene la parte convolucional de extracción de características y las 7 primeras capas transformer, y devuelve `hidden_states[7]`. El grafo no incluye máscara de atención: la entrada tiene el batch fijado a 1 y el relleno con ceros altera el resultado, por lo que cada llamada debe recibir un único clip ya normalizado por el llamador (`(x - mean) / sqrt(var + 1e-7)`). La paridad frente a la referencia en `torch 2.16.0` y `transformers 5.27.1` se midió con ONNX Runtime 1.32.0 en CPU: máxima diferencia de 3.0e-5 en 23 clips de 1,7 a 10,7 s a 10, 16 y 24 kHz, 2,6e-5 en entradas aleatorias de 400 a 480.000 muestras, 3,7e-7 en la media de 4.964 tramas, 4,3e-7 en la covarianza y distancia de Frechet de 8,9e-11; en la velocidad de habla con k-means de 100 clústeres no cambia ninguna trama de clúster.

## Capacidades

- Extracción de características de audio: devuelve el estado oculto de la capa 7 (`[1, frames, 768]`, float32) para audio mono a 16 kHz.
- Representación acústica auto-supervisada reutilizable: sirve como base para métricas de texto a voz (TTSDS2) y para estimación de velocidad de habla mediante k-means sobre las tramas.
- Procesamiento vía ONNX Runtime con `CPUExecutionProvider` y grafo autocontenido en un único fichero.
- No incluye cabezas de clasificación, reconocimiento automático del habla ni modelo de lenguaje: no genera texto ni transcripciones.
- No soporta tool calling, function calling ni flujos de agentes.
- No dispone de etiquetas think, modo de razonamiento, visión ni audio generativo.
- No hay capacidades multilingües documentadas; el codificador es agnóstico al idioma por construcción, pero no se ha validado por idioma.

## Casos de uso

- Evaluación de calidad de sistemas de texto a voz (TTS): alimentando las tramas de la capa 7 a la métrica TTSDS2, que compara la distribución de características de audio sintetizado con la de audio real; la exportación reproduce el pipeline de referencia con distancia de Frechet de 8,9e-11.
- Cálculo de velocidad de habla: ajustando k-means de 100 clústeres sobre las tramas extraídas y midiendo la tasa de cambio de clúster; el export no cambia ninguna asignación de clúster frente a PyTorch, por lo que la métrica conserva su escala.
- Evaluación de corpus de audio a gran escala: al requerir solo ONNX Runtime y ~650 MB de pico y 1,6-1,8 s por clip de 10 s en un hilo de CPU, es adecuado para otros datos procesados por lotes de forma secuencial sin GPU.
- Integración en entornos ligeros: agentes de voz o dispositivos con recursos limitados que necesiten representaciones acústicas sin instalar PyTorch ni `transformers`.
- Control de regresión de modelos de TTS: uso como extractor fijo de referencia para comparar checkpoints de síntesis antes y después de un cambio de datos; la salida de la capa 7 suele usarse como entrada de clasificadores de control de calidad.
- Preprocesado para clasificadores aguas abajo: entrenamiento de cabezales específicos (detección de voz, segmentación, detección de idioma, emociones) sobre las tramas de 768 dimensiones sin recomputar el backbone en cada iteración.
- Etiquetado y limpieza de corpus: extracción de embeddings para deduplicación, búsqueda por similitud o alineación de duraciones aproximadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye, sin embargo, medidas de rendimiento y paridad numérica:

| Prueba | Resultado |
|---|---|
| Diferencia máxima de un valor de estado oculto, 23 clips en ingles y portugues (1,7 a 10,7 s, 10/16/24 kHz) | 3.0e-5 (valores hasta 4,2) |
| Diferencia máxima en entradas aleatorias (400, 719, 16.000, 51.234 y 480.000 muestras) | 2.6e-5 |
| Diferencia máxima en la media de las 4.964 tramas | 3.7e-7 |
| Diferencia máxima en la covarianza de las tramas | 4.3e-7 (valores hasta 1,2) |
| Distancia de Frechet entre tramas de torch y de ONNX | 8.9e-11 |
| Velocidad de habla (k-means de 100 clústeres sobre tramas de torch) | 0 tramas cambian de clúster |
| Tiempo por clip de 10 s, un hilo de CPU, 7 capas | 1,6 a 1,8 s, ~650 MB de pico |
| Tiempo por clip de 10 s, un hilo de CPU, 12 capas | 2,1 a 2,6 s, ~850 MB de pico |

## Requisitos de hardware

- Inferencia en CPU: ~650 MB de memoria pico y 1,6-1,8 s por clip de 10 s en un hilo de CPU con ONNX Runtime 1.32.0 (grafo de 7 capas).
- GPU: no disponible; el export se validó en CPU con `CPUExecutionProvider` y la model card no aporta datos de ejecución en GPU.
- VRAM: no disponible. El fichero ONNX en float32 ocupa 235.853.751 bytes, por lo que un grafo cargado en memoria se sitúa en torno a ese orden (la memoria pico en CPU reportada es 650 MB).
- GPU de consumo: el modelo no está pensado para este escenario; el consumo de memoria de 650 MB permite ejecutarlo en cualquier máquina con CPU suficiente, sin necesidad de GPU.
- Despliegue: ONNX Runtime como runtime de referencia; el grafo es autocontenido y no requiere dependencias de PyTorch ni de `transformers` en inferencia.
- Latencia: 1,6 a 1,8 s por clip de 10 s (7 capas) y 2,1 a 2,6 s (12 capas), en un hilo de CPU. Throughput: no disponible de forma agregada, se deduce inversamente de esa cifra para audio secuencial.
- Restricción: el batch está fijado a 1 y no hay máscara de atención, por lo que no se puede procesar en lotes suministrando clips con relleno de longitud.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto o entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `OpenVoiceOS-Model-Exports/hubert-base-ls960-onnx` (esta ficha) | ONNX, 7 capas, salida `hidden_states[7]` de 768 | Audio 16 kHz mono, `[1, samples]`, mínimo 400 muestras | Apache-2.0 | Hugging Face, repo de 0,2 GB, ONNX |
| `facebook/hubert-base-ls960` | PyTorch original, 12 capas, HuBERT base (~95 M de parámetros) | Audio 16 kHz mono, secuencia variable | Apache-2.0 | Hugging Face, requiere PyTorch y `transformers` |
| `facebook/hubert-large-ls960-ft` | HuBERT large ajustado para reconocimiento de voz (usado como extractor de referencia en la nota de paridad) | Audio 16 kHz mono | Apache-2.0 | Hugging Face |
| TTSDS2 (`ttsds` commit `8ce85ad9...`) | Métrica que consume HuBERT, no un modelo de pesos propio | Depende de HuBERT | No disponible | GitHub (`TigreGotico`, repositorio de la suite) |

No se dispone en la información proporcionada de comparativas de rendimiento entre esos modelos: el original y este export生产方式 la misma representación, con la diferencia de que la exportación devuelve la salida de la capa 7 y reduce el coste en CPU.

## Limitaciones y advertencias

- La salida es `hidden_states[7]` de 7 capas, no la representación final de las 12 capas; un pipeline que espere el estado oculto completo obtendrá valores distintos.
- No incorpora máscara de atención y el batch está fijado a 1: el relleno con ceros cambia el resultado, por lo que cada llamada debe procesar un solo clip sin padding.
- El llamador debe remuestrear a 16 kHz mono y aplicar la normalización `(x - mean) / sqrt(var + 1e-7)`; omitirlo invalida la paridad numérica.
- Entrada mínima de 400 muestras (~25 ms); clips más cortos no son válidos.
- No ofrece generación de texto, transcripción ni cabezal de clasificación: es únicamente un extractor de características.
- Al ser un codificador agnóstico al idioma sin validación por idioma, el sesgo y el comportamiento multilingüe no están documentados; no se han medido sesgos de género, acento o edad.
- El rendimiento de la paridad se midió con un conjunto reducido (23 clips en inglés y portugués); diferencias de clips con formato de audio inusual o más ruidosos no están medidas.
- No se documenta cuantización; el tag `base_model:quantized` en los metadatos no va acompañado de un esquema verificable en la model card.
- Licencia Apache-2.0: permite uso comercial, pero el uso debe mantener el aviso de licencia y la atribución a Meta AI como autores del HuBERT original.
- El repo tiene 0 descargas y 0 likes y se creó y actualizó el mismo día (24 de diciembre de 2026): es un artefacto recién publicado sin adopción documentada, por lo que conviene verificar el hash SHA-256 (`6d3083c2e74e75b0e092ba8ab9fc9ec7925e3b37acfad3d22705ee3d7d255542`) antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/hubert-base-ls960-onnx
- Modelo original: https://huggingface.co/facebook/hubert-base-ls960
- Breakdown base usado en la nota de paridad: https://huggingface.co/facebook/hubert-large-ls960-ft
- Repositorio de exportación: https://github.com/TigreGotico/speechonnxmetrics
- Paper de HuBERT: https://arxiv.org/abs/2106.07447
- Suite de métricas `ttsds` (referencia de paridad, commit `8ce85ad9e1072a542dc2a6735932a991ebf6e442`): repositorio `TigreGotico` citado en la model card, sin URL completa en la información proporcionada.
