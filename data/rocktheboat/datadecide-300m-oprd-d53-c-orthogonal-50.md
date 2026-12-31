# RockTheBoat/DataDecide-300M-OPRD-D53-C-orthogonal-50

## Resumen

DataDecide-300M-OPRD-D53-C-orthogonal-50 es un modelo de lenguaje experimental de tipo transformer con arquitectura Llama, publicado por el usuario RockTheBoat en Hugging Face. Se trata de un fine-tuning (destilación de conocimiento, en la línea de los métodos denominados OPRD) sobre el checkpoint allenai/DataDecide-dolma1_7-300M, un modelo de 300M de parámetros perteneciente a la familia DataDecide de AI2, orientada a estudiar el efecto de las mezclas de datos de preentrenamiento.

El modelo corresponde a una ablación concreta (`d53_ablation_orthogonal`) ejecutada durante 50 pasos desde el paso 42500 de la semilla por defecto, usando como profesor el checkpoint del paso 45787 de la misma semilla. El interés es puramente de investigación: sirve para validar si la receta de destilación ortogonal reduce la pérdida (NLL) en el conjunto de validación Dolma respecto al modelo inicial, cosa que ocurre de forma marginal (2,3577212 frente a 2,3606719).

No es un modelo listo para producción: no tiene licencia declarada, no hay idiomas ni pipeline especificados, tiene cero descargas y su tarjeta describe explícitamente un experimento de ablación de pasos muy corto con hiperparámetros de investigación (batch 64, LR pico 2e-05). Su valor está en reproducir o comparar el efecto de la técnica OPRD sobre la familia DataDecide.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a la arquitectura Llama) |
| Parametros totales | 371.491.840 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño de repo 0,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de allenai/DataDecide-dolma1_7-300M, un transformer denso de ~300M de parámetros entrenado sobre el corpus Dolma 1.7 dentro del proyecto DataDecide de AI2. Sobre ese checkpoint se aplica una fase de destilación de conocimiento experimental etiquetada como `d53_ablation_orthogonal` y `oprd`, ejecutada desde el paso 42500 de la semilla por defecto (`step42500-seed-default`) y usando como profesor el modelo del paso 45787 de esa misma semilla (`step45787-seed-default`).

El entrenamiento de destilación emplea batch de 64 y una tasa de aprendizaje máxima de 2e-05, y consta de solo 50 pasos (de ahí el sufijo `-50` del nombre). El resultado reportado es una pérdida NLL en el conjunto de validación retenido Dolma de 2,3577212, frente a 2,3606719 del modelo de partida, es decir, una mejora de aproximadamente 0,003 puntos. Los pesos se convierten posteriormente a la arquitectura Llama para compatibilidad con el stack estándar. No se detallan en la información disponible la composición exacta del dataset, el número de tokens vistos en esta fase ni si se aplicó RLHF o DPO (no procede en un modelo base de este tipo). El código de entrenamiento está enlazado en el repositorio `adamo1139/OPRD-Link` (rama `dca9246`, directorio `olmicro`).

## Capacidades

- Generación de texto autoregresiva como modelo base de lenguaje (no instruct, sin ajuste de instrucciones).
- Modelado de lenguaje y cálculo de perplejidad/NLL, que es la métrica con la que se evalúa en la tarjeta (Dolma held-out NLL).
- Base para experimentos de destilación de conocimiento y ablaciones de recetas de entrenamiento.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito.
- No se documentan capacidades multilingües específicas; los idiomas no están declarados.
- No hay capacidades de visión, audio ni multimodalidad.
- Uso experimental en investigación de mezclas de datos (DataDecide) y de métodos OPRD.

## Casos de uso

