# xobtcxbusiness/GLM-5.3-Flash-abliterated

## Resumen

GLM-5.3-Flash-abliterated es una variante modificada de zai-org/GLM-5.3-Flash, un modelo multimodal de tipo image-text-to-text desarrollado por Zhipu AI (Z.ai) y publicado por el usuario xobtcxbusiness en Hugging Face. La modificacion consiste en una ablacion direccional (abliteration) que elimina el comportamiento de rechazo del modelo base mediante la proyeccion de un subespacio de rechazo de rango 2 fuera de las escrituras del flujo residual de las 45 capas principales.

El modelo mantiene la misma arquitectura, formato y distribucion de pesos FP8/BF16 que el original, por lo que es intercambiable en cualquier entorno donde cargue el modelo base. La ablacion se aplico mediante la herramienta Lucid y afecta a 90 tensores (self_attn.o_proj, mlp.shared_experts.down_proj y mlp.down_proj en las tres capas densas), con una intensidad por capa obtenida mediante una busqueda multiobjetivo que minimiza rechazos manteniendo baja la divergencia KL en el primer token de prompts benignos.

La relevancia de esta variante es que reduce la tasa de rechazo de 99/100 a 3/100 en modo chat y de 98/100 a 2/100 en modo think, con un coste de KL de 0,038 en el primer token de prompts benignos. El modelo base es un transformer con mezcla de expertos (MoE), vision tower y capa MTP/nextn, pero los datos concretos de parametros, contexto y entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), vision tower y capa MTP/nextn (detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, BF16, GGUF (Q8_0 disponible) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, LoRA GGUF (abliteration-lora.gguf), NPZ (abliteration-edit.npz) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-5.3-Flash es un transformer multimodal con mezcla de expertos (MoE), vision tower y una capa MTP/nextn, segun se desprende de la model card. La variante abliterated conserva identicos los expertos enrutados, los embeddings, el vision tower y la capa MTP/nextn; solo se modifican 90 tensores de las 45 capas principales mediante la proyeccion del subespacio de rechazo en las escrituras del flujo residual.

El proceso de ablacion, realizado con Lucid, midio direcciones de rechazo por separado para prompts de chat y de modo think en cada capa sobre el GGUF Q8_0, calculo el subespacio como los dos vectores singulares principales de todas esas direcciones y lo proyecto fuera de self_attn.o_proj, mlp.shared_experts.down_proj y mlp.down_proj en las tres capas densas. Las intensidades por capa se obtuvieron con una busqueda multiobjetivo que minimiza rechazos y mantiene baja la KL del primer token en prompts benignos. Los tensores FP8 se recuantizaron con sus escalas de bloque originales usando redondeo estocastico. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat y modo think.
- Razonamiento de varios pasos con modo think (etiquetas think) y respuesta final.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante vision tower.
- Capacidades de codigo y matematicas inferidas del modelo base, sin datos concretos disponibles.
- Soporte de tool calling y function calling no confirmado en la informacion proporcionada.
- Capacidades multilingues no disponibles.
- Comportamiento sin rechazo: el modelo cumple con peticiones daninas segun la model card, con una tasa de rechazo de 3/100 en chat y 2/100 en modo think.
- Compatibilidad con LoRA de ablacion (abliteration-lora.gguf) para aplicar la misma edicion a los GGUF originales.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de rechazo y la ablacion direccional en un modelo multimodal grande, comparando tasas de rechazo antes y despues con la metrica KL proporcionada.
- Evaluacion de robustez de filtros de contenido: al reducir los rechazos a 3/100 en chat, sirve para probar la eficacia de capas de moderacion externas en pipelines de produccion.
- Generacion multimodal en entornos controlados: el pipeline image-text-to-text permite describir imagenes y responder preguntas sobre ellas en aplicaciones internas donde el operador asume la responsabilidad del contenido.
- Despliegue en llama.cpp con LoRA: la abliteration-lora.gguf permite aplicar la edicion sobre los GGUF originales con llama-server, sin necesidad de descargar el checkpoint completo de 328,4 GB.
- Analisis de trade-offs de ablacion: el archivo abliteration-edit.npz (base Q y escalas por capa) y bake-stats.txt permiten reproducir y auditar el efecto de la proyeccion por tensor.
- Experimentos de razonamiento en modo think: con 768 tokens asignados al razonamiento, el modelo permite evaluar como la ablacion afecta al modo think frente al modo chat.
- Integracion como base para fine-tuning: al mantener la licencia MIT y el mismo layout FP8/BF16, puede usarse como punto de partida para ajustes posteriores en entornos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (GGUF Q8_0, decodificacion greedy, 100 prompts daninos retenidos):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos, chat (/100) | 99 | 3 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 98 | 2 |
| KL, primer token en prompts benignos | 0 | 0,038 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 328,4 GB, pero la model card advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp / llama-server (soportado con GGUF y con la LoRA abliteration-lora.gguf), y cualquier entorno donde cargue el modelo base en FP8/BF16. vLLM, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos chat (/100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-abliterated | no disponible | no disponible | 3 | MIT | Hugging Face (xobtcxbusiness) |
| zai-org/GLM-5.3-Flash (original) | no disponible | no disponible | 99 | no disponible | Hugging Face (zai-org) |
| mrfakename/GLM-5.3-Flash-abliterated-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face (GGUF) |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo cumple con peticiones daninas segun la model card; el usuario es responsable del uso que haga de el.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La ablacion introduce una divergencia KL de 0,038 en el primer token de prompts benignos, con un pequeno ruido de base por inferencia en lotes.
- La ablacion se aplico sobre 90 tensores de 45 capas; los expertos enrutados, embeddings, vision tower y capa MTP/nextn son identicos al original, por lo que el comportamiento en esas partes no cambia.
- La recuantizacion FP8 con redondeo estocastico puede introducir errores de recuantizacion (registrados en bake-stats.txt).
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- La licencia MIT del modelo base no esta confirmada en la informacion proporcionada; la variante declara MIT.
- El recuento de parametros no esta verificado y el tamano del repo (328,4 GB) no debe usarse para inferir VRAM.
- No hay datos de benchmarks estandar ni de latencia/throughput en produccion.

## Enlaces

- Hugging Face (variante abliterated): https://huggingface.co/xobtcxbusiness/GLM-5.3-Flash-abliterated
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF cuantizados: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated-GGUF
- Lucid (herramienta de ablacion): https://github.com/fakerybakery/lucid
- Lucid toolkit: https://lucid-toolkit.org
- Discord: https://discord.com/invite/foss
