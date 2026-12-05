# Xylolabs/GR00T-N1.7-3B-Tenstorrent-Tensix

## Resumen

GR00T-N1.7-3B-Tenstorrent-Tensix es una versión cuantizada y precalibrada del modelo fundacional de robótica humanoides NVIDIA Isaac GR00T N1.7 (3B), publicada por Xylolabs. No se trata de un modelo nuevo, sino de una conversión de los pesos originales a los formatos de bloque de coma flotante compartido que consumen los aceleradores Tenstorrent Tensix: `bfloat8_b` (mantisa de 7 bits) y `bfloat4_b` (mantisa de 3 bits). El objetivo es que el modelo pueda cargarse directamente en hardware Tenstorrent sin deriva de re-redondeo y con mayor precisión que un cuantizado round-to-nearest (RTN) convencional.

El modelo base es un VLA (vision-language-action) cross-embodiment para manipulación robótica: recibe lenguaje e imágenes y produce trozos de acciones condicionados por visión, lenguaje y propiocepción. Su columna vertebral es el VLM Cosmos-Reason2-2B (visión + lenguaje), complementado por una auto-atención VL de 4 capas y una cabeza de acción DiT de flow matching de 32 capas. La cuantización cubre 432 matrices lineales 2D repartidas entre codificador visual, backbone de lenguaje, auto-atención VL y cabeza de acción.

