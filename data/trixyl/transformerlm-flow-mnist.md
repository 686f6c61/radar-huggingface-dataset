# trixyL/transformerlm-flow-mnist

## Resumen

`trixyL/transformerlm-flow-mnist` es un modelo generativo de imágenes de tipo DiT (Diffusion Transformer) entrenado con el objetivo de *flow matching* sobre el conjunto MNIST. Lo publica el usuario `trixyL` bajo licencia Apache 2.0 y está pensado como modelo de juguete o de referencia para experimentar con flow matching en lugar de difusión clásica. Genera dígitos manuscritos de 28x28 píxeles condicionados por clase, con soporte para *classifier-free guidance* (CFG) mediante una etiqueta nula.

El modelo trabaja con representaciones de 784 valores (los píxeles de la imagen aplanada) y una dimensión interna `d_model` de 256. Es un transformer pequeño de 8 capas y 16 cabezas con `d_ff` de 1024, entrenado en una única NVIDIA A40 durante unas 3 horas, lo que lo convierte en un caso didáctico útil para estudiar arquitecturas DiT y probar pipelines de generación condicional con CFG.

Su relevancia radica en la combinación de *flow matching* con una arquitectura transformer para datos de baja dimensión: sirve como baseline reproducible, permite inspeccionar checkpoints intermedios (el repo incluye estados de optimizador y RNG) y es apto para experimentos docentes o de investigación en modelos generativos, no para aplicaciones de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (*image_dit*), transformer para flow matching |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 784 valores (28x28 píxeles) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (etiqueta del repo; el modelo genera imágenes, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer DiT con 8 capas, 16 cabezas de atención, `d_model` de 256 y `d_ff` de 1024. La entrada es una representación de 784 valores correspondientes a los píxeles de una imagen MNIST de 28x28 aplanada, y el objetivo de entrenamiento es *flow matching* (regresión de un campo vectorial que transporta ruido a datos, en lugar de la parametrización epsilon o v de la difusión clásica). Es un modelo condicional por clase, con una etiqueta nula que permite aplicar *classifier-free guidance* durante la inferencia.

El entrenamiento se realizó sobre el dataset MNIST completo con valores de píxel de 8 bits (256 niveles), durante aproximadamente 3 horas en una única NVIDIA A40 de 48 GB. No se indica en la información disponible el número total de tokens, la composición de datos más allá de MNIST, ni si hubo fases de RLHF o DPO (no aplican en un modelo de generación de imágenes). El repo incluye checkpoints intermedios (por ejemplo, alias `v007000` como mejor checkpoint y `v008000` como último) junto con la configuración de ejecución, el estado del optimizador y el estado RNG.

## Capacidades

- Generación condicional de dígitos manuscritos MNIST (28x28, valores de 0 a 255).
- Generación incondicional o con etiqueta nula para *classifier-free guidance* (CFG).
- Muestreo por integración numérica de un campo vectorial de flow matching (ODEs).
- Inspección y reanudación de entrenamiento gracias a los estados de optimizador y RNG incluidos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No es un modelo de lenguaje: no genera texto ni presenta capacidades multilingües reales más allá de la etiqueta "en" del repo.

## Casos de uso

- Estudio educativo de flow matching: usar el checkpoint como referencia para comparar la dinámica de integración de ODEs frente a la difusión clásica sobre un dataset pequeño y manejable.
- Reproducción de experimentos con CFG: entrenar y comparar variantes con y sin etiqueta nula para entender el efecto del guidance en el muestreo condicionado.
- Baseline para investigación en DiT: servir como punto de partida para probar mejoras en arquitectura transformer aplicadas a datos de baja dimensión antes de escalar a datasets de imagen reales.
- Docencia sobre checkpoints y trazabilidad: inspeccionar los alias `v007000` y `v008000`, el estado de optimizador y el RNG para explicar cómo se guarda y reanuda un entrenamiento reproducible.
- Pruebas de pipelines de muestreo: validar implementaciones de integradores ODE/Euler/Midpoint en código propio usando un modelo pequeño con resultados inspeccionables visualmente.
- Generación de figuras ilustrativas para documentación técnica: producir plantillas de dígitos controlados por clase para ejemplos en blogs o notebooks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 1.0 GB, pero no se detalla el tamaño del checkpoint ni la memoria de inferencia.
- GPU recomendadas para entrenamiento: NVIDIA A40 (48 GB), que es la usada por el autor durante unas 3 horas.
- Cabe en GPU de consumo doméstico: no disponible (al ser un modelo de juguete, probablemente sí, pero no se confirma en la información proporcionada).
- Opciones de despliegue: no disponibles; solo se indica carga desde safetensors. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trixyL/transformerlm-flow-mnist | no disponible | 784 valores (28x28) | sin benchmarks | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de juguete entrenado solo con MNIST; no generaliza a otras distribuciones de imagen ni a dominios reales.
- No es un modelo de lenguaje: no genera texto, no hace tool calling ni mantiene conversaciones.
- La etiqueta de idioma "en" del repo no implica capacidades multilingües ni de procesamiento de lenguaje.
- El marcado del repo como `flow-matching` y `dit` sin benchmarks publicados impide garantizar calidad subjetiva del muestreo sin evaluación propia.
- La licencia Apache 2.0 permite uso comercial, pero la utilidad práctica fuera de investigación y docencia es limitada.
- Riesgo de alucinación en el sentido de generar dígitos implausibles si el CFG o la integración ODE están mal configurados; no hay guía de inferencia documentada en la información disponible.
- No hay información sobre cuantización, requisitos de memoria ni latencias, lo que complica planificar despliegues.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/trixyL/transformerlm-flow-mnist
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- No se han encontrado otros enlaces (papers, blogs, demos o repos) en la información proporcionada.
