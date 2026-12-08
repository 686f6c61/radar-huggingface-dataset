# yakkshit/VEGA

## Resumen

VEGA (Visual-Encoder Graph-Augmented Framework) es un framework multimodal orientado a robótica y computación en el borde (edge AI), desarrollado por Venkata Sai Yakkshit Reddy Asodi. Se presenta como una arquitectura construida desde cero que combina un modelo base Qwen2-VL-2B-Instruct con una cabeza neuronal personalizada de planificación latente sobre grafos y un procesador de logits que restringe la decodificación a estructuras verificadas. El objetivo declarado es reducir la alucinación en tareas de razonamiento fundamentado en datos de sensores (telemetría) manteniendo un consumo de recursos propio de dispositivos empotrados.

El modelo empaquetado en el repositorio tiene 2.208.985.600 parámetros (2,2 mil millones) y se distribuye en safetensors y GGUF con cuantización Q8_0, con un peso aproximado de 1,53 GB en GGUF y un consumo estimado de 1,58 GB de VRAM en 4 bits. La licencia es Apache 2.0 y el único idioma declarado es el inglés. El pipeline registrado en Hugging Face es "robotics".

La relevancia del proyecto radica en su enfoque arquitectónico: en lugar de escalar parámetros, propone un pipeline de tres etapas (tokenización unificada, planificación latente sobre grafo y decodificación restringida por grafo) para lograr inferencia fundamentada con latencia baja. Conviene señalar que el repositorio no registra descargas ni interacciones y que parte de la documentación interna presenta inconsistencias de nomenclatura y de cifras que se detallan en las secciones siguientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen2-VL-2B-Instruct con cabeza personalizada de planificación latente sobre grafo (`LatentGraphPlanningHead`, 16 nodos latentes) y decodificación restringida por grafo |
| Parametros totales | 2.208.985.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes), Q8_0 GGUF; safetensors en precisión original |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Tamano del repositorio | 5,4 GB |
| Pipeline declarado | robotics |
| Fecha de creacion / actualizacion | 2026-12-07 / 2026-12-07 |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2-VL-2B-Instruct como modelo base multimodal (texto, visión y telemetría) y le añade una cabeza neuronal propia, `LatentGraphPlanningHead`, con 16 nodos latentes que proyecta los estados ocultos contextuales en un grafo estructural verificado antes de la generación. Sobre esa planificación actúa un `GraphConstrainedLogitsProcessor` que asigna probabilidad cero a los tokens que contradicen los datos de sensores, de modo que la salida queda matemáticamente restringida al grafo planificado.

El pipeline de preprocesamiento está implementado en Rust/WASM, con una latencia media declarada de 0,0174 ms y un p99 de 0,0714 ms sobre 632 payloads reales y fuera de distribución (OOD). El entrenamiento y la exportación se realizaron en Google Colab sobre GPU T4 y CPU, con validación en 4-bit NF4 y exportación a safetensors y GGUF Q8_0. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla si la cabeza de planificación se entrenó de forma supervisada sobre pares de telemetría y grafos, ni con qué objetivo de pérdida.

## Capacidades

- Generación de texto multimodal: procesa entradas de texto, imagen y telemetría como una única secuencia tokenizada.
- Razonamiento fundamentado en sensores: la decodificación restringida por grafo limita la generación a los valores y relaciones presentes en los datos de entrada.
- Planificación latente sobre grafo: genera una estructura intermedia de 16 nodos antes de producir la respuesta.
- Preprocesamiento de baja latencia: motor Rust/WASM con latencia sub-milisegundo en el preprocesado.
- Despliegue en el borde: compatible con Ollama mediante Modelfile y GGUF Q8_0.
- Integración con Hugging Face: carga mediante `Qwen2VLForConditionalGeneration` y `AutoProcessor`.
- Capacidades de tool calling / function calling: no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (thinking), audio o vídeo: no disponible en la información proporcionada.

## Casos de uso

