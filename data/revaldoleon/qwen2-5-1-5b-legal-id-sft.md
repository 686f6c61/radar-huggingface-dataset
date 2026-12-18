# revaldoleon/qwen2.5-1.5b-legal-id-sft

## Resumen

`revaldoleon/qwen2.5-1.5b-legal-id-sft` es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario revaldoleon en Hugging Face. El nombre sugiere un fine-tuning orientado al ambito legal en indonesio ("legal-id"), aunque la model card no documenta ni el dataset ni la tarea concreta. El modelo se entreno con Unsloth y la libreria TRL de Hugging Face, partiendo de la version cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`).

Se trata de un modelo pequeno (1.543.714.304 parametros, ~1,5B) de la familia Qwen2, con arquitectura transformer decoder-only y ventana de contexto de 32.768 tokens heredada de Qwen2.5. Su relevancia es limitada: tiene 0 descargas y 0 likes, no incluye datos de entrenamiento, benchmarks ni evaluacion, y la licencia Apache 2.0 permite uso comercial sin restricciones. Es util como ejemplo de pipeline de SFT con Unsloth, pero no como modelo de produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (el modelo base se entreno desde una version bnb-4bit; los pesos publicados son safetensors en precision completa) |
| Idiomas soportados | Ingles (segun metadatos del Hub); el nombre sugiere indonesio, pero no esta declarado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado (SFT) sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, RoPE y normalizacion RMSNorm, propio de la familia Qwen2. El punto de partida fue la variante cuantizada en 4 bits de Unsloth (`unsloth-bnb-4bit`), lo que indica que el entrenamiento se realizo con QLoRA o LoRA sobre pesos cuantizados, aunque la model card no especifica el metodo exacto ni si los adaptadores se fusionaron.

No se dispone de informacion sobre el dataset de entrenamiento: numero de tokens, composicion, dominio (el sufijo "legal-id" sugiere textos legales en indonesio, pero no hay confirmacion), ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica mas alla del uso de Unsloth para acelerar el entrenamiento (la model card afirma "2x faster"). La ausencia de estos datos impide evaluar la calidad del ajuste.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational` en el Hub).
- Razonamiento basico y respuesta a instrucciones heredadas de Qwen2.5-1.5B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas tras el SFT).
- Soporte de tool calling y function calling: no confirmado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero el fine-tuning podria haberlo degradado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: el Hub declara solo ingles; el nombre sugiere indonesio, pero no hay evidencia documentada.
- Modo "thinking": no disponible (Qwen2.5 no lo incorpora; es propio de Qwen3).
- Vision y audio: no disponibles.

## Casos de uso

- Prototipado de asistentes legales en indonesio: si el fine-tuning realmente se realizo sobre corpus legal indonesio (no confirmado), el modelo podria usarse para responder consultas basicas sobre normativa, siempre con revision humana y validacion contra fuentes oficiales.
- Experimentacion con pipelines de SFT: sirve como referencia para reproducir un flujo de ajuste fino con Unsloth y TRL sobre un modelo de 1,5B, util en entornos con recursos limitados.
- Clasificacion y extraccion de informacion en documentos: con 32.768 tokens de contexto, puede procesar contratos o expedientes de longitud media para tareas de resumen o extraccion de clausulas, aunque la calidad no esta evaluada.
- Generacion de borradores en atencion al cliente: para dominios acotados y con supervision humana, un modelo de 1,5B permite despliegue en CPU o GPU consumer con latencia baja.
- Educacion y formacion: como base para demos de fine-tuning en cursos o talleres, dado su tamano reducido y licencia permisiva.
- Investigacion sobre transferencia de idioma: util para estudiar como un SFT en un idioma no declarado (indonesio) afecta a las capacidades del modelo base en ingles.
- Despliegue en entornos con restricciones de VRAM: al caber en 4-8 GB de VRAM cuantizado, puede ejecutarse en portatiles o GPUs de gama media para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3-4 GB en FP16/BF16 (1,5B parametros), ~1-1,5 GB en cuantizacion 4 bits (GGUF Q4_K_M o similar).
- GPU recomendadas: cualquier GPU con >=4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4); para cuantizacion 4 bits basta una GPU integrada o CPU con 8 GB de RAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; tambien en CPU via llama.cpp.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag en el Hub), vLLM, llama.cpp, Ollama (previa conversion a GGUF), Unsloth para reentrenamiento.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,5B en una RTX 4090 se espera del orden de decenas de tokens por segundo en FP16, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| revaldoleon/qwen2.5-1.5b-legal-id-sft | 1,5B | 32.768 (heredado) | Apache 2.0 | Hugging Face, 0 descargas | SFT no documentado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, evaluado y mantenido |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 | Hugging Face | Mayor capacidad, ~2x VRAM |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Hugging Face | Contexto mayor, licencia con restricciones |

## Limitaciones y advertencias

- Modelo sin evaluacion: no hay benchmarks, ni datos de entrenamiento, ni ejemplos de uso; no se recomienda para produccion sin validacion exhaustiva.
- Riesgo de alucinacion: al ser un modelo de 1,5B con SFT no documentado, la probabilidad de respuestas incorrectas en dominios especializados (legal) es alta.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct.
- Idioma: el Hub declara solo ingles; el sufijo "id" sugiere indonesio, pero el soporte real no esta verificado. El espanol no esta declarado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion sin condiciones relevantes, pero el autor no ofrece garantias.
- Caveat de entrenamiento: el punto de partida fue una version cuantizada en 4 bits; si los adaptadores se fusionaron sobre esos pesos, la calidad puede diferir de un SFT sobre el modelo en precision completa.
- Repositorio sin mantenimiento aparente: creado y actualizado el mismo dia, 0 descargas y 0 likes; no hay evidencia de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/revaldoleon/qwen2.5-1.5b-legal-id-sft
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Qwen2.5 (modelo original): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
