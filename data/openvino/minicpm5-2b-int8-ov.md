# OpenVINO/MiniCPM5-2B-int8-ov

## Resumen

MiniCPM5-2B-int8-ov es la conversión al formato OpenVINO IR (Intermediate Representation) con compresión de pesos a INT8 del modelo MiniCPM5-2B, desarrollado originalmente por OpenBMB y empaquetado por el equipo de OpenVINO (Intel). El modelo base es un transformer causal de 2.000 millones de parámetros orientado a generación de texto y conversación, con soporte para inglés y chino. Esta versión concreta no modifica la arquitectura ni el entrenamiento: únicamente transforma los pesos para su despliegue optimizado sobre hardware Intel (CPU, GPU integrada y NPU).

La relevancia de esta ficha radica en que se trata de una distribución de inferencia, no de un modelo nuevo. La compresión INT8 asimétrica sin agrupación (group_size: -1) reduce el tamaño del repositorio a 2,5 GB y permite ejecutar un modelo de 2B parámetros en equipos sin GPU dedicada, lo que lo hace útil para escenarios de despliegue en AI PCs, edge y servidores sin aceleradores de gran VRAM.

La licencia Apache 2.0 del modelo original se mantiene, lo que facilita su uso comercial. La información publicada por el autor se limita a los parámetros de cuantización y a las instrucciones de ejecución; los detalles de arquitectura interna, datos de entrenamiento y benchmarks deben consultarse en la model card del modelo original, que no se incluye en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only); detalles internos no disponibles en esta ficha |
| Parametros totales | 2B (según nombre del modelo); desglose no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 asimétrica (INT8_ASYM), group_size -1, vía NNCF `compress_weights` |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (compatible con OpenVINO >= 2026.5.0) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer causal de 2.000 millones de parámetros. Esta distribución concreta no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esos datos corresponden al modelo original de OpenBMB y no están incluidos en la información disponible.

La innovación técnica de esta versión es puramente de despliegue: los pesos se convierten a OpenVINO IR y se comprimen a INT8 mediante `nncf.compress_weights` en modo INT8_ASYM con group_size -1 (cuantización por tensor completo, sin agrupación). El resultado es un artefacto de 2,5 GB que se ejecuta con OpenVINO Runtime 2026.5.0 o superior, a través de Optimum Intel (>= 2.3.0) o de OpenVINO GenAI (>= 2026.5.0.0). No se documentan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento extendido.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Razonamiento y respuesta a instrucciones en formato chat (la model card usa `apply_chat_template`).
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en AI PCs: el modelo INT8 se ejecuta sobre CPU o iGPU Intel con OpenVINO GenAI, permitiendo un chatbot local sin GPU dedicada ni conexión a la nube.
- Procesamiento de lenguaje natural en el edge: al caber en 2,5 GB, puede desplegarse en dispositivos con memoria limitada para tareas de clasificación, resumen o extracción de información en inglés y chino.
- Generación de texto en servidores sin acelerador: con Optimum Intel y OpenVINO Runtime se puede servir el modelo en CPU con latencia aceptable para cargas moderadas.
- Prototipado rápido de aplicaciones RAG: los notebooks de OpenVINO incluyen ejemplos de generación de texto con RAG, lo que permite integrar el modelo como generador en pipelines de recuperación aumentada.
- Traducción y asistencia bilingüe inglés-chino: el soporte nativo de ambos idiomas lo hace adecuado para herramientas internas de traducción o atención al cliente en esos mercados.
- Inferencia en entornos con requisitos de privacidad: al ejecutarse localmente sobre hardware Intel, los datos no salen del dispositivo, lo que encaja en escenarios sanitarios o financieros con restricciones de confidencialidad.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad INT8 frente al modelo original en tareas de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser INT8, los pesos ocupan aproximadamente 2 GB; el repositorio completo son 2,5 GB. La memoria adicional depende de la longitud de contexto y del tamaño de lote.
- GPU recomendadas: no se especifican; OpenVINO soporta CPU, GPU y NPU. En hardware Intel, funciona en iGPU y NPU integradas, además de GPU Arc.
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con al menos 3-4 GB de memoria libre es suficiente en teoría, aunque la ruta oficial es OpenVINO sobre hardware Intel.
- Opciones de despliegue: OpenVINO GenAI (`LLMPipeline`), Optimum Intel (`OVModelForCausalLM`), OpenVINO Runtime >= 2026.5.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-int8-ov | 2B | no disponible | OpenVINO IR INT8 | Apache 2.0 | Optimizado para hardware Intel |
| MiniCPM5-2B (original) | 2B | no disponible | safetensors (presumible) | Apache 2.0 | Pesos sin cuantizar de OpenBMB |
| Alternativas de 2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información |

No se dispone de información suficiente para comparar rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- La model card remite a la del modelo original para limitaciones; no se detallan sesgos conocidos en la información disponible.
- Riesgo de alucinación inherente a modelos de 2B parámetros; no cuantificado.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- La cuantización INT8 puede introducir una degradación de calidad respecto al modelo original; no se documenta su magnitud.
- Requiere OpenVINO >= 2026.5.0 y Optimum Intel >= 2.3.0; versiones anteriores no son compatibles.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card del modelo original para condiciones adicionales.
- El artefacto está pensado para hardware Intel; su rendimiento en otras plataformas no está documentado.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/MiniCPM5-2B-int8-ov
- Modelo original: https://huggingface.co/openbmb/MiniCPM5-2B
- Documentación de OpenVINO: https://docs.openvino.ai/
- Repositorio de OpenVINO: https://github.com/openvinotoolkit/openvino
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- NNCF: https://github.com/openvinotoolkit/nncf
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Guía de compresión de pesos: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Formato IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Notebooks de OpenVINO: https://openvinotoolkit.github.io/openvino_notebooks/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
