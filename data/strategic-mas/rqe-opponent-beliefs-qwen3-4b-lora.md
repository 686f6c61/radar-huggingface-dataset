# strategic-mas/rqe-opponent-beliefs-qwen3-4b-lora

## Resumen

rqe-opponent-beliefs-qwen3-4b-lora es un adaptador LoRA de tipo PEFT desarrollado por strategic-mas sobre el modelo base Qwen/Qwen3-4B. El adaptador está especializado en teoría de juegos, concretamente en el cálculo de equilibrios de respuesta cuantílica (RQE, *Risk Quantal Equilibrium*) cuando cada jugador tiene su propia aversión al riesgo (tau_i) y su propio nivel de ruido (eps_i). El modelo genera una traza de iteraciones y una línea final con la estrategia predicha, incorporando en el prompt las creencias del jugador sobre los parámetros del resto de participantes.

Se trata de un artefacto de investigación (research artifact) que continúa el entrenamiento SFT de un adaptador previo (step 3.000) durante 1.500 pasos adicionales con un mix de 48.000 filas. La innovación principal es que el prompt sustituye la suposición de parámetros homogéneos por una frase explícita de creencias sobre cada oponente. Con ello, la tasa de acierto en ítems con parámetros por jugador pasa del 93,8% al 99,3%, y la dirección del movimiento de la estrategia predicha del oponente modificado sube del 53,8% (azar) al 97,8%.

