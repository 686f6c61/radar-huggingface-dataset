# TwoBitsOneDemo/oft-libero-640

## Resumen

oft-libero-640 es un checkpoint de un modelo vision-language-action (VLA) para robótica, derivado de OpenVLA-OFT y cuantizado a 2 bits en pesos y 4 bits en activaciones de entrada en 224 proyecciones del bloque de lenguaje. Lo publica el usuario TwoBitsOneDemo como artefacto de demostración asociado a un artículo técnico y a un repositorio de código propios, con el objetivo de evaluar la viabilidad de la cuantización agresiva en políticas robóticas de manipulación.

El modelo parte de `moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10`, un VLA de aproximadamente 7.000 millones de parámetros basado en la familia Llama 2 y afinado con optimizado fine-tuning (OFT) sobre el benchmark LIBERO. Sobre esa base, el checkpoint empaquetado incluye los 32 bloques del modelo de lenguaje, los tensores compartidos, la cabeza de acciones y los ficheros de procesador y tokenizador, todo en formato safetensors y con un tamaño de repositorio de 4,5 GB.

Su relevancia es doble: por un lado, demuestra que un VLA de 7B puede comprimirse a W2A4 manteniendo un rendimiento razonable en tareas de manipulación simuladas (79,00 % de episodios exitosos en LIBERO); por otro, expone un pipeline reproducible de descarga, preparación e inferencia con verificación de integridad (SHA256SUMS y manifiesto de artefactos). Está pensado para investigación en robótica y eficiencia de modelos, no como producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer tipo Llama 2 con cabeza de acciones; derivada de OpenVLA-OFT |
| Parametros totales | Aproximadamente 7.000 millones (modelo base OpenVLA-7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W2A4 (pesos a 2 bits, activaciones de entrada a 4 bits en 224 proyecciones del bloque de lenguaje) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Llama 2 Community License (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Safetensors empaquetado con procesador y tokenizador |
| Tamano del repositorio | 4,5 GB |
| Pipeline | Robotics |
| Modelo base | moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10 |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de OpenVLA-OFT: un codificador visual que procesa observaciones de camara, un proyector que alinea las representaciones visuales con el espacio del modelo de lenguaje, y un transformer de lenguaje de la familia Llama 2 (32 bloques) que genera representaciones a partir de las cuales una cabeza de acciones produce comandos motores continuos. La variante OFT introduce optimizaciones de fine-tuning orientadas a mejorar la eficiencia y el rendimiento en tareas de manipulación respecto al OpenVLA original.

El entrenamiento del checkpoint se realizó en tres etapas, cada una con 640 observaciones (640 / 640 / 640), lo que sugiere un ajuste ligero sobre el modelo base ya afinado en LIBERO. La innovación principal es la cuantización post-entrenamiento a W2A4 aplicada selectivamente a 224 proyecciones del bloque de lenguaje, manteniendo el resto de tensores en mayor precision. No se detalla en la informacion disponible la composicion exacta del dataset, el numero total de tokens ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Percepción visual y generación de acciones motoras: el modelo recibe observaciones (imágenes) y produce comandos de acción para robots manipuladores.
- Ejecución de tareas de manipulación en entornos simulados del benchmark LIBERO: suites Spatial, Object, Goal y Long.
- Razonamiento visomotor de corto horizonte: adecuado para tareas de alcance, agarre y colocación de objetos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo está especializado en políticas de acción.
- Capacidades multilingües: limitadas al inglés segun la model card.
- Capacidades especiales: cuantización W2A4 con verificación de integridad de artefactos (SHA256SUMS y manifiesto).

## Casos de uso

- Investigación en eficiencia de modelos VLA: permite estudiar el impacto de la cuantización W2A4 en el rendimiento de políticas robóticas comparando con el modelo base sin cuantizar.
- Evaluación reproducible en LIBERO: el checkpoint incluye `evaluation.json` con los resultados por episodio, lo que facilita replicar y auditar la evaluación en las cuatro suites.
- Prototipado de pipelines de inferencia robótica: el flujo `hf download` → `prepare_model.py` → `infer.py` permite montar un entorno de prueba con observaciones en JSON y salida de acciones en JSON.
- Benchmarking de compresión: útil para comparar técnicas de cuantización (W2A4 frente a otras configuraciones) en modelos de 7B con cabeza de acciones.
- Educación y divulgación: sirve como ejemplo didáctico de cómo empaquetar un VLA cuantizado con tokenizador, procesador y cabecera de acciones en un único artefacto.
- Validación de integridad en despliegues: los ficheros SHA256SUMS y el manifiesto permiten verificar la descarga antes de ejecutar inferencia en entornos de laboratorio.
- Investigación en simulación a realidad: como punto de partida para estudiar la transferencia de políticas cuantizadas a robots reales, siempre con validación adicional.

## Benchmarks y rendimiento

Resultados de evaluación en LIBERO publicados en la model card (episodios exitosos sobre 150 por suite):

| Suite | Episodios exitosos | Tasa |
|---|---|---|
| Spatial | 129/150 | 86,00 % |
| Object | 135/150 | 90,00 % |
| Goal | 90/150 | 60,00 % |
| Long | 120/150 | 80,00 % |
| **Total** | **474/600** | **79,00 %** |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base sin cuantizar ni frente a otros VLA en las mismas condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,5 GB en disco; con cuantización W2A4 y overhead de activaciones y del codificador visual, se estima un consumo en el rango de 6 a 10 GB de VRAM, aunque no se dispone de una cifra oficial en la informacion proporcionada.
- GPU recomendadas: no disponible de forma explícita; por el tamaño del modelo base (7B) y la cuantización, cabría esperar viabilidad en GPUs de consumo con al menos 8-12 GB, pero debe validarse.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090), si bien no se confirma en la documentacion.
- Opciones de despliegue: el runtime propio TwoBitsOneDemo (`scripts/prepare_model.py` e `scripts/infer.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y su compatibilidad con ellos no está confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oft-libero-640 (este) | ~7B (W2A4) | No disponible | 79,00 % (474/600) | Llama 2 Community | Hugging Face, repo 4,5 GB |
| moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10 (base) | ~7B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| OpenVLA-7B (original) | ~7B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |

No se dispone de datos de rendimiento del modelo base ni de OpenVLA original en la informacion proporcionada, por lo que la comparacion cuantitativa queda pendiente.

## Limitaciones y advertencias

- Especializacion estrecha: es una política de acción para manipulación en LIBERO, no un modelo de lenguaje general; no debe usarse para generación de texto libre.
- Rendimiento desigual por suite: la suite Goal cae al 60,00 %, muy por debajo de Object (90,00 %), lo que indica fragilidad en objetivos de largo horizonte.
- Evaluación solo en simulación: los resultados proceden de una evaluación simulada registrada; no hay evidencia de transferencia a robots reales.
- Idiomas: únicamente inglés segun la model card.
- Licencia: Llama 2 Community License, con obligaciones de atribución y restricciones de uso comercial que deben revisarse en los ficheros `LLAMA2_COMMUNITY_LICENSE.txt`, `LLAMA2_NOTICE.txt` y `THIRD_PARTY_NOTICES.md`.
- Riesgo de alucinación motora: como política, puede generar acciones inválidas o inseguras fuera de la distribución de entrenamiento; requiere validación y límites de seguridad en cualquier despliegue físico.
- Contexto: no se documenta la longitud de contexto, lo que dificulta planificar tareas multi-paso largas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se publicó en diciembre de 2026; su adopción y validación por la comunidad son aún inexistentes.
- Dependencia de un runtime propio: la inferencia requiere el repositorio TwoBitsOneDemo y sus scripts, lo que limita la portabilidad a otros stacks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TwoBitsOneDemo/oft-libero-640
- Paper: https://arxiv.org/abs/2611.41603
- Codigo e instalacion: https://github.com/Qiuxu00/TwoBitsOneDemo
- Guia de inferencia y benchmark: https://github.com/Qiuxu00/TwoBitsOneDemo/blob/main/docs/evaluation.md
- Detalles del checkpoint: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/MODEL_CARD.md
- Resultados por episodio: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/evaluation.json
- Configuracion de entrenamiento: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/config.json
- Sumas de verificacion: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/SHA256SUMS
- Manifiesto de artefactos: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/artifact_manifest.json
- Licencia Llama 2 Community: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/licenses/LLAMA2_COMMUNITY_LICENSE.txt
- Aviso de atribucion: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/licenses/LLAMA2_NOTICE.txt
- Avisos de terceros: https://huggingface.co/TwoBitsOneDemo/oft-libero-640/blob/main/licenses/THIRD_PARTY_NOTICES.md
- Modelo base: https://huggingface.co/moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10
