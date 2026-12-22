# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES

## Resumen
Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES es una cuantización empaquetada del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un Mixture-of-Experts (MoE) de 30.000 millones de parámetros totales y 3.000 millones activos, diseñado por NVIDIA Labs para tareas de codificación agéntica. Esta versión concreta, publicada por Xylolabs, traduce el modelo a un único archivo `.mxqpack` de 17,47 GB optimizado para la tarjeta NPU Mobilint MLA100, que dispone de 16 GiB de memoria.

El problema que resuelve esta variante es el despliegue del modelo en hardware NPU específico con memoria limitada: la cuantización W4 para expertos enrutados, W8 para proyecciones Mamba-2, atención, expertos compartidos y LM head, y W16 para entrada/salida de la tarjeta, permite que el modelo completo quepa en 16.035 MiB. La versión mantiene una fidelidad alta respecto al modelo BF16 original (KL medio de 0,0441 y 91,23 % de acuerdo top-1 sobre 40.800 posiciones) con un consumo de 22,6 W y una velocidad de decodificación de 16,04 tok/s.

Es relevante ahora porque combina un modelo MoE de última generación orientado a agentes con un formato de cuantización y runtime propios para aceleradores NPU, lo que abre la evaluación de modelos de 30B en dispositivos de bajo consumo energético fuera del ecosistema GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) híbrida con capas Mamba-2 y atención (familia Nemotron H) |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4 para 2.944 expertos enrutados (salvo proyecciones de entrada de 104 expertos más activos en W6), W8 para proyecciones Mamba-2, atención, expertos compartidos y LM head, W16 en entrada/salida de la NPU |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | `.mxqpack` (empaquetado para Mobilint MLA100); modelo base en BF16 |

## Arquitectura y entrenamiento
El modelo base es un MoE de 30B parámetros totales con 3B activos, construido sobre la familia Nemotron H de NVIDIA, que combina capas Mamba-2 con capas de atención. El modelo se post-entrena a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo base que Nemotron-Cascade 2, mediante Cascade RL y destilación on-policy multidominio (MOPD). El entrenamiento se centra en entornos y datos de codificación agéntica, con cerca de un millón de entornos y tareas repartidos entre ingeniería de software (SWE), uso de terminal, desarrollo front-end, ciberseguridad y creación 3D.

La cuantización de Xylolabs aplica un esquema mixto por componente: los 2.944 expertos enrutados se cuantizan a 4 bits, excepto las proyecciones de entrada de los 104 expertos más activos, que suben a 6 bits; las proyecciones Mamba-2, la atención, los expertos compartidos y el LM head se mantienen en 8 bits; la tarjeta recibe y devuelve valores de 16 bits. La búsqueda de embeddings, el enrutamiento, el estado de Mamba-2, las puntuaciones de atención y la caché KV permanecen en el host. El archivo resultante ocupa 17,47 GB y se carga en 16.035 MiB de memoria de la tarjeta.

## Capacidades
- Generación de texto con modo de razonamiento previo a la respuesta (etiquetas think); puede forzarse respuesta directa con `--thought-stub true`.
- Codificación agéntica: entrenado específicamente en tareas de ingeniería de software, uso de terminal, front-end, ciberseguridad y creación 3D.
- Razonamiento multi-paso y ejecución de tareas de agente en entornos.
- Capacidades matemáticas y de razonamiento evaluadas en GPQA-Diamond según la model card del modelo base.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Asistente de codificación en terminal: el modelo puede ejecutar tareas de SWE y uso de terminal de forma autónoma; su entrenamiento con cerca de un millón de entornos lo hace adecuado para agentes que interpretan comandos y editan código en un bucle de varios pasos.
- Generación de código front-end: para tareas de creación de interfaces y componentes web, aprovechando el entrenamiento específico en front-end coding.
- Análisis de seguridad y ciberseguridad: el modelo ha sido entrenado en entornos de ciberseguridad, por lo que puede asistir en revisión de vulnerabilidades y tareas de pentesting guiadas.
- Despliegue en dispositivos de bajo consumo: con 22,6 W de consumo y 1,41 J/token, es adecuado para entornos con restricciones energéticas donde no hay GPU disponible, usando la NPU Mobilint MLA100.
- Evaluación de modelos MoE en NPU: útil para investigadores que quieran medir el rendimiento de un MoE de 30B en aceleradores NPU frente a GPU, comparando KL y top-1 con el modelo BF16.
- Prototipado de agentes con razonamiento: el modo de pensamiento previo permite tareas de razonamiento multi-paso; para aplicaciones donde la latencia importa, puede activarse la respuesta directa con `--thought-stub true`.
- Creación 3D asistida: el entrenamiento incluye tareas de creación 3D, por lo que puede usarse como asistente en pipelines de generación de escenas o activos.

