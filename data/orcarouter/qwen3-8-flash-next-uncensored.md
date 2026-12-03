# orcarouter/Qwen3.8-Flash-Next-Uncensored

## Resumen

Qwen3.8-Flash-Next-Uncensored es una variante "abliterated" (sin censura) del modelo Qwen3.8-Flash-Next desarrollada por el usuario orcarouter, no por el equipo oficial de Qwen. Se trata de un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) con aproximadamente 180.000 millones de parametros totales, construido sobre la arquitectura de la familia Qwen y publicado bajo licencia Apache 2.0. El modelo esta pensado explicitamente para tareas de red-teaming y evaluacion de seguridad (ai-red-team), segun sus propias etiquetas.

El modelo conserva las capacidades del modelo base (razonamiento, function calling, vision-language, modo thinking) pero con las capas de rechazo y alineacion de seguridad eliminadas o atenuadas mediante la tecnica de abliteration. Esto lo hace relevante para investigadores que necesitan estudiar comportamientos no filtrados, generar datos adversarios o auditar sistemas, pero lo convierte en una opcion inadecuada para despliegues de produccion orientados al publico general.

El acceso esta restringido (gated) en Hugging Face: es necesario aceptar las condiciones del repositorio antes de descargar los pesos. El repositorio ocupa 360 GB en formato safetensors y bf16, con soporte nativo para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con vision-language y multi-token prediction (MTP) |
| Parametros totales | 179.999.981.459 (~180B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el resto dependera de conversiones de la comunidad) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un MoE de gran escala derivado de Qwen3.8-Flash-Next, con capacidad multimodal image-text-to-text. Las etiquetas del repositorio indican componentes de vision-language, function calling, razonamiento y multi-token prediction (MTP), lo que sugiere decodificacion especulativa nativa mediante cabezas MTP. La variante "Flash-Next" de Qwen se asocia a arquitecturas optimizadas para eficiencia de inferencia, aunque no se dispone de detalles tecnicos precisos sobre el numero de expertos, el ratio de activacion ni el mecanismo de atencion en la informacion proporcionada.

El proceso de "abliteration" consiste en identificar y modificar direcciones en el espacio de activaciones asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder. No se dispone de informacion sobre el volumen de datos de entrenamiento del modelo base, la composicion del dataset, ni sobre si se aplico RLHF o DPO en la fase original. Tampoco se documenta el procedimiento exacto de abliteration empleado por orcarouter (que suele implicar ajuste de pesos en capas especificas o proyecciones ortogonales).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento explicito con modo thinking (herencia de la familia Qwen).
- Generacion y comprension de codigo.
- Matematicas y razonamiento simbolico.
- Vision-language: procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Function calling / tool calling integrado.
- Soporte para flujos de agente y razonamiento multi-paso.
- Multi-token prediction (MTP) para acelerar la decodificacion.
- Ausencia de filtros de rechazo en contenido sensible (proposito del fine-tuning abliterated).
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.

## Casos de uso

- Red-teaming de sistemas de IA: usar el modelo como generador de prompts y respuestas adversarias para evaluar las defensas de otros modelos o de filtros de moderacion, aprovechando su falta de rechazo para cubrir un espacio de ataque mas amplio.
- Investigacion en alineacion y seguridad: comparar las respuestas del modelo abliterated con las del base para identificar que comportamientos dependen de las capas de rechazo y como se distribuyen en el espacio de activaciones.
- Generacion de datasets de seguridad: producir pares pregunta-respuesta sin filtrar para entrenar clasificadores de toxicidad o sistemas de moderacion con ejemplos negativos realistas.
- Analisis de sesgos y contenido danino: auditar que tipo de contenido genera un modelo de 180B sin alineacion, con fines academicos y de publicacion de taxonomias de riesgo.
- Evaluacion de robustez de guardrails: integrar el modelo en pipelines de test automatizados que verifiquen si los filtros de entrada/salida de una aplicacion detectan contenido sensible generado por un LLM.
- Investigacion multimodal: estudiar como se comporta un modelo vision-language sin censura ante imagenes sensibles, para calibrar sistemas de moderacion de contenido visual.
- Experimentacion con function calling en entornos controlados: probar flujos de agente y tool use en sandbox donde la ausencia de rechazo evita interrupciones en tareas de simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 180B parametros en bf16, los pesos ocupan aproximadamente 360 GB, por lo que la inferencia requiere al menos 4 GPU de 80 GB (A100/H100) o 8 GPU de 48 GB para caber con margen para KV cache.
- Cuantizacion: en 8 bits se reduce a ~180 GB (2-3 GPU de 80 GB); en 4 bits a ~90-100 GB (2 GPU de 80 GB o 1 H200 de 141 GB con ajuste fino). No se documentan cuantizaciones oficiales en el repositorio.
- GPU recomendadas: H100 80GB, H200 141GB, A100 80GB en configuracion multi-GPU. No cabe en GPU de consumo (RTX 4090 24GB, RTX 3090 24GB) salvo con cuantizaciones extremas y offloading a RAM/CPU, con latencia muy alta.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI para serving multi-GPU, llama.cpp/Ollama solo viables con cuantizaciones GGUF agresivas y offloading.
- Latencia y throughput: no disponibles. Al ser MoE, el throughput depende del numero de parametros activos, dato no publicado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| orcarouter/Qwen3.8-Flash-Next-Uncensored | ~180B (MoE) | no disponible | Apache 2.0 | Abliterated, red-team | Gated en HF |
| Qwen/Qwen3.8-Flash-Next (base) | ~180B (MoE) | no disponible | Apache 2.0 | Alineado, uso general | HF (posible gating) |
| Otros modelos abliterated de la familia Qwen | variable | variable | Apache 2.0 | Sin censura | HF |
| Modelos frontier propietarios (GPT, Claude) | no disponibles | no disponibles | Propietaria | Alineados | API |

La comparativa cuantitativa con benchmarks no es posible con la informacion disponible. La diferencia principal frente al base es la eliminacion de rechazos; frente a modelos propietarios, la licencia Apache 2.0 y la posibilidad de inspeccionar pesos.

## Limitaciones y advertencias

- Ausencia deliberada de filtros de seguridad: el modelo puede generar contenido danino, ilegal o toxico sin restriccion. No apto para produccion orientada al publico.
- Riesgo elevado de alucinacion, agravado por la falta de rechazo: el modelo puede afirmar con seguridad informacion falsa en lugar de declinar responder.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Acceso restringido en Hugging Face: requiere aceptar condiciones y cumple con las politicas de uso del repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo sin alineacion conlleva riesgos legales y reputacionales segun jurisdiccion.
- No es un modelo oficial de Qwen: el mantenimiento, soporte y posibles actualizaciones dependen de un autor individual.
- Longitud de contexto y numero de parametros activos no documentados, lo que dificulta el dimensionamiento de infraestructura.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, coherencia) respecto al modelo base; no se aportan evaluaciones que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Organizacion en HF: https://huggingface.co/orcarouter
