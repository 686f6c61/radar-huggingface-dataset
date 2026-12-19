# tvnguyen/qwen3.5-9b-kicad-footprint-lora

## Resumen

`tvnguyen/qwen3.5-9b-kicad-footprint-lora` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-9B` que genera ficheros de huella de KiCad (`.kicad_mod`) a partir de descripciones de land patterns de datasheets. El adaptador cubre resistencias y condensadores de montaje superficial, encapsulados de dos filas (SOIC, TSSOP, MSOP, SSOP) y QFNs, y está pensado para automatizar la creación de footprints de PCB dentro de un flujo de diseño electrónico asistido por LLM.

El adaptador se entrenó únicamente con respuestas del propio modelo que pasaron un verificador, mediante tres rondas de rejection-sampling fine-tuning (2.310 + 1.200 + 1.800 rollouts muestreados; 634 ejemplos finales). El resultado principal es un aumento de la tasa de acierto estricto del 23,3 % al 41,7 % sobre 300 tareas held-out, con una mejora de +18,3 puntos porcentuales (IC 95 % de +12,3 a +24,3; McNemar p < 1e-8). Es relevante porque demuestra que un adaptador de bajo rango puede especializar un modelo generalista en un formato de salida estructurado y verificable sin reentrenar el modelo completo, con un coste de cómputo de una sola H100 80 GB.

El repositorio pesa 0,7 GB e incluye el adaptador final y dos adaptadores anteriores en subcarpetas (`round1-adapter-r1/` y `round0-adapter-v1c/`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer denso Qwen3.5-9B; rank 32, alpha 64, dropout 0,05 |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene 9B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ejemplos de entrenamiento de hasta 26.000 tokens) |
| Tipos de cuantización | No disponible (el adaptador se publica en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere cargar `Qwen/Qwen3.5-9B` en bfloat16) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rank 32 y alpha 64, con dropout 0,05, sobre las proyecciones `q/k/v/o_proj` y `gate/up/down_proj` del transformer Qwen3.5-9B. El entrenamiento parte de los pesos base (no de un adaptador previo) y usa AdamW con learning rate 1e-4, decaimiento coseno, batch efectivo 4, 3 épocas y precisión bf16. Los ejemplos llegan hasta 26.000 tokens. Se entrenó en una única H100 de 80 GB.

El método es rejection-sampling fine-tuning en tres rondas: en cada ronda el mejor modelo disponible hasta ese momento respondía a los prompts de entrenamiento con temperatura 0,7 y un verificador conservaba únicamente las respuestas que pasaban la comprobación estricta, una por prompt. La ronda 0 muestreó 2.310 rollouts del modelo base, la ronda 1 muestreó 1.200 del adaptador de la ronda 0 y la ronda 2 muestreó 1.800 de un adaptador de la ronda 1 mejorado, restringido a dos filas y QFN con un límite de 32.000 tokens. El conjunto final tiene 634 ejemplos (79 de chip, 289 de dos filas, 266 de QFN), cada uno con el prompt plantillado exacto y la respuesta cruda del modelo, incluyendo las etiquetas think. No hubo edición manual ni generación por otros modelos.

Un detalle técnico destacable es que la función de pérdida divide los logits por 0,7, la temperatura a la que se muestrearon las respuestas de entrenamiento. Con la pérdida ordinaria, el ajuste sobre muestras propias del modelo agudizaba la distribución y lo llevaba a bucles de repetición.

## Capacidades

- Generación de ficheros `.kicad_mod` completos a partir de descripciones de land patterns de datasheets.
- Cobertura de familias concretas: resistencias y condensadores chip, encapsulados de dos filas (SOIC, TSSOP, MSOP, SSOP) y QFN.
- Modo de razonamiento activado por defecto (etiquetas think en la plantilla de chat por defecto).
- Salida estructurada verificable: nombre de huella, números de pad, posiciones y tamaños de pad (tolerancia de 0,006 mm), capas de pad y courtyard.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo específicas del adaptador.
- El adaptador no añade capacidades fuera del dominio KiCad; hereda las del modelo base Qwen3.5-9B.

## Casos de uso

- Generación automática de footprints para resistencias y condensadores chip en un flujo de captura de esquemático: el adaptador produce el `.kicad_mod` con pads, capas y courtyard correctos a partir de las dimensiones del datasheet, lo que evita la creación manual en el editor de huellas.
- Creación de huellas SOIC, TSSOP, MSOP y SSOP para librerías internas: el adaptador eleva la tasa de acierto estricto en dos filas del 11,7 % al 31,7 %, útil como primer borrador que un ingeniero revisa y corrige.
- Huellas QFN para prototipado rápido: con una tasa de acierto del 31,7 % frente al 10,0 % del base, sirve para generar candidatos que se validan con DRC antes de fabricar.
- Integración en un pipeline de CI de librerías de componentes: el verificador estricto (parseo del fichero, nombre, pads, posiciones, capas y courtyard) permite aceptar automáticamente las salidas que pasan y marcar para revisión las que no.
- Asistente de documentación de componentes: a partir de la descripción textual del datasheet se genera la huella y se adjunta a la ficha del componente en la librería.
- Servicio de inferencia con vLLM y múltiples adaptadores LoRA: el adaptador se sirve junto al modelo base con `--enable-lora --max-lora-rank 32`, de modo que un mismo despliegue atiende tareas generales y generación de footprints.
- Evaluación de técnicas de rejection-sampling fine-tuning: el repositorio publica tres adaptadores sucesivos con métricas por ronda, lo que permite reproducir la curva de mejora (23,3 % → 27,7 % → 30,7 % → 41,7 %).

## Benchmarks y rendimiento

Evaluación sobre 300 tareas held-out, una muestra por tarea, temperatura 0,7, modo thinking activado, plantilla de chat por defecto y sin system prompt:

| Modelo | Strict pass@1 | IC 95 % | Mean reward |
|---|---|---|---|
| Qwen3.5-9B (base) | 70/300 = 23,3 % | 18,9-28,4 % | 0,678 |
| + adaptador ronda 0 (`round0-adapter-v1c/`) | 83/300 = 27,7 % | 22,9-33,0 % | 0,723 |
| + adaptador ronda 1 (`round1-adapter-r1/`) | 92/300 = 30,7 % | 25,7-36,1 % | 0,739 |
| + adaptador final (este repo) | 125/300 = 41,7 % | 36,2-47,3 % | 0,798 |

Mejora frente al base en las mismas tareas: +18,3 puntos de strict (bootstrap pareado, IC 95 % de +12,3 a +24,3; McNemar exacto p < 1e-8).

Desglose por familia (base → adaptador final):

| Familia | Base | Adaptador final |
|---|---|---|
| Chip | 73,3 % | 81,7 % |
| Dos filas | 11,7 % | 31,7 % |
| QFN | 10,0 % | 31,7 % |

En un subconjunto de 100 tareas: 38 % frente a 18 % a temperatura 0,6 y 40 % frente a 21 % a temperatura 1,0. "Strict" significa que el fichero parsea y que el nombre de la huella, los números de pad, las posiciones y tamaños de pad (con tolerancia de 0,006 mm), las capas de pad y el courtyard son correctos, según una versión corregida del scorer de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un consumo marginal; el modelo base de 9B en bfloat16 requiere aproximadamente 18-20 GB de VRAM para pesos, más KV cache según la longitud de contexto.
- GPU recomendadas: H100 80 GB (usada en entrenamiento); para inferencia son suficientes A100 40/80 GB, L40S o H100.
- GPU de consumo: un modelo de 9B en bfloat16 no cabe en GPUs de 16 GB; con cuantización de 4 bits del base podría caber en RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque el autor no publica configuración de cuantización del base.
- Opciones de despliegue: transformers + PEFT (carga del adaptador con `PeftModel.from_pretrained`), y vLLM con `--enable-lora --max-lora-rank 32 --lora-modules kicad=...`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de decodificación: con decodificación greedy el modelo entra en bucles de repetición en la mayoría de las tareas, con o sin adaptador; usar temperatura 0,6-1,0.

## Comparativa con modelos similares

No se dispone de benchmarks publicados de otros adaptadores LoRA de generación de footprints KiCad en la información proporcionada. La comparación disponible es frente al propio modelo base y a las rondas anteriores del adaptador:

| Modelo | Parámetros | Contexto | Strict pass@1 (300 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (base) | 9B | No disponible | 23,3 % | No disponible en la ficha | Hugging Face |
| Adaptador ronda 0 | LoRA rank 32 sobre 9B | No disponible | 27,7 % | Apache 2.0 | Subcarpeta del repo |
| Adaptador ronda 1 | LoRA rank 32 sobre 9B | No disponible | 30,7 % | Apache 2.0 | Subcarpeta del repo |
| Adaptador final | LoRA rank 32 sobre 9B | No disponible | 41,7 % | Apache 2.0 | Repo principal |

## Limitaciones y advertencias

- El 58 % de las huellas generadas sigue fallando al menos una comprobación estricta; la tasa de acierto del 41,7 % no es suficiente para uso sin revisión humana.
- El scorer corregido exige que el courtyard encierre el cuerpo del encapsulado, tal como indica el prompt de la tarea; un scorer que solo encierre los pads puntúa de forma distinta las huellas de dos filas.
- Las tareas son sintéticas y provienen de un único generador; los datasheets reales son más ruidosos y pueden degradar el rendimiento.
- Con decodificación greedy el modelo cae en bucles de repetición en la mayoría de las tareas, con o sin adaptador; es obligatorio muestrear con temperatura 0,6-1,0.
- El adaptador solo cubre chip, dos filas y QFN; no se ha entrenado para otros tipos de encapsulado.
- El adaptador se entrenó con las etiquetas think incluidas en las respuestas; el modo thinking debe estar activado y la plantilla de chat por defecto debe usarse sin system prompt.
- Licencia Apache 2.0 en el adaptador; la licencia del modelo base Qwen3.5-9B no se detalla en la información disponible y debe verificarse antes de uso comercial.
- Sesgos conocidos y comportamiento multilingüe: no disponibles.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/tvnguyen/qwen3.5-9b-kicad-footprint-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
