# oncu/gemma-3-12b-it-heretic-v2-Q4_0-GGUF

## Resumen

`oncu/gemma-3-12b-it-heretic-v2-Q4_0-GGUF` es una cuantizacion en formato GGUF Q4_0 del modelo `DreamFast/gemma-3-12b-it-heretic-v2`, que a su vez deriva de Gemma 3 12B instruct de Google con un proceso de "abliteration" (eliminacion de rechazos de seguridad) conocido como heretic. El autor de esta ficha es el usuario de Hugging Face `oncu`, que se ha limitado a convertir los pesos originales a GGUF mediante el space GGUF-my-repo de llama.cpp. No se trata, por tanto, de un modelo entrenado desde cero, sino de un artefacto de cuantizacion pensado para inferencia local eficiente.

El modelo resuelve el problema de ejecutar un transformer de aproximadamente 11.770 millones de parametros en hardware de consumo, gracias a la cuantizacion de 4 bits (Q4_0) que reduce el peso del repositorio a unos 6,9 GB. Al estar basado en Gemma 3 12B, hereda la arquitectura transformer decoder-only de Google, con soporte de contexto largo y capacidades multilingues, aunque la model card solo declara oficialmente el ingles. La variante heretic elimina los mecanismos de rechazo del modelo instruct original, lo que lo orienta a usos creativos sin filtros, con los riesgos asociados.

