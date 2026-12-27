# OpenVoiceOS-Model-Exports/hubert-base-ls960-onnx

## Resumen

HuBERT base (ONNX) es una exportación a formato ONNX de `facebook/hubert-base-ls960`, el codificador de voz auto-supervisado de HuBERT desarrollado por Hsu et al. en Meta AI. Se trata de un transformer de 12 capas y 768 dimensiones ocultas, preentrenado mediante predicción enmascarada de unidades ocultas sobre audio sin etiquetar, y publicado bajo licencia Apache-2.0.

Este export concreto no incluye el modelo completo: contiene únicamente las primeras 7 de las 12 capas del transformer en un único grafo ONNX de opset 17, que devuelve el estado oculto de la capa 7 con forma `[1, frames, 768]` a una trama cada 20 ms. Está pensado para servir como extractor de características dentro de TTSDS2 (métrica de evaluación de Text-to-Speech), donde se usa tanto para la característica HuBERT como para la estimación de velocidad de habla.

Su relevancia es operativa: permite reproducir la extracción de características de HuBERT en entornos sin PyTorch y con ONNX Runtime, con una paridad numérica verificada frente a la referencia en torch muy alta (diferencias máximas del orden de 3e-5 sobre estados ocultos y distancia Fréchet de 8.8e-11 entre las tramas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (HuBERT), 7 de 12 capas exportadas |
| Parametros totales | No disponible (repo de 0.2 GB; el grafo ocupa ~235.85 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; entrada `[1, samples]` a 16 kHz, mínimo 400 muestras; una trama de salida cada 20 ms |
| Tipos de cuantizacion | No disponible (el export incluido es float32; el repo tiene tag de cuantización del base model, sin detalles) |
| Idiomas soportados | No disponibles (el modelo base es un codificador acústico independiente de idioma; la paridad se validó con clips en inglés y portugués) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, archivo único autocontenido) |

## Arquitectura y entrenamiento

HuBERT (Hidden-Unit BERT) es un transformer de tipo BERT adaptado a audio: la señal se codifica con una CNN de extracción de características y se procesa con bloques de auto-atención. Se preentrena de forma auto-supervisada prediciendo unidades discretas enmascaradas derivadas de características MFCC, en un esquema iterativo al estilo de HuBERT. El modelo base `ls960` se entrenó con 960 horas de audio (LibriSpeech).

Esta exportación constituye un grafo parcial: reproduce la ruta hasta la capa 7 y emite `hidden_states[7]` con 768 dimensiones. La entrada esperada son valores float32 mono a 16 kHz, con normalización `(x - mean) / sqrt(var + 1e-7)`, batch fijo a 1. La exportación se generó con `conversion/export_hubert.py` del repositorio `speechonnxmetrics`. La verificación de paridad se realizó frente a torch 2.16.0 y transformers 5.27.1 con ONNX Runtime 1.32.0 en CPU: diferencia máxima de 3.0e-5 en valores de estado oculto (valores hasta 4.2), 2.6e-5 en entradas aleatorias, 3.7e-7 en la media de 4,964 tramas, 4.3e-7 en la covarianza y distancia Fréchet de 8.8e-11. No se aplicó RLHF/DPO; es un modelo auto-supervisado sin ajuste por refuerzo.

## Capacidades

- Extracción de características de voz (representaciones acústicas de 768 dimensiones por trama).
- Salida de estados ocultos de capa intermedia (capa 7), útil para métricas de evaluación de TTS, no para transcripción directa.
- Estimación de velocidad de habla a través de las tramas extraídas (usado por TTSDS2).
- Independiente del idioma a nivel acústico (los estados ocultos no dependen de un vocabulario de texto).
- Ejecución con ONNX Runtime en CPU sin dependencias de PyTorch.
- No incluye cabeceo de clasificación, tool calling, agentes, visión, audio generativo ni modos de razonamiento: es un codificador de características.
- Limitación de batch: entrada fija a 1 muestra por llamada; sin máscara de atención, el padding con ceros altera el resultado.

## Casos de uso

- Evaluación de sistemas TTS con TTSDS2: el grafo devuelve exactamente `hidden_states[7]` y alimenta las métricas HuBERT de TTSDS2 sin necesidad de instalación de torch, facilitando pipelines de CI para comparar voces sintéticas.
- Servicio de métricas de voz en un backend Python ligero: al cargar el archivo ONNX (235 MB) con ONNX Runtime CPU se pueden calcular distancias entre distribuciones de características de audio en un contenedor sin GPU.
- Estimación de velocidad de habla en audios de referencia o sintéticos: las tramas a 20 ms permiten derivar métricas de rate que TTSDS2 consume como característica adicional.
- Extracción de embeddings acústicos para clasificación aguas abajo: los vectores de 768 dimensiones por trama pueden alimentar modelos de detección de emoción, género o calidad de audio entrenados de forma supervisada.
- Reproducibilidad de experimentos de investigación: permite recalcular las métricas de un paper con la misma referencia numérica (paridad con error del orden de 1e-5) en entornos sin GPU ni PyTorch.
- Comparación entre motores de inferencia (PyTorch vs. ONNX Runtime): sirve como caso de validación de conversión por sus comprobaciones de paridad publicadas y sus magnitudes de error conocidas.
- Integración en aplicaciones de borde (edge): con ONNX Runtime en CPU y sin requisitos de PyTorch, es viable en dispositivos con memoria limitada para tareas de análisis acústico puntual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta métricas de paridad numérica frente a la referencia en torch (diferencias máximas de 3.0e-5 en estados ocultos, 2.6e-5 en entradas aleatorias, 3.7e-7 en la media de tramas y distancia Fréchet de 8.8e-11), no resultados de evaluaciones estándar de reconocimiento de voz o clasificación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el grafo ONNX ocupa 235,853,751 bytes, por lo que la inferencia puede ejecutarse íntegramente en CPU o en GPU con esa huella de memoria más la de activaciones.
- GPU recomendadas: no se proporcionan recomendaciones; el export está verificado en CPU con ONNX Runtime 1.32.0.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~250 MB de VRAM libre disponible.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no aplica llama.cpp ni Ollama por no ser un modelo de lenguaje; vLLM/TGI no son adecuados para un extractor de características de audio.
- Latencia y throughput: no disponible; las verificaciones de paridad se ejecutaron en CPU, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension oculta | Capas | Formato | Licencia |
|---|---|---|---|---|---|
| HuBERT base ONNX (este) | Codificador de voz | 768 | 7 de 12 (export parcial) | ONNX | Apache-2.0 |
| facebook/hubert-base-ls960 | Codificador de voz | 768 | 12 | PyTorch (bin) | Apache-2.0 |
| HuBERT large (ls960) | Codificador de voz | 1024 | 24 | PyTorch | No disponible en esta ficha |

El modelo base `facebook/hubert-base-ls960` tiene la misma arquitectura completa (12 capas) y licencia Apache-2.0, pero en formato PyTorch; este export recorta a 7 capas para servir a métricas específicas. No se dispone de comparativas frente a wav2vec2 u otros codificadores en la información proporcionada.

## Limitaciones y advertencias

- Salida parcial: solo se emite la capa 7; no sirve para tareas que requieran las 12 capas del modelo base.
- Sin máscara de atención: el padding con ceros modifica la salida; debe usarse un clip por llamada.
- Batch fijo a 1: no admite lotes, lo que limita el throughput en servidores.
- Preprocesado sensible: la normalización esperada es `(x - mean) / sqrt(var + 1e-7)` y la frecuencia 16 kHz; audios ya muestreados directamente a 16 kHz producen valores distintos a los de TTSDS2, que remuestrea tras normalizar.
- Sin cabezales de tarea: no realiza ASR, clasificación, traducción ni generación; es un extractor de características.
- Idiomas: no se documenta soporte multilingüe; el modelo es acústico y la paridad se validó solo en inglés y portugués.
- Licencia Apache-2.0: permite uso comercial con atribución; las restricciones específicas de modelos derivados no están documentadas en la información disponible.
- Descargas y likes a cero en el momento de la consulta: el repo se creó y actualizó en diciembre de 2026 y su adopción pública aún no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/hubert-base-ls960-onnx
- Modelo base: https://huggingface.co/facebook/hubert-base-ls960
- Modelo de referencia del feature extractor: https://huggingface.co/facebook/hubert-large-ls960-ft
- Repositorio de exportación: https://github.com/TigreGotico/speechonnxmetrics
- Paper: https://arxiv.org/abs/2106.07447 (HuBERT: Self-Supervised Speech Representation Learning by Masked Prediction of Hidden Units)
