# orcarouter/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-NVFP4 es una cuantizacion en precision mixta NVFP4/FP8 del modelo Qwen/Qwen3.8-27B, publicada por el usuario orcarouter en Hugging Face. Se trata de un derivado "abliterated" y "uncensored" del modelo base de Qwen, orientado explicitamente a tareas de red-teaming y evaluacion de seguridad de IA (ai-red-team). El pipeline declarado es image-text-to-text, lo que indica que conserva la torre de vision del modelo original y acepta entradas multimodales de imagen y texto.

El modelo emplea la libreria compressed-tensors con formato NVFP4 (FP4 de NVIDIA) combinado con capas en FP8, una estrategia de cuantizacion pensada para maximizar el rendimiento en GPUs Blackwell y en despliegues con vLLM. Los pesos suman aproximadamente 21.230 millones de parametros reales en safetensors, con un repositorio de 24,7 GB, lo que supone una reduccion sustancial frente a los pesos en BF16 del modelo de 27B original.

Su relevancia actual radica en dos factores: por un lado, ofrece una via de despliegue de bajo coste en VRAM para un modelo de ~27B con capacidades de vision, razonamiento y function calling; por otro, su naturaleza "uncensored" lo convierte en una herramienta util para investigadores de seguridad que necesitan medir comportamientos sin las capas de rechazo del modelo alineado. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5`), multimodal image-text-to-text con MTP (multi-token prediction) |
| Parametros totales | 21.232.112.736 (~21,23 mil millones, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4) combinado con FP8 en precision mixta, via compressed-tensors; tag adicional `8-bit` |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B pertenece a la familia Qwen3.5 y se distribuye como un transformer multimodal de tipo image-text-to-text. La ficha del derivado incluye la etiqueta `mtp`, que corresponde a multi-token prediction, una tecnica de decodificacion especulativa integrada en el propio modelo que permite proponer varios tokens por paso y acelerar la generacion. Tambien aparece la etiqueta `reasoning`, lo que sugiere modos de razonamiento extendido heredados del modelo original.

La intervencion de orcarouter consiste en una cuantizacion post-entrenamiento en precision mixta: capas seleccionadas en NVFP4 (formato de 4 bits con escala de bloque de NVIDIA) y otras en FP8, empaquetadas con compressed-tensors para su carga eficiente en vLLM. Adicionalmente, el modelo ha sido sometido a un proceso de "abliteration", una tecnica de modificacion de pesos que elimina o atenua la direccion de rechazo aprendida durante el alineamiento, dando lugar a la variante "uncensored". No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base, por lo que estos datos deben consultarse en la ficha de Qwen/Qwen3.8-27B.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento extendido (tag `reasoning`), presumiblemente con modo de pensamiento explicito heredado del base.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), incluyendo descripcion, VQA y extraccion de informacion de documentos visuales.
- Function calling y tool calling (tag `function-calling`), apto para integracion en pipelines de agentes.
- Razonamiento multi-paso y uso de herramientas en flujos agenticos.
- Decodificacion especulativa mediante MTP para reducir latencia.
- Comportamiento sin rechazos (uncensored/abliterated): responde a peticiones que el modelo alineado rechazaria, lo que lo hace util para auditoria de seguridad.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en vLLM.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el base alineado bloquearia, lo que facilita la construccion de conjuntos de datos adversarios y la medicion de la robustez de clasificadores y filtros de contenido en produccion.
- Despliegue de un VLM de ~21B en hardware limitado: la cuantizacion NVFP4/FP8 reduce la huella de VRAM frente a BF16, permitiendo servir un modelo multimodal con vLLM en una unica GPU de gama alta o en nodos con varias GPU consumer.
- Asistente multimodal de atencion al cliente: el modelo puede procesar capturas de pantalla o fotos de producto junto con texto y mantener conversaciones multi-turno, aprovechando su naturaleza image-text-to-text.
- Extraccion de datos de documentos escaneados: gracias a la torre de vision y al razonamiento, puede transcribir y estructurar informacion de facturas, formularios o tickets en ingles y chino.
- Agentes con tool calling: su soporte de function calling permite integrarlo en orquestadores que consulten APIs, bases de datos o servicios internos, con el modelo decidiendo que herramienta invocar en cada paso.
- Generacion de codigo asistida en entornos controlados: el modelo base Qwen3.8 incluye capacidades de codigo; el derivado puede usarse en asistentes internos donde no se requieran las capas de rechazo, por ejemplo para generar casos de prueba de seguridad o payloads de fuzzing.
- Investigacion academica sobre alineamiento: comparar las respuestas del derivado abliterated con las del base permite estudiar que comportamientos estan cubiertos por el alineamiento y como se distribuyen en el espacio de pesos.
- Generacion de contenido creativo sin restricciones editoriales: util en prototipos de ficcion o guiones donde el filtrado del modelo alineado resulta limitante, siempre con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos de ~24,7 GB en el repositorio, la inferencia requiere al menos ~25-28 GB de VRAM contando cache KV y overhead del runtime; en FP8 puro o BF16 el modelo de 27B superaria los 50 GB.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 5090, RTX PRO 6000) para aprovechar nativamente NVFP4; tambien A100 80GB y H100 80GB, aunque el kernel FP4 no se explota en Ampere/Hopper.
- GPU consumer: cabe en RTX 5090 (32 GB) y, con margen ajustado, en RTX 4090 (24 GB) solo si el runtime permite offload parcial o el contexto es muy corto; no cabe en GPUs de 16 GB o menos.
- Despliegue: vLLM es la opcion principal (tag `vllm` y formato compressed-tensors); transformers tambien soporta la carga. No se indica soporte de GGUF ni de llama.cpp/Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El uso de MTP deberia mejorar el throughput frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Cuantizacion | Disponibilidad |
|---|---|---|---|---|---|---|
| orcarouter/Qwen3.8-27B-Uncensored-NVFP4 | ~21,23B (safetensors) | no disponible | Imagen + texto | Apache 2.0 | NVFP4 + FP8 | Gated en HF |
| Qwen/Qwen3.8-27B (base) | ~27B (nominal) | no disponible | Imagen + texto | Apache 2.0 | BF16 (original) | Publico en HF |
| Derivados GGUF de la familia Qwen3 | no disponible | no disponible | Texto | Apache 2.0 | Q4_K_M, Q5_K_M, Q8_0 | Publicos en HF |

La comparativa se limita a la familia Qwen porque no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan contrastar con alternativas de otros fabricantes. La diferencia clave frente al base es la cuantizacion (menor VRAM, requiere hardware Blackwell para NVFP4 nativo) y la eliminacion del alineamiento de rechazo.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no aplica las capas de rechazo del base, por lo que puede generar contenido danino, ilegal o sexualmente explicito. No debe exponerse a usuarios finales sin filtros externos.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face y disponer de token autenticado para descargar los pesos.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no declarada en la informacion disponible; no debe asumirse la ventana del modelo base sin verificarla.
- Riesgo de alucinacion inherente a los modelos de ~20B, agravado en tareas multimodales con imagenes de baja calidad o documentos densos.
- La cuantizacion NVFP4/FP8 puede degradar ligeramente la calidad frente a BF16, especialmente en tareas de razonamiento matematico y codigo; no se aportan mediciones de esta perdida.
- El soporte de NVFP4 esta ligado a hardware Blackwell y a versiones recientes de vLLM; en GPUs Ampere u Hopper el rendimiento puede no ser optimo.
- Sesgos: no documentados en la informacion disponible; al derivar de Qwen, hereda los sesgos del corpus de entrenamiento original.
- Licencia Apache 2.0 permite uso comercial, pero el autor del derivado no ofrece garantias y la responsabilidad legal del contenido generado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Libreria compressed-tensors: https://github.com/vllm-project/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
- Documentacion de transformers: https://huggingface.co/docs/transformers
