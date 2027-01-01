# netprojects/DaisyRose-27B-LayerFit-MLX-2.5bit

## Resumen

DaisyRose-27B-LayerFit-MLX-2.5bit es una cuantización de precisión mixta a 2,5 bits del modelo RadixArk/DaisyRose-27B (un ajuste por RL agéntico de Qwen3.8-27B), publicada por netprojects y diseñada específicamente para Apple Silicon mediante la técnica LayerFit. El modelo resuelve el problema de ejecutar un modelo de 27B y capacidad multimodal (image-text-to-text) en Macs de 16 GB de memoria unificada, ocupando 11,5 GB en disco.

La innovación principal es LayerFit: en lugar de aplicar el mismo número de bits a todas las capas, se realiza una búsqueda por capa que asigna más precisión a las partes del modelo (MLP, atención, atención lineal, embeddings y cabeza de salida) donde la degradación es mayor. Mantiene la torre de visión en bf16 e incluye la cabeza de predicción multi-token (MTP) de Qwen3.8-27B cuantizada a 4 bits para acelerar la decodificación.

Es relevante porque permite usar un modelo agéntico de 27B con visión en hardware de consumo Apple con formato MLX estándar, compatible con mlx-lm, mlx-vlm y LM Studio, con una licencia Apache-2.0 permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.8-27B (con bloques de atención lineal y cabeza MTP), cuantizada en MLX; torre de visión en bf16 |
| Parametros totales | No disponible de forma verificada (el repo se etiqueta como 27B; el recuento de parámetros no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2,5 bits por capa con precisión mixta (LayerFit); torre de visión en bf16; cabeza MTP a 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 11,5 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint RadixArk/DaisyRose-27B, que a su vez es un ajuste por RL agéntico de Qwen3.8-27B. La arquitectura base es un transformer con atención estándar y bloques de atención lineal, más una torre de visión que se conserva en bf16 y una cabeza de predicción multi-token (MTP) que se mantiene a 4 bits para habilitar decodificación especulativa.

La técnica LayerFit mide cuánto sufre cada parte del modelo (MLP de cada capa, atención y atención lineal, embeddings y cabeza de salida) al cuantizar a pocos bits y reparte el mismo presupuesto de tamaño donde más ayuda. La receta de bits empleada es la que LayerFit encontró para la base Qwen3.8-27B, revalidada sobre este modelo y documentada en `layerfit-recipe.json`. El autor no detalla en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional de múltiples turnos.
- Entrada de imagen y texto (pipeline image-text-to-text) con la torre de visión.
- Razonamiento con modo thinking (el autor indica "thinking 2/2: pass" y pruebas con thinking desactivado).
- Generación de código y matemáticas (GSM8K-50 y pruebas de coding).
- Tool calling / function calling (el autor reporta "tool call: pass").
- Decodificación acelerada mediante predicción multi-token (MTP) usando el propio modelo como draft.
- Capacidades agénticas heredadas del ajuste RL agéntico de DaisyRose-27B.
- Soporte multilingüe: no disponible de forma explícita.

## Casos de uso

- Asistente de imagen a texto en Mac de 16 GB: describir fotografías o capturas mediante mlx-vlm con la torre de visión en bf16, aprovechando que el modelo cabe en 11,5 GB y deja margen para macOS y prompts largos.
- Generación de código en local para desarrolladores en Apple Silicon: el modelo reporta "Coding 3/3" y soporta tool calling, integrándose en flujos de edición asistida con mlx-lm.
- Automatización agéntica con llamadas a herramientas: al heredar el ajuste RL agéntico de DaisyRose-27B y superar la prueba de tool call, permite construir agentes de múltiples pasos en local sin depender de la nube.
- Resolución de problemas matemáticos en local: con GSM8K-50 en 45/50 (thinking desactivado), es adecuado para asistentes educativos o validación de ejercicios en Mac.
- Decodificación acelerada en producción local: usando la cabeza MTP como draft-model (draft-kind mtp) se acelera la generación de respuestas largas, útil para chatbots en tiempo real.
- Flujos de razonamiento con modo thinking: para tareas de análisis donde se requiere reflexión explícita (el autor reporta "Thinking 2/2: pass"), activando el modo thinking en consultas complejas.
- Evaluación y prototipado de modelos multimodales: investigadores pueden comparar el comportamiento de un 27B cuantizado a 2,5 bits frente a versiones 3-bit, 4-bit, 6-bit y 8-bit del mismo modelo para estudiar el impacto de la cuantización.

## Benchmarks y rendimiento

El autor publica resultados propios de la cuantización LayerFit frente a una cuantización estándar de 2,5 bits del mismo modelo (pesos de lenguaje, comparados contra el build bf16 de RadixArk/DaisyRose-27B, con pasajes en inglés, otros idiomas, código, tool calls y matemáticas):

| Prueba (mismo tamaño) | Top-1 de acuerdo con bf16 | Error (KL) |
|---|---|---|
| Cuantización estándar 2,5 bits | 76,0% | 0,3896 |
| LayerFit 2,5 bits | 83,4% | 0,1879 (52% menor) |

Resultados del build en pruebas del autor:

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 45/50 |
| Coding | 3/3 |
| Tool call | pass |
| Thinking | 2/2 |
| Image input | misma torre de visión que el build de 4 bits (verificado allí) |

Para los resultados de benchmarks del publicador original, se remite a la model card de RadixArk/DaisyRose-27B. No se han publicado en la información disponible resultados de MMLU, HumanEval ni otros benchmarks estándar del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,5 GB en disco; el autor indica que está pensado para Macs de 16 GB (la descarga es como máximo ~60% de la memoria).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; para 16 GB se recomienda el build 2,5-bit; 24 GB para el 3-bit (13,1 GB); 32 GB para el 4-bit (16,5 GB); 48 GB o más para 6-bit/8-bit.
- En GPU de consumo fuera de Apple Silicon: el formato MLX es específico de Apple Silicon, por lo que no es directamente desplegable en RTX 4090 u otras GPU NVIDIA.
- En Mac de 16 GB es un build "stretch": el autor recomienda cerrar otras apps, mantener prompts de unos pocos miles de tokens y ejecutar `sudo sysctl iogpu.wired_limit_mb=12800` (dura hasta reiniciar).
- Opciones de despliegue: mlx-vlm (imagen+texto), mlx-lm (texto) y LM Studio; formato MLX estándar.
- Latencia y throughput: no disponibles de forma cuantificada; se ofrece decodificación acelerada con MTP usando `--draft-model` y `--draft-kind mtp`.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Precision | Memoria objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-LayerFit-MLX-2.5bit (este) | 11,5 GB | 2,5 bits LayerFit + visión bf16 | Mac 16 GB | Apache-2.0 | Hugging Face (53 descargas) |
| DaisyRose-27B-LayerFit-MLX-3bit | 13,1 GB | 3 bits LayerFit | Mac 24 GB | Apache-2.0 | Hugging Face (netprojects) |
| DaisyRose-27B-LayerFit-MLX-4bit | 16,5 GB | 4 bits LayerFit | Mac 32 GB | Apache-2.0 | Hugging Face (netprojects) |
| DaisyRose-27B-MLX-6bit / 8bit | no disponible | 6 bits / 8 bits | Mac 48 GB+ | Apache-2.0 | Hugging Face (netprojects) |
| RadixArk/DaisyRose-27B (base) | no disponible | bf16 | no disponible | Apache-2.0 | Hugging Face |

No hay datos de benchmarks comparativos frente a otros modelos fuera de la familia DaisyRose en la información disponible.

## Limitaciones y advertencias

- Cuantización agresiva a 2,5 bits: el propio autor reporta un 83,4% de acuerdo top-1 con bf16, es decir, hay degradación medible respecto al original; no es apta para tareas que exijan fidelidad del modelo bf16.
- En Mac de 16 GB el build es "stretch": requiere cerrar aplicaciones, limitar prompts a pocos miles de tokens y ajustar `iogpu.wired_limit_mb`; no es un entorno de producción desatendido.
- Longitud de contexto no disponible: no se puede planificar el uso de ventanas largas sin verificarla.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingüe específica más allá de lo indicado en la evaluación del autor (pasajes en inglés y otros idiomas).
- Se recomienda el harness de evaluación del autor (pasajes de inglés, otros idiomas, código, tool calls y matemáticas), lo que sesga hacia esos dominios y no cubre todas las tareas.
- Riesgo de alucinación propio de un modelo de 27B cuantizado a 2,5 bits; no hay datos de RLHF/DPO detallados en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero netprojects no está afiliado al publicador de RadixArk/DaisyRose-27B; revisar LICENSE y NOTICE del repo.
- Formato MLX exclusivo de Apple Silicon: no portable a GPU NVIDIA ni a ecosistemas como vLLM o llama.cpp en CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Build 3-bit: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/DaisyRose-27B-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/DaisyRose-27B-MLX-8bit
- Colección LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
