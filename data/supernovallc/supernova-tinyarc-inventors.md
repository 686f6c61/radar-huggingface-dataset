# Supernovallc/supernova-tinyarc-inventors

## Resumen

Supernova TinyArc Inventors es un modelo de lenguaje experimental de aproximadamente 10 millones de parametros, desarrollado desde cero por Supernova AI and Software Foundations (Nepal). Se trata de un transformer decoder-only denso entrenado exclusivamente con el dataset sintetico Cosmopedia-100K, con el objetivo de explorar la viabilidad de modelos compactos capaces de generar lenguaje coherente con recursos computacionales limitados.

El modelo emplea una arquitectura densa de 7 capas, dimension oculta de 256, 8 cabezas de atencion y un vocabulario de 16.000 tokens, con una longitud de contexto de 512 tokens. Su publicacion corresponde al checkpoint de la epoca 2, que alcanzo una perdida de validacion de 3,5253778369.

Es relevante como caso de estudio de desarrollo independiente y reproducible de modelos pequenos desde cero, sin pesos preentrenados de terceros. No obstante, el propio autor lo califica como experimental y no apto para produccion, con limitaciones reconocidas en precision factual y coherencia a largo plazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 10.063.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoint PyTorch original) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) y PyTorch (best_model.pt) |
| Capas del transformer | 7 |
| Dimension oculta | 256 |
| Cabezas de atencion | 8 |
| Vocabulario | 16.000 tokens |
| Framework de entrenamiento | PyTorch |
| Checkpoint publicado | Epoca 2 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 7 capas con dimension oculta de 256 y 8 cabezas de atencion. El vocabulario esta limitado a 16.000 tokens y la ventana de contexto es de 512 tokens, lo que restringe las tareas que requieren memoria extensa. La implementacion se distribuye junto al repositorio (model.py, generation.py), lo que facilita la reproducibilidad de la inferencia.

El entrenamiento se realizo desde cero con inicializacion aleatoria de pesos y modelado de lenguaje causal, utilizando unicamente el dataset HuggingFaceTB/cosmopedia-100k. No se documenta el numero total de tokens procesados, la composicion detallada del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El mejor checkpoint disponible corresponde a la epoca 2, con una perdida de validacion de 3,5253778369. El autor senala que el modelo logra generar texto en ingles con estructuras linguisticas reconocibles y asociaciones basicas de tema, pero con limitaciones en precision factual y coherencia.

## Capacidades

- Generacion de texto en ingles mediante modelado de lenguaje causal.
- Produccion de texto extendido con estructuras linguisticas reconocibles y asociaciones basicas de tema.
- Inferencia local en CPU o GPU compatible con CUDA.
- Reproducibilidad de inferencia gracias a la inclusion de codigo de implementacion y generacion en el repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (solo ingles).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion educativa sobre entrenamiento de modelos desde cero: el repositorio incluye codigo de modelo, generacion y registros de entrenamiento, lo que permite reproducir el pipeline completo con fines didacticos o de experimentacion.
- Experimentos de generalizacion con corpus sintetico: el modelo sirve como banco de pruebas para evaluar como un transformer pequeno aprende a partir de datos educativos sinteticos de Cosmopedia-100K.
- Prototipado rapido de interfaces de generacion de texto: al ejecutarse en CPU o GPU basica y ocupar 0,2 GB en disco, permite integrar una interfaz de generacion en entornos de desarrollo con recursos muy limitados.
- Estudio de escalado y eficiencia de parametros: con 10 millones de parametros y 7 capas, es util para comparar curvas de perdida frente a modelos de mayor tamano bajo el mismo dataset.
- Generacion de texto breve para demos y pruebas de concepto: puede emplearse para validar pipelines de inferencia (transformers, text-generation-inference) antes de migrar a modelos mayores.
- Analisis de limitaciones de coherencia y factualidad: el modelo es adecuado para estudiar fenomenos de repeticion, perdida de consistencia semantica y alucinacion en modelos pequenos, tal como documenta el autor.
- Evaluacion de tokenizadores de vocabulario reducido: con 16.000 tokens, permite analizar el impacto del tamano de vocabulario en modelos compactos entrenados en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion proporcionado es la perdida de validacion del checkpoint de la epoca 2: 3,5253778369.

| Metrica | Valor |
|---|---|
| Perdida de validacion (epoca 2) | 3,5253778369 |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que el modelo tiene 10.063.616 parametros (aproximadamente 40 MB en fp32 y 20 MB en fp16). El repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: cualquier GPU compatible con CUDA; no requiere GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo, e incluso en CPU.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (tag declarado) y ejecucion local con el codigo incluido (model.py, generation.py). No se documenta soporte para llama.cpp, Ollama ni TGI en produccion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de transformers densos de ~10 millones de parametros entrenados desde cero, pero no se han encontrado benchmarks ni comparaciones oficiales con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supernova TinyArc Inventors | 10.063.616 | 512 tokens | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor califica explicitamente el checkpoint como experimental y no apto como asistente de produccion.
- Riesgo de alucinacion: el modelo puede generar informacion inexacta e inventar hechos.
- Problemas de coherencia: puede repetir texto y perder consistencia semantica, especialmente en generaciones largas.
- No esta establecido como sistema de razonamiento fiable.
- Contexto limitado a 512 tokens, lo que restringe tareas de memoria extensa.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Entrenado exclusivamente con Cosmopedia-100K, un corpus sintetico, lo que limita la diversidad y el conocimiento factual.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el estado experimental del modelo desaconseja su despliegue en produccion.
- No se documentan datos de sesgo, evaluaciones de seguridad ni procesos de alineacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernovallc/supernova-tinyarc-inventors
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-100k
