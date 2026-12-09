# Xerxes-28/AEGIS-Mini-V1-LoRA

## Resumen

Aegis-mini-1.0 es un adaptador LoRA (PEFT) desarrollado por Xerxes-28 que se aplica sobre el modelo base Qwen3-4B en su variante cuantizada a 4 bits de Unsloth. El adaptador ha sido entrenado mediante supervisión fina (SFT) con QLoRA para especializarse en dominios técnicos concretos: electrónica, drones, robótica, matemáticas y física. El resultado es un modelo compacto de aproximadamente 4.055 millones de parámetros totales, de los cuales solo 33 millones son entrenables (un 0,81%), lo que refleja la naturaleza ligera del ajuste.

El modelo resuelve el problema de disponer de un asistente técnico especializado que pueda ejecutarse en hardware modesto, incluso en un teléfono móvil tras la conversión a GGUF (disponible en un repositorio separado). Está pensado para explicar conceptos teóricos, resolver cálculos paso a paso y servir como herramienta de estudio y práctica en disciplinas de ingeniería. La fecha de creación del repositorio es el 31 de octubre de 2026.

Es relevante ahora porque demuestra cómo un ajuste fino eficiente sobre un modelo base pequeño y abierto puede producir un asistente de dominio específico con un coste de entrenamiento mínimo, manteniendo la licencia Apache-2.0 del modelo base. No obstante, el autor no ha publicado resultados de benchmarks públicos, por lo que su rendimiento real en tareas estandarizadas no está cuantificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3-4B) con adaptador LoRA (PEFT) |
| Parámetros totales | 4.055.498.240 (modelo base); 33.030.144 entrenables en el adaptador (0,81%) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; contexto del modelo base no especificado en la información disponible |
| Tipos de cuantización | QLoRA (4 bits) en entrenamiento; GGUF disponible en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B, un transformer causal decoder-only. El entrenamiento se realizó con QLoRA, técnica que combina cuantización a 4 bits del modelo base con adaptadores de bajo rango entrenables, reduciendo drásticamente los requisitos de memoria. Se empleó la librería Unsloth para acelerar el proceso, junto con TRL para el SFT. El adaptador añade 33.030.144 parámetros entrenables sobre los 4.055.498.240 del modelo base.

Los datos de entrenamiento provienen de los conjuntos HuggingFaceH4/MATH-500 y mrohith29/high-school-physics, complementados con material sobre electrónica, drones y robótica. Según la model card, la mayor parte de los datos es teoría. La longitud de contexto durante el entrenamiento fue de 2.048 tokens. No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Las referencias bibliográficas incluidas (arXiv 2505.09388, 2103.03874, 2305.20050, 2106.09685, 2305.14314, 2110.02861, 1711.05101, 1608.03983) corresponden a trabajos sobre Qwen3, LoRA, QLoRA, atención y optimización, pero la model card no detalla innovaciones técnicas propias más allá del ajuste fino supervisado.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat.
- Explicación de conceptos de electrónica: ley de Ohm, filtros, polarización de transistores.
- Explicación de conceptos de drones y robótica: control PID, fusión de sensores.
- Resolución de cálculos matemáticos y físicos paso a paso, mostrando fórmulas y unidades.
- Elaboración de borradores de respuestas técnicas que el usuario debe verificar.
- Asistencia al estudio y práctica en disciplinas de ingeniería.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Estudio de electrónica básica: el modelo explica la ley de Ohm, el diseño de filtros RC o la polarización de un transistor, mostrando la fórmula y los pasos con unidades, lo que lo hace adecuado como tutor de práctica para estudiantes.
- Cálculo de resistencias y componentes: ante un problema como calcular la resistencia limitadora de un LED, el modelo desarrolla el cálculo paso a paso; el usuario debe contrastar el valor final con la hoja de datos del componente.
- Apoyo al aprendizaje de control de drones: explica conceptos como el control PID o la fusión de sensores, útil para quien se inicia en robótica aérea y necesita una primera explicación teórica.
- Resolución de problemas de física de bachillerato: gracias a su entrenamiento con mrohith29/high-school-physics, puede abordar ejercicios de física escolar mostrando el desarrollo completo.
- Borrador de documentación técnica: genera una primera versión de explicaciones sobre teoría de circuitos o robótica que el ingeniero revisa y corrige antes de publicar.
- Asistente local en dispositivos móviles: al existir una versión GGUF, puede desplegarse en un teléfono o portátil para consultas offline sobre electrónica y matemáticas, sin depender de la nube.
- Práctica autodidacta de matemáticas: el modelo plantea y resuelve ejercicios de cálculo, sirviendo como compañero de estudio para repasar procedimientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente en la model card que no ejecutó benchmarks públicos y remite a las secciones de resultados y limitaciones antes de usar el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre Qwen3-4B en 4 bits, la huella es reducida; el modelo base cuantizado a 4 bits ocupa del orden de 2-3 GB, más la sobrecarga del adaptador (33 millones de parámetros, unos 0,1 GB en el repositorio).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM puede ejecutar la versión 4 bits; para mayor comodidad, RTX 3060/4060 o superiores.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más en cuantización 4 bits; la versión GGUF está pensada para teléfonos y portátiles.
- Opciones de despliegue: Unsloth (método recomendado por el autor), Transformers + PEFT + bitsandbytes, y llama.cpp/Ollama mediante el repositorio GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aegis-mini-1.0 (este) | 4B base + 33M adaptador | 2.048 en entrenamiento | Electrónica, drones, robótica, matemáticas, física | Apache-2.0 | Hugging Face (LoRA y GGUF) |
| Qwen3-4B (base) | 4B | No especificado en la información disponible | Generalista | Apache-2.0 | Hugging Face |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Aegis-mini-1.0 con el modelo base ni con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor advierte explícitamente de que no se use la salida del modelo como única fuente para cálculos de seguridad; puede dar un número erróneo con tono seguro, lo que podría causar lesiones o incendios.
- No debe usarse para decisiones críticas de seguridad, valores finales de diseño de circuitos, baterías o aeronaves, ni para consejo médico, legal o financiero.
- No es fiable para datos exactos de hojas de datos, como direcciones de registro o números de pin.
- Riesgo de alucinación en valores numéricos y especificaciones de componentes; el autor recomienda verificar cada valor en la hoja de datos.
- Solo soporta inglés; no se declaran capacidades multilingües.
- Contexto de entrenamiento limitado a 2.048 tokens, lo que restringe conversaciones o documentos largos.
- No se han publicado benchmarks, por lo que el rendimiento real frente al modelo base es desconocido.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre la exactitud técnica recae en el usuario.
- Al ser un adaptador, requiere cargar el modelo base cuantizado de Unsloth; no es un modelo autónomo en este repositorio.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/Xerxes-28/AEGIS-Mini-V1-LoRA
- Repositorio GGUF: https://huggingface.co/Xerxes-28/AEGIS-Mini-V1-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-unsloth-bnb-4bit
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset de física de bachillerato: https://huggingface.co/datasets/mrohith29/high-school-physics
- Paper Qwen3: https://arxiv.org/abs/2505.09388
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Paper QLoRA: https://arxiv.org/abs/2305.14314
- Paper sobre atención: https://arxiv.org/abs/2103.03874
- Paper sobre optimización: https://arxiv.org/abs/1711.05101
- Paper sobre inicialización: https://arxiv.org/abs/1608.03983
- Paper sobre instrucciones: https://arxiv.org/abs/2110.02861
- Paper sobre alineación: https://arxiv.org/abs/2305.20050