## Benchmarks y rendimiento
Datos de fidelidad y rendimiento de la cuantización frente al modelo BF16 (40.800 posiciones de WikiText-2, chat y texto reservado):

| Metrica | Valor |
|---|---|
| Tamano del archivo | 17,47 GB |
| Memoria en tarjeta | 16.035 MiB |
| KL medio | 0,0441 |
| Acuerdo top-1 | 91,23 % |
| Velocidad de decodificacion | 16,04 tok/s (un usuario, decodificacion greedy tras prompt de 128 tokens, firmware 1.2.8) |
| Velocidad de lectura de prompt | 17,66 tok/s (un token a la vez; un prompt de 512 tokens tarda 29 s) |
| Consumo | 22,6 W, 1,41 J/token |

La model card del modelo base menciona comparativas con Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B y Qwen4 35B-A3B en ocho benchmarks de codificación agéntica y GPQA-Diamond, pero los valores numéricos de esa tabla no están disponibles en la información proporcionada.

## Requisitos de hardware
- Memoria de tarjeta: 16.035 MiB en la NPU Mobilint MLA100 (16 GiB). El archivo `.mxqpack` ocupa 17,47 GB en disco.
- GPU recomendadas: no aplica; el formato está pensado para la NPU Mobilint MLA100. No se indica compatibilidad con GPU.
- Cabe en GPU de consumo: no disponible; el formato `.mxqpack` requiere el runtime `aries-open-runtime` v0.3.0 o superior y el driver `aries-open-driver`.
- Opciones de despliegue: `aries-rt pack-llm` con el archivo `.mxqpack`; el modelo base puede desplegarse con runtimes estándar (vLLM, llama.cpp, Ollama, TGI) si se dispone de los pesos BF16 originales, pero no se detalla en la información proporcionada.
- Latencia y throughput: 16,04 tok/s en decodificación y 17,66 tok/s en lectura de prompt (un usuario, greedy, firmware 1.2.8). Un prompt de 512 tokens tarda 29 segundos en procesarse.
- Consumo energético: 22,6 W y 1,41 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES | 30B | 3B | no disponible | OpenMDW-1.1 | Hugging Face (Xylolabs), formato `.mxqpack` para NPU MLA100 |
| NVIDIA Nemotron-Labs-Cascade-3-30B-A3B | 30B | 3B | no disponible | OpenMDW-1.1 | Hugging Face (NVIDIA), BF16 |
| Qwen3.6 35B-A3B | 35B | 3B | no disponible | no disponible | no disponible |
| Qwen3.8 27B | 27B | no disponible | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible | no disponible |
| Inkling2 Mini 26B-A5B | 26B | 5B | no disponible | no disponible | no disponible |
| Qwen4 35B-A3B | 35B | 3B | no disponible | no disponible | no disponible |

Los modelos comparables aparecen mencionados en la model card del modelo base como referencias de la evaluación, pero no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de bucles en el modo de razonamiento: en 40 preguntas de prueba, una respuesta quedó atrapada en un bucle mientras pensaba; la respuesta directa con `--thought-stub true` funcionó. Conviene monitorizar o limitar el modo de pensamiento en producción.
- Latencia de prompt alta: la lectura del prompt es secuencial a 17,66 tok/s, por lo que prompts largos (512 tokens) tardan 29 segundos; no es adecuado para cargas con prompts extensos y requisitos de baja latencia.
- Dependencia de hardware y runtime específicos: requiere la NPU Mobilint MLA100, el driver `aries-open-driver` y `aries-open-runtime` v0.3.0 o superior; no es portable a GPU sin usar el modelo base.
- Estado de la caché y componentes en host: la búsqueda de embeddings, el enrutamiento, el estado de Mamba-2, las puntuaciones de atención y la caché KV permanecen en el host, lo que condiciona el rendimiento y la arquitectura del sistema anfitrión.
- Licencia OpenMDW-1.1: es una licencia "other" con términos específicos; deben revisarse las condiciones para uso comercial antes de desplegar en producción. Los pesos, la arquitectura y el tokenizador son Copyright NVIDIA Corporation; la cuantización y el empaquetado son Copyright 2026 Jiyong Youn (hletrd) y Xylolabs Inc.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES
- Modelo base en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base de post-entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Research sobre Nemotron-Cascade 3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Colección Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Nemotron-Cascade 2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Runtime aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Mobilint-ARIES/blob/main/accuracy-by-size.csv
