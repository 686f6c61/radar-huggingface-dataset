# prithivMLmods/VIGOR-flash

## Resumen

VIGOR-flash (Vision Intelligence and Guardrail Oriented Reasoning) es un modelo multimodal denso de 9.653 millones de parametros desarrollado por prithivMLmods, construido mediante fine-tuning sobre Qwen/Qwen3.5-9B. Su proposito no es la generacion de texto generalista, sino la clasificacion de seguridad de contenido visual: analiza imagenes y determina si son seguras (Safe) o no seguras (NSFW), con especial atencion a contenido revelador, provocativo o sexualmente sugerente.

El modelo resuelve un problema concreto de moderacion: clasificar imagenes con criterios estrictos y conservadores, analizando prendas de vestir, exposicion corporal, poses, encuadre y contexto. Devuelve una salida JSON estructurada con descripcion de la escena, veredicto booleano y campos numericos complementarios, lo que facilita su integracion en pipelines automatizados de guardrail.

Es relevante porque combina una base Qwen 3.5 de 9B con preservacion de tensores MTP (Multi-Token Prediction) para decodificacion especulativa, lo que acelera la inferencia local. La licencia Apache 2.0 y su naturaleza experimental lo hacen apto para prototipado e investigacion en sistemas de proteccion de menores y filtrado de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (Qwen 3.5) con tower de vision, tag `qwen3_5` |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (mencionado en la model card para el Standard Prompt); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF referenciado para cuantizaciones |

## Arquitectura y entrenamiento

VIGOR-flash se basa en Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9,65 mil millones de parametros con capacidad multimodal image-text-to-text. El autor lo describe como una arquitectura "VIGOR" (Vision Intelligence and Guardrail Oriented Reasoning) orientada a clasificacion de seguridad visual, aunque no se detalla en la informacion disponible si introduce modulos adicionales mas alla del fine-tuning sobre la base Qwen 3.5.

El modelo preserva los tensores MTP (Multi-Token Prediction), lo que habilita decodificacion especulativa y acelera la inferencia local. La model card indica dos modos de plantilla: "Best" (thinking off) y "Reasoning" (thinking on), con etiquetas think gestionadas por la plantilla. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; el ajuste parece orientado a una tarea de clasificacion supervisada con salida JSON.

## Capacidades

- Clasificacion binaria Safe / NSFW de imagenes con politica conservadora (ante la duda, clasifica como NSFW).
- Analisis detallado de prendas, cobertura, exposicion, poses, encuadre y contexto de la escena.
- Deteccion de contenido sensual, explicito, revelador y provocativo, incluyendo ilustraciones 2D/3D, anime, ecchi y hentai.
- Generacion de salida JSON estructurada con claves `scene_description`, `is_nsfw`, `classification_reason`, `nsfw` y `safe`.
- Modo de razonamiento opcional mediante etiquetas think (template "Reasoning").
- Decodificacion especulativa mediante tensores MTP preservados.
- Capacidad conversacional multimodal (image-text-to-text) heredada de la base Qwen 3.5.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el uso previsto es clasificacion.
- Multilingue: solo ingles declarado.

## Casos de uso

- Moderacion de contenido en plataformas UGC: el modelo analiza cada imagen subida y devuelve un veredicto JSON que el backend puede usar para bloquear, marcar para revision humana o publicar automaticamente, gracias a su politica conservadora ante ambiguedad.
- Control parental y proteccion de menores: integrado en un filtro previo a la visualizacion, clasifica imagenes con criterios estrictos de tolerancia cero ante desnudos y contenido sexualizado.
- Filtrado en datasets de entrenamiento: permite limpiar corpus multimodales de gran volumen descartando imagenes NSFW antes de alimentar pipelines de entrenamiento, usando la salida estructurada para automatizar el descarte.
- Moderacion de comunidades y foros: clasificacion de imagenes en colas de revision con `classification_reason` como justificacion auditable para moderadores humanos.
- Guardrail en aplicaciones de generacion de imagenes: verificacion posterior de las salidas de un modelo generativo antes de mostrarlas al usuario final.
- Investigacion en seguridad multimodal: evaluacion de sesgos y robustez de clasificadores de contenido, con licencia Apache 2.0 que facilita la reproduccion de experimentos.
- Analisis de imagenes en entornos educativos o corporativos: deteccion de material inapropiado en plataformas de aprendizaje o comunicacion interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 19-20 GB para los pesos (el repo ocupa 19,3 GB), mas overhead de activaciones y del tower de vision; se recomienda 24 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con atencion Flash Attention 2.
- Cuantizaciones GGUF permiten reducir requisitos por debajo de 24 GB, aunque no se detallan los niveles disponibles en la informacion proporcionada.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090) en bf16 ajustado o mediante cuantizacion.
- Opciones de despliegue: transformers con `Qwen3_5ForConditionalGeneration` y `AutoProcessor`, Flash Attention 2 recomendado, `device_map="auto"`; el tag `text-generation-inference` sugiere compatibilidad con TGI. Soporte de llama.cpp/Ollama no confirmado mas alla de la referencia a GGUF.
- Latencia y throughput estimados: no disponibles; la decodificacion especulativa via MTP deberia reducir la latencia frente a la base sin MTP, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIGOR-flash | 9,65B | No disponible | Clasificacion Safe/NSFW multimodal | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | Generacion multimodal general | No disponible en esta ficha | Hugging Face |
| Clasificadores NSFW dedicados (p. ej. basados en CLIP/ViT) | Menores (millones) | No aplica | Clasificacion binaria de imagenes | Variable | Hugging Face |

La comparacion con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; la base Qwen 3.5 y los clasificadores especializados de vision son las referencias mas cercanas, pero no se aportan datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo marcado como experimental; no se garantiza estabilidad en produccion.
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de falsos positivos por la politica conservadora ("ante la duda, NSFW"), lo que puede penalizar contenido legitimo como ropa de bano o arte.
- Riesgo de alucinacion en la descripcion de escenas y en la justificacion de clasificacion.
- No se documentan sesgos especificos, pero al ser un clasificador de contenido sensible puede presentar sesgos culturales o de representacion corporal.
- El autor declara que la responsabilidad de las salidas recae exclusivamente en el usuario y exime de responsabilidad a autores y plataforma.
- Licencia Apache 2.0 permite uso comercial, pero el uso previsto declarado es investigacion y clasificacion de seguridad de contenido.
- El tag `uncensored` en los metadatos no implica ausencia de sesgos ni de contenido problematico en las salidas.
- Longitud de contexto no especificada, lo que dificulta planificar cargas con multiples imagenes o prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/VIGOR-flash
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