- Monitorización de telemetría en robots autónomos: el modelo recibe lecturas de batería, velocidad y temperatura de motor y genera diagnósticos restringidos a esos valores, evitando que la salida invente magnitudes no observadas. Encaja por su pipeline de decodificación restringida y su huella de 1,58 GB en 4 bits.
- Detección de anomalías en IoT industrial: con el preprocesador Rust/WASM de latencia sub-milisegundo, puede procesar payloads de sensores en flujos continuos y emitir alertas fundamentadas en el grafo de estado.
- Asistencia a operadores de maquinaria: responde en lenguaje natural a consultas sobre el estado de un equipo a partir de logs de telemetría y capturas de imagen, manteniendo la respuesta anclada a los datos de entrada.
- Despliegue en dispositivos empotrados sin GPU dedicada: el GGUF Q8_0 de 1,53 GB permite ejecución local mediante Ollama en hardware de borde, útil para prototipos y validación en campo.
- Inspección visual con contexto de sensores: al heredar la torre de visión de Qwen2-VL, puede combinarse con lecturas de telemetría para tareas de verificación de estado de equipos (por ejemplo, comprobar temperatura mostrada en un panel frente a la lectura del sensor).
- Investigación en decodificación restringida: sirve como banco de pruebas reproducible para estudiar el efecto de la planificación latente y el enmascaramiento de logits sobre la tasa de alucinación en dominios con datos estructurados.
- Educación y demostraciones de arquitecturas desde cero: el código de la cabeza y del procesador de logits, disponible en el repositorio de GitHub, permite analizar un pipeline completo de tokenización unificada y planificación sobre grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas del preprocesador Rust/WASM (0,0174 ms de media y 0,0714 ms en p99 sobre 632 payloads) y cifras de huella de memoria (1,58 GB en 4 bits y 1,53 GB en GGUF Q8_0), sin comparaciones en MMLU, HumanEval, GSM8K ni conjuntos equivalentes.

## Requisitos de hardware

- VRAM estimada: 1,58 GB en cuantización 4-bit NF4; aproximadamente 1,53 GB para el GGUF Q8_0 según la model card.
- GPU de validación: NVIDIA T4 (entorno Google Colab) para la validación en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para 4 bits; A100, H100 o RTX 4090 no son necesarias y no se han documentado pruebas en ellas.
- GPU de consumo: cabe en tarjetas consumer con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050 y superiores), aunque no se han publicado pruebas específicas.
- Opciones de despliegue: Ollama mediante Modelfile con el GGUF Q8_0; Hugging Face Transformers con `Qwen2VLForConditionalGeneration` y `device_map="auto"`; la cabeza de planificación y el procesador de logits requieren el repositorio complementario de GitHub.
- Latencia y throughput: solo se documenta la latencia del preprocesador Rust/WASM (0,0174 ms de media, 0,0714 ms en p99). No hay datos de latencia de generación ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| VEGA | 2,2 mil millones | no disponible | Apache 2.0 | Multimodal con planificación latente y decodificación restringida por grafo | Hugging Face (safetensors, GGUF) y GitHub |
| Qwen2-VL-2B-Instruct | 2 mil millones | no disponible en esta ficha | Apache 2.0 | Multimodal visión-lenguaje de propósito general | Hugging Face |
| Modelos de robótica edge de 2-3B | no disponible | no disponible | variable | Razonamiento sobre telemetría | variable |

La comparación cuantitativa con alternativas no está disponible: no se han publicado métricas de rendimiento de VEGA frente a Qwen2-VL-2B-Instruct ni frente a otros modelos de robótica, por lo que la única diferencia verificable es arquitectónica (cabeza de planificación y decodificación restringida) y de huella de despliegue.

## Limitaciones y advertencias

- Inconsistencias en la documentación: la model card cita el identificador `yakkshit/vega-unified-0.5b` en el ejemplo de código, mientras que el repositorio es `yakkshit/VEGA` y los parámetros reales son 2,2 mil millones, no 0,5 mil millones. Verificar el identificador antes de cargar el modelo.
- Ausencia de benchmarks: no hay resultados publicados en MMLU, HumanEval, GSM8K ni conjuntos de robótica, lo que impide evaluar su calidad frente a alternativas.
- Sin métricas de alucinación: la afirmación de "hallucination-free" no está respaldada por una evaluación cuantitativa en la información disponible.
- Idioma: solo inglés declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Contexto: la longitud de contexto no está especificada, lo que dificulta planificar cargas de trabajo con ventanas largas.
- Dependencia del repositorio complementario: la cabeza de planificación y el procesador de logits no forman parte del paquete estándar de Transformers; requieren clonar el repositorio de GitHub.
- Madurez del proyecto: cero descargas y cero interacciones en Hugging Face, con una única actualización el mismo día de creación; no hay evidencia de uso en producción.
- Riesgo de sobreajuste al dominio: el enmascaramiento de logits está diseñado para telemetría y grafos de sensores; fuera de ese dominio puede degradar la fluidez o bloquear respuestas válidas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2-VL-2B-Instruct y de las dependencias (bitsandbytes, llama.cpp/Ollama).
- Cita académica: la referencia BibTeX apunta a un preprint de arXiv de 2024 sin identificador ni enlace verificable en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yakkshit/VEGA
- Repositorio del proyecto en GitHub: https://github.com/yakkshit/VEGA
- Perfil del autor en GitHub: https://github.com/yakkshit
- Modelo base: Qwen2-VL-2B-Instruct (no se proporciona enlace directo en la información disponible)
- Paper: no disponible (la model card cita un preprint de arXiv sin identificador)
