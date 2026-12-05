# Xylolabs/GR00T-N1.5-3B-Tenstorrent-Tensix

## Resumen

GR00T-N1.5-3B-Tenstorrent-Tensix es una versión cuantizada y precalibrada del modelo fundacional de robótica humanoides NVIDIA Isaac GR00T N1.5-3B, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix. No es un modelo nuevo: es una redistribución de los pesos del modelo base de NVIDIA (revisión `869830fc749c`) reajustados a las rejillas de coma flotante por bloques (BFP) nativas del hardware Tensix, en dos variantes, `bfp8/` (bfloat8_b) y `bfp4/` (bfloat4_b).

El modelo subyacente es un VLA (vision-language-action) de 3 000 millones de parámetros que combina un backbone VLM Eagle-Qwen3-1.7B con SigLIP2 para visión y lenguaje, una capa de self-attention VL de 4 capas y una cabeza de acción DiT (Diffusion Transformer) de 16 capas con flow matching. El objetivo del modelo es generar trozos de acciones (action chunks) para robots manipuladores y humanoides condicionados por imagen, instrucción en lenguaje natural y propiocepción, con capacidad cross-embodiment.

La relevancia de esta ficha concreta es de infraestructura: permite desplegar un VLA de NVIDIA en silicio Tenstorrent sin re-redondeo en tiempo de carga, con una pérdida de precisión medida y documentada frente al redondeo al más próximo (RTN). Es material de interés para equipos que evaluan aceleradores alternativos a GPU en robótica embebida o en servidores de inferencia de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone VLM Eagle-Qwen3-1.7B + SigLIP2 (vision + lenguaje), self-attention VL de 4 capas, cabeza de accion Flow-Matching DiT de 16 capas |
| Parametros totales | 3B (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP: `bfloat8_b` (mantisa de 7 bits) y `bfloat4_b` (mantisa de 3 bits), bloque compartido de 16 elementos; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA OneWay Noncommercial License (uso no comercial) |
| Formato de pesos | safetensors (BF16 preajustado a rejillas BFP de Tensix) |
| Tamano del repo | 10,9 GB |
| Matrices cuantizadas | 370 proyecciones lineales 2D (vision encoder, language backbone, VL self-attention, DiT action head) |
| Tensores preservados en BF16 | embeddings, layer norms, biases, patch convolutions, action_encoder, action_decoder, state_encoder, time_embed, proj_out_*, position_embedding, future_tokens |
| Hardware objetivo | Tenstorrent Tensix (ttnn) |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un VLA modular. Un backbone VLM compuesto por Eagle-Qwen3-1.7B y el encoder visual SigLIP2 procesa las entradas multimodales (imágenes y lenguaje); una pila de 4 capas de self-attention VL fusiona ambas modalidades; y una cabeza de acción basada en un Diffusion Transformer de 16 capas con flow matching genera un chunk de acciones condicionado por visión, lenguaje y propiocepción del robot. El modelo es cross-embodiment, es decir, está diseñado para adaptarse a distintas morfologías de robot mediante post-entrenamiento con datos reales o sintéticos.

Esta publicación concreta no aporta información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base de NVIDIA y no se detallan aquí. La innovación técnica documentada en esta ficha es el proceso de calibración de cuantización: cada una de las 370 proyecciones lineales 2D se optimiza directamente sobre la rejilla BFP de bloque 16 con exponente compartido, mediante (1) búsqueda del exponente compartido con desplazamiento en {-2, -1, 0, 1} por bloque de 16 elementos, para equilibrar el recorte de valores atípicos frente a la resolución fina de mantisa, y (2) descenso por coordenadas espectral-Gram con 4 barridos, que preserva el subespacio singular derecho dominante de cada proyección con una guarda de aceptación monótona por fila frente a RTN. El resultado se almacena en BF16 preajustado a la rejilla exacta, de modo que la carga con `ttnn.bfloat8_b` o `ttnn.bfloat4_b` no introduce deriva de re-redondeo.

## Capacidades

- Razonamiento visual y lingüístico sobre el backbone VLM Eagle-Qwen3-1.7B + SigLIP2.
- Generación de acciones robóticas en chunks mediante flow matching condicionado por imagen, instrucción de lenguaje y propiocepción.
- Manipulación en entornos diversos con capacidad cross-embodiment (distintas morfologías de robot).
- Post-entrenamiento posible con datos reales o sintéticos para adaptar el modelo a un robot o tarea concretos.
- Inferencia cuantizada en BFP8 y BFP4 sobre hardware Tenstorrent Tensix.
- No se documentan en esta ficha capacidades de tool calling, function calling, agentes multi-paso, audio ni modo thinking; no disponible.

## Casos de uso

- Manipulación robótica en investigación: el modelo recibe imagen e instrucción en lenguaje natural y emite un chunk de acciones que un brazo o humanoide ejecuta; encaja en laboratorios que experimentan con VLA fundacionales sin entrenar desde cero.
- Post-entrenamiento por tarea: un equipo puede partir de estos pesos para ajustar el modelo a una tarea concreta (por ejemplo, pick-and-place en una celda de trabajo) con un dataset reducido de demostraciones reales o sintéticas.
- Evaluación de aceleradores Tenstorrent en robótica: sirve para medir latencia y precisión de un VLA de 3B en silicio Tensix frente a GPU, con las variantes BFP8 y BFP4 como puntos de comparación controlados.
- Prototipado de humanoides en entornos simulados: integración en pipelines de simulación para validar políticas antes de trasladarlas al robot físico, aprovechando la naturaleza cross-embodiment del modelo.
- Investigación en cuantización de modelos de acción: el informe `quant_report.json` y las métricas por subsistema permiten estudiar el impacto de BFP4 frente a BFP8 en cabezas de difusión y encoders visuales.
- Despliegue en robótica de borde con presupuesto energético restringido: la variante BFP4 reduce el coste de memoria y cómputo de las 370 proyecciones, adecuada para plataformas embebidas basadas en Tensix.
- Docencia y divulgación: como ejemplo reproducible de flujo completo VLM + flow-matching en robótica, con pesos públicos y manifiesto de checksums.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí aporta métricas de fidelidad de la cuantización frente al modelo en BF16, por subsistema:

| Variante | Subsistema | Matrices | Min output PCC (RTN -> calibrado) | Rel-L2 medio (RTN -> calibrado) | Caida de loss ponderada |
|---|---|---:|---|---|---:|
| bfp8 | dit_action_head | 96 | 0,999953 -> 0,999954 | 0,00758 -> 0,00755 | +1,4 % |
| bfp8 | language_backbone | 84 | 0,999968 -> 0,999968 | 0,00765 -> 0,00762 | +1,1 % |
| bfp8 | vision_encoder | 166 | 0,999947 -> 0,999947 | 0,00769 -> 0,00767 | +1,5 % |
| bfp8 | vl_self_attention | 24 | 0,999971 -> 0,999971 | 0,00755 -> 0,00751 | +1,4 % |
| bfp4 | dit_action_head | 96 | 0,989329 -> 0,989353 | 0,11621 -> 0,11340 | +10,2 % |
| bfp4 | language_backbone | 84 | 0,992418 -> 0,993005 | 0,11739 -> 0,11438 | +11,0 % |
| bfp4 | vision_encoder | 166 | 0,989715 -> 0,989931 | 0,11757 -> 0,11556 | +13,3 % |
| bfp4 | vl_self_attention | 24 | 0,993095 -> 0,993430 | 0,11584 -> 0,11261 | +11,8 % |

Agregados globales: en BFP8, PCC medio de salida 0,999971 y L2 relativo medio 0,00762; en BFP4, PCC medio 0,993412 y L2 relativo medio 0,11454. En ambos casos las 370 matrices igualan o mejoran a RTN. No se aportan métricas de éxito de tarea robótica (tasas de acierto en manipulación) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix; la carga está pensada para `ttnn.bfloat8_b` y `ttnn.bfloat4_b`.
- VRAM/DRAM estimada: el repo ocupa 10,9 GB e incluye ambas variantes (`bfp8/` y `bfp4/`); cada variante por separado requiere aproximadamente la mitad de ese espacio, aunque el tamaño exacto por variante no está desglosado en la información disponible.
- GPU: no aplica como destino principal; no se documenta soporte CUDA en esta publicación.
- Consumer GPU: no disponible; el modelo está calibrado para Tensix, no para GPU de consumo.
- Opciones de despliegue: stack `ttnn` de Tenstorrent; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1.5-3B-Tenstorrent-Tensix (esta ficha) | 3B | no disponible | VLA cuantizado BFP para Tensix | NVIDIA noncommercial | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.5-3B (base) | 3B | no disponible | VLA en BF16 | NVIDIA noncommercial | Hugging Face (modelo base) |
| Otros VLA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros VLA (por ejemplo, familias OpenVLA o pi0) en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Licencia NVIDIA OneWay Noncommercial: el uso comercial está restringido; cualquier despliegue en producto requiere revisar los términos con NVIDIA.
- Es una cuantización, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base, que no se documentan en esta ficha.
- Riesgo de alucinación y de acciones incorrectas inherente a los VLA; no se aportan tasas de éxito en tareas reales.
- La variante BFP4 degrada la fidelidad de forma notable frente a BFP8 (PCC medio 0,9934 frente a 0,99997; L2 relativo 0,1145 frente a 0,0076), lo que puede afectar a la precisión de las acciones generadas.
- Dependencia de hardware: los pesos están preajustados a la rejilla Tensix; usarlos fuera de `ttnn` con BFP8/BFP4 introduce re-redondeo y pierde la ventaja de calibración.
- Idiomas soportados y longitud de contexto no documentados; no se puede garantizar cobertura multilingüe.
- Repositorio sin descargas ni likes en el momento de la ficha (0/0), lo que indica ausencia de validación comunitaria.
- No se documentan garantías de seguridad para operación de robots físicos; el uso en entornos reales exige validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GR00T-N1.5-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Repositorio NVIDIA Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Web de NVIDIA Isaac GR00T: https://developer.nvidia.com/isaac/gr00t
- Licencia NVIDIA OneWay Noncommercial: https://developer.download.nvidia.com/licenses/NVIDIA-OneWay-Noncommercial-License-22Mar2022.pdf
- Paper Eagle 2 (referencia del backbone VLM): arXiv:2410.24164
- Paper GR00T (arXiv:2501.14818)
- Paper SigLIP (arXiv:2209.03003)
