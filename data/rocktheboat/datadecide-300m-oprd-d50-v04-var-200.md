# RockTheBoat/DataDecide-300M-OPRD-D50-v04-var-200

## Resumen

DataDecide-300M-OPRD-D50-v04-var-200 es un checkpoint experimental publicado por el usuario RockTheBoat en Hugging Face, derivado del modelo base allenai/DataDecide-dolma1_7-300M de AI2. Se trata de un modelo de lenguaje de tipo Llama entrenado mediante destilación de conocimiento con la técnica OPRD (on-policy reverse distillation, segun las etiquetas y el repositorio asociado), partiendo del paso 42500 de un run previo y usando como profesor el paso 45787 del mismo seed.

El modelo no busca ser un asistente conversacional, sino un banco de pruebas para estudiar cómo la destilación y el ajuste de learning rate afectan a las curvas de scaling en modelos de 300 millones de parámetros sobre el corpus Dolma 1.7. Su interés reside en la reproducibilidad experimental: la model card documenta hiperparámetros (batch 64, LR pico 2e-05), checkpoint de partida, profesor y la pérdida final de validación en NLL sobre Dolma.

Con 371,49 millones de parámetros almacenados en pesos safetensors bajo arquitectura Llama y un repositorio de 0,7 GB, el checkpoint es manejable en GPU de consumo para fine-tuning o evaluación, aunque requiere revisar la compatibilidad de la conversión de pesos antes de tratarlo como un Llama estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only); pesos convertidos a la arquitectura Llama |
| Parametros totales | 371.491.840 (metadatos del Hub; el nombre del modelo indica escala 300M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de estilo Llama, con los pesos convertidos desde el formato original del checkpoint DataDecide a la implementación Llama. El modelo procede de un run experimental denominado `datadecide_white_v04-var_head_norm`, iniciado desde el checkpoint `step42500-seed-default` del modelo base `allenai/DataDecide-dolma1_7-300M`.

El entrenamiento usa destilación de conocimiento con esquema OPRD (según las etiquetas del repo y el código enlazado `OPRD-Link`): el profesor es el paso 45787 del mismo seed. Los hiperparámetros declarados son batch 64 y learning rate pico de 2e-05, y el checkpoint corresponde al paso 200 del proceso de destilación. La métrica de validación reportada es la NLL sobre un conjunto de validación de Dolma: 2,3600918 para este checkpoint frente a 2,3606719 del modelo de partida, una mejora de aproximadamente 5,8e-4 puntos de NLL. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autorregresiva propia de un modelo base de 300M parámetros; no está ajustado por instrucciones.
- Modelado de lenguaje y cálculo de perplejidad/NLL sobre corpus como Dolma, que es su métrica de referencia.
- Capacidad de continuación de texto y evaluación de curvas de scaling en experimentos de investigación.
- Soporte de tool calling: no disponible (no se declara ni se ha ajustado para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el corpus Dolma es predominantemente inglés, pero la model card no lo especifica.
- Capacidades especiales: no se declaran modo de razonamiento ni visión o audio.

## Casos de uso

- Investigación sobre destilación de conocimiento: el modelo sirve como punto de comparación frente a su checkpoint de partida (step 42500) para medir el efecto de OPRD en la NLL de validación.
- Estudios de scaling laws: al estar alineado con la familia DataDecide de 300M, permite analizar cómo varía la pérdida con el número de pasos de destilación.
- Reproducción de experimentos de learning rate: el LR pico documentado (2e-05) y el batch 64 facilitan repetir el run y validar la conversión de pesos.
- Benchmarking de infraestructura de entrenamiento: un modelo de 371M y 0,7 GB es adecuado para probar pipelines de fine-tuning distribuido o de bajo presupuesto antes de escalar a modelos mayores.
- Evaluación de herramientas de inferencia: sirve para validar cargas de safetensors en frameworks tipo transformers o vLLM con un checkpoint pequeño y rápido de mover.
- Generación de texto en tareas de perplejidad y filtrado de datos: puede usarse para puntuar textos de un corpus y detectar muestras anómalas en pipelines de curación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la NLL de validación en Dolma:

| Metrica | Valor |
|---|---|
| NLL de validacion Dolma (checkpoint final) | 2.3600918 |
| NLL de validacion Dolma (modelo de partida, step42500) | 2.3606719 |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 1,5 GB de pesos (371M x 4 bytes) más activaciones y overhead; en bf16/fp16, alrededor de 0,75 GB.
- VRAM estimada con cuantización de 8 bits: aproximadamente 0,4 GB; en 4 bits, unos 0,2 GB de pesos, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16, como RTX 3050, RTX 3060 o superiores; para entrenamiento o destilación, se recomienda RTX 4090, A100 o H100 según el tamaño de batch.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en fp16 y en la mayoría de integradas con cuantización.
- Opciones de despliegue: transformers (carga de safetensors), llama.cpp u Ollama si se convierte a GGUF, y vLLM o TGI para servir en producción con throughput alto.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera una latencia de milisegundos por token en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D50-v04-var-200 | 371,49M | no disponible | NLL Dolma 2.3600918 | no disponible | Hugging Face (0 descargas) |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~300M | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Checkpoint de partida step42500-seed-default | ~300M | no disponible | NLL Dolma 2.3606719 | no disponible | dentro del proyecto DataDecide |
| Modelos Llama de 300M-500M (p. ej. variantes TinyLlama) | 300M-1,1B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base experimental: no está ajustado por instrucciones ni alineado, por lo que puede generar texto incoherente o repetitivo en tareas de chat.
- Riesgo de alucinación propio de un modelo de 300M sin ajuste por instrucciones; no debe usarse para tareas de precisión factual sin verificación.
- Sesgos conocidos: no disponibles; el corpus Dolma tiene composición conocida pero la model card no documenta análisis de sesgo.
- Limitaciones de contexto e idioma: no se especifican ni la ventana de contexto ni los idiomas; se asume inglés por el corpus Dolma.
- Licencia no disponible: antes de un uso comercial es obligatorio revisar la licencia del modelo base (allenai/DataDecide-dolma1_7-300M) y del corpus Dolma, ya que la ficha del checkpoint no la declara.
- La conversión de pesos a Llama puede introducir discrepancias respecto al formato original; conviene validar la NLL reproducida antes de comparar resultados.
- Es un checkpoint intermedio (paso 200 de destilación), no un modelo final, y presenta 0 descargas y 0 likes, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D50-v04-var-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/5ed524e/olmicro
