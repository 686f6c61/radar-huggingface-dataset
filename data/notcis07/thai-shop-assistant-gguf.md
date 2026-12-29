# NotCis07/thai-shop-assistant-gguf

## Resumen

thai-shop-assistant-gguf es un modelo conversacional ajustado (fine-tuned) a partir de Qwen2.5-3B-Instruct y distribuido en formato GGUF para su uso con llama.cpp y Ollama. Lo publica el usuario NotCis07 en Hugging Face, sin que haya datos sobre si el ajuste se ha realizado con datos propios o sobre la composicion del dataset. El nombre y la naturaleza del fine-tune apuntan a un asistente orientado a tiendas en tailandes, pero la model card no documenta el dataset ni el idioma de entrenamiento.

El modelo parte de un transformer de Qwen2.5 de 3.085.938.688 parametros (aproximadamente 3,09 mil millones), lo que lo situa en la gama de modelos pequenos aptos para inferencia en GPU de consumo incluso en cuantizacion Q4_K_M. El repositorio ocupa 1,9 GB y contiene un unico archivo de pesos GGUF cuantizado a Q4_K_M, ademas de un Modelfile para Ollama. La licencia del modelo no esta declarada en los metadatos ni en la model card.

Su relevancia es limitada pero concreta: sirve como ejemplo de pipeline rapido de ajuste y cuantizacion con Unsloth sobre un modelo base de Qwen2.5, y como artefacto listo para desplegar en local mediante llama.cpp u Ollama. Al no haber benchmarks ni licencia declarados, no se recomienda usarlo en produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen2.5-3B-Instruct (familia Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); incluye Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen2.5-3B-Instruct, con 3.085.938.688 parametros en los pesos completos segun los metadatos del Hub. La arquitectura concreta de Qwen2.5 (dimensiones, cabezas, uso de GQA o RoPE, etc.) no se detalla en la model card; el identificador del archivo (Qwen2.5-3B-Instruct.Q4_K_M.gguf) confirma la base.

El ajuste fino y la conversion a GGUF se realizaron con Unsloth, segun indica la propia model card, que menciona un entrenamiento "2x mas rapido" con esa libreria. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO o SFT, ni sobre tecnicas como LoRA o QLoRA, aunque el flujo de Unsloth suele implicar LoRA/QLoRA. Tampoco se documenta si se aplico alguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (tag "conversational").
- Herencia esperada de las capacidades de Qwen2.5-3B-Instruct (razonamiento, codigo, matematicas, comprension multilingue), aunque no documentadas especificamente para este fine-tune.
- Uso con plantilla de chat mediante `--jinja` en llama-cli, lo que permite aplicar el chat template de Qwen2.
- Compatibilidad con endpoints compatibles con OpenAI (tag "endpoints_compatible").
- Soporte de conversaciones en tailandes segun el nombre del modelo, no verificado con documentacion.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo thinking.
- No se documenta el numero de idiomas soportados ni la calidad por idioma.

## Casos de uso

- Chat local de atencion al cliente en tiendas: el modelo se puede servir con llama.cpp u Ollama mediante el Modelfile incluido, y atender conversaciones multi-turno con la plantilla de chat Qwen2. Es adecuado por su tamano reducido (3B) que permite despliegue en una sola GPU de consumo.
- Prototipado rapido de asistentes especificos: al estar ya cuantizado en Q4_K_M (1,9 GB), se puede descargar y ejecutar con un comando (`llama-cli -hf NotCis07/thai-shop-assistant-gguf --jinja`) sin infraestructura adicional.
- Integracion en entornos offline o de baja latencia: el tamano Q4_K_M permite cargar el modelo en portatiles con GPU de 6-8 GB de VRAM, util para demos en tienda o quioscos sin conexion.
- Evaluacion de pipelines de fine-tuning con Unsloth: sirve como referencia de salida de un flujo Unsloth -> GGUF y para validar el Modelfile generado en Ollama.
- Servicio como backend compatible con OpenAI: el tag `endpoints_compatible` sugiere que puede exponerse a traves de endpoints que hablen ese protocolo, integrandose en aplicaciones existentes que ya consumen la API de OpenAI.
- Base para experimentos academicos de adaptacion de Qwen2.5 a dominios de comercio minorista en tailandes, siempre que se asuma la falta de licencia declarada y se evalue el sesgo y la calidad antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones en tailandes para este fine-tune. Tampoco se han publicado mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2-2,8 GB con cuantizacion Q4_K_M (1,9 GB de pesos mas KV cache y overhead de llama.cpp), dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o mas para Q4_K_M en contextos cortos; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 son compatibles sin problema.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650 4 GB, RTX 3050 8 GB, RTX 3060 6 GB y superiores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), cualquier servidor que consuma GGUF; vLLM y TGI no consumen GGUF directamente y requeririan los pesos originales en safetensors, que no se incluyen en este repositorio.
- Latencia y throughput estimados: no disponibles por falta de mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato publicado | Licencia | Rendimiento |
|---|---|---|---|---|---|
| thai-shop-assistant-gguf (este) | 3,09B | no disponible | GGUF Q4_K_M | no disponible | sin benchmarks |
| Qwen2.5-3B-Instruct (base) | 3,09B | 32K (segun documentacion de Qwen, no incluida en esta ficha) | safetensors, GGUF | Apache 2.0 (segun documentacion de Qwen) | benchmarks publicos en la model card original |
| Gemma 2 2B Instruct | 2,6B | 8K | safetensors, GGUF | Gemma Terms of Use | benchmarks publicos |
| Llama 3.2 3B Instruct | 3,2B | 128K | safetensors, GGUF | Llama 3.2 Community License | benchmarks publicos |

Nota: los datos de Qwen2.5-3B-Instruct, Gemma 2 2B y Llama 3.2 3B proceden de conocimiento general sobre esos modelos y no de la informacion proporcionada en esta busqueda; se incluyen como referencia de categoria. La licencia del modelo base Qwen2.5-3B-Instruct (Apache 2.0) no aparece declarada en este repositorio, lo que constituye una caveat importante.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no indica licencia, lo que impide confirmar si el uso comercial esta permitido. Al derivar de Qwen2.5-3B-Instruct, las condiciones del modelo base deberian verificarse antes de cualquier despliegue.
- Sin documentacion sobre el dataset de fine-tuning: no se puede evaluar el sesgo ni la calidad del ajuste, ni verificar que el entrenamiento sea realmente en tailandes.
- Sin benchmarks: no hay evidencia cuantitativa de mejora frente al modelo base ni de regresion en capacidades generales.
- Riesgo de alucinacion: al ser un modelo de 3B y sin evaluacion publicada, la tasa de alucinacion no esta medida; en dominios comerciales puede ser significativa.
- Contexto no documentado: aunque Qwen2.5 suele soportar ventanas largas, no se especifica el contexto soportado tras el fine-tune ni si se entreno con extension de contexto.
- Unico archivo Q4_K_M: no se ofrecen cuantizaciones alternativas (Q8, Q5, FP16), lo que limita el control de calidad frente a velocidad.
- Zero descargas y zero likes: no hay senales de adopcion ni validacion de la comunidad.
- No se documenta el uso de tool calling ni capacidades de agente en el fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/NotCis07/thai-shop-assistant-gguf
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-3B-Instruct (referencia): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Documentacion de llama.cpp (referencia, no enlazada en la busqueda): https://github.com/ggerganov/llama.cpp