- Reproducción de ablaciones de destilación: el modelo permite repetir el experimento `d53_ablation_orthogonal` con el código enlazado en `OPRD-Link` y comparar la NLL held-out frente al checkpoint base `step42500-seed-default`.
- Estudio del efecto de la ortogonalidad en la destilación: al haberse ejecutado solo 50 pasos, sirve para aislar el impacto inmediato de la regularización ortogonal sobre la pérdida de validación Dolma.
- Línea base en experimentos de DataDecide: puede usarse como referencia de un checkpoint intermedio (paso 42500) con destilación parcial frente a los modelos DataDecide completos de la misma familia.
- Evaluación de convertidores de arquitectura: al haberse convertido los pesos a arquitectura Llama, es útil para probar pipelines de carga con `transformers` y comprobar que la conversión preserva la NLL reportada.
- Investigación sobre presupuestos de cómputo mínimos: con 50 pasos de destilación y una mejora de ~0,003 en NLL, sirve para calibrar cuánto se gana con muy poco cómputo adicional sobre un checkpoint ya entrenado.
- Docencia y divulgación sobre destilación de conocimiento: es un ejemplo pequeño (0,7 GB) y reproducible de un experimento de destilación con profesor de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado en la tarjeta del modelo es la pérdida de validación Dolma (NLL):

| Metrica | Modelo | Valor |
|---|---|---|
| Dolma held-out NLL | DataDecide-300M-OPRD-D53-C-orthogonal-50 | 2,3577212 |
| Dolma held-out NLL | Modelo de partida (step42500-seed-default) | 2,3606719 |

No hay resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estándar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~1,5 GB para 371,5M de parámetros; en BF16/FP16: ~0,75 GB.
- En cuantización de 8 bits: ~0,4 GB; en 4 bits: ~0,2 GB (estimaciones teóricas, no se publican versiones cuantizadas).
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) donde ocuparía una fracción mínima de memoria.
- Despliegue: al usar arquitectura Llama y pesos safetensors, es compatible con `transformers`, vLLM y TGI; para llama.cpp u Ollama sería necesario convertir los pesos a GGUF, algo no publicado por el autor.
- Latencia y throughput: no disponibles. Por el tamaño (371,5M) se espera inferencia muy rápida en GPU consumer, pero no hay mediciones publicadas.
- El tamaño del repositorio (0,7 GB) sugiere que los pesos están en BF16/FP16, no en FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D53-C-orthogonal-50 | 371,5M | No disponible | Dolma NLL 2,3577 | No disponible | Hugging Face (0 descargas) |
| allenai/DataDecide-dolma1_7-300M | ~300M | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face (modelo base) |
| Otros checkpoints DataDecide de 300M | ~300M | No disponible | No disponible | No disponible | Hugging Face (familia AI2 DataDecide) |

La comparativa se limita a la familia DataDecide porque no se dispone de datos de benchmarks ni de especificaciones de contexto para establecer comparaciones con modelos de 300M de otras familias (por ejemplo, Pythia, OPT o Qwen pequeños) sin inventar cifras.

## Limitaciones y advertencias

- Modelo experimental de investigación: la tarjeta lo etiqueta como `experimental` y describe una ablación de solo 50 pasos; no debe usarse como modelo de producción.
- Sin licencia declarada: no se especifica licencia en el Hub ni en la model card, por lo que el uso comercial queda sin garantías y conviene consultar la licencia del modelo base allenai/DataDecide-dolma1_7-300M antes de cualquier uso.
- Sin idiomas declarados: no hay información sobre cobertura lingüística; se asume entrenamiento sobre Dolma, mayoritariamente inglés, pero no está confirmado en la información disponible.
- Sin longitud de contexto declarada: no se puede asumir una ventana concreta más allá de la del modelo base DataDecide.
- Modelo base sin ajuste de instrucciones: no sigue instrucciones ni tiene formato de chat; no soporta tool calling ni agentes.
- Riesgo de alucinación inherente a un modelo base de 300M entrenado con un presupuesto de cómputo pequeño.
- La mejora reportada en NLL es muy pequeña (~0,003 puntos), por lo que diferencias de esa magnitud pueden estar dentro del ruido experimental.
- Cero descargas y cero likes: no hay validación comunitaria ni evidencia de uso fuera del autor.
- No se publican pesos en GGUF ni cuantizaciones; el despliegue en CPU requeriría conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D53-C-orthogonal-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link, rama `dca9246`, directorio `olmicro`): https://github.com/adamo1139/OPRD-Link/tree/dca9246/olmicro
