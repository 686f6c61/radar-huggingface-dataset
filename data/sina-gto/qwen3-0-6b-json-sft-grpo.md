# sina-gto/Qwen3-0.6B-JSON-SFT-GRPO

## Resumen

Qwen3-0.6B-JSON-SFT-GRPO es un ajuste fino (fine-tuning) del modelo Qwen3-0.6B, publicado por el usuario sina-gto en Hugging Face. Se trata de un modelo de generacion de texto de 596 millones de parametros, derivado en dos etapas: primero un SFT (supervised fine-tuning) sobre Qwen3-0.6B para tareas de generacion de JSON (NotoriousH2/Qwen3-0.6B-JSON-SFT) y, posteriormente, un entrenamiento con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo.

El modelo esta pensado para generar salidas estructuradas en formato JSON, un caso de uso frecuente en pipelines de extraccion de datos, function calling y automatizacion de agentes. Su tamano reducido (0.6B) permite ejecutarlo en hardware muy modesto, incluso en CPU o GPUs de consumo, lo que lo hace interesante para entornos con restricciones de recursos.

La relevancia actual radica en la combinacion de un modelo base moderno de la familia Qwen3 con tecnicas de RL (GRPO) aplicadas a una tarea concreta (JSON), un patron cada vez mas comun para especializar modelos pequenos en tareas verificables. El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 596.049.920 (~0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-0.6B, un transformer decoder-only de la familia Qwen3 de Alibaba. Sobre ese modelo base se aplico un ajuste fino supervisado (SFT) orientado a generacion de JSON, dando lugar al checkpoint NotoriousH2/Qwen3-0.6B-JSON-SFT. Posteriormente, sina-gto aplico GRPO (Group Relative Policy Optimization), una variante de RLHF/RL que optimiza la politica del modelo comparando grupos de respuestas generadas, sin necesidad de un modelo critico separado.

El entrenamiento se realizo con Unsloth (que acelera el fine-tuning) y la libreria TRL de Hugging Face. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros utilizados. La model card es minima y no detalla innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto en ingles.
- Generacion de salidas estructuradas en formato JSON (objetivo principal del ajuste).
- Razonamiento basico y respuesta conversacional (heredado del modelo base Qwen3).
- Soporte de tool calling / function calling: no confirmado explicitamente en la model card, aunque el ajuste a JSON sugiere compatibilidad con formatos estructurados.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos estructurados: el modelo puede convertir texto libre en JSON valido, util para pipelines de scraping, parsing de documentos o normalizacion de datos.
- Function calling en agentes ligeros: gracias a su ajuste a JSON, puede generar argumentos estructurados para invocar herramientas en flujos de automatizacion.
- Clasificacion y etiquetado: genera respuestas JSON con categorias o etiquetas, adecuado para tareas de moderacion o enrutamiento.
- Prototipado rapido en entornos sin GPU: su tamano (0.6B) permite ejecutarlo en CPU o GPUs de consumo, ideal para pruebas de concepto y desarrollo local.
- Generacion de respuestas de API simuladas: util para construir mocks o servicios de prueba que devuelven JSON.
- Educacion e investigacion: modelo pequeno para experimentar con tecnicas de RL (GRPO) y fine-tuning con Unsloth/TRL sin grandes recursos.
- Relleno de formularios y validacion: puede generar campos estructurados a partir de entradas de usuario en aplicaciones de back-office.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.2-2.5 GB en precision fp16/bf16 (el repo ocupa 1.2 GB); en cuantizacion 4-bit puede bajar a ~0.5-1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4060, T4, etc.). Tambien es viable en A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluso integradas con suficiente memoria).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp/Ollama (previa conversion a GGUF), Unsloth para fine-tuning.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-0.6B-JSON-SFT-GRPO | ~0.6B | No disponible | Apache 2.0 | Ajuste a JSON con GRPO |
| Qwen3-0.6B (base) | ~0.6B | No disponible | Apache 2.0 | Modelo base sin ajuste a JSON |
| NotoriousH2/Qwen3-0.6B-JSON-SFT | ~0.6B | No disponible | No disponible | Ajuste SFT a JSON previo |
| Qwen2.5-0.5B | ~0.5B | 32K (segun documentacion publica de Qwen2.5) | Apache 2.0 | Alternativa de tamano similar |

Nota: los datos de contexto de Qwen2.5-0.5B provienen de documentacion publica general; para el modelo de esta ficha no se dispone de ese dato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo de 0.6B; especialmente relevante en tareas de extraccion donde se espera precision.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.
- Caveats para produccion: la model card es minima (sin datos de entrenamiento, benchmarks ni evaluacion); el modelo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad. No se recomienda su uso en produccion sin evaluacion propia.
- El ajuste a JSON no garantiza que la salida sea siempre JSON valido; se recomienda validacion y reintentos en pipelines.

## Enlaces

- Hugging Face: https://huggingface.co/sina-gto/Qwen3-0.6B-JSON-SFT-GRPO
- Modelo base del ajuste: https://huggingface.co/NotoriousH2/Qwen3-0.6B-JSON-SFT
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Qwen3 (familia base): https://huggingface.co/Qwen/Qwen3-0.6B
