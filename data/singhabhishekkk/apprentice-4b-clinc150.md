# singhabhishekkk/apprentice-4b-clinc150

## Resumen

Apprentice 4B CLINC150 es un adaptador LoRA con cabeza clasificadora logística sobre el modelo base Qwen3.5-4B (cuantizado a 4 bits en formato MLX), especializado en clasificación de intenciones sobre las 150 clases dentro de dominio del conjunto de datos CLINC150. Lo desarrolla el usuario singhabhishekkk en el contexto del proyecto Apprentice, y fue entrenado el 4 de noviembre de 2026 en un Mac con Apple Silicon mediante MLX.

El modelo no genera texto para clasificar: la cabeza logística lee el estado oculto de la última posición del prompt en la capa 32 del transformer y produce directamente la distribución sobre las 150 intenciones, sin decodificación. Esto reduce drásticamente la latencia frente a un enfoque generativo y permite además aplicar una regla de aplazamiento (defer) acotada por riesgo selectivo.

Es relevante porque demuestra un patrón práctico de especialización de un LLM de 4B para una tarea cerrada de clasificación con muy pocos ejemplos por clase (20 por intención), manteniendo el modelo generativo subyacente disponible y con una licencia permisiva (Apache-2.0). El repositorio es pequeño (adaptador de 32 MB y cabeza de 1,6 MB) porque depende del modelo base público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-4B (MLX, 4 bits) + cabeza logística sobre estado oculto de capa 32 |
| Parametros totales | No disponible (adaptador LoRA de 16 capas; modelo base Qwen3.5-4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (OptiQ-4bit de MLX); adaptador en `safetensors` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapters.safetensors` + `adapter_config.json` (MLX LoRA) y `head_L32.npz` (NumPy con coef, intercept, scaler_mean, scaler_scale, labels) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de 16 capas entrenado durante dos épocas, batch 1, learning rate 1e-5 y semilla 42, sobre el modelo base `mlx-community/Qwen3.5-4B-OptiQ-4bit` (3,3 GB). El entrenamiento se realizó a través del flujo local del producto Apprentice en un Mac con Apple Silicon (M3 Pro), con 20 ejemplos por intención del conjunto CLINC150 en configuración `plus` y descartando la clase fuera de dominio (150 intenciones dentro de dominio).

La cabeza clasificadora es una regresión logística entrenada sobre 4.500 filas etiquetadas (3.000 de ajuste más 1.500 no vistas durante el ajuste), con la constante de regularización C seleccionada por validación cruzada de 5 particiones únicamente sobre esas filas. La cabeza lee el estado oculto del último token del prompt tras la capa 32, lo estandariza con `scaler_mean` y `scaler_scale` y aplica softmax sobre 150 clases. El fichero `head_L32.npz` incluye además el SHA-256 del adaptador para verificar correspondencia. Se añade una regla de aplazamiento basada en la confianza del modelo con cota de riesgo selectivo al 5 %.

## Capacidades

- Clasificación de intenciones sobre 150 clases dentro de dominio de CLINC150 (sin detección fuera de dominio entrenada).
- Clasificación sin decodificación mediante la cabeza logística sobre la capa 32 (baja latencia).
- Clasificación generativa alternativa: el adaptador también produce respuestas de texto con la intención (93,3 % de exactitud en el split de test).
- Regla de aplazamiento por confianza con cota de riesgo selectivo al 5 % (mantiene 89-92 % de peticiones con 1,2-1,4 % de error en las respuestas retenidas según el autor).
- Capacidades generativas heredadas del modelo base Qwen3.5-4B (no evaluadas específicamente en esta ficha).
- Soporte de tool calling: no disponible / no documentado para este adaptador.
- Capacidades multilingües: no; el adaptador está entrenado y etiquetado solo en inglés.
- Modo thinking: no disponible / no documentado para este adaptador.

## Casos de uso

- Enrutamiento de consultas en un asistente conversacional: la cabeza clasifica la intención del usuario en una de 150 clases sin generar texto, lo que permite decidir el flujo (base de conocimiento, acción, transferencia a humano) con latencia mínima y opción de aplazar cuando la confianza es baja.
- Clasificación de tickets de soporte en un pipeline de triaje: el adaptador asigna una intención a cada mensaje entrante y, gracias a la regla de aplazamiento, deja pasar solo las predicciones fiables al sistema automático mientras el resto se envía a revisión humana.
- Filtrado previo en un sistema de agentes: usar la intención predicha para seleccionar la herramienta o el subagente adecuado antes de invocar al LLM generativo, reduciendo coste y latencia en la parte de enrutamiento.
- Análisis de conversaciones a escala: procesar grandes volúmenes de mensajes para etiquetar intenciones y construir métricas de producto (distribución de intenciones, temas emergentes) sin necesidad de decodificación.
- Prototipado en local en Apple Silicon: el adaptador más el base 4-bit caben en un Mac con 8 GB o más (4,7 GB de pico medidos en M3 Pro), lo que permite experimentar con clasificación de intenciones sin GPU dedicada.
- Evaluación de métodos de riesgo selectivo: el modelo sirve como banco de pruebas reproducible para estudiar reglas de aplazamiento con cota de error al 5 %, con código y datos de calibración publicados en el repositorio de benchmark.
- Clasificación con modelo generativo de respaldo: cuando se necesita, además de la etiqueta, una respuesta textual justificada, el adaptador puede generar la intención (93,3 % de exactitud), a costa de mayor latencia.

## Benchmarks y rendimiento

Resultados sobre el split público de test dentro de dominio (4.500 filas, 150 intenciones, coincidencia exacta):

| Sistema | Exactitud | Quien lo ejecuto |
|---|---|---|
| Cabeza sobre este adaptador, sin decodificacion | 95,6 | Apprentice |
| Respuesta generada por este adaptador | 93,3 | Apprentice |
| Sustituto clasico de TRACER (split propio; manejo OOS puede diferir) | 92,4 | arXiv 2604.14531 |
| DeepOpen, tres clasificadores DeBERTa-v3-large y un especialista fusionados, filas dentro de dominio | 98,0 | arXiv 2610.31104 |

Verificación con cinco semillas adicionales en una RTX 5090 alquilada (PyTorch + PEFT, noviembre de 2026), evaluadas sobre las mismas 4.500 filas de test:

| Medida, 5 semillas | Media | Minimo a maximo |
|---|---|---|
| Cabeza, sin decodificacion | 96,3 | 96,2 a 96,4 |
| Respuesta generada | 94,2 | 93,5 a 94,8 |
| Peticiones retenidas bajo el limite del 5 % | — | 89,9 a 99,9 % |
| Error maximo en peticiones retenidas (15 comprobaciones) | 4,1 % | — |

Auditoría del límite del 5 %: en 5.000 particiones aleatorias del conjunto de test, 5 superaron el 5 % de error (como máximo 3 para un mismo modelo). El propio autor señala que esta evidencia es débil en este conjunto porque el error total de la cabeza ya está por debajo del 5 %. Los pesos de las cinco semillas no están en el repositorio; los ficheros publicados corresponden a la ejecución original.

## Requisitos de hardware

- VRAM/memoria estimada: 4,7 GB de pico medidos en un Apple M3 Pro con 36 GB sobre una tarea distinta con prompts más largos (19 de noviembre de 2026). El adaptador (32 MB) y la cabeza (1,6 MB) son despreciables; el grueso es el modelo base.
- GPU recomendadas: Apple Silicon (M3 Pro o superior con GPU) para la ruta MLX; RTX 5090 usada por el autor para las repeticiones con PyTorch + PEFT.
- ¿Cabe en GPU de consumo? Sí en Apple Silicon con 8 GB o más de memoria unificada; en NVIDIA de consumo no se documenta, pero el modelo base 4-bit de 3,3 GB debería caber en GPUs con 8 GB o más.
- Opciones de despliegue: MLX (ruta principal documentada); PyTorch + PEFT para entrenamiento/inferencia; no hay ficheros llama.cpp en el repositorio, por lo que la ruta CPU vía llama.cpp no está soportada actualmente.
- Latencia y throughput: no disponibles de forma numérica; la clasificación por cabeza evita la decodificación, lo que reduce la latencia frente a la respuesta generada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud CLINC150 (in-scope) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apprentice 4B CLINC150 (este) | Base 4B + LoRA + cabeza logistica | No disponible | 95,6 (cabeza) / 93,3 (generativo) | Apache-2.0 | Hugging Face (adaptador) |
| TRACER (sustituto clasico) | No disponible | No disponible | 92,4 (split propio) | No disponible | Referencia arXiv 2604.14531 |
| DeepOpen (ensemble DeBERTa-v3-large) | Varios clasificadores DeBERTa-v3-large | No disponible | 98,0 (filas in-scope) | No disponible | Referencia arXiv 2610.31104 |

El autor reconoce explícitamente que no es una reivindicación de estado del arte: el ensemble de codificadores de DeepOpen supera a la cabeza en exactitud. La ventaja diferencial del enfoque Apprentice es disponer del modelo generativo subyacente y de una regla de aplazamiento acotada por riesgo selectivo.

## Limitaciones y advertencias

- Solo cubre las 150 intenciones dentro de dominio de CLINC150; la detección fuera de dominio no está entrenada ni se reclama.
- Entrenado y etiquetado únicamente en inglés; no hay soporte multilingüe documentado.
- El adaptador se entrenó con 20 ejemplos por intención y dos épocas en un solo portátil; el autor advierte de que un único entrenamiento puede ser una ejecución afortunada (mitigado parcialmente por las cinco semillas adicionales, cuyos pesos no se publican).
- La cota de riesgo selectivo es una promesa sobre tráfico similar a las filas de calibración; la auditoría realizada usa particiones aleatorias de un mismo conjunto de test, no cambios en la mezcla de peticiones.
- La evidencia de la cota del 5 % es débil en este conjunto porque el error total de la cabeza ya está por debajo del 5 %.
- El repositorio no incluye ficheros para llama.cpp; la ruta CPU no está soportada.
- La caja de "compatibilidad de hardware" de Hugging Face solo lee el tamaño del adaptador; hay que sumar el modelo base (3,3 GB en 4 bits) al comprobar la máquina.
- Riesgo de alucinación: no aplica directamente a la cabeza logística (clasificación cerrada), pero sí a la ruta generativa del adaptador, que puede producir etiquetas incorrectas (93,3 % de exactitud).
- Licencia Apache-2.0 en el adaptador; el conjunto CLINC150 es CC BY 3.0, por lo que su uso debe respetar la atribución correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/singhabhishekkk/apprentice-4b-clinc150
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Base cuantizada MLX: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
- Conjunto de datos CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- Repositorio de benchmark y tarea de clasificación de intenciones: https://github.com/singhabhishekkk/apprentice-benchmark/tree/main/tasks/intent-classification
- Producto Apprentice: https://runapprentice.com
- Paper TRACER: https://arxiv.org/abs/2604.14531
- Paper DeepOpen: https://arxiv.org/abs/2610.31104
