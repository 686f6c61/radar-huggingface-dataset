# nokeepai/Qwen4-35B-A3B-Unbound-LoRA

## Resumen

Qwen4-35B-A3B-Unbound-LoRA es un kit de reproduccion y adaptadores LoRA publicado por nokeep labs (usuario nokeepai en Hugging Face) sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo independiente, sino de un conjunto de deltas en formato safetensors que permiten reconstruir bit a bit el modelo completo Qwen4-35B-A3B-Unbound (una variante "abliterated" y sin censura del Qwen4 original) a partir de los pesos oficiales de Qwen. El repositorio pesa 8,8 GB frente a los 106 GB que ocuparia la descarga completa en BF16.

El modelo base es un transformer MoE (mixture of experts) con 35 000 millones de parametros totales y aproximadamente 3000 millones de parametros activos por token, segun se deduce de la nomenclatura A3B. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de vision y texto. La adaptacion aplica actualizaciones sobre atencion estandar (self_attn), atencion lineal (linear_attn), el experto compartido (shared_expert), los 256 expertos enrutados del MoE y la cabeza de salida (lm_head), incluyendo un ajuste multilingue.

La relevancia de este repositorio es doble: por un lado, documenta de forma reproducible y verificable con SHA-256 el proceso de eliminacion de rechazos (abliteration) y alineacion de un modelo grande; por otro, expone una limitacion tecnica actual de llama.cpp, que no aplica adaptadores LoRA 3D sobre expertos MoE en tiempo de ejecucion, lo que obliga a distribuir el kit de reconstruccion en safetensors en lugar de un unico fichero LoRA ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion estandar y atencion lineal (hibrida) |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | aproximadamente 3000 millones (3B), segun nomenclatura A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (reconstruccion), GGUF con imatrix, NVFP4 (build Basalt) |
| Idiomas soportados | no disponible (la model card menciona un ajuste multilingue en lm_head) |
| Licencia | Apache-2.0 (con atribucion obligatoria via NOTICE) |
| Formato de pesos | safetensors (deltas LoRA y kit de reconstruccion); GGUF y NVFP4 en repos hermanos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados mas un experto compartido, combinando capas de atencion estandar (self_attn) con capas de atencion lineal (linear_attn), lo que configura un esquema hibrido orientado a eficiencia en contextos largos. La cabeza de salida (lm_head) es de gran tamano y se ajusta de forma especifica en la variante Unbound para corregir el comportamiento multilingue.

El proceso de adaptacion documentado en este repositorio sigue una cadena secuencial de deltas verificados con SHA-256: un kit de inicializacion de baja deriva para eliminacion de rechazos (s1_bake_kit, 14,7 MB), un delta de refinamiento SFT (1,09 GB), dos deltas DPO de alineacion de directness y multi-turno (2,19 GB y 1,09 GB), dos deltas de contexto largo (SFT de 1,09 GB y DPO de 2,19 GB), un delta DPO multilingue (1,09 GB) y un delta de calibracion de la cabeza de salida en BF16 (14,5 MB). El entrenamiento combina SFT y DPO en varias fases (s2 a s5) con enfasis en eliminar rechazos, reducir hedging y mejorar la higiene del modo thinking. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con un modo thinking cuyo comportamiento se ha ajustado para evitar respuestas evasivas.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de vision-lenguaje.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4, aunque no se detallan en la informacion disponible.
- Soporte multilingue mejorado mediante el delta de calibracion de lm_head y el DPO multilingue de la fase s5.
- Comportamiento "uncensored" y "abliterated": se han eliminado los mecanismos de rechazo del modelo original.
- No se documenta explicitamente soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta explicitamente soporte de agentes o multi-step reasoning nativo en la informacion disponible.

## Casos de uso

