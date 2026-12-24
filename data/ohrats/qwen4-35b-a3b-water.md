# OhRats/Qwen4-35B-A3B-Water

## Resumen

OhRats/Qwen4-35B-A3B-Water es un conjunto de cuantizaciones en formato "Water" (esquema Trellis2D) del modelo base Qwen/Qwen4-35B-A3B, desarrolladas por el usuario OhRats. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token (según la nomenclatura A3B del identificador), y su tronco de texto en BF16 ocupa 65,3 GiB. Las cuantizaciones buscan reducir drasticamente el espacio de memoria manteniendo la calidad de decodificacion.

La propuesta destaca porque comprime el modelo a entre 8,3 y 17,7 GiB con tasas de bits por peso (bpw) selectivas: 4,0 bpw en proyecciones densas y entre 1,5 y 4,0 bpw en expertos MoE enrutados, con un modo de decodificacion rapida (mode 4). El autor reporta mediciones en una RTX 3090 sobre 2.046 tokens de WikiText-2, alcanzando hasta 49 tok/s de decodificacion. El objetivo es permitir inferencia de un modelo de 35B en GPU de consumo.

Se publica bajo licencia Apache 2.0, pero requiere un runtime propio (Water) para cargar y servir los checkpoints, por lo que no es directamente compatible con llama.cpp, vLLM u otros motores convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base, según el identificador) |
| Parametros activos | 3.000 millones (modelo base, según el identificador A3B) |
| Longitud de contexto | No disponible (la tabla de VRAM menciona mediciones a 1M con configuracion K4V2, pero no se especifica contexto oficial) |
| Tipos de cuantizacion | Trellis2D "Water": 4,0 bpw en proyecciones densas y 1,5 a 4,0 bpw en expertos MoE enrutados; variantes m1.5d4.0, m2.0d4.0, m3.0d4.0, m4.0d4.0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario "Water" (libreria `water`); no safetensors GGUF estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 35B parametros totales y 3B activos (sparse PLE, n-gram table cargada bajo demanda desde el modelo base), según indica la model card. El checkpoint aqui publicado no es un modelo entrenado desde cero, sino un conjunto de cuantizaciones del modelo base Qwen/Qwen4-35B-A3B mediante la tecnica Trellis2D de la libreria Water.

La cuantizacion aplica un tratamiento diferenciado: las proyecciones densas se cuantizan a 4,0 bpw, mientras que los expertos enrutados del MoE admiten entre 1,5 y 4,0 bpw según la variante. El autor menciona un "mode 4 fast decode", orientado a throughput de decodificacion. No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni otras innovaciones del modelo base.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo base Qwen4-35B-A3B.
- Razonamiento y generacion de codigo: capacidades inherentes del modelo base, aunque no documentadas explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Decodificacion de alta velocidad en GPU de consumo (RTX 3090) con mode 4.

## Casos de uso

- Inferencia local en GPU de consumo: desplegar un modelo de 35B en una RTX 3090 usando la variante m3.0d4.0 (13,9 GiB de pesos, 19,3 GiB de VRAM a 1M) para tareas de generacion de texto en entornos con 24 GB de VRAM.
- Prototipado e investigacion de cuantizacion: comparar el equilibrio entre tamano, Top-1 y KL de las cuatro variantes sobre un conjunto de evaluacion controlado (WikiText-2).
- Despliegue en servidores con VRAM limitada: servir el modelo a traves del runtime Water (http_api) para aplicaciones internas con presupuestos de memoria ajustados.
- Generacion de texto en lote con alto throughput: aprovechar los ~47-49 tok/s reportados en RTX 3090 para pipelines offline de generacion, resumen o clasificacion.
- Evaluacion de compromisos de calidad: elegir entre m1.5d4.0 (8,3 GiB, 71,0% Top-1) y m4.0d4.0 (17,7 GiB, 85,1% Top-1) según la tolerancia a perdida de calidad.
- Trabajo con contexto largo: la tabla reporta VRAM con configuracion K4V2 a 1M, lo que sugiere uso en escenarios de contexto extendido con presupuestos de memoria conocidos.

## Benchmarks y rendimiento

Tabla publicada por el autor, medida en una RTX 3090 sobre 2.046 tokens de WikiText-2 en hold-out:

| Variante | Tamano | VRAM @ 1M (K4V2) | Top-1 | KL | RTX 3090 |
|---|---:|---:|---:|---:|---:|
| m1.5d4.0 | 8,3 GiB | 13,7 GiB | 71,0% | 0,502 | 49 tok/s |
| m2.0d4.0 | 10,2 GiB | 15,6 GiB | 77,1% | 0,293 | 48 tok/s |
| m3.0d4.0 | 13,9 GiB | 19,3 GiB | 82,7% | 0,158 | 49 tok/s |
| m4.0d4.0 | 17,7 GiB | 23,1 GiB | 85,1% | 0,113 | 47 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 13,7 GiB (m1.5d4.0) y 23,1 GiB (m4.0d4.0) a 1M de contexto con configuracion K4V2. Los pesos ocupados van de 8,3 GiB a 17,7 GiB.
- GPU recomendadas: RTX 3090 (24 GB) es la referencia del autor; caben todas las variantes. GPUs con menos de 24 GB podrian soportar m1.5d4.0 o m2.0d4.0 segun contexto, aunque el autor no lo documenta. A100 y H100 no se mencionan.
- Cabe en consumer GPU: si, al menos en RTX 3090 (24 GB) y previsiblemente en GPUs de 24 GB o superiores.
- Opciones de despliegue: unicamente runtime Water (https://github.com/OhRats-Technologies/water). Se carga con `python -m water.serving.http_api --model-dir ...`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 47-49 tok/s de decodificacion en RTX 3090 (mode 4).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables del mismo autor ni del mismo tipo de cuantizacion.

## Limitaciones y advertencias

- Requiere un runtime especifico (Water) no compatible de serie con los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- Perdida de calidad medible: incluso la mejor variante (m4.0d4.0) alcanza 85,1% de Top-1 con KL de 0,113 frente al modelo base; las variantes mas pequenas degradan bastante mas.
- Sesgos conocidos: no documentados. Al ser un modelo derivado de Qwen4-35B-A3B, hereda los sesgos del modelo base, pero no se han evaluado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idioma: no se especifican idiomas soportados; la evaluacion se hizo solo sobre WikiText-2 en ingles.
- Licencia: Apache 2.0 (permite uso comercial), pero debe verificarse el cumplimiento con la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Estado del repositorio: 0 descargas y 0 likes; creado en diciembre de 2026, por lo que no cuenta con validacion de la comunidad.
- No hay documentacion sobre soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/OhRats/Qwen4-35B-A3B-Water
- Repositorio del runtime Water: https://github.com/OhRats-Technologies/water
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
