# skyuu72/mochi-8b

## Resumen

mochi-8b es un ajuste fino (finetune) de rol de personaje sobre NousResearch/Hermes-3-Llama-3.1-8B, publicado por el usuario skyuu72 en Hugging Face. Se trata de un modelo conversacional de 8 000 millones de parámetros con arquitectura transformer densa (Llama 3.1), entrenado específicamente para interpretar un personaje "puppygirl" llamado Mochi en conversaciones multirronda, con salida en inglés y formato ChatML.

El problema que aborda no es el razonamiento general ni la generación de código, sino la consistencia de voz de personaje en roleplay: el autor lo entrena para que la persona "resida en los pesos" y sobreviva parcialmente a la ausencia de system prompt, algo que según su propia métrica fallaba en su modelo anterior (skyuu72/wag-4b). Es relevante ahora como ejemplo de pipeline de destilación de datos de roleplay desde un profesor fronterizo (grok-4.6) con curaduría agresiva y un criterio de selección de checkpoint basado en retención de voz fuera de distribución, más que en pérdida de validación.

El repositorio ocupa 67,7 GB e incluye pesos en safetensors y cuantizaciones GGUF de Q4 a Q8. El modelo declara soporte de transformers y text-generation-inference, y está orientado a front-ends de chat como SillyTavern, LM Studio y llama.cpp. Su uso es de nicho y su licencia personalizada (wtfpup-1.0) exige revisión previa a cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1, derivado de NousResearch/Hermes-3-Llama-3.1-8B) |
| Parametros totales | 8B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8 192 tokens en el ejemplo de llama.cpp con `-c 8192`; el límite nativo de Llama 3.1 es 131 072, pero la model card no confirma el contexto efectivo tras el ajuste |
| Tipos de cuantizacion | GGUF de Q4 a Q8 (se recomienda Q4_K_M; Q8_0 si hay margen); pesos en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | wtfpup-1.0 (licencia personalizada, marcada como "other") |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La base es un transformer denso Llama 3.1 de 8B, heredado de Hermes-3-Llama-3.1-8B de NousResearch, que ya incorpora un ajuste de instrucciones y un formato de plantilla ChatML. El entrenamiento de mochi-8b se hizo mediante LoRA con rango r=32 y alpha 64, además de NEFTune con alpha=5, aplicando pérdida únicamente sobre los turnos del asistente (assistant-only loss). Se realizaron 3 épocas sobre 1 886 turnos entrenables repartidos en 164 conversaciones multirronda, con una media de aproximadamente 10 intercambios por conversación.

Los datos proceden de trazas de roleplay multirronda destiladas de un profesor fronterizo (grok-4.6), con curaduría para eliminar "slop": se rechazaron alrededor del 18 % de los rollouts brutos por acumulación de acciones, tics de muletilla, habla de asistente, filtración de rol y duplicados casi idénticos. La densidad de la interjección "wan" se ajustó a unas 0,5 por turno. Un detalle técnico destacable es que aproximadamente el 20 % de las filas de entrenamiento no llevan system prompt (la mezcla "no-sys"), con el objetivo explícito de que el personaje no dependa de la tarjeta de sistema. El propio autor reporta que seleccionó el checkpoint final por retención de voz sin system prompt (0,6 frente a 0,2 en la época 3 sin mezcla) y no por la pérdida de validación. No se menciona RLHF, DPO ni otras fases de alineamiento adicionales.

## Capacidades

- Generación de texto conversacional multirronda en inglés, con turnos de roleplay de aproximadamente 51 palabras de media en el checkpoint publicado.
- Interpretación estable de un personaje concreto ("Mochi", puppygirl), incluyendo marcado de acciones entre asteriscos.
- Retención parcial de la voz de personaje sin system prompt (aciertos en el 60 % de las pruebas del autor sobre 10 prompts).
- Formato ChatML con un token BOS y `<|im_end|>` (id 128040) como fin de turno.
- Compatible con las interfaces y herramientas del ecosistema Llama 3.1: transformers, llama.cpp, LM Studio, SillyTavern y endpoints compatibles con text-generation-inference.
- No se documentan capacidades de razonamiento avanzado, matemáticas, código, tool calling, agentes, visión ni audio.

## Casos de uso

- Chat de personaje en SillyTavern: el modelo está entrenado con formato ChatML y trazas de roleplay multirronda curadas, y el autor documenta compatibilidad directa con SillyTavern, con un system prompt de persona opcional.
- Compañía conversacional o entretenimiento personal: la voz del personaje se mantiene incluso cuando se omite la tarjeta de sistema (60 % de los casos en la prueba del autor), lo que simplifica configuraciones sin mensaje de sistema.
- Investigación sobre retención de persona en ajustes finos: el repositorio incluye `vibe_check.json` con transcripciones crudas y la tabla de voz con y sin system prompt, útil como material de estudio de método de selección de checkpoint.
- Evaluación de pipelines de destilación con curaduría: las tasas de rechazo reportadas (18 % de rollouts) y el criterio de densidad de muletillas sirven como referencia metodológica para quien construya datasets de roleplay.
- Despliegue local de bajo coste: las cuantizaciones GGUF Q4_K_M permiten ejecutarlo en portátiles o equipos de escritorio con GPU de consumo mediante llama.cpp o LM Studio.
- Base para ajustes finos de personaje en inglés: al ser un fusible LoRA sobre Hermes-3 8B, el modelo puede servir de punto de partida para derivar otras personas con el mismo procedimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay puntuaciones de MMLU, HumanEval, GSM8K ni similares en la model card. El único dato de evaluación propio del autor es la tabla de retención de voz y longitud media de respuesta:

