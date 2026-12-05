# pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated-GGUF es una distribucion cuantizada en formato GGUF de un modelo derivado de la familia Qwen3.5, publicado por el usuario pastdc en Hugging Face. El modelo base, yuna1126/DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated, es un ajuste fino de destilacion (distillation) sobre una base Qwen3.5 de aproximadamente 9.197 millones de parametros, orientado a razonamiento, matematicas, STEM, uso de herramientas y function calling. La nomenclatura del repositorio combina referencias a DeepSeek-V4-Pro y Qwen3.5, lo que sugiere una destilacion de capacidades de razonamiento de un modelo mayor hacia una base Qwen3.5 de 9B.

El modelo resuelve el problema de disponer de capacidades de razonamiento y tool use en un tamano contenido (9B) que puede ejecutarse en hardware de consumo mediante cuantizacion GGUF. La licencia Apache 2.0 facilita su integracion en productos comerciales, y los tags indican soporte multilingue para ingles, chino, coreano, japones, espanol y ruso. La relevancia actual radica en la tendencia a destilar modelos grandes de razonamiento en variantes pequenas desplegables localmente.

Conviene senalar que el repositorio tiene un unico registro de descarga y ningun like en el momento de la consulta, el acceso esta restringido (gated) y no se dispone de model card publica con detalles de entrenamiento, benchmarks o composicion del dataset. El tamano del repositorio (85.1 GB) es coherente con un conjunto de cuantizaciones GGUF de distinto nivel para un modelo de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5), sin confirmacion oficial de detalles |
| Parametros totales | 9.197.093.888 (aprox. 9.2B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo denso de aproximadamente 9.2B parametros construido sobre una base Qwen3.5. Los tags del repositorio mencionan tecnicas de entrenamiento como SFT, RL y GSPO (Group Sequence Policy Optimization), asi como distillation, lo que apunta a un pipeline de ajuste supervisado seguido de optimizacion por refuerzo para reforzar razonamiento, matematicas y STEM. Tambien aparece el tag mtp (multi-token prediction), aunque no se detalla su implementacion en este derivado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni los detalles del proceso de destilacion desde DeepSeek-V4-Pro. El sufijo "Tema_Q-Abliterated" sugiere una modificacion de los pesos orientada a eliminar o atenuar un componente especifico (posiblemente una tematica o un comportamiento), pero no hay documentacion que lo confirme. El repositorio es unicamente una redistribucion cuantizada; no aporta arquitectura propia ni innovaciones tecnicas documentadas.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento segun los tags (reasoning).
- Matematicas y problemas STEM, reforzados mediante SFT y RL segun los metadatos.
- Generacion de codigo y uso de herramientas (tool-use, function-calling).
- Soporte de function calling para integracion en pipelines de agentes.
- Capacidades multilingues en ingles, chino, coreano, japones, espanol y ruso.
- Compatibilidad con text-generation-inference y endpoints compatibles (tag endpoints_compatible).
- Conversacional (tag conversational).
- No se ha confirmado soporte de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de razonamiento local: desplegado con llama.cpp u Ollama en una estacion de trabajo, el modelo puede resolver problemas de matematicas y logica paso a paso sin enviar datos a la nube, aprovechando su tamano de 9B y las cuantizaciones GGUF.
- Automatizacion de agentes con function calling: el soporte de tool-use permite conectarlo a APIs externas (calendarios, bases de datos, busquedas) en flujos de agentes multi-paso orquestados por frameworks como LangChain o similares.
- Generacion y revision de codigo en entornos con requisitos de privacidad: al ejecutarse localmente, puede integrarse en pipelines de CI/CD o asistentes de IDE sin exponer el codigo a terceros.
- Atencion al cliente multilingue: con soporte para espanol, ingles, chino, coreano, japones y ruso, puede gestionar conversaciones multi-turno en centros de soporte con requisitos de soberania de datos.
- Tutoria educativa en STEM: la combinacion de razonamiento y matematicas lo hace adecuado para generar explicaciones paso a paso en plataformas de aprendizaje, con la ventaja de un despliegue de bajo coste.
- Prototipado e investigacion: util como base para experimentos de destilacion, evaluacion de tecnicas de RL o comparacion de cuantizaciones GGUF en un modelo de 9B con licencia permisiva.
- Procesamiento de documentos tecnicos: resumen y extraccion de informacion en varios idiomas en entornos on-premise donde no se permite el uso de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de 9.2B, en cuantizacion Q4 se situa aproximadamente entre 5 y 6 GB; en Q8 alrededor de 10 GB; en FP16 alrededor de 18-19 GB (estimaciones teoricas, no verificadas para este modelo concreto).
- GPU recomendadas: RTX 4090 (24 GB) para FP16 o cuantizaciones altas; RTX 3060/4060 Ti (12-16 GB) para Q4-Q8; A100/H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun tags), y servidores compatibles con GGUF. vLLM requeriria conversion a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated (este) | 9.2B | no disponible | Apache 2.0 | GGUF, acceso gated |
| Qwen3.5 base (familia) | ~9B | no disponible | segun variante | publica |
| Modelos de razonamiento destilados de 7-9B | 7-9B | variable | variable | publica |

No se dispone de datos de rendimiento comparativo para este modelo concreto, por lo que la comparacion se limita a parametros y licencia.

## Limitaciones y advertencias

- No hay model card publica con detalles de entrenamiento, dataset ni evaluacion; la trazabilidad es limitada.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- El sufijo "Abliterated" indica una modificacion de pesos no documentada que puede afectar al comportamiento en dominios concretos; conviene validar antes de produccion.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en tareas de conocimiento factual.
- La longitud de contexto no esta confirmada; no asumir ventanas largas sin verificacion.
- El rendimiento multilingue en espanol no esta evaluado en la informacion disponible.
- Aunque la licencia es Apache 2.0, debe verificarse que las condiciones del modelo base no impongan restricciones adicionales.
- Repositorio con muy poca actividad (1 descarga, 0 likes) y creado y actualizado el mismo dia; no hay evidencia de mantenimiento.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated-GGUF
- Modelo base: https://huggingface.co/yuna1126/DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated
