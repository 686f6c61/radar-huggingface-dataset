# Vishva007/Qwen3.5-4B-W4A16-AutoRound

## Resumen

Qwen3.5-4B-W4A16-AutoRound es una version cuantizada a 4 bits del modelo Qwen/Qwen3.5-4B, desarrollada por el usuario Vishva007 (la model card menciona OpenTensorLab) mediante la tecnica AutoRound de Intel, basada en descenso de gradiente sobre el signo y disenada para retener la precision del modelo original en entornos de produccion. La cuantizacion es de tipo W4A16: los pesos se almacenan en enteros de 4 bits mientras que las activaciones permanecen en FP16, lo que reduce aproximadamente un 50 % la memoria frente al modelo base en FP16.

El modelo base Qwen3.5-4B pertenece a la familia Qwen3.5 y esta orientado a tareas multimodales de imagen a texto (pipeline image-text-to-text), con capacidad declarada de prediccion multi-token (MTP) que habilita decodificacion especulativa. La ficha tecnica oficial del modelo base no esta incluida en la informacion disponible, por lo que los detalles de arquitectura, contexto y composicion del entrenamiento se marcan como no disponibles cuando no constan.

La relevancia de esta publicacion radica en que permite desplegar un modelo de 4B con vision en GPUs de gama media o consumer, manteniendo un formato de pesos compatible con vLLM, SGLang y AutoGPTQ, y con soporte de decodificacion especulativa para mejorar el throughput. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 1.541.787.136 (segun safetensors del repo cuantizado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones FP16), AutoRound, grupo de tamano 32, simetrica |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato GPTQ compatible con AutoRound) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3.5-4B original. La arquitectura subyacente corresponde a la familia Qwen3.5, que en este caso se presenta como pipeline image-text-to-text, es decir, un transformer multimodal capaz de procesar imagenes y texto. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion del dataset de entrenamiento del modelo base.

El proceso de cuantizacion emplea AutoRound con configuracion de alta precision: 1200 iteraciones, 512 muestras de calibracion, longitud de secuencia 4096, batch size 8, cuantizacion simetrica por grupos de 32 y torch compile habilitado. Se indica que el modelo conserva el soporte de MTP (Multi-Token Prediction) del base, lo que permite decodificacion especulativa en backends compatibles como vLLM mediante el parametro `--speculative_config '{"method":"mtp","num_speculative_tokens":3}'`. No consta informacion sobre RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), lo que habilita tareas de descripcion de imagenes, VQA y comprension de documentos visuales.
- Decodificacion especulativa mediante MTP, con `num_speculative_tokens` configurable (1 como valor estable por defecto, valores superiores para mayor throughput).
- Compatibilidad con backends que soportan pesos AutoRound en formato GPTQ: vLLM, SGLang y AutoGPTQ, ademas de transformers.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada (dependen de las capacidades del modelo base, cuya model card no se incluye).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un asistente multimodal en GPUs de gama media: gracias a la reduccion de memoria del ~50 % frente a FP16, el modelo puede servir tareas de imagen a texto en tarjetas con 8-16 GB de VRAM, algo inviable con el base en precision completa.
- Analisis de documentos escaneados y capturas: el pipeline image-text-to-text permite extraer informacion de facturas, formularios o pantallazos en un flujo de back office, con la ventaja de que el modelo cuantizado cabe en un solo nodo de inferencia.
- Prototipado rapido de aplicaciones de vision-lenguaje: al ser compatible con transformers y vLLM, se puede integrar en notebooks o servicios FastAPI sin necesidad de infraestructura de gran escala.
- Servicio de inferencia de alto throughput: la decodificacion especulativa MTP con 3 tokens especulativos permite aumentar tokens por segundo en vLLM, adecuado para APIs con muchas peticiones concurrentes de baja latencia.
- Clasificacion y moderacion de contenido visual: el modelo puede etiquetar imagenes o describir escenas en pipelines de moderacion, con coste de memoria reducido frente al base.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir la degradacion de AutoRound W4A16 frente al modelo original en tareas multimodales, dado que la model card documenta la configuracion exacta (grupo 32, 1200 iteraciones, 512 muestras).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 25,9 GB, pero el peso efectivo de los parametros cuantizados a 4 bits ronda los 0,77 GB; con overhead de activaciones, KV cache y vision encoder, se estima un uso de 2-4 GB en funcion de la longitud de contexto (estimacion propia, no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, L4, A10G, A100 y H100 para despliegues de produccion con mayor concurrencia.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 8 GB o mas de VRAM, aunque la cifra exacta no esta publicada.
- Opciones de despliegue: vLLM (con soporte de MTP via `--speculative_config`), SGLang, AutoGPTQ y transformers. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el autor solo indica que MTP mejora el throughput mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-W4A16-AutoRound (este) | 1.541.787.136 | no disponible | W4A16 AutoRound | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | FP16/BF16 | Apache 2.0 (segun este repo) | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | no disponible | no disponible | 4/8 bits | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion respecto al modelo base; el autor afirma que es minima, pero no publica mediciones que lo respalden.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- No se documentan los sesgos del modelo base ni del proceso de cuantizacion.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento correcto fuera de los idiomas del modelo base.
- La model card menciona el nombre "OpenTensorLab" mientras que el autor del repo es Vishva007; conviene verificar la procedencia antes de usarlo en produccion.
- El repo incluye enlaces de afiliado a RunPod y plantillas de despliegue ajenas al modelo; no deben interpretarse como requisitos tecnicos.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar tambien las condiciones del modelo base Qwen3.5-4B.
- El soporte de MTP depende del backend; en transformers no se aprovecha la decodificacion especulativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/Qwen3.5-4B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- AutoRound (Intel): https://github.com/intel/auto-round
