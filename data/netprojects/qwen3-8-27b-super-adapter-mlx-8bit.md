# netprojects/Qwen3.8-27B-super-adapter-MLX-8bit

## Resumen

Qwen3.8-27B-super-adapter-MLX-8bit es una conversión a formato MLX de 8 bits del modelo Qwen3.8-27B con el super-adapter de harness-hub fusionado. El autor de la conversión es netprojects, y el modelo base es harness-hub/Qwen3.8-27B-super-adapter, a su vez un LoRA que combina tres especialistas de reinforcement learning entrenados para tres agentes de programación (pi, Hermes Agent y OpenCode) sobre el modelo Qwen/Qwen3.8-27B.

El modelo resuelve el problema de ejecutar un agente de código de 27.781 millones de parámetros en Apple Silicon con la máxima fidelidad respecto a bf16: la cuantización 8-bit affine con grupo 64 conserva el 99,6% de los mismos tokens siguientes que bf16 y una divergencia KL de 0,0005. Incluye el encoder de visión y la capa MTP (multi-token prediction) de Qwen, por lo que mantiene entrada image-text-to-text.

Es relevante ahora porque ofrece, en un Mac de 64 GB o superior, un agente de programación con tool calling y razonamiento extendido que supera al modelo base en SWE-bench Pro y Terminal-Bench 2.1 con thinking activado, con un tamaño de 30,0 GB y un pico de memoria de 29,7 GB con prompts de 8.000 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.8 (qwen3_5) con encoder de visión y capa MTP, convertido a MLX |
| Parámetros totales | 27.781.427.952 (27,78 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | 8-bit affine, grupo 64 (existen builds 6-bit, 4-bit, 3-bit y 2.5-bit del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX; existe build GGUF del mismo autor |
| Tamaño del repo | 30,0 GB |
| Librería | mlx (mlx-lm, mlx-vlm) |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen3.8-27B-super-adapter (revisión adb00e9) sobre Qwen/Qwen3.8-27B (revisión 3756181) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer Qwen3.8 de 27,78 mil millones de parámetros, con encoder de visión y capa MTP de predicción multi-token, convertido con mlx-vlm. Sobre ese modelo base, harness-hub aplicó un super-adapter: un LoRA que fusiona a peso ½ cada uno de tres especialistas de reinforcement learning entrenados con los arneses pi y Hermes Agent (paso 160) y OpenCode (paso 150), sin entrenamiento adicional tras la fusión. Los detalles del dataset de RL, el número de tokens y la composición no están disponibles en la información proporcionada.

La conversión de netprojects cuantiza las capas lineales a 8 bits con cuantización afín y grupo de 64, e incluye tanto el encoder de visión como la capa MTP. La model card reporta métricas de fidelidad frente a una conversión local a bf16: 99,6% de coincidencia en el siguiente token, KL de 0,0005 y 45/50 en GSM8K con 50 preguntas, idéntico al bf16 de referencia.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable o desactivable mediante el argumento de plantilla de chat `enable_thinking`.
- Programación agéntica: tool calling y ejecución multi-paso dentro de arneses como pi, Hermes Agent y OpenCode.
- Entrada image-text-to-text: el encoder de visión está incluido en la conversión.
- Predicción multi-token (MTP) heredada de Qwen3.8.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Integración con servidor compatible con OpenAI mediante `mlx_lm.server`.
- Compatibilidad declarada con LM Studio (MLX), mlx-lm y mlx-vlm.

## Casos de uso

- Agente de programación local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a pi, Hermes Agent u OpenCode mediante la API compatible con OpenAI; el super-adapter está específicamente entrenado para estos tres arneses y reporta entre un 19% y un 48% menos de llamadas a herramientas por tarea con thinking activado.
- Resolución de incidencias sobre repositorios: usar el modelo con thinking activado y hasta 32.768 tokens de salida para tareas de SWE-bench Pro, donde el adaptador alcanza 66,7% de pass@1 bajo OpenCode frente al 47,1% del base.
- Automatización de terminal: ejecución de tareas de Terminal-Bench 2.1 en un entorno local sin depender de APIs en la nube, con el modelo servido en el puerto 8000 y consumido por el arnés.
- Asistente de código con capturas de pantalla: gracias al encoder de visión incluido, se pueden adjuntar imágenes de interfaces o diagramas junto al contexto de código en flujos image-text-to-text.
- Evaluación de fidelidad de cuantización: usar el build 8-bit como referencia casi bf16 (KL 0,0005) para comparar contra los builds 6-bit, 4-bit, 3-bit y 2.5-bit del mismo autor en tareas de código y matemáticas.
- Desarrollo en Mac con memoria de 64 GB o más: ejecutar el modelo completo con prompts de hasta 8.000 tokens con un pico de 29,7 GB, dejando margen para macOS y otras aplicaciones.
- Investigación sobre adaptadores multi-arnés: comparar el rendimiento del super-adapter frente a los especialistas individuales (pi, Hermes Agent, OpenCode) publicados por el mismo autor en MLX de 6 bits.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el super-adapter, comparados con el modelo base con el mismo esfuerzo de razonamiento:

| Configuración | Métrica | Base | Super-adapter |
|---|---|---|---|
| Thinking on, media de 6 pares arnés-benchmark | pass@1 | 55,5% | 63,5% |
| Thinking off, media de 6 pares | pass@1 | 39,5% | 49,0% |
| Thinking on, OpenCode, SWE-bench Pro (hard 51) | pass@1 | 47,1% | 66,7% |
| Thinking on, Hermes Agent, SWE-bench Pro (hard 51) | pass@1 | 45,1% | 60,8% |

Con thinking activado el adaptador supera al base en cinco de los seis pares arnés-benchmark y empata en el sexto, con entre un 19% y un 48% menos de llamadas a herramientas por tarea; con thinking desactivado supera al base en los seis pares, con entre un 53% y un 73% menos de llamadas.

Métricas de fidelidad de la cuantización de este build:

| Build | Tamaño | Mismo siguiente token que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Pico de memoria, prompt de 8K | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| 8-bit (este) | 30,0 GB | 99,6% | 0,0005 | 45/50 | 29,7 GB | 48 GB+ |
| 6-bit | 23,1 GB | 99,5% | 0,0014 | 45/50 | 23,4 GB | 36 GB+ |
| 4-bit | 16,3 GB | 96,2% | 0,0194 | 45/50 | 17,1 GB | 32 GB+ |
| 3-bit | 13,8 GB | 92,2% | 0,0885 | 46/50 | 14,6 GB | 24 GB+ |
| 2,5-bit | 11,8 GB | 85,2% | 0,2433 | 41/50 | 13,8 GB | 24 GB+ |
| bf16 (referencia local) | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

## Requisitos de hardware

- VRAM equivalente: 29,7 GB de pico de memoria con un prompt de 8.000 tokens; el repo ocupa 30,0 GB en disco.
- Memoria unificada de Mac recomendada: 48 GB o más; la model card sitúa este build en el tramo de 64 GB en adelante.
- No está pensado para GPU discretas: es una conversión MLX para Apple Silicon; para CUDA existen los builds GGUF del mismo autor (Q8_0 de 29,0 GB para llama.cpp, Ollama o LM Studio).
- Despliegue: `mlx_lm.server` (mlx-lm 0.32.2 o superior) con API compatible con OpenAI, mlx-vlm y LM Studio en modo MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para Macs de 16 GB existe el build 2,5-bit (11,5 GB) con la advertencia de cerrar otras aplicaciones y limitar los prompts a unos miles de tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (super-adapter MLX 8-bit) | 27,78 mil millones | no disponible | 63,5% pass@1 medio con thinking on; KL 0,0005 vs bf16 | apache-2.0 | MLX, 30,0 GB |
| Qwen3.8-27B base | 27,78 mil millones | no disponible | 55,5% pass@1 medio con thinking on | no disponible | pesos originales en Qwen |
| Especialista pi (MLX 6-bit) | 27,78 mil millones | no disponible | mejor con thinking off y un solo arnés | apache-2.0 | MLX, 6-bit |
| Especialista Hermes Agent (MLX 6-bit) | 27,78 mil millones | no disponible | mejor con thinking off y un solo arnés | apache-2.0 | MLX, 6-bit |
| Especialista OpenCode (MLX 6-bit) | 27,78 mil millones | no disponible | mejor con thinking off y un solo arnés | apache-2.0 | MLX, 6-bit |

## Limitaciones y advertencias

- La cuantización 8-bit no es idéntica a bf16: conserva el 99,6% de los siguientes tokens, con una divergencia KL de 0,0005 que puede acumularse en generaciones largas.
- El super-adapter está entrenado y evaluado para tres arneses concretos (pi, Hermes Agent y OpenCode); su ventaja frente al base no está garantizada en otros flujos.
- La model card recomienda thinking activado; con thinking desactivado y un solo arnés, harness-hub sugiere usar el especialista correspondiente en lugar del super-adapter.
- Las evaluaciones con thinking usaron hasta 32.768 tokens de salida por llamada, lo que exige configurar límites de respuesta largos y aumenta el consumo de memoria y tiempo.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específico en la información proporcionada.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del adaptador original.
- Diseñado para Apple Silicon; en otras plataformas hay que recurrir a los builds GGUF del mismo autor.
- En Macs de 16 GB solo cabe el build 2,5-bit, con una fidelidad notablemente menor (85,2% de mismos tokens y KL 0,2433).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Modelo base (adaptador original): https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
- Build MLX 2,5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
- Build GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
- Especialista pi (MLX 6-bit): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Especialista Hermes Agent (MLX 6-bit): https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Especialista OpenCode (MLX 6-bit): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Repositorio de pi: https://github.com/earendil-works/pi
- Repositorio de Hermes Agent: https://github.com/NousResearch/hermes-agent
- OpenCode: https://opencode.ai
- Perfil del autor: https://huggingface.co/netprojects
