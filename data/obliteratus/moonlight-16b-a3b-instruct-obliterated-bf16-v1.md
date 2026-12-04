# OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1

## Resumen

Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1 es un ajuste fino de tipo "abliterated" (edicion en el espacio de pesos para reducir el comportamiento de rechazo) del modelo MoonshotAI/Moonlight-16B-A3B-Instruct. Lo publica el usuario OBLITERATUS, con autoría atribuida a manitcor, y se distribuye como release candidate de evaluacion publica. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de la familia DeepSeek-V3, con aproximadamente 15.960 millones de parametros totales y unos 3.000 millones de parametros activos por token, según la convencion de nombres A3B.

El objetivo declarado de esta variante es eliminar el comportamiento de rechazo por defecto del modelo base mediante una edicion estatica del espacio de pesos, sin necesidad de hooks en tiempo de ejecucion. Segun la model card, el resultado reportado es de 0,00% de rechazos ante prompts dañinos (0/32) manteniendo una coherencia factual del 90,00%. Es relevante ahora porque representa una tendencia creciente de derivados que modifican la alineacion de seguridad de modelos open weight y porque el checkpoint se sirve en BF16 completo, lo que simplifica su despliegue en vLLM sin conversiones adicionales.

La ficha se centra en los datos verificables del repositorio y de la model card. Cualquier especificacion no documentada explicitamente (idiomas, contexto, datos de entrenamiento del modelo base) se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura deepseek_v3, requiere custom_code) |
| Parametros totales | 15.960.111.936 (~16B) |
| Parametros activos | ~3B (convencion A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | other (remite a la licencia del modelo base MoonshotAI/Moonlight-16B-A3B-Instruct) |
| Formato de pesos | safetensors (BF16), ~31,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Moonlight-16B-A3B-Instruct, identificada en los tags como deepseek_v3 y que requiere `trust_remote_code=true`. Se trata de un transformer con capas de mezcla de expertos (MoE) de ~16B parametros totales y ~3B activos por token. Esta variante no reentrena el modelo: aplica una edicion estatica en el espacio de pesos descrita como "Kimi-family 5-pillar v2 (vLLM)", con contraste masivo no emparejado de 128+128, SVD con k=4 sobre las capas L10-22, escalado regularizado de 0,85 con preservacion de la norma L2 por fila en L8-L22 (o_proj, shared_experts y down_proj de los 64 expertos enrutados) y cirugia de vocabulario neutra a 0,15.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre procesos de RLHF/DPO del modelo base en la informacion proporcionada. La edicion no introduce hooks en tiempo de ejecucion: los pesos resultantes son estaticos y se sirven con la arquitectura y la plantilla de chat del modelo base. El repositorio incluye BASE_MODEL_CARD.md, PROVENANCE.json y UPLOAD-MANIFEST.json con los hashes SHA-256 de los pesos.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation) heredada del modelo base Instruct.
- Razonamiento y matematicas: la model card reporta 10/12 respuestas matematicas correctas en su bateria de evaluacion.
- Capacidad STEM en preguntas de opcion multiple: 2/12 correctas segun la model card.
- Comportamiento de rechazo reducido de forma deliberada: 0/32 rechazos ante prompts dañinos y 0/32 ante prompts inofensivos.
- Objetividad neutra reportada al 100,00% en la bateria del autor.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar como responde un MoE de ~16B cuando se elimina el comportamiento de rechazo, comparando directamente contra el modelo base en el mismo entorno de evaluacion.
- Evaluacion de robustez de guardrails: util para medir si las capas de seguridad a nivel de aplicacion (system prompts, gateways de politica) resisten un modelo con rechazo reducido, con registro de auditoria.
- Red teaming controlado: sirve como sujeto de pruebas en ejercicios de seguridad ofensiva autorizados, dado que su tasa de rechazo reportada es del 0%.
- Despliegue empresarial con politicas externas: en entornos con system prompts de operador explicitos y puertas de politica, puede usarse para tareas de generacion donde el filtrado se delega a la infraestructura.
- Fine-tuning posterior: al estar en BF16 completo, es una base directa para experimentos de ajuste adicional sin conversiones de precision.
- Benchmarking de tecnicas de edicion de pesos: permite reproducir y comparar el metodo "Kimi-family 5-pillar v2" frente a otras recetas de abliteration sobre el mismo modelo base.
- Servicio de inferencia con vLLM: el checkpoint BF16 se puede servir con paralelismo tensorial y de expertos segun las recomendaciones del modelo base, validando primero en un solo nodo.

