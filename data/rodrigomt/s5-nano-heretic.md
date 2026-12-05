# rodrigomt/S5-nano-heretic

## Resumen

S5-nano-heretic es un checkpoint derivado de maritaca-ai/S5-nano, el modelo multimodal de Maritaca AI orientado en primer lugar al portugues de Brasil y construido sobre la arquitectura hibrida Qwen3_5. Lo desarrolla el usuario rodrigomt aplicando una compilacion adaptada de Heretic 1.2.0, una herramienta de ablacion de rechazos que modifica selectivamente los pesos del modelo para eliminar el comportamiento de negativa a responder, manteniendo intactas el resto de capacidades. El resultado es un modelo de 4.539.265.536 parametros (9,32 GB en BF16, 738 tensores) que conserva el encoder de vision, el modulo de prediccion multi-token (MTP), los embeddings y toda la maquinaria de atencion lineal del modelo original.

La relevancia de este checkpoint reside en su metodologia quirurgica: solo se alteran 33 de los 738 tensores (las proyecciones `attn.o_proj` de 7 de las 9 capas de atencion completa y las `mlp.down_proj` de 26 de los 32 bloques feed-forward), lo que se traduce en una divergencia KL de 0,0408 respecto al modelo base, aproximadamente diez veces menor que la seleccion automatica de Pareto del propio proceso. Esto permite conservar el razonamiento, la fluidez en portugues e ingles y el estilo conversacional con una deriva minima, mientras se reduce la tasa de rechazo a 3 de cada 100 en el conjunto de evaluacion.

El modelo esta pensado para despliegues en el borde (edge): con 9,5 GB de VRAM en BF16 cabe en GPUs de 12 GB y, cuantizado con `bnb_4bit`, en tarjetas de 8 GB. Soporta portugues, ingles y espanol, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3_5 (atencion completa + atencion lineal/convolucional), multimodal image-text-to-text con modulo MTP |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; se menciona `bnb_4bit` para GPUs de 8 GB; no se detallan otros formatos |
| Idiomas soportados | pt, en, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (738 tensores, 9,32 GB en BF16) |

## Arquitectura y entrenamiento

El modelo hereda el backbone hibrido Qwen3_5 de S5-nano, que combina capas de atencion completa con capas de atencion lineal/convolucional, e incorpora un encoder de vision con indices `deepstack` y un modulo de prediccion multi-token (MTP). El checkpoint no se ha reentrenado: es el resultado de una ablacion de rechazos aplicada sobre los pesos de maritaca-ai/S5-nano mediante una version adaptada de Heretic 1.2.0 con parche para capas hibridas Qwen3_5.

La intervencion se limita a los escritores del flujo residual: las proyecciones `attn.o_proj` de las capas de atencion completa 7, 11, 15, 19, 23, 27 y 31 (7 de 9) y las `mlp.down_proj` de los bloques feed-forward 6 a 31 (26 de 32). Los 705 tensores restantes son identicos byte a byte al lanzamiento oficial, incluidos el encoder de vision, la cabeza MTP, los embeddings, las normas por capa y todas las proyecciones de atencion lineal y convolucional; ademas se preservan 15 tensores adicionales del checkpoint fuente (`model-extra.safetensors`). El proceso reporta una divergencia KL de 0,0408 y una tasa de rechazo de 3/100. No se dispone de informacion sobre el volumen de tokens de entrenamiento original ni sobre la composicion del dataset, ya que corresponden al modelo base.

## Capacidades

- Generacion de texto conversacional en portugues, ingles y espanol.
- Razonamiento y respuesta a instrucciones con el estilo del modelo base, preservado por la baja divergencia KL.
- Comprension de imagenes y respuesta image-text-to-text mediante el encoder de vision intacto.
- Prediccion multi-token (MTP) heredada del backbone, orientada a acelerar la decodificacion.
- Comportamiento sin rechazos: la ablacion elimina las negativas a responder en la mayoria de casos (3/100 de rechazo residual).
- Soporte de plantilla de chat mediante `apply_chat_template` con roles system/user.
- Generacion con muestreo configurable segun `generation_config.json` del modelo base (`do_sample=True`, `temperature=1.0`, `top_p=0.95`, `top_k=20`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion creativa sin filtros: el modelo permite escribir narrativa, guiones o ficcion con tematicas sensibles sin las negativas del checkpoint original, gracias a la ablacion de rechazos con KL de 0,0408 que preserva el estilo.
- Asistente conversacional en portugues de Brasil: adecuado para productos dirigidos al mercado brasileño por su entrenamiento first-portuguese y su ventana multilingue pt/en/es.
- Descripcion y analisis de imagenes: el encoder de vision permanece byte-identico al original, por lo que se puede usar para captioning, extraccion de informacion de documentos escaneados o moderacion visual asistida.
- Despliegue en el borde: con 9,5 GB en BF16 cabe en GPUs de 12 GB y con `bnb_4bit` en tarjetas de 8 GB, lo que permite inferencia local en estaciones de trabajo o dispositivos con recursos limitados.
- Investigacion sobre alineacion y ablacion: sirve como caso de estudio reproducible de como una intervencion en 33 tensores afecta al comportamiento de rechazo manteniendo el resto de capacidades.
- Prototipado rapido de aplicaciones multimodales: la integracion con `transformers` y `AutoModelForImageTextToText` permite montar demos de chat con imagen en pocas lineas de codigo.
- Evaluacion comparativa de robustez: util para medir deriva de comportamiento frente al modelo base en tareas de razonamiento y fluidez, dado el bajo KL reportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas del proceso de ablacion:

| Metrica | Valor |
|---|---|
| Tasa de rechazo | 3 / 100 |
| Divergencia KL respecto al base | 0,0408 |
| Tensores alterados | 33 / 738 |
| Tensores intactos | 705 / 738 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,5 GB para inferencia en BF16; con cuantizacion `bnb_4bit` se reduce para caber en GPUs de 8 GB.
- GPUs recomendadas: cualquier GPU con 12 GB o mas para BF16 (RTX 3090, RTX 4080, RTX 4090, A100, H100); GPUs de 8 GB con cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB en BF16 y de 8 GB con cuantizacion.
- Opciones de despliegue: `transformers` (linea 5.x o >= 4.57 con `trust_remote_code=True`), `accelerate` para `device_map`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Dependencias indicadas: `pip install "transformers>=4.57" torch accelerate soundfile`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| S5-nano-heretic | 4.539.265.536 | no disponible | apache-2.0 | Checkpoint ablacionado, sin rechazos, vision y MTP intactos |
| maritaca-ai/S5-nano | no disponible (mismo backbone) | no disponible | apache-2.0 | Modelo base oficial, con comportamiento de rechazo estandar |
| Otros modelos de ~4B multimodales | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido sensible, ofensivo o inseguro sin las salvaguardas del modelo base; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones especificas de fidelidad factual.
- La ablacion puede degradar sutilmente la coherencia en dominios especializados pese al bajo KL reportado; se recomienda validacion propia antes de produccion.
- El modelo esta optimizado para portugues de Brasil; el rendimiento en espanol e ingles puede ser inferior al de modelos nativos de esos idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con contextos largos.
- Requiere `trust_remote_code=True` y una version moderna de `transformers`; la compatibilidad con herramientas de inferencia de terceros no esta verificada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint ablacionado.
- Solo 157 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rodrigomt/S5-nano-heretic
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Maritaca AI: https://maritaca.ai/
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
