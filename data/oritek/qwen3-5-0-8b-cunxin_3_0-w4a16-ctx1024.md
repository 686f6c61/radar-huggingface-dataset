# oritek/Qwen3.5-0.8B-Cunxin_3_0-W4A16-CTX1024

## Resumen

Qwen3.5-0.8B-Cunxin_3_0-W4A16-CTX1024 es una conversión cuantizada del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario oritek. Se trata de un OfflineModel generado con la herramienta Cunxin 3.0, orientado a la ejecución en plataformas de chips NPU compatibles con dicha toolchain, no a la inferencia convencional en GPU. La cuantización aplicada es W4A16 (pesos en 4 bits, activaciones en 16 bits) y la longitud de contexto se ha fijado en 1024 tokens.

El paquete incluye además el fichero `vision_model.ortm`, que corresponde a la torre visual del modelo Qwen3.5 original, de modo que el mismo directorio permite responder preguntas sobre imágenes. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con 0,8 mil millones de parámetros, y la conversión conserva las capacidades multimodales y de generación de texto del original dentro de los límites impuestos por la cuantización y el contexto reducido.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un fine-tuning, sino de un artefacto de despliegue para hardware específico (NPUs con soporte Cunxin 3.0). Resulta útil para desarrolladores que necesiten ejecutar un modelo pequeño y multimodal en dispositivos de borde, pero no es adecuado para servidores GPU convencionales ni para tareas que requieran ventanas de contexto amplias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen3.5-0.8B; no se detalla en la model card) |
| Parametros totales | 0,8 mil millones (modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OfflineModel de Cunxin 3.0 (incluye `vision_model.ortm`); no se distribuyen safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-0.8B, por lo que no se dispone de detalles sobre número de capas, tipo de atención, composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. Lo único documentado es el proceso de conversión: el modelo original se transforma mediante la herramienta `omg` de la toolchain Cunxin 3.0, tomando como entradas el índice de safetensors, el `config.json` y el `tokenizer.json` del modelo Qwen, y generando un artefacto OfflineModel con cuantización W4A16 y contexto fijado a 1024.

La innovación técnica destacable no está en el modelo en sí, sino en el pipeline de despliegue: el artefacto resultante se ejecuta sobre plataformas de chips NPU compatibles con Cunxin 3.0 mediante el binario `openai_server`, que expone una interfaz compatible con la API de chat completions de OpenAI. El paquete incorpora además la torre visual (`vision_model.ortm`), lo que preserva la capacidad de respuesta a preguntas sobre imágenes del modelo original.

## Capacidades

- Generación de texto en chino e inglés.
- Respuesta a preguntas sobre imágenes (image question answering) gracias a la inclusión de `vision_model.ortm`.
- Servicio mediante API compatible con OpenAI chat completions, lo que permite conectarse desde clientes como ChatBox u otros agentes compatibles.
- Modo prompt de un solo turno para preguntas y respuestas aisladas.
- Modo servidor HTTP en el propio dispositivo, accesible desde un PC en red.
- Soporte de tool calling, agentes multi-paso, modo thinking o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo puede desplegarse en una NPU compatible con Cunxin 3.0 y responder consultas de un solo turno mediante el modo prompt, útil en escenarios sin conectividad a la nube.
- Preguntas sobre imágenes en entornos embebidos: gracias a `vision_model.ortm`, el mismo directorio permite construir un servicio de VQA local para inspección visual sencilla, por ejemplo en kioscos o dispositivos de campo.
- Integración con agentes de escritorio: el modo servidor expone una API compatible con OpenAI, de modo que herramientas como ChatBox pueden conectarse desde un PC y usar el modelo como backend local sin modificar el código del cliente.
- Prototipado de asistentes multilingües zh/en: el modelo cubre ambos idiomas, lo que permite validar flujos de conversación bilingües antes de escalar a modelos mayores.
- Demostraciones de inferencia en NPU: sirve como referencia para evaluar el rendimiento y la calidad de la toolchain Cunxin 3.0 con un modelo pequeño y multimodal.
- Pruebas de integración de pipelines de despliegue: el flujo `omg` + `openai_server` permite validar el proceso de conversión y ejecución en hardware objetivo antes de aplicar la misma cadena a modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo no está pensado para GPU convencionales: requiere plataformas de chips NPU compatibles con Cunxin 3.0 (consultar la `npu_toolchain_doc` para el listado concreto).
- VRAM estimada para inferencia en GPU: no disponible; el artefacto es un OfflineModel específico de la toolchain, no un formato estándar como GGUF o safetensors.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no disponible; el despliegue documentado es sobre NPU.
- Opciones de despliegue: binario `openai_server` (modo prompt o modo servidor HTTP), incluido en la toolchain Cunxin 3.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 1,7 GB, coherente con un modelo de 0,8 mil millones de parámetros cuantizado a 4 bits más la torre visual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Cunxin_3_0-W4A16-CTX1024 | 0,8 B | 1024 | Apache 2.0 | OfflineModel Cunxin 3.0 (NPU) | Cuantizado W4A16, incluye torre visual |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8 B | no disponible | Apache 2.0 | safetensors (GPU/CPU) | Modelo original sin cuantizar |
| Otros modelos pequeños multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación con alternativas de la misma categoría (modelos multimodales de menos de 1 000 millones de parámetros) no está disponible en la información proporcionada. El único punto de referencia claro es el modelo base, del que este artefacto hereda capacidades pero con contexto reducido a 1024 tokens y cuantización W4A16.

## Limitaciones y advertencias

- Contexto muy reducido (1024 tokens), lo que limita conversaciones multi-turno largas, documentos extensos y razonamiento multi-paso.
- Cuantización W4A16: puede introducir degradación de calidad respecto al modelo base, especialmente en tareas de razonamiento y generación de código.
- Dependencia de hardware específico: solo se ejecuta en plataformas NPU compatibles con Cunxin 3.0; no es portable a GPU estándar sin reconversión.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano.
- Riesgo de alucinación inherente a modelos de 0,8 mil millones de parámetros, agravado por la cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la toolchain Cunxin 3.0 y de los drivers asociados, que son independientes de la licencia del modelo.
- El repositorio no registra descargas ni likes, y la model card no incluye evaluación de calidad; se recomienda validar el modelo en el caso de uso concreto antes de producción.
- La versión del driver debe coincidir con la rama de publicación descargada; usar la rama por defecto con un driver antiguo puede provocar incompatibilidades.

## Enlaces

- Hugging Face: https://huggingface.co/oritek/Qwen3.5-0.8B-Cunxin_3_0-W4A16-CTX1024
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- ModelScope (descarga del mismo artefacto): referencia `oritek/Qwen3.5-0.8B-Cunxin_3_0-W4A16-CTX1024`
- Documentación de la toolchain: `npu_toolchain_doc` (no se proporciona URL en la información disponible)
