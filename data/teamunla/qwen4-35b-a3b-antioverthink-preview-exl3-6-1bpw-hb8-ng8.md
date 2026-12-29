# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-6.1bpw-hb8-ng8

## Resumen
Qwen4-35B-A3B-AntiOverthink-Preview-exl3-6.1bpw-hb8-ng8 es una conversión cuantizada al formato ExLlamaV3 (EXL3) del modelo TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16, realizada por el equipo TeamUNLa (Comunidad de Sistemas de la UNLa). Se trata de un modelo de tipo Mixture-of-Experts (MoE) basado en la familia Qwen4, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, afinado para reducir la tendencia del modelo original a extender innecesariamente los bloques de razonamiento (etiquetas think).

La relevancia de esta variante reside en su equilibrio entre tamaño y capacidad de ejecución local: la cuantización a 6,1 bits por peso (bpw) con asignación no uniforme de bits por tensor reduce la huella a unos 27 GB de descarga, permitiendo su despliegue en equipos domésticos con tan solo 8 GB de VRAM si se reparten capas y expertos entre memoria gráfica y RAM del sistema (recomendándose unos 48 GB totales entre VRAM y RAM).

El modelo está orientado a generación de texto y conversación en español e inglés, con soporte para uso como agente local mediante API compatible con OpenAI a través de TabbyAPI. La versión publicada es una vista previa (preview) de carácter preliminar; el autor ha anunciado una versión final v1.0 con mejoras en el ajuste, la plantilla de chat, las cabezas MTP y un modelo borrador DFlash dedicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Qwen4 (`qwen4_moe`); incluye 35B parámetros + 20B embeddings n-gram + 2B MTP |
| Parametros totales | 35B (según model card); metadatos del Hub: 14.492.688.000 |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,1 bpw con asignación no uniforme de bits por tensor (`hb8-ng8`); modelo base en BF16 |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato ExLlamaV3 (EXL3) |

## Arquitectura y entrenamiento
La arquitectura es de tipo Mixture-of-Experts (MoE) de la familia Qwen4, con 35.000 millones de parámetros totales, aproximadamente 3.000 millones activos por token, 20.000 millones de parámetros correspondientes a embeddings n-gram y 2.000 millones adicionales de cabezas MTP (Multi-Token Prediction). Esta configuración permite el razonamiento de un modelo de gran tamaño con un coste computacional por token propio de un modelo de ~3B activos.

El ajuste fino (fine-tune) se centra en mitigar el exceso de razonamiento (overthinking) del modelo original, acortando de forma significativa sus bloques de pensamiento (etiquetas think) para entregar resultados iguales o mejores en menos tiempo de cómputo. La cuantización a 6,1 bpw se realizó con ExLlamaV3 aplicando una asignación no uniforme de bits por tensor, con el objetivo de preservar la capacidad de razonamiento en un tamaño reducido y maximizar la velocidad de inferencia. El punto de partida del ajuste es el trabajo de harness-hub sobre Qwen4-35B-A3B-opencode-adapted-xhigh-preview. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF o DPO. Los parámetros de muestreo recomendados para uso general son `temperature=0.75`, `top_p=0.95`, `top_k=20`, `min_p=0.0` y `presence_penalty=0.6`.

## Capacidades
- Generación de texto y conversación multilingüe en español e inglés.
- Razonamiento mediante bloques de pensamiento (etiquetas think), con la extensión de dichos bloques reducida mediante el ajuste AntiOverthink respecto al modelo base.
- Uso como agente local de programación (coding agent) integrado en VS Code y otros IDE a través de una API compatible con OpenAI servida por TabbyAPI.
- Predicción multi-token (cabezas MTP) como característica de la arquitectura del modelo base; el autor anuncia un modelo borrador DFlash dedicado para la versión v1.0.
- No se documentan en la información disponible capacidades de tool calling, function calling, visión, audio ni matemáticas avanzadas más allá de las inherentes al modelo base.