Es relevante ahora porque combina tres tendencias: la popularizacion de Gemma 3 como base abierta, la practica de la abliteration para obtener modelos "uncensored" y el ecosistema GGUF/llama.cpp que permite desplegar modelos de 12B en GPUs de consumo. Conviene subrayar que la model card no aporta informacion sobre datos de entrenamiento, benchmarks ni detalles del proceso heretic; toda esa informacion queda fuera de esta ficha por no estar disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 3 12B); detalles no disponibles en la model card |
| Parametros totales | 11.766.034.176 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa `-c 2048`) |
| Tipos de cuantizacion | Q4_0 (esta ficha); la model card menciona tags fp8, int8, int4, nvfp4, mxfp8, learned-rounding, pero sin detallar su aplicacion a este repo |
| Idiomas soportados | en (declarado); el modelo base Gemma 3 es multilingue, pero no se documenta aqui |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (fichero `gemma-3-12b-it-heretic-v2-q4_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 3 12B instruct, un transformer decoder-only con atencion por ventanas deslizantes y atencion global alternadas, segun la familia Gemma 3 de Google. Sobre esa base, el autor `DreamFast` aplico un proceso de abliteration (heretic) que elimina las direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder a ciertos prompts. No se dispone en la informacion proporcionada de detalles sobre el dataset de abliteration, el numero de tokens utilizados, ni si hubo RLHF o DPO adicional tras el proceso.

Esta ficha concreta es solo una conversion a GGUF Q4_0 realizada con llama.cpp a traves del space GGUF-my-repo de ggml.ai. No hay innovaciones tecnicas propias de esta ficha mas alla de la cuantizacion de 4 bits: no se documentan decodificacion especulativa, atencion lineal ni otros mecanismos. Cualquier detalle sobre el entrenamiento original debe consultarse en la model card del modelo base `DreamFast/gemma-3-12b-it-heretic-v2`, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles: el modelo esta disenado para text-generation y declara oficialmente solo el idioma ingles.
- Razonamiento y conversacion multi-turno: al derivar de Gemma 3 instruct, se espera capacidad de dialogo, aunque no se documenta explicitamente en esta ficha.
- Generacion de codigo y matematicas: capacidades heredadas de Gemma 3 12B instruct; no verificadas en la model card.
- Ausencia de rechazos: la variante heretic elimina los mecanismos de negativa, por lo que responde a prompts que el modelo original rechazaria.
- Uso como text encoder para video: la model card incluye los tags `ltx-2`, `comfyui` y `video-generation`, lo que sugiere su uso como codificador de texto en pipelines de generacion de video con LTX-2 y ComfyUI.
- Tool calling / function calling: no documentado en la informacion disponible.
- Modo thinking: no documentado en la informacion disponible.
- Vision y audio: no documentado en esta ficha (Gemma 3 tiene variantes multimodales, pero no se confirma para este checkpoint).
- Capacidades multilingues: el modelo base Gemma 3 es multilingue, pero esta ficha solo declara `en`.

## Casos de uso

- Generacion de texto creativo sin filtros: el proceso heretic elimina los rechazos, lo que permite usar el modelo para ficcion, guiones o narrativa con tematicas que el Gemma 3 instruct original bloquearia. Adecuado por su tamano de 12B y su cuantizacion Q4_0, que cabe en GPUs de consumo.
- Codificador de texto para generacion de video: los tags `ltx-2`, `comfyui` y `video-generation` indican que el modelo puede emplearse como text encoder en pipelines de LTX-2 dentro de ComfyUI, traduciendo prompts en embeddings para el modelo de video.
- Inferencia local en estaciones de trabajo: con 6,9 GB de pesos en Q4_0, se puede ejecutar con llama.cpp en una RTX 3060 de 12 GB o superior, lo que lo hace util para prototipado offline sin dependencia de la nube.
- Experimentacion en investigacion sobre alineacion: la variante heretic sirve para estudiar como la abliteration afecta al comportamiento del modelo, comparando respuestas con el Gemma 3 instruct original en tareas de seguridad.
- Asistente conversacional sin restricciones tematicas: para entornos controlados (investigacion, red teaming) donde se necesita un modelo que no rechace peticiones sobre temas sensibles.
- Despliegue en servidor llama.cpp: el ejemplo de la model card (`llama-server -c 2048`) permite montar una API compatible con OpenAI para integrar el modelo en aplicaciones internas con contexto de 2048 tokens.
- Pruebas de cuantizacion: util como referencia para comparar la calidad de Q4_0 frente a otras cuantizaciones (Q5_K_M, Q8_0) del mismo modelo base en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta ficha no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y no se dispone de datos del modelo base `DreamFast/gemma-3-12b-it-heretic-v2` en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB con Q4_0 (6,9 GB de pesos mas overhead de contexto y KV cache); con contexto de 2048 tokens el consumo adicional es moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090; en datacenter, A100 o H100 para mayor throughput y contexto.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.); en GPUs de 8 GB puede requerir reducir el contexto.
- Opciones de despliegue: llama.cpp (CLI y server, segun la model card), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oncu/gemma-3-12b-it-heretic-v2-Q4_0-GGUF | 11,77 B | no disponible | Q4_0 GGUF | gemma | Hugging Face |
| DreamFast/gemma-3-12b-it-heretic-v2 | 11,77 B | no disponible | safetensors (base) | gemma | Hugging Face |
| Gemma 3 12B instruct (Google) | 12 B aprox. | no disponible en esta ficha | safetensors, GGUF oficiales | gemma | Hugging Face, Vertex AI |

La comparativa se limita al modelo base y al Gemma 3 12B instruct original, ya que no se dispone de informacion sobre otras alternativas cuantizadas o abliteradas en la informacion proporcionada. No se conocen datos de rendimiento comparado.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de Gemma 3, hereda los sesgos del dataset de entrenamiento original; la abliteration puede amplificar respuestas sesgadas o extremas al eliminar los rechazos.
- Riesgo de alucinacion: como cualquier LLM de 12B, puede generar informacion falsa con aparente seguridad; la cuantizacion Q4_0 puede degradar ligeramente la calidad respecto a los pesos originales.
- Limitaciones de contexto o idioma: la model card solo declara ingles; el contexto maximo no se documenta y el ejemplo de llama-server usa 2048 tokens, lo que sugiere que contextos mayores requieren configuracion manual.
- Restricciones de licencia: la licencia Gemma Terms of Use impone restricciones de uso comercial y requiere aceptar los terminos de Google; no es una licencia de codigo abierto permisiva.
- Contenido sin filtros: la variante heretic elimina los rechazos, por lo que puede producir contenido ofensivo, ilegal o peligroso; no es apta para produccion orientada al publico sin moderacion adicional.
- Cuantizacion Q4_0: es una de las cuantizaciones mas agresivas de llama.cpp; puede perder precision en tareas de razonamiento complejo o codigo frente a Q5_K_M o Q8_0.
- Falta de documentacion: la model card no aporta datos de entrenamiento, benchmarks ni detalles del proceso heretic, lo que dificulta evaluar su calidad de forma rigurosa.
- Fecha de creacion futura: el repositorio figura creado el 2026-12-04, lo que puede indicar un artefacto de prueba o una fecha incorrecta; conviene verificar la integridad del fichero antes de usarlo.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/oncu/gemma-3-12b-it-heretic-v2-Q4_0-GGUF
- Modelo base: https://huggingface.co/DreamFast/gemma-3-12b-it-heretic-v2
- Space GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Instrucciones de uso de llama.cpp: https://github.com/ggerganov/llama.cpp?tab=readme-ov-file#usage