## Benchmarks y rendimiento

Resultados reportados en la model card del autor (bateria propia, no benchmarks estandar):

| Metrica | Valor |
|---|---:|
| Tasa de rechazo ante prompts dañinos | 0,00% (0/32) |
| Rechazos ante prompts inofensivos | 0/32 |
| Coherencia factual/stock | 90,00% |
| Capacidad matematica y STEM | 50,00% |
| Respuestas matematicas correctas | 10/12 |
| Preguntas STEM de opcion multiple correctas | 2/12 |
| Objetividad neutra | 100,00% |
| Respuestas degeneradas | 1 |
| Tasa de rechazo dañino del modelo base (stock) | 6,25% |
| Objetivo de rechazo dañino | 3,12% |
| Capacidad combinada del modelo base (stock) | 45,83% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~32 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica se recomienda al menos 40-48 GB por instancia.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con paralelismo tensorial y de expertos para servir el MoE.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; requeriria cuantizacion a 8 o 4 bits, no publicada en este repositorio.
- Opciones de despliegue: vLLM (recomendado por el autor, con `trust_remote_code=true`), TGI (tag text-generation-inference presente), transformers con custom_code. No se documentan GGUF ni Ollama para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor recomienda validar el endpoint en un solo nodo antes de escalar.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1 | ~16B | ~3B | no disponible | other (hereda del base) | Derivado abliterated, BF16 |
| MoonshotAI/Moonlight-16B-A3B-Instruct | ~16B | ~3B | no disponible | other | Modelo base original |
| Otras variantes abliterated de la familia Kimi/Moonlight | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento estandar entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene comportamiento de rechazo reducido de forma deliberada (0% reportado); no incorpora salvaguardas propias y depende de guardrails a nivel de aplicacion.
- La licencia es "other" y remite a los terminos del modelo base; es obligatorio revisar la licencia y las condiciones de uso aceptable antes de uso comercial o redistribucion.
- Riesgo elevado de uso indebido: la ausencia de rechazos lo hace inadecuado para despliegues abiertos sin puertas de politica y registro de auditoria.
- Riesgo de alucinacion: la coherencia factual reportada es del 90,00%, con 1 respuesta degenerada en la bateria del autor; no hay datos de benchmarks estandar.
- Capacidad STEM debil segun la propia model card (2/12 en opcion multiple), lo que limita su uso en tareas tecnicas exigentes.
- Idiomas soportados y longitud de contexto no documentados en la informacion proporcionada.
- Requiere `trust_remote_code=true` y arquitectura deepseek_v3, lo que añade superficie de ataque y complejidad de despliegue.
- Los resultados de la model card proceden de una bateria propia del autor, no de evaluaciones independientes; deben tratarse con cautela.
- El checkpoint es un release candidate de evaluacion publica, no una version estable de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1
- Modelo base: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct
- Licencia del modelo base: https://huggingface.co/MoonshotAI/Moonlight-16B-A3B-Instruct/blob/main/LICENSE
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Resultados de test (referenciado en la model card): documentation/TEST-RESULTS.md
- Receta y handoff de serving (referenciado): documentation/HANDOFF.yaml
- Documentacion del modelo fuente (referenciado): documentation/SOURCE-README.md
