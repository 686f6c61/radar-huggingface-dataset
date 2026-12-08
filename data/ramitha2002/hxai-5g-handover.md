# ramitha2002/HXAI-5G-Handover

## Resumen

HXAI-5G-Handover es un adaptador QLoRA publicado por el usuario ramitha2002 en el marco del proyecto de investigación HXAI. Se monta sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct y está especializado en una tarea muy concreta: dado un conjunto de parámetros de configuración de una simulación de handover 5G en ns-3, generar un objeto JSON con los resultados esperados de red (goodput, pérdida de paquetes, ping-pongs, fallos de enlace radio, intentos y éxitos de handover, latencia media de handover y peor hueco de recepción por UE).

El modelo no es un modelo de propósito general ni un asistente de telecomunicaciones: es un predictor de resultados de simulación entrenado sobre 1.753 registros generados por ns-3, con 1.096 ejemplos de entrenamiento, 219 de validación y 438 de test reservados. Su utilidad práctica es la de acelerar la planificación de experimentos, permitiendo estimar de forma aproximada el comportamiento de un escenario antes de lanzar la simulación completa, que es computacionalmente mucho más costosa.

La relevancia actual del adaptador es limitada pero clara en su nicho: demuestra que un modelo de 1.5B parámetros con un adaptador LoRA de rango 16 y apenas 18,5 millones de parámetros entrenables (1,18% del total) puede aprender una función de mapeo configuración-a-resultado en un dominio técnico acotado. No obstante, el autor advierte explícitamente de que las predicciones no sustituyen a la simulación ni a mediciones reales de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen2.5-1.5B-Instruct) con adaptador QLoRA (LoRA r=16, alpha=32, dropout=0,05) |
| Parametros totales | 1.562.179.072 (modelo base); adaptador: 18.464.768 parámetros entrenables (1,182%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de secuencia máxima durante el entrenamiento; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, aunque el adaptador no fue entrenado para ello |
| Tipos de cuantizacion | Carga del base en 4-bit NF4 durante entrenamiento (QLoRA); el adaptador se distribuye en safetensors y puede combinarse con cuantizaciones del base (GGUF, AWQ, GPTQ) siempre que se aplique el adaptador sobre el modelo sin cuantizar o se fusionen los pesos |
| Idiomas soportados | Inglés para instrucciones y salida JSON numérica (según model card); no se declaran otros idiomas |
| Licencia | No declarada para el adaptador; el autor recomienda confirmar licencia del adaptador y de los datos de entrenamiento antes de reutilizar o redistribuir |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en formato Hugging Face Transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only causal de 1.5B parámetros con atención estándar y RoPE, entrenado originalmente por Alibaba con instrucciones y alineamiento. Sobre él se añade un adaptador LoRA de rango 16, alpha 32 y dropout 0,05, entrenado con QLoRA: el modelo base se carga en 4-bit NF4 y el cálculo se realiza en FP16. Solo se actualizan los parámetros del adaptador, lo que reduce el coste de entrenamiento a unos 20 minutos y 31 segundos en una Tesla T4 de 15 GB de VRAM en Google Colab.

Los datos de entrenamiento provienen de simulaciones de handover 5G en ns-3. Cada ejemplo contiene una instrucción de sistema, los ajustes del escenario (espaciado de celdas, número de gNB y UE, velocidad, ruta, condición de propagación, shadowing, TTT, histéresis, CIO, ideal-RRC, tipo de tráfico y Mbps ofrecidos) y un objetivo JSON con los resultados del simulador. La pérdida se calcula únicamente sobre los tokens de la respuesta JSON, no sobre la instrucción. Se entrenaron 3 épocas con learning rate 2e-4, batch size 2, acumulación de gradiente 8, semilla 20261106 y longitud máxima de 512 tokens. La pérdida de validación bajó de 0,2502 tras la época 1 a 0,2124 tras la época 3.

El conjunto final combina revisiones de varias fuentes y versiones del simulador, lo que el propio autor señala como una limitación para la reproducibilidad estricta. Las versiones repetidas de una misma ejecución se mantuvieron en un único split para evitar filtraciones entre entrenamiento y test.

## Capacidades

- Generación de JSON estructurado a partir de una configuración de simulación de handover 5G, con campos como `goodput_mbps`, `packet_loss_fraction`, `pingpongs`, `pingpong_per_successful_ho`, `radio_link_failures`, `ho_attempts`, `ho_successes`, `handover_delay_ms_mean` y `worst_ue_rx_gap_s`.
- Predicción determinista (decodificación greedy con `do_sample=False`) pensada para producir una única salida JSON sin texto adicional.
- Interpretación de parámetros de red radio: espaciado de celdas, número de gNB y UE, velocidad de UE, ruta, condición LOS/NLOS, shadowing, TTT, histéresis, CIO, ideal-RRC y perfil de tráfico.
- Capacidad de instrucción en inglés y salida numérica en JSON; no se declaran capacidades multilingües adicionales.
- No soporta de forma declarada tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode); el adaptador se limita a la tarea de predicción.
- Puede integrarse como componente de un pipeline mayor que proponga configuraciones de simulación, siempre que las estimaciones se etiqueten como predicciones.

