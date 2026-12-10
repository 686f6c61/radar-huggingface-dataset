# yujl24/SAGE-9B

## Resumen

SAGE-9B es un modelo multimodal image-text-to-text desarrollado por Yuji Wang, Jilin Yu, Xiaoyu Wang y colaboradores (con Yansong Tang como autor de correspondencia), presentado en la AAAI-27 Main Technical Track. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-9B orientado a una tarea muy concreta: la delegacion agentica de habilidades (skill routing) para razonamiento visual con herramientas. El modelo actua como orquestador: planifica una inspeccion visual, selecciona una skill, delega las imagenes relevantes a un subagente que usa herramientas y, con las observaciones devueltas, planifica el siguiente paso o responde a la pregunta.

Con 9.653.104.368 parametros totales (aproximadamente 9,65 mil millones) y pesos en BF16, SAGE-9B se distribuye como checkpoint completo fusionado, acompanado del adaptador LoRA original (rank 64, alpha 128) fusionado sobre 248 proyecciones del backbone de lenguaje. El modelo no es un asistente visual generalista: esta especializado en el bucle de delegacion orquestador-subagente, lo que lo hace relevante para quienes investigan agentes multimodales y razonamiento visual multi-paso.

La relevancia actual reside en su enfoque de "delegacion con enrutado de habilidades": en lugar de que un unico modelo resuelva toda la tarea visual, el orquestador reparte el trabajo a subagentes especializados con acceso a herramientas (por ejemplo, recorte y lectura de regiones). El modelo se publica bajo licencia de investigacion (sage-research-use), con el modelo base Qwen3.5-9B bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B; orquestador con enrutado de skills |
| Parametros totales | 9.653.104.368 (aproximadamente 9,65 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | sage-research-use (fine-tuning); modelo base Qwen3.5-9B bajo Apache 2.0 |
| Formato de pesos | safetensors (BF16); adaptador LoRA en `adapter/` (adapter_model.safetensors) |

## Arquitectura y entrenamiento

SAGE-9B parte del modelo Qwen/Qwen3.5-9B (revision `c2022362`) y se obtiene mediante un fine-tuning con PEFT LoRA de rank 64 y alpha 128, fusionado en BF16 sobre 248 proyecciones del backbone de lenguaje. El repositorio incluye los pesos completos fusionados, el tokenizer, la plantilla de chat y el procesador visual. La arquitectura subyacente es un transformer multimodal capaz de procesar entradas de imagen y texto, tal como indica el pipeline `image-text-to-text` y el uso de `AutoModelForImageTextToText` y `AutoProcessor`.

El entrenamiento se realizo sobre el dataset SAGE-SFT-8K, compuesto por 8.121 trayectorias. El objetivo del fine-tuning es ensenar al modelo a comportarse como orquestador: planificar una inspeccion visual, elegir una skill adecuada y delegar imagenes a un subagente con herramientas, para despues integrar las observaciones devueltas. No se dispone en la informacion proporcionada de detalles sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el propio esquema de delegacion con enrutado de habilidades, que separa el razonamiento de alto nivel (orquestador) de la ejecucion especializada (subagente congelado y verificador).

## Capacidades

- Razonamiento visual multi-paso: planifica inspecciones visuales y decide el siguiente paso a partir de observaciones devueltas por herramientas.
- Enrutado de habilidades (skill routing): selecciona una skill concreta (por ejemplo, `region_crop_read`) y delega las imagenes relevantes a un subagente.
- Delegacion agentica: coordina un subagente congelado (Qwen3.5) y un verificador en un bucle orquestador-subagente.
- Visual question answering (VQA): responde preguntas sobre imagenes, incluyendo detalles finos obtenidos mediante recortes ampliados.
- Generacion de texto y conversacion multi-turno con plantilla de chat compatible con Transformers.
- Soporte de modo thinking: la plantilla de chat permite `enable_thinking` (etiquetas think), activable o desactivable en la generacion.
- Integracion con endpoints compatibles con OpenAI mediante SGLang.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: el modelo esta disenado para delegar en herramientas a traves del subagente, aunque no se detalla un esquema generico de function calling.

## Casos de uso

- Inspeccion visual de detalle: el orquestador envia al subagente la skill `region_crop_read` para ampliar una region concreta (por ejemplo, el color del rotulado de un barco) y responde con la observacion devuelta. Es adecuado porque el modelo esta entrenado especificamente para ese bucle de delegacion.
- Razonamiento visual multi-paso: tareas que requieren varias inspecciones encadenadas, donde el modelo planifica el siguiente paso segun las observaciones previas.
- Investigacion en agentes multimodales: servir como orquestador de referencia para experimentar con enrutado de skills y subagentes congelados en entornos de laboratorio.
- Evaluacion de pipelines orquestador-subagente: desplegar el checkpoint mediante SGLang como endpoint compatible con OpenAI y conectarlo a un subagente Qwen3.5 y un verificador para reproducir el flujo de delegacion.
- Respuesta a preguntas sobre imagenes en entornos controlados: VQA con necesidad de recortes y lectura de regiones, integrada en Transformers con `AutoProcessor` y `AutoModelForImageTextToText`.
- Reproduccion de resultados de investigacion: cargar el adaptador LoRA original con PEFT para reproducir la inferencia en modo adaptador o reanudar el fine-tuning con `is_trainable=True`.
- Prototipado de asistentes visuales especializados: usar el modelo como base para experimentar con nuevas skills de delegacion sobre el mismo esquema de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion de resultados del paper (arXiv:2612.11154) y al repositorio de GitHub, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,65 mil millones de parametros en BF16, los pesos ocupan aproximadamente 19,3 GB, por lo que se necesita al menos esa cantidad de VRAM mas el overhead del procesador visual y del contexto.
- GPU recomendadas: no disponibles en la informacion; por tamano, el checkpoint BF16 completo encaja en GPUs de 24 GB o mas (por ejemplo, A100, H100 o RTX 4090) con margen limitado.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en BF16 con contexto corto; no confirmado en la informacion.
- Opciones de despliegue: Transformers (`AutoModelForImageTextToText` con `device_map="auto"`), SGLang (`python -m sglang.launch_server --model-path yujl24/SAGE-9B --port 8006`) y PEFT para el adaptador. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAGE-9B | 9,65 mil millones | no disponible | Orquestador multimodal con enrutado de skills | sage-research-use (fine-tuning); base Apache 2.0 | Hugging Face |
| SAGE-4B | no disponible | no disponible | Variante menor del mismo esquema de delegacion | no disponible | Hugging Face (yujl24/SAGE-4B) |
| Qwen/Qwen3.5-9B | no disponible | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: el fine-tuning SAGE se publica bajo licencia sage-research-use, orientada a investigacion; el uso comercial requiere revisar los terminos en LICENSE.md. El modelo base Qwen3.5-9B es Apache 2.0.
- Dependencia de infraestructura externa: el flujo de delegacion requiere un subagente congelado (Qwen3.5) y un verificador; el checkpoint por si solo no ejecuta las skills.
- Especializacion estrecha: el modelo esta entrenado para el bucle orquestador-subagente, no como asistente visual generalista; su comportamiento fuera de ese esquema no esta documentado.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue sin datos.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos o secuencias largas.
- Riesgo de alucinacion: no cuantificado en la informacion; como modelo generativo, puede producir respuestas incorrectas, especialmente si las observaciones del subagente son ambiguas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Madurez y adopcion: 47 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y escasa validacion por la comunidad.
- Compatibilidad: requiere versiones recientes de Transformers, accelerate y pillow; el adaptador SGLang necesita copiar `adapter_config.sglang.json` como `adapter_config.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujl24/SAGE-9B
- Paper (arXiv): https://arxiv.org/abs/2612.11154
- HF Papers: https://huggingface.co/papers/2612.11154
- Codigo: https://github.com/VoyageWang/SAGE
- Variante SAGE-4B: https://huggingface.co/yujl24/SAGE-4B
- Dataset de entrenamiento SAGE-SFT-8K: https://huggingface.co/datasets/yujl24/SAGE-SFT-8K
- Benchmarks del paper: https://github.com/VoyageWang/SAGE#paper-results
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Terminos de licencia: https://huggingface.co/yujl24/SAGE-9B/blob/main/LICENSE.md
- Licencia Qwen: https://huggingface.co/yujl24/SAGE-9B/blob/main/LICENSE-Qwen
- Ejemplo de delegacion (imagen): https://github.com/VoyageWang/SAGE#how-delegation-works
- Guia de inicio rapido: https://github.com/VoyageWang/SAGE#quick-start
