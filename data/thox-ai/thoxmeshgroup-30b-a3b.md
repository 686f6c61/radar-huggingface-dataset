# Thox-ai/ThoxMeshGroup-30B-A3B

## Resumen

ThoxMeshGroup-30B-A3B es un empaquetado de configuración sobre los pesos originales de Qwen/Qwen3-30B-A3B, un modelo de mezcla de expertos (MoE) de Alibaba Cloud con unos 30B de parámetros totales y aproximadamente 3B activos por token. Lo publica Thox-ai bajo licencia Apache-2.0 y se distribuye como archivo GGUF para llama.cpp y Ollama, orientado a despliegue en PC o GPU mediante Ollama.

La aportación de Thox no es el entrenamiento: los pesos son idénticos byte a byte a los del modelo base. El valor añadido consiste en un perfil de sistema para grupos de trabajo empresariales, un paquete de prompts y el Knowledge Pack v0.1, que sirven para anclar las respuestas de la plataforma THOX. El modelo está pensado para entornos con aislamiento entre grupos de seguridad y para flujos con llamadas a herramientas.

Su relevancia actual es limitada pero concreta: permite ejecutar un MoE de 30B en formato Q4_K_M (18,56 GB) con Ollama en equipos de escritorio o GPU, con un perfil preconfigurado para casos de uso empresariales. No obstante, el archivo publicado supera la RAM de los dispositivos propios de THOX (12 GB), por lo que no está dimensionado para ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen3-30B-A3B |
| Parametros totales | ~30B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado, 18,56 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen3-30B-A3B: una red de mezcla de expertos con aproximadamente 30B de parámetros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Thox no ha entrenado ni ajustado estos pesos; el repositorio contiene únicamente el empaquetado, el perfil de sistema de grupo de trabajo, el paquete de prompts y el Knowledge Pack v0.1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si el modelo base empleó RLHF o DPO. La model card indica que las mediciones de la sección de evaluación se realizaron con el archivo Ollama publicado, 50 ítems por conjunto, ollama 0.40.22, modo de razonamiento activado y semilla por ítem, sobre una instancia GPU de AWS (NVIDIA L40S). Los tamaños de muestra implican márgenes de error de ±4 puntos con 150 ítems y ±7 con 50, por lo que las diferencias pequeñas deben interpretarse como empates.

## Capacidades

- Generación de texto en inglés con modo de razonamiento activado (etiquetas think).
- Razonamiento matemático: GSM8K y MATH niveles 1-4 evaluados en la model card.
- Llamadas a herramientas (tool calling / function calling) nativas, con capacidad de abstenerse cuando ninguna herramienta ofrecida es aplicable (100% en el conjunto de 100 preguntas sin herramienta válida).
- Razonamiento multi-paso y flujos de agente, medidos en el conjunto de 146 prompts de function calling.
- Anclaje de respuestas de la plataforma THOX en el Knowledge Pack v0.1 (grounding 8/8 en la evaluación del 2026-11-01).
- Aislamiento por grupos de seguridad: el trabajo entre grupos o sitios requiere una concesión explícita de política.
- Capacidades multilingües: no disponible (solo inglés declarado).
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de grupo de trabajo empresarial: el perfil de sistema y el paquete de prompts están diseñados para grupos como dominios de seguridad aislados, de modo que cada grupo opera con su propia configuración y el cruce entre grupos exige una concesión de política explícita.
- Automatización con llamadas a herramientas: con un 58% de llamadas nativas y un 44% de coincidencia exacta en el conjunto de evaluación, es adecuado para asistentes que deben invocar APIs internas y abstenerse cuando no hay herramienta aplicable (100% en ese escenario).
- Resolución de problemas matemáticos y cuantitativos: GSM8K al 92% y MATH L1-4 al 66% permiten usarlo en asistentes de cálculo, validación de fórmulas o apoyo a tareas de análisis numérico en inglés.
- Atención al cliente interna con base de conocimiento: el Knowledge Pack v0.1 ancla las respuestas de la plataforma THOX, lo que resulta útil para consultas sobre la propia plataforma con respuestas fundamentadas.
- Despliegue en estación de trabajo con Ollama: el archivo Q4_K_M de 18,56 GB cabe en PC con GPU de gama alta o en instancias cloud con NVIDIA L40S, permitiendo prototipado local sin infraestructura dedicada.
- Evaluación comparativa de configuraciones: al compartir pesos con Thox-ai/thoxmesh-agent-30b, sirve para medir el efecto de distintos perfiles de sistema y prompts sobre el mismo modelo base en tareas de razonamiento y tool calling.
- Procesamiento de documentación técnica en inglés: el modo de razonamiento y la ventana de contexto (no disponible) permiten resúmenes y extracción de información en flujos internos de trabajo.