## Casos de uso

- Planificación de experimentos en ns-3: antes de lanzar una simulación completa de handover, el modelo estima goodput, pérdida y número de handovers para un escenario dado, lo que permite descartar configuraciones poco prometedoras y ahorrar tiempo de cómputo.
- Comparación rápida de escenarios: variando TTT, histéresis o CIO en la entrada, se pueden obtener estimaciones comparativas del impacto en ping-pongs y fallos de enlace radio, útil para priorizar qué combinaciones simular en detalle.
- Docencia y formación en redes móviles: el adaptador sirve para ilustrar de forma interactiva cómo afectan los parámetros de handover a métricas como la latencia media o el peor hueco de recepción por UE, con la advertencia de que son predicciones y no resultados reales.
- Herramientas de asistencia a la configuración: integrado en un asistente que proponga ajustes de simulación, el modelo puede generar una primera estimación del resultado y marcarla como tal, dejando la validación al simulador.
- Investigación en modelado surrogado: como ejemplo de que un adaptador LoRA de bajo rango sobre un modelo de 1.5B puede aproximar una función de simulación en un dominio técnico acotado, sirve de base para experimentos similares en otras áreas de telecomunicaciones.
- Generación de datasets sintéticos preliminares: las predicciones pueden usarse como etiquetas aproximadas para preentrenar o filtrar configuraciones antes de ejecutar la simulación real, siempre con validación posterior.
- Análisis de sensibilidad educativa: explorar cómo cambian las métricas al modificar un único parámetro (por ejemplo, la velocidad del UE o el espaciado de celdas) sin necesidad de ejecutar ns-3 en cada paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación sobre el split de test de 438 registros con decodificación determinista y salida JSON, pero el texto proporcionado se interrumpe antes de presentar las métricas numéricas. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de métricas específicas de la tarea (MAE de goodput, error en conteos de handover, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade unos 18,5 millones de parámetros (aproximadamente 37 MB en FP16 o 18 MB en 8-bit) sobre el modelo base. El base Qwen2.5-1.5B-Instruct ocupa unos 3 GB en FP16, unos 1,5-2 GB en 8-bit y alrededor de 1 GB en 4-bit.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4 de 15 GB, por lo que cualquier GPU con al menos 4-6 GB de VRAM es suficiente para inferencia en FP16. Una RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4090 o A100 sobran para esta carga.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con 6 GB o más, e incluso en 4 GB si se cuantiza el base a 4-bit.
- Opciones de despliegue: transformers con PEFT (como en el ejemplo de la model card), llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF, vLLM o TGI si se fusionan los pesos LoRA en el modelo base. El adaptador en sí solo se carga con PEFT.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño del modelo base (1.5B) y la salida corta (máximo 160 tokens nuevos en el ejemplo), la latencia debería ser baja en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HXAI-5G-Handover | 1.5B base + 18,5M adaptador | 512 tokens de entrenamiento | Predicción de resultados de simulación de handover 5G | No declarada | Hugging Face (42 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 tokens | Instrucción general, texto y código | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| Alternativas específicas de predicción de handover en ns-3 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la información disponible otros adaptadores públicos comparables especializados en predicción de resultados de simulación de handover 5G. La comparación más directa es con el modelo base sin adaptador, que no está especializado en esta tarea y no produce JSON estructurado de resultados de simulación de forma fiable.

## Limitaciones y advertencias

- El adaptador no declara licencia; el autor recomienda confirmar la licencia del adaptador y de los datos de entrenamiento antes de cualquier reutilización o redistribución, lo que bloquea de facto el uso comercial sin aclaración previa.
- Los datos de entrenamiento provienen de un conjunto seleccionado de escenarios ns-3; las predicciones pueden no generalizar a otras topologías, patrones de movilidad, modelos de radio, condiciones de tráfico, versiones del simulador o redes operativas reales.
- El conjunto final combina varias revisiones de simulador y fuentes, lo que limita las afirmaciones de reproducibilidad estricta.
- El modelo es más fiable para goodput y menos para conteos exactos de handover, ping-pongs y peores huecos de recepción de paquetes; puede subestimar algunos resultados basados en conteos.
- Riesgo de alucinación en la salida JSON: al ser un modelo generativo, puede producir campos mal formados o valores fuera de rango si la entrada se aleja de la distribución de entrenamiento.
- La ventana de entrenamiento es de 512 tokens, por lo que entradas muy largas o con muchas variables adicionales pueden degradar la calidad de la predicción.
- El modelo solo maneja instrucciones en inglés y salida numérica; no se declaran capacidades multilingües.
- Uso fuera de alcance explícitamente prohibido por el autor: controlador de red celular en vivo, sistemas de decisión críticos para la seguridad, sistemas de medición radio real o sustitución de una simulación ns-3 completa.
- Las predicciones deben tratarse como estimaciones exploratorias y validarse con el simulador o con datos de red medidos; no deben presentarse como verdad de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramitha2002/HXAI-5G-Handover
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper: no disponible en el momento de la publicación según la model card
- Demo: no disponible según la model card
- Repositorio del proyecto HXAI: no disponible en la información proporcionada
