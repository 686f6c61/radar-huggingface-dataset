# Xylolabs/Qwen3.5-4B-Base-GGUF

## Resumen

Qwen3.5-4B-Base-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs para su uso con llama.cpp. El modelo original lo desarrolla el equipo Qwen (Alibaba), y esta versión concreta es una conversión de pesos a Q4_K_M junto con los proyectores multimodales (mmproj) en BF16 y Q8_0, pensada para ejecutar el modelo en hardware de consumo y estaciones de trabajo sin necesidad de GPUs de datacenter.

El modelo base es un transformer denso de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), con una ventana de contexto de 32K según la tabla de hardware de la model card. Se distribuye bajo licencia Apache 2.0 y está etiquetado para inglés y coreano, aunque la model card upstream describe Qwen3.5 como una familia con entrenamiento multimodal de fusión temprana (vision-lenguaje). Esta conversión concreta omite el codificador de visión del archivo principal, pero incluye proyectores mmproj separados para entrada multimodal.

Su relevancia práctica es doble: por un lado, permite ejecutar localmente un modelo de la generación Qwen3.5 en GPUs de 24 GB o incluso en equipos con memoria unificada, con una pérdida de calidad medida (KL de 0,013224 frente a BF16 en WikiText-2 y 94,353% de acuerdo top-1). Por otro, al ser un modelo *base* (no ajustado por instrucciones), está orientado a fine-tuning, experimentos de aprendizaje en contexto y desarrollo de investigación, no a interacción directa en producción sin ajuste previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5, con soporte multimodal mediante proyectores separados) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | Q4_K_M (pesos principales); mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base es un transformer denso de unos 4,2 mil millones de parámetros. La model card upstream describe Qwen3.5 como una familia con "unified vision-language foundation" basada en entrenamiento de fusión temprana sobre tokens multimodales, aunque la información proporcionada se interrumpe antes de detallar el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF/DPO. Los tokens de control `<|im_start|>` y `<|im_end|>` fueron entrenados para permitir PEFT tipo LoRA con la plantilla de chat oficial, lo que reduce la necesidad de reentrenar embeddings dada la amplitud del vocabulario de Qwen3.5.

Esta publicación de Xylolabs no reentrena el modelo: convierte los pesos a GGUF y los cuantiza. La versión Q4_K_M (2,644 GB) se actualizó el 6 de diciembre de 2026 usando una técnica descrita como "Full-Hessian Block-OBS + Intra-Block GPTQ", que combina optimización de bloques con información de segundo orden y cuantización post-entrenamiento por bloques. La model card indica que el codificador de visión se omite del archivo principal, pero se ofrecen proyectores multimodales separados para usar con `llama-mtmd-cli`.

## Capacidades

- Generación de texto autoregresiva (modelo base, sin ajuste por instrucciones).
- Continuación de texto a partir de un prefijo, según el flujo documentado con `llama-completion -no-cnv`.
- Entrada multimodal (imagen + texto) mediante los archivos mmproj BF16 o Q8_0 y `llama-mtmd-cli`.
- Capacidad de fine-tuning y PEFT tipo LoRA gracias a los tokens de control preentrenados.
- Aprendizaje en contexto para experimentos de investigación.
- Soporte de inglés y coreano según las etiquetas del modelo.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; al ser un modelo base, no se documenta este uso.

## Casos de uso

- Fine-tuning supervisado sobre dominio propio: al ser un modelo base de 4,2B con licencia Apache 2.0, se puede ajustar con SFT o LoRA para tareas específicas (clasificación, extracción, generación de informes) sin restricciones de uso comercial, y desplegar después la versión cuantizada en local.
- Experimentos de aprendizaje en contexto: la ventana de 32K permite introducir ejemplos largos o documentación extensa en el prompt para estudiar el comportamiento del modelo sin reentrenar, adecuado para investigación académica.
- Generación de texto asistida en local: con el GGUF Q4_K_M de 2,6 GB cabe en una RTX 4090 o incluso en GPUs de 8-12 GB, lo que permite continuaciones de texto y prototipos de escritura sin conexión a la nube.
- Procesamiento de documentos con imagen: usando los proyectores mmproj con `llama-mtmd-cli`, se puede pasar una imagen junto a texto para tareas de descripción o extracción, útil en prototipos de digitalización de documentos.
- Base para modelos especializados en coreano e inglés: las etiquetas de idioma permiten usarlo como punto de partida para ajustes bilingües en atención al cliente o generación de contenido en esos mercados.
- Evaluación de técnicas de cuantización: la model card publica métricas de KL y acuerdo top-1 frente a BF16, por lo que el repositorio sirve como referencia para comparar pipelines de cuantización (Block-OBS, GPTQ) en modelos de ~4B.
- Despliegue en estaciones de trabajo con memoria unificada: la tabla de hardware documenta ejecución en Mac Studio M5 Max/Ultra, DGX Spark y GPUs de 24-288 GB con contexto de 32K, lo que facilita entornos de desarrollo sin clúster.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a los pesos BF16 del propio modelo, medidas con WikiText-2 en llama.cpp:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 2,644 GB | 0,013224 | 94,353% | 0,014679 | 93,912% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 2,6 GB para los pesos Q4_K_M; hay que sumar la memoria del contexto KV, que crece con los 32K tokens de ventana.
- Para entrada multimodal, añadir 0,676 GB (mmproj BF16) o 0,367 GB (mmproj Q8_0).
- GPUs recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí; con 2,6 GB de pesos es viable en tarjetas de 8-12 GB, aunque la model card solo documenta configuraciones desde 24 GB para contexto de 32K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256/512 GB).
- Despliegue: llama.cpp (build concreto enlazado en la model card o posterior), con `llama-completion` para texto y `llama-mtmd-cli` para multimodal. No se documentan vLLM, TGI u Ollama para esta conversión GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-GGUF | 4,2B | 32K | Apache 2.0 | GGUF Q4_K_M | Cuantización de Qwen3.5-4B-Base con mmproj separado |
| Qwen/Qwen3.5-4B-Base | 4,2B | no disponible | Apache 2.0 | safetensors (Transformers) | Modelo original, compatible con Transformers, vLLM y SGLang |
| Otras cuantizaciones GGUF de Qwen3.5-4B-Base | 4,2B | no disponible | Apache 2.0 | GGUF | La model card menciona comparaciones con "rivals" en BENCHMARKS.md, sin detallar cifras en la información disponible |

No se dispone de datos de benchmarks de capacidad que permitan comparar rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es un modelo *base*: no está ajustado por instrucciones, por lo que no debe usarse para interacción directa en producción sin fine-tuning o plantilla de chat adecuada.
- La model card indica explícitamente que los usos previstos son fine-tuning, aprendizaje en contexto e investigación, no interacción directa.
- Idiomas limitados a inglés y coreano según las etiquetas; el rendimiento en castellano no está documentado.
- El codificador de visión se omite del archivo GGUF principal; la multimodalidad requiere cargar los mmproj por separado.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información proporcionada; al ser un modelo base, estos riesgos no están mitigados por alineamiento.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y citar la release original de Qwen3.5-4B-Base.
- Requiere un build específico de llama.cpp (enlazado en la model card) o posterior; versiones anteriores pueden no cargar correctamente los pesos.
- La cuantización Q4_K_M introduce una pérdida medible (KL 0,013224 en WikiText-2); para tareas sensibles a la fidelidad conviene evaluar el impacto en el dominio concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Model card upstream (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
