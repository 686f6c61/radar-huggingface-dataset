# nsayyed91/arabic-chef-pro-3b-GGUF

## Resumen

`arabic-chef-pro-3b-GGUF` es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, publicado por el usuario nsayyed91 y distribuido en formato GGUF para su ejecución con llama.cpp y Ollama. El modelo tiene 3.085.938.688 parámetros totales (aproximadamente 3,09 B) y su nombre sugiere una especialización en contenido culinario en árabe, aunque la model card no documenta de forma explícita ni el dominio de entrenamiento ni los datos utilizados.

El ajuste fino y la conversión a GGUF se realizaron con Unsloth, una librería de entrenamiento optimizada que reduce el uso de memoria y acelera el fine-tuning. El repositorio ocupa 1,9 GB e incluye un único archivo cuantizado en Q4_K_M, además de un Modelfile para Ollama. No se publican datos sobre licencia, idiomas soportados, longitud de contexto, dataset de entrenamiento ni resultados de benchmarks.

Su relevancia es limitada pero práctica: se trata de un modelo pequeño (3 B) ejecutable en hardware de consumo, orientado a conversación, y disponible vía `llama-cli` y Ollama con una sola línea de comandos. Para evaluar su idoneidad en producción sería necesario verificar la licencia del modelo base (Qwen2.5-3B-Instruct) y validar empíricamente su calidad en árabe y en tareas culinarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, según tags del repositorio) |
| Parametros totales | 3.085.938.688 (≈ 3,09 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | No disponibles (el nombre sugiere árabe; el modelo base Qwen2.5 soporta múltiples idiomas) |
| Licencia | No disponible en la model card (el modelo base Qwen2.5-3B-Instruct se distribuye bajo licencia Apache 2.0, pero no se confirma para este derivado) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Qwen2.5-3B-Instruct, un transformer decoder-only con 3,09 B de parámetros. El repositorio etiqueta el modelo con `qwen2`, `gguf`, `llama.cpp`, `llama-cpp` y `unsloth`, lo que confirma la familia arquitectónica y el pipeline de conversión. El fine-tuning y la exportación a GGUF se realizaron con Unsloth, que según la model card permitió un entrenamiento "2x más rápido".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del ajuste. Tampoco se documenta si el fine-tuning fue completo o mediante LoRA/QLoRA, aunque el uso de Unsloth es compatible con ambos enfoques. La única cuantización publicada es Q4_K_M, una cuantización de 4 bits con mezcla de precisión que prioriza el equilibrio entre tamaño y calidad.

## Capacidades

- Generación de texto conversacional en formato chat, según el tag `conversational` y el uso de `--jinja` para aplicar la plantilla de chat.
- Razonamiento y código heredados del modelo base Qwen2.5-3B-Instruct (no verificados en este derivado).
- Soporte de plantilla Jinja para chat (`llama-cli --jinja`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües del modelo base Qwen2.5 (no confirmadas para este ajuste).
- No se documentan tool calling, function calling, modo thinking, visión ni audio en la información disponible.

## Casos de uso

- Asistente culinario en árabe: el nombre del modelo (`arabic-chef-pro`) sugiere un ajuste orientado a recetas y conversación gastronómica; podría desplegarse como chatbot de recetas en árabe, aunque la calidad real no está verificada.
- Despliegue local en hardware de consumo: con 3 B de parámetros en Q4_K_M (1,9 GB de repositorio), cabe en GPU de gama media y en CPU, lo que permite ejecutarlo en portátiles o mini-PC sin GPU dedicada mediante Ollama o llama.cpp.
- Prototipado rápido de chatbots: el Modelfile de Ollama incluido permite levantar un endpoint conversacional en minutos para pruebas internas.
- Aplicaciones offline o con requisitos de privacidad: al ejecutarse localmente con llama.cpp, no requiere enviar datos a servicios externos, adecuado para entornos con datos sensibles.
- Evaluación comparativa de fine-tunes: útil como caso de estudio de un pipeline Unsloth → GGUF para equipos que quieran replicar el flujo con sus propios datos.
- Integración en pipelines de inferencia ligera: compatible con `llama-cli` y `llama-mtmd-cli` según la model card, lo que facilita su inclusión en scripts y automatizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-2,5 GB con la cuantización Q4_K_M publicada (1,9 GB de pesos más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque el modelo está claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf nsayyed91/arabic-chef-pro-3b-GGUF --jinja`), Ollama (Modelfile incluido), y presumiblemente cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio, Jan). No se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| arabic-chef-pro-3b-GGUF | 3,09 B | No disponible | No disponible | GGUF (Q4_K_M) | Fine-tune de Qwen2.5-3B-Instruct con Unsloth |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (según documentación pública del base) | Apache 2.0 | Safetensors, GGUF | Modelo base oficial; referencia para comparar calidad |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens (según documentación pública) | Llama 3.2 Community License | Safetensors, GGUF | Alternativa de tamaño similar con contexto amplio |
| Gemma 2 2B | 2,6 B | 8.192 tokens (según documentación pública) | Gemma Terms of Use | Safetensors, GGUF | Alternativa más pequeña, ejecutable en hardware muy limitado |

La comparativa se basa en datos públicos de los modelos de referencia; para este derivado no hay benchmarks que permitan afirmar si el fine-tuning mejora o degrada el rendimiento del base.

## Limitaciones y advertencias

- Licencia no especificada en la model card: antes de uso comercial es imprescindible verificar la licencia aplicable, presumiblemente heredada de Qwen2.5-3B-Instruct (Apache 2.0), pero no confirmada por el autor.
- Sin benchmarks ni evaluación publicada: no hay evidencia de que el ajuste mejore el rendimiento del modelo base en árabe o en tareas culinarias.
- Sin documentación del dataset de entrenamiento: se desconoce la composición, el volumen y la posible presencia de sesgos o datos contaminados.
- Contexto no documentado: se desconoce si el fine-tuning modificó la ventana de contexto del base.
- Riesgo de alucinación: como todo modelo de 3 B, es propenso a generar información incorrecta, especialmente en dominios especializados como recetas o ingredientes.
- Idiomas no declarados: aunque el nombre sugiere árabe, no hay confirmación oficial del soporte multilingüe del derivado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.
- Una sola cuantización (Q4_K_M): no se ofrecen variantes Q5, Q8 o Q2 para ajustar el equilibrio calidad/tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/nsayyed91/arabic-chef-pro-3b-GGUF
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Modelo base de referencia (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct (no enlazado en la model card, incluido como referencia del base)