## Casos de uso
- Asistente de programación integrado en el IDE: el modelo puede servirse localmente con TabbyAPI exponiendo una API compatible con OpenAI y utilizarse como agente de código en VS Code u otros IDE, aprovechando su naturaleza MoE de ~3B parámetros activos para mantener la latencia baja en hardware de consumo.
- Desarrollo local en PC doméstica: con 27 GB de descarga y unos 48 GB totales recomendados entre VRAM y RAM, es adecuado para desarrolladores que quieran ejecutar un modelo de 35B MoE sin depender de la nube.
- Prototipado de agentes conversacionales en español e inglés: el modelo cubre ambos idiomas y puede sostener conversaciones multi-turno para experimentar con flujos de agente antes de llevar la carga a servicios gestionados.
- Investigación sobre control del razonamiento: este ajuste AntiOverthink con cuantización EXL3 permite estudiar cómo la longitud de los bloques de pensamiento afecta a la velocidad de inferencia y a la calidad de la respuesta frente al modelo BF16 original.
- Evaluación de cuantizaciones EXL3 en hardware de consumo: sirve como caso de estudio para comparar el rendimiento y la calidad de una cuantización a 6,1 bpw con reparto entre GPU y RAM frente a flexionar el modelo en BF16 o en formatos KO.
- Despliegue con OFFLOAD de expertos en trabajos de extralimitación de memoria: escenarios en los que la calidad del modelo de 35B es deseable pero únicamente se dispone de 8-16 GB de VRAM, describiendo la carga de capas y expertos entre GPU y RAM del sistema.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM mínima recomendada: 8 GB, repartiendo capas y expertos entre VRAM y RAM del sistema.
- Memoria total recomendada (VRAM + RAM): aproximadamente 48 GB.
- Tamaño de descarga del repositorio: 27 GB (el repositorio en el Hub ocupa 49,9 GB, incluyendo archivos adicionales).
- GPU compatibles según el autor: cualquier GeForce GTX 10 o posterior con suficiente VRAM para CUDA; para ROCm, serie RX 7000 o más nueva (los RX 6800 y superiores de la serie RX 6000 deberían funcionar, aunque no fueron probados). Las GPU Intel no están soportadas.
- No cabe completamente en una GPU de consumo de 8-16 GB por el tamaño del modelo, requiere offloading a RAM del sistema.
- Opciones de despliegue: ExLlamaV3 y servidor TabbyAPI (únicamente soporta APIs CUDA y ROCm). Los formatos GGUF/llama.cpp, vLLM, Ollama o TGI no están soportados para este formato EXL3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-6.1bpw-hb8-ng8 | 35B totales / ~3B activos | no disponible | EXL3 6,1 bpw | Apache 2.0 | Hugging Face (EXL3) |
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16 | 35B totales / ~3B activos | no disponible | BF16 sin cuantizar | Apache 2.0 | Hugging Face (safetensors/EXL3) |
| harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B (modelo base original) | 35B totales / ~3B activos | no disponible | no disponible | no disponible | no disponible |

La variante EXL3 reduce el tamaño a 27 GB descargables frente al modelo BF16 del que parte, manteniendo la misma arquitectura MoE de 35B totales y ~3B activos, a cambio de permitir su ejecución en hardware de consumo con offloading entre GPU y RAM. El modelo no dispone de comparativa pública de rendimiento frente a estos modelos.

## Limitaciones y advertencias
- Es una versión preliminar (preview): el autor advierte de que la versión final v1.0 incluirá mejoras en el ajuste, la plantilla de chat, las cabezas MTP y un modelo borrador DFlash dedicado, por lo que comportamientos actuales pueden cambiar.
- Alucinación: no se documentan medidas específicas de mitigación en la información disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: solo están declarados español e inglés; el comportamento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y cumplimiento de sus condiciones, pero el modelo es un fine-tune derivado que podría arrastrar restricciones del upstream no documentadas.
- Compatibilidad: el formato EXL3 solo puede ejecutarse con ExLlamaV3 y TabbyAPI; requiere CUDA o ROCm, y las GPU Intel no están soportadas.
- Memoria: aunque se indica una VRAM mínima de 8 GB, el modelo necesita del orden de 48 GB entre VRAM y RAM, por lo que el rendimiento dependerá del ancho de banda de la memoria del sistema.
- Contexto: no se ha publicado la longitud de contexto soportada; tareas que exijan ventanas largas requieren verificación previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de comunidad, sin validación externa amplia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-6.1bpw-hb8-ng8
- Modelo base BF16: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16
- Modelo de partida (harness-hub): https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Índice de modelos del autor: https://huggingface.co/TeamUNLa/LLMs-UNLa
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