## Benchmarks y rendimiento

Resultados de la evaluación estándar de THOX (2026-12-13, 50 ítems por conjunto, ollama 0.40.22, razonamiento activado, semilla por ítem, prompt de sistema plano):

| Test | Base (Qwen/Qwen3-30B-A3B) | ThoxMeshGroup-30B-A3B |
|---|---|---|
| GSM8K accuracy | 96,0% | 92,0% |
| MATH L1-4 accuracy | 68,0% | 66,0% |
| ARC-Challenge accuracy | 94,0% | 92,0% |
| Tool calls: llamada nativa realizada | 56,0% | 58,0% |
| Tool calls: coincidencia exacta | 40,0% | 44,0% |
| Sin llamada cuando ninguna herramienta encaja | 100,0% | 100,0% |
| GSM8K tokens medianos de respuesta | 855 | 791 |
| MATH tokens medianos de respuesta | 1.396 | 1.346 |
| ARC tokens medianos de respuesta | 525 | 468 |

Mediciones adicionales del 2026-11-01 (host compartido): 53,68 tok/s en formato largo, huella cargada de 14,99 GB, factory smoke 3/3 y Knowledge Pack grounding 8/8. Con 50 ítems por conjunto, el margen es de ±7 puntos, por lo que las diferencias de 2-4 puntos entre base y variante deben tratarse como empates.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa 18,56 GB en disco y la huella cargada medida es de 14,99 GB; se recomienda al menos 20 GB de memoria disponible para inferencia cómoda.
- GPU recomendadas: NVIDIA L40S (instancia AWS usada en la evaluación), A100 o H100 para mayor throughput; en consumer, RTX 4090 (24 GB) es la opción realista para el Q4_K_M.
- No cabe en los dispositivos THOX (ThoxMini y ThoxClip tienen 12 GB de RAM); la propia model card lo indica explícitamente.
- Opciones de despliegue: Ollama (probado en ollama 0.40.22), llama.cpp y cualquier runtime compatible con GGUF.
- Rendimiento medido: 53,68 tok/s en generación de formato largo (medición del 2026-11-01 en host compartido). No hay datos de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMeshGroup-30B-A3B | ~30B totales, ~3B activos (MoE) | no disponible | GSM8K 92%, MATH L1-4 66%, ARC-C 92% | Apache-2.0 | GGUF en Ollama |
| Qwen/Qwen3-30B-A3B (base) | ~30B totales, ~3B activos (MoE) | no disponible | GSM8K 96%, MATH L1-4 68%, ARC-C 94% | Apache-2.0 | Hugging Face |
| Thox-ai/thoxmesh-agent-30b | ~30B totales, ~3B activos (MoE) | no disponible | Mismos pesos (SHA256 compartido) | Apache-2.0 | Ollama |

La única diferencia relevante entre las tres entradas son la configuración, el prompt de sistema y el Knowledge Pack; los pesos son idénticos. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por THOX: los pesos son idénticos a los de Qwen/Qwen3-30B-A3B; cualquier mejora atribuida proviene de la configuración y los prompts, no de ajuste de pesos.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- La longitud de contexto no está disponible en la información proporcionada.
- Riesgo de alucinación inherente al modelo base; el anclaje en el Knowledge Pack solo cubre respuestas sobre la plataforma THOX.
- Las evaluaciones se hicieron con 50 ítems por conjunto (±7 puntos), por lo que las diferencias frente al base son en su mayoría no significativas.
- El archivo Q4_K_M (18,56 GB) no cabe en dispositivos THOX de 12 GB; requiere PC o GPU.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-30B-A3B.
- El aislamiento entre grupos de seguridad depende de la plataforma THOX y de concesiones de política explícitas; no es una garantía del modelo en sí.
- El repositorio de Hugging Face tiene tamaño 0,0 GB: solo contiene el empaquetado y la documentación, no los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMeshGroup-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Ollama (versión compartida): https://ollama.com/Thox-ai/thoxmesh-agent-30b
- Ejecución: `ollama run Thox-ai/thoxmeshgroup-30b-a3b`
- SHA256 del archivo: `58574f2e94b99fb9e4391408b57e5aeaaaec10f6384e9a699fc2cb43a5c8eabf`
