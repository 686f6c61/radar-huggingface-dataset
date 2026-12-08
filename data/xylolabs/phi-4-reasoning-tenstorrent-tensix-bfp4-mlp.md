# Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP es una versión cuantizada del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs y optimizada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (NPUs) mediante las pilas tt-metal y ttnn. El modelo conserva la arquitectura y los pesos del Phi-4-reasoning original (14.659.507.200 parámetros), pero aplica cuantización de bloque en punto flotante (block floating point) sobre las capas MLP en formato bfloat4_b, mientras que las capas de atención se mantienen en bfloat8_b y el resto de tensores en bf16.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue para hardware alternativo a las GPU de NVIDIA o AMD. Para desarrolladores que trabajan con Tenstorrent, este repositorio ofrece pesos ya empaquetados con herramientas de verificación (pack_tensix.py y verify_grid.py) y una métrica de fidelidad respecto a BF16 (KL media de 0,015808 sobre 14.528 posiciones de texto en inglés y coreano).

El modelo base Phi-4-reasoning es un modelo de razonamiento con modo de pensamiento explícito (etiquetas think) que escribe un bloque de razonamiento antes de la respuesta final. Esta versión cuantizada mantiene esa capacidad, aunque el idioma declarado oficialmente es únicamente inglés, y la licencia MIT permite uso comercial sin restricciones adicionales más allá de las del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4-reasoning, base) |
| Parámetros totales | 14.659.507.200 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | MLP en bfloat4_b; atención en bfloat8_b; resto en bf16 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado para ttnn/Tensix) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Phi-4-reasoning de Microsoft, un transformer decoder-only de aproximadamente 14,7 mil millones de parámetros. No se ha reentrenado ni ajustado el modelo: la intervención de Xylolabs consiste exclusivamente en cuantización post-entrenamiento (PTQ) con un esquema de block floating point orientado al hardware Tensix. Las capas MLP se almacenan en bfloat4_b (bloque de 4 bits con exponente compartido), las proyecciones de atención en bfloat8_b y el resto de tensores permanecen en bf16.

La innovación técnica principal es el pipeline tensix-bfp-gptq (v0.1.0), que incluye scripts para empaquetar matrices en el formato nativo de ttnn y verificar la ida y vuelta de los valores empaquetados. La model card reporta una divergencia KL media de 0,015808 frente a BF16, calculada sobre 14.528 posiciones de WikiText-2 (inglés) y Wikipedia en coreano. No se detalla la composición del dataset de entrenamiento original ni si hubo RLHF o DPO, ya que esa información pertenece al modelo base y no se incluye aquí.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento explícito (el modelo emite un bloque de razonamiento delimitado por etiquetas think antes de la respuesta).
- Razonamiento matemático y resolución de problemas, heredado de Phi-4-reasoning.
- Generación de código y explicación de código.
- Conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidad de razonamiento extendido con hasta 4096 tokens nuevos en el ejemplo de generación de la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible explícitamente, aunque el modo de pensamiento facilita cadenas de razonamiento.
- Capacidades multilingües: limitadas oficialmente a inglés; la evaluación KL incluye coreano, pero el modelo declara solo en.
- Capacidades especiales: visión, audio y otras modalidades no disponibles.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas paso a paso mostrando el bloque de pensamiento, útil en entornos educativos o de verificación de cálculos donde se requiere trazabilidad del razonamiento.
- Generación de código en pipelines de desarrollo: puede integrarse en herramientas de asistencia a la programación que se ejecuten sobre hardware Tenstorrent, aprovechando la cuantización BFP4 para reducir huella de memoria.
- Despliegue en infraestructura Tenstorrent: organizaciones que ya operan NPUs Tensix pueden servir este modelo con ttnn sin necesidad de GPU NVIDIA, usando los scripts de empaquetado incluidos.
- Evaluación de cuantización: investigadores pueden usar este repositorio como referencia para medir el impacto de BFP4 en MLP frente a BF16, gracias a la métrica KL publicada y a las herramientas de verificación.
- Prototipado de asistentes conversacionales en inglés: la plantilla de chat y el modo de pensamiento permiten construir asistentes multi-turno con respuestas razonadas.
- Investigación en eficiencia de hardware: el formato bfloat4_b sobre MLP permite estudiar compromisos entre precisión y rendimiento en aceleradores de bloque flotante.
- Servicio de razonamiento en entornos con restricciones de memoria: la reducción de tamaño empaquetado (11,034 GB frente a los ~29,3 GB del repo completo) facilita el despliegue en nodos con DRAM limitada.

## Benchmarks y rendimiento

La model card solo publica la métrica de fidelidad de cuantización, no benchmarks de tareas:

| Métrica | Valor |
|---|---|
| Tamaño empaquetado (BFP4) | 11,034 GB |
| KL media frente a BF16 | 0,015808 |
| Cobertura de la KL | 14.528 posiciones (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: el formato BFP4 empaquetado ocupa 11,034 GB; el repo completo en safetensors pesa 29,3 GB, por lo que se recomienda al menos 12 GB de memoria de dispositivo para el formato cuantizado y ~30 GB para los pesos sin empaquetar.
- GPU recomendadas: el modelo está diseñado para NPUs Tenstorrent Tensix; para ejecución en GPU convencional se requeriría una GPU con al menos 16-24 GB (RTX 4090, A100 40GB, H100) usando el formato bf16, aunque no es el objetivo del artefacto.
- ¿Cabe en GPU de consumo? El formato BFP4 empaquetado (11 GB) podría caber en GPUs de 12-16 GB, pero la ruta soportada es Tensix; en GPU consumer la ejecución no está validada en la información disponible.
- Opciones de despliegue: ttnn / tt-metal / tt-forge sobre Tenstorrent; transformers con dtype bfloat16 para carga en GPU (según el ejemplo de la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP (este) | 14,66 B | no disponible | BFP4 (MLP) / BFP8 (atención) | MIT | Tenstorrent Tensix |
| microsoft/Phi-4-reasoning (base) | 14,66 B | no disponible | bf16 | MIT | GPU |
| Alternativas de razonamiento de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación de rendimiento con otros modelos.

## Limitaciones y advertencias

- El idioma oficial es únicamente inglés; el uso en castellano no está garantizado ni evaluado.
- La cuantización BFP4 en MLP introduce una divergencia medible (KL 0,015808) que puede degradar tareas sensibles a la precisión numérica, como matemáticas complejas o código de baja tolerancia.
- Riesgo de alucinación inherente al modelo base Phi-4-reasoning; el modo de pensamiento no elimina este riesgo.
- El artefacto está optimizado para hardware Tenstorrent; su ejecución en GPU requiere cargar los pesos en bf16 y no aprovecha la cuantización, con el consiguiente aumento de memoria.
- No se documentan sesgos específicos en la información proporcionada.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) y respetar la licencia Apache-2.0 de los scripts pack_tensix.py y verify_grid.py.
- La longitud de contexto no se especifica en esta ficha; debe consultarse la model card del modelo base para planificar despliegues con ventanas largas.
- El repositorio tiene pocas descargas (154) y 0 likes, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face