El adaptador ocupa 0,3 GB en el repositorio, usa LoRA con r=32, alpha=64 y dropout 0,05, y se distribuye bajo licencia MIT. No está pensado como asistente general: es una pieza de un estudio en curso sobre modelado de oponentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (adaptador LoRA de 0,3 GB sobre Qwen3-4B; parametros del adaptador no detallados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador es PEFT; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-4B mediante LoRA con r=32, alpha=64 y dropout 0,05, y se carga con la librería PEFT. El entrenamiento es un SFT continuado del adaptador step 3.000 del repositorio SFT previo: 1.500 pasos sobre un mix de 48.000 filas (24.000 vistas en estos 1.500 pasos). La composición del dataset es 67,5% problemas con (tau_i, eps_i) distintos por jugador (tau_i log-uniforme en [0,1; 6,5], eps_i >= suma sobre los demás de 1/tau_j para cada jugador, según el teorema 9 de Mazumdar et al.), 7,5% parámetros iguales con la nueva redacción y 25% problemas SFT anteriores no vistos por el modelo step 3.000.

El optimizador es AdamW con lr pico 7,4e-5, 50 pasos de warm-up, schedule coseno sobre 3.000 pasos detenido en el paso 1.500, batch 16 en 4 GPU H100, con una duración de 2 horas. La innovación técnica es la incorporación en el prompt de una frase de creencias sobre cada oponente ("Your belief about the other players: player 2 has tau = ... and eps = ...; ...") en lugar de asumir parámetros idénticos. El formato de respuesta no cambia: traza de iteraciones más línea final. La evaluación se puntúa con la regla de suma corregida (las probabilidades deben sumar 1 con margen 0,002 y 1e-9 de tolerancia en coma flotante).

## Capacidades

- Cálculo de equilibrios RQE con parámetros heterogéneos por jugador (tau_i, eps_i).
- Generación de traza de iteraciones y línea final con la estrategia predicha.
- Manejo explícito de creencias sobre los parámetros de los oponentes en el prompt.
- Razonamiento matemático iterativo orientado a teoría de juegos.
- Capacidades generales heredadas de Qwen3-4B (generación de texto, código, matemáticas) aunque degradadas parcialmente por el ajuste.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en teoría de juegos conductual: generar predicciones de estrategia en juegos con aversión al riesgo heterogénea para validar modelos de equilibrio cuantílico frente a datos experimentales.
- Simulación de agentes económicos: usar el modelo para predecir la acción de un jugador dado su tau_i, eps_i y sus creencias sobre los oponentes en entornos de subasta o negociación.
- Modelado de oponentes en agentes multiagente: integrar el adaptador como módulo de predicción de la estrategia rival en un pipeline de planificación, aprovechando la mejora del 97,8% en dirección del movimiento de la estrategia del oponente modificado.
- Evaluación de robustez de equilibrios: comparar ítems emparejados donde cambia el tau de un solo oponente para medir sensibilidad del equilibrio a las creencias.
- Generación de datasets sintéticos de RQE: producir trazas de iteración etiquetadas para entrenar o auditar otros modelos de teoría de juegos.
- Docencia y análisis de mecanismos: ilustrar cómo las creencias sobre los parámetros de los demás alteran la estrategia de equilibrio en problemas de pequeño formato.

## Benchmarks y rendimiento

| Test | SFT step 3.000 | Este modelo |
|---|---|---|
| 400 ítems con parámetros por jugador, tasa de acierto | 93,8% | 99,3% |
| 400 ítems emparejados (cambia el tau de un oponente), tasa de acierto | 92,5% | 98,8% |
| Estrategia predicha del oponente modificado se mueve en la dirección de la etiqueta | 53,8% (azar) | 97,8% |
| Examen previo de 2.414 ítems | 90,0% | 90,3% |

Capacidad general frente a SFT step 3.000: GPQA 27,3% -> 20,2% (p = 0,044), MATH-500 70,0% -> 67,4% (no significativo), GSM8K, MMLU y LiveCodeBench sin cambios. Evaluación con la regla de suma corregida (probabilidades suman 1 con margen 0,002 y 1e-9 de tolerancia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende de la cuantización del modelo base Qwen3-4B (el adaptador LoRA añade 0,3 GB). En fp16 el base de 4B ronda los 8 GB; en 4 bits, alrededor de 3-4 GB.
- GPU recomendadas: el entrenamiento se realizó en 4 x H100 con batch 16; para inferencia basta una GPU consumer de gama media-alta.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090, siempre que se cargue el base Qwen3-4B en cuantización adecuada.
- Opciones de despliegue: PEFT sobre transformers; el base Qwen3-4B admite vLLM, llama.cpp, Ollama y TGI, aunque la carga del adaptador LoRA debe verificarse en cada runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea RQE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rqe-opponent-beliefs-qwen3-4b-lora | Adaptador LoRA sobre Qwen3-4B | no disponible | 99,3% en ítems con parámetros por jugador | MIT | Hugging Face |
| SFT step 3.000 (mismo autor) | Adaptador LoRA sobre Qwen3-4B | no disponible | 93,8% en ítems con parámetros por jugador | no disponible | Repositorio SFT del autor |
| Qwen/Qwen3-4B (base) | 4B | no disponible | no disponible (no entrenado en RQE) | no disponible | Hugging Face |

No se dispone de otros modelos comparables especializados en RQE con creencias por oponente en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación sin garantía (research artifact; no warranty).
- Degradación en GPQA: 27,3% -> 20,2% (p = 0,044), lo que indica pérdida de capacidad general tras el ajuste.
- El adaptador asume que el prompt incluye explícitamente las creencias sobre los parámetros de los oponentes; sin esa frase el comportamiento no está garantizado.
- La evaluación se realiza con la regla de suma corregida; resultados con otras reglas de puntuación pueden diferir.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en trazas de iteración fuera de la distribución de entrenamiento: no cuantificado.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia que debe respetarse.
- Idiomas soportados no documentados; el entrenamiento se describe en inglés.
- Es el paso 1 de un estudio en curso (el siguiente paso es inferir las creencias del historial de juego del oponente); la API y el formato pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/strategic-mas/rqe-opponent-beliefs-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio SFT previo: no disponible (referenciado en la model card como "the SFT repository" del autor)
- Paper de referencia: Mazumdar et al., teorema 9 (citado en la model card; enlace no disponible)