- Investigacion sobre abliteration y alineacion: el kit permite reproducir bit a bit el proceso completo de eliminacion de rechazos y alineacion DPO sobre un MoE de 35B, util para estudiar como afectan los deltas a cada componente (atencion, expertos, cabeza de salida).
- Auditori­a de seguridad y red-teaming: disponer de la cadena exacta de deltas permite aislar que fase de entrenamiento introduce cada cambio de comportamiento, facilitando analisis de robustez y sesgos.
- Despliegue de asistentes sin restricciones de rechazo en entornos controlados: la variante Unbound en GGUF o NVFP4 puede ejecutarse en llama.cpp, LM Studio u Ollama para prototipos de conversacion multi-turno donde se requiere respuesta directa.
- Procesamiento multimodal de documentos: al ser image-text-to-text, puede emplearse para extraer y razonar sobre contenido de imagenes y texto combinados en pipelines de analisis documental.
- Experimentacion con cuantizacion en hardware consumer: los builds GGUF (12-64 GB) y Basalt NVFP4 (16-32 GB en Blackwell) permiten probar un MoE de 35B en GPUs de gama alta consumer.
- Reproducibilidad de artefactos: el uso de SHA-256 y scripts de reconstruccion lo convierte en un ejemplo practico de publicacion reproducible de modelos derivados para equipos de MLOps.
- Fine-tuning posterior sobre la base Unbound: los deltas intermedios pueden servir como punto de partida para adaptaciones especificas de dominio manteniendo el comportamiento sin censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para BF16 completo: aproximadamente 96 GB o mas, segun la model card, lo que requiere multiples GPU o una GPU de 96 GB+ (por ejemplo, H100 80 GB en configuracion multi-GPU o A100 80 GB x2).
- VRAM para GGUF: entre 12 y 64 GB segun el nivel de cuantizacion, apto para llama.cpp, LM Studio, Ollama y Unsloth Desktop.
- VRAM para Basalt NVFP4: entre 16 y 32 GB o mas en GPUs NVIDIA Blackwell (sm_120).
- GPU recomendadas: H100 o A100 para BF16 con vLLM/SGLang/Transformers; RTX 4090 o superiores para GGUF cuantizado; GPUs Blackwell para el build NVFP4.
- Cabe en GPU consumer: si, en formato GGUF cuantizado o NVFP4, con requisitos de 12-64 GB segun configuracion.
- Opciones de despliegue: vLLM, SGLang, Transformers (BF16), llama.cpp, LM Studio, Ollama, Unsloth Desktop (GGUF), y runtime Blackwell para NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound (nokeep) | 35B totales / ~3B activos | no disponible | Apache-2.0 | BF16, GGUF, NVFP4 | Variante abliterated y sin censura del Qwen4 base |
| Qwen/Qwen4-35B-A3B (oficial) | 35B totales / ~3B activos | no disponible | Apache-2.0 | BF16 | Modelo base original con alineacion estandar |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | variable | variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": se han eliminado los rechazos, lo que implica riesgo elevado de generar contenido danino, ofensivo o inapropiado sin filtros. No apto para produccion orientada a usuarios finales sin capas adicionales de moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- El repositorio es un kit de reconstruccion, no un modelo listo para cargar directamente con `from_pretrained`; requiere ejecutar los scripts de reconstruccion sobre los pesos oficiales de Qwen.
- Limitacion tecnica de llama.cpp: no aplica adaptadores LoRA 3D sobre expertos MoE en tiempo de ejecucion, por lo que no es posible usar un unico fichero LoRA ligero; hay que recurrir al kit de safetensors o a los builds GGUF/NVFP4 pre-cuantizados.
- La licencia Apache-2.0 exige conservar el fichero NOTICE con la atribucion a nokeep en cualquier redistribucion o trabajo derivado (seccion 4(d)).
- No se documentan los idiomas soportados ni la longitud de contexto, lo que dificulta planificar despliegues multilingues o de contexto largo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- El modelo base Qwen4-35B-A3B debe descargarse por separado (106 GB) para poder reconstruir la version Unbound.

## Enlaces

- Repositorio LoRA / kit de reproduccion: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Modelo completo BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Build GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Build Basalt NVFP4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina del proyecto en nokeep labs: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