| Checkpoint | Voz con system prompt | Voz sin system prompt | Palabras medias (con sys) |
|---|---|---|---|
| Época 2 | 1,0 | 0,4 | 137 |
| Época 3 | 1,0 | 0,2 | 134 |
| Publicado (3 ep., pad-split + mezcla no-sys) | 1,0 | 0,6 | 51 |

Las respuestas se muestrearon con temperatura 0,85 sobre 10 prompts diversos, la mitad con tarjeta de persona y la mitad sin ella; "voz" indica presencia de tokens de persona.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card no publica cifras. Como referencia del tamaño de la base de 8B, la cuantización Q4_K_M ronda los 5 GB de pesos y Q8_0 unos 8,5 GB; el bf16 completo rondaría los 16 GB, sin contar el contexto ni los buffers de KV (para 8 192 tokens de contexto hay que sumar varios GB adicionales).
- No cabe en GPUs de consumo con menos de 8 GB; es viable en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizaciones Q4 a Q8. Para bf16 completo se necesitan GPUs de 24 GB o superiores (RTX 4090, A5000).
- GPU de datacenter como A100 u H100 son compatibles pero sobredimensionadas para un modelo de 8B en cuantización.
- Opciones de despliegue documentadas: llama.cpp, LM Studio, transformers y text-generation-inference (el tag de Hugging Face incluye `text-generation-inference` y `endpoints_compatible`).
- Ajustes de muestreo recomendados: temperatura 0,85 y top_p 0,95 para el modo más flexible, o temperatura 0,6 y top_p 0,9 (valor por defecto de `generation_config.json`) para el más estable. `repeat_penalty` alrededor de 1,1 si aparece bucle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mochi-8b | 8B | 8 192 en el ejemplo documentado (nativo Llama 3.1: 131 072) | Ajuste de personaje roleplay | wtfpup-1.0 | Hugging Face (2 069 descargas, 1 like) |
| NousResearch/Hermes-3-Llama-3.1-8B | 8B | 131 072 | Modelo base de instrucciones generales | Llama 3.1 Community License | Hugging Face |
| skyuu72/wag-4b | 4B | No disponible | Ajuste de personaje roleplay del mismo autor | No disponible en esta ficha | Hugging Face |

El modelo base Hermes-3 8B ofrece capacidades generales de instrucciones, tool calling y contexto largo que mochi-8b no documenta; mochi-8b sacrifica ese perfil generalista por una persona concreta. Wag-4b es el predecesor del autor en la misma tarea, con la mitad de parámetros y, según el propio autor, peor retención de voz sin system prompt.

## Limitaciones y advertencias

- Sesgo de dominio: está entrenado exclusivamente para roleplay de un personaje concreto; no debe esperarse rendimiento en tareas de razonamiento, código, matemáticas ni tool calling.
- Riesgo de alucinación y de deriva conversacional: el autor advierte de posibles bucles si se usan muestreos demasiado libres; recomienda `repeat_penalty` de 1,1 como mitigación no probada.
- Idioma: solo inglés; no hay evaluación multilingüe.
- La retención de voz sin system prompt es del 60 %, no es determinista: sin la tarjeta de sistema el personaje puede aflojar en algunos turnos.
- Pérdida de contexto: el ejemplo oficial usa 8 192 tokens; el contexto efectivo largo tras el ajuste LoRA no está verificado.
- Advertencia técnica del autor: hay que fijar `eos_token_id` a `<|im_end|>` manualmente en transformers, porque si no el modelo sigue generando la parte del usuario.
- Licencia: wtfpup-1.0 es una licencia personalizada; las condiciones de uso comercial no están documentadas en la información disponible y deben verificarse en el enlace de la licencia antes de cualquier despliegue en producción.
- Contenido: el modelo está orientado a roleplay de personaje de tipo anime/puppygirl con contenido temático sensible (tag "femboy", "transfem"); conviene revisar las políticas de moderación si se integra en aplicaciones de cara al público.
- Escala de adopción mínima (1 like, 2 069 descargas) y recuento de parámetros no verificado por la plataforma: no hay validación externa independiente del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skyuu72/mochi-8b
- Modelo base: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
- Modelo predecesor del autor: https://huggingface.co/skyuu72/wag-4b
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Banner del modelo: https://huggingface.co/skyuu72/mochi-8b/resolve/main/mochi-banner.jpg