La relevancia es doble: por un lado, demuestra un flujo de calibración específico para la rejilla BFP de 16 elementos de Tensix; por otro, ofrece una vía para desplegar robótica fundacional en aceleradores alternativos a GPU. El repositorio ocupa 13,8 GB y contiene los conjuntos `bfp8/` y `bfp4/` junto con un informe de calibración y un manifiesto de checksums.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: VLM Cosmos-Reason2-2B (vision + lenguaje) + auto-atencion VL de 4 capas + cabeza de accion DiT de flow matching de 32 capas |
| Parametros totales | 3B (aproximado, segun denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` (bfp8, mantisa 7 bits) y `bfloat4_b` (bfp4, mantisa 3 bits), ambos en rejilla BFP compartida de 16 elementos; tensores de control, embeddings e I/O en BF16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors (BF16 pre-snap a rejillas Tensix BFP) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina un codificador visual y un backbone de lenguaje procedentes del VLM Cosmos-Reason2-2B con un cabezal de acción basado en flow matching. Sobre el backbone se añade una auto-atención VL de 4 capas que fusiona las representaciones multimodales, y una cabeza DiT de 32 capas que modela un chunk de acciones condicionado por visión, lenguaje y propiocepción. El modelo es cross-embodiment: está pensado para post-entrenarse con datos reales o sintéticos de un robot o tarea concretos. Los detalles completos de la arquitectura N1.X se describen en el white paper de GR00T N1 (arXiv:2503.14734). Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La innovación de esta publicación es el método de calibración. Cada proyección lineal 2D se optimiza directamente sobre la rejilla BFP exacta de bloque 16 mediante dos pasos: una búsqueda del exponente compartido (desplazamientos en −2, −1, 0, +1) por bloque para equilibrar recorte de outliers y resolución de mantisa, y un descenso por coordenadas espectral-Gram de 4 barridos que preserva el subespacio singular derecho dominante de cada proyección con una guarda de aceptación monótona por fila frente a RTN. Se cuantizan 432 matrices; se preservan en BF16 embeddings, layer norms, biases, convoluciones de parches, `action_encoder`, `action_decoder`, `state_encoder`, `time_embed`, `proj_out_*`, `position_embedding` y `future_tokens`.

## Capacidades

- Razonamiento multimodal visión-lenguaje mediante el backbone Cosmos-Reason2-2B.
- Generación de acciones robóticas en chunks mediante flow matching condicionado por visión, lenguaje y propiocepción.
- Control de manipulación cross-embodiment: el modelo base está diseñado para adaptarse a distintos humanoides y tareas mediante post-entrenamiento.
- Comprensión de instrucciones en lenguaje natural para guiar la ejecución de tareas.
- Integración con el ecosistema Isaac GR00T para post-entrenamiento con datos propios.
- Inferencia en hardware Tenstorrent Tensix con pesos precalibrados en `bfloat8_b` y `bfloat4_b`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio especiales: no disponible (más allá de la entrada visual del VLA).

## Casos de uso

- Manipulación humanoide en laboratorio: el modelo genera chunks de acciones a partir de instrucciones e imágenes, adecuado para prototipos de agarre y colocación en entornos controlados; su naturaleza cross-embodiment permite post-entrenarlo con el robot disponible.
- Despliegue en aceleradores Tenstorrent: los pesos `bfp8/` y `bfp4/` permiten cargar el VLA en hardware Tensix sin re-redondeo adicional, útil para equipos que evalúan alternativas a GPU en robótica.
- Investigación en cuantización BFP: el par `bfp8/`/`bfp4/` con informe de calibración sirve para estudiar el impacto de la precisión de mantisa en tareas de control, comparando PCC y L2 relativo por subsistema.
- Post-entrenamiento con datos propios: partiendo del modelo base y de esta conversión, un equipo puede ajustar la cabeza de acción para una tarea concreta (por ejemplo, apilado de piezas) usando el flujo de Isaac GR00T.
- Evaluación comparativa de backends: al conservar los tensores de control en BF16 y cuantizar solo proyecciones 2D, permite aislar el efecto del backend de cómputo en la calidad de las acciones generadas.
- Docencia y demostraciones: el tamaño de 3B y la disponibilidad de dos niveles de precisión facilitan montar demos de VLA en hardware modesto de Tensix para cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye métricas de fidelidad de la calibración frente a RTN:

| Variante | Subsistema | Matrices | Min output PCC (RTN -> calibrado) | L2 relativo medio (RTN -> calibrado) |
|---|---|---:|---:|---:|
| bfp8 | dit_action_head | 192 | 0,999962 -> 0,999962 | 0,00746 -> 0,00743 |
| bfp8 | language_backbone | 112 | 0,999968 -> 0,999969 | 0,00767 -> 0,00763 |
| bfp8 | vision_encoder | 104 | 0,999952 -> 0,999952 | 0,00771 -> 0,00768 |
| bfp8 | vl_self_attention | 24 | 0,999971 -> 0,999972 | 0,00741 -> 0,00737 |
| bfp4 | dit_action_head | 192 | 0,991082 -> 0,991168 | 0,11411 -> 0,11163 |
| bfp4 | language_backbone | 112 | 0,992512 -> 0,992949 | 0,11767 -> 0,11457 |
| bfp4 | vision_encoder | 104 | 0,989083 -> 0,989251 | 0,11797 -> 0,11570 |
| bfp4 | vl_self_attention | 24 | 0,993132 -> 0,993724 | 0,11325 -> 0,10994 |

En conjunto, `bfp8/` pasa de PCC medio 0,999971 a 0,999972 y de L2 relativo 0,00757 a 0,00754; `bfp4/` pasa de PCC 0,993285 a 0,993555 y de L2 relativo 0,11591 a 0,11328. En ambos casos, 432/432 matrices mejoran o igualan a RTN.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU; el destino principal es hardware Tenstorrent Tensix, no CUDA. El repositorio pesa 13,8 GB e incluye ambas variantes (`bfp8/` y `bfp4/`).
- GPU recomendadas: no aplica como destino primario; el modelo está precalibrado para Tensix. Para el modelo base en BF16 se requeriría una GPU con memoria suficiente para 3B parámetros, pero no se documenta en la información disponible.
- ¿Cabe en GPU consumer? No disponible para esta conversión; el formato BFP de Tensix no es el formato nativo de inferencia en GPU.
- Opciones de despliegue: carga con `ttnn.bfloat8_b` o `ttnn.bfloat4_b` en hardware Tenstorrent; el modelo base se despliega mediante el repositorio Isaac-GR00T de NVIDIA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.7-3B-Tenstorrent-Tensix | 3B | no disponible | safetensors BFP (Tensix) | NVIDIA Open Model License | Hugging Face (Xylolabs) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | safetensors BF16 | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| GR00T N1.7 SimplerEnv Bridge | 3B (familia) | no disponible | safetensors | NVIDIA Open Model License | Hugging Face (NVIDIA) |

Las tres variantes comparten arquitectura y licencia; la diferencia principal es el formato de pesos y el destino de hardware. No se dispone de datos de rendimiento comparativo entre ellas en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión cuantizada, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base GR00T N1.7, que no se detallan en la información disponible.
- La variante `bfp4/` introduce un error de cuantización notable (L2 relativo medio en torno a 0,113 frente a 0,0075 en `bfp8/`), lo que puede degradar la precisión de las acciones; conviene validar la tarea antes de usarla en producción.
- El formato BFP de Tensix no es directamente portable a GPU ni a runtimes estándar como vLLM o llama.cpp; el despliegue está atado al stack `ttnn` y a hardware Tenstorrent.
- Riesgo de alucinación y de acciones incorrectas inherente a los VLA; no hay datos de evaluación de seguridad en la información disponible.
- Licencia NVIDIA Open Model License: permite uso comercial y no comercial según el modelo base, pero conviene revisar sus términos completos antes de un despliegue en producto.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Longitud de contexto no disponible, lo que limita la planificación de conversaciones o instrucciones largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1.7-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Repositorio Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Web oficial Isaac GR00T: https://developer.nvidia.com/isaac/gr00t
- White paper GR00T N1: https://arxiv.org/abs/2503.14734
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset Bridge (LeRobot): https://huggingface.co/datasets/IPEC-COMMUNITY/bridge_orig_lerobot
