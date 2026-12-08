# Vishva007/Qwen3.5-2B-W4A16-AutoRound-GPTQ

## Resumen

Vishva007/Qwen3.5-2B-W4A16-AutoRound-GPTQ es una version cuantizada del modelo base Qwen/Qwen3.5-2B, publicada por el usuario Vishva007 y derivada de un trabajo previo de OpenTensorLab. La cuantizacion aplica el metodo AutoRound de Intel en configuracion W4A16: pesos en enteros de 4 bits y activaciones en FP16, con grupo de 32 y simetria, lo que reduce aproximadamente un 50 % la huella de memoria frente al modelo en FP16.

El modelo conserva la arquitectura del base Qwen3.5-2B y anade soporte de Multi-Token Prediction (MTP), lo que habilita decodificacion especulativa en backends compatibles como vLLM. Con 2.213.241.664 parametros totales y un repositorio de 2,7 GB, esta pensado para desplegar un modelo de 2B en GPUs de gama media y consumer sin renunciar a una calidad cercana al original.

Su relevancia practica esta en el binomio tamano/coste: permite servir un modelo de 2B con pesos de 4 bits en entornos con VRAM limitada, manteniendo las activaciones en FP16 para estabilidad numerica. La licencia Apache 2.0 facilita el uso comercial, aunque la model card no documenta evaluaciones de calidad tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), derivada del modelo base Qwen/Qwen3.5-2B; soporte de Multi-Token Prediction (MTP) |
| Parametros totales | 2.213.241.664 (2,21 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la calibracion uso secuencias de 4096 tokens) |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones FP16), AutoRound, group size 32, simetrica, 1000 iteraciones, 512 muestras de calibracion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato GPTQ/AutoRound compatible con AutoGPTQ, vLLM y SGLang) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base Qwen3.5-2B, no un entrenamiento desde cero. La arquitectura subyacente es la del base (familia Qwen3.5, transformer decoder-only de 2,21 B parametros), y la model card no detalla la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO. La innovacion tecnica documentada es la habilitacion de MTP, que permite decodificacion especulativa con `num_speculative_tokens` configurable.

El proceso de cuantizacion emplea AutoRound, el metodo de descenso por gradiente de signo de Intel, con 1000 iteraciones sobre 512 muestras de calibracion de 4096 tokens y `torch.compile` activado. La configuracion se presenta como de alta precision, orientada a minimizar la degradacion respecto al modelo original. Los pesos resultantes son de 4 bits con grupo de 32 y simetria, mientras que las activaciones se mantienen en FP16 durante la inferencia.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-2B.
- Generacion de codigo y matematicas, en la medida en que lo soporte el base (no se aportan evaluaciones especificas de esta version cuantizada).
- Decodificacion especulativa mediante MTP, con configuracion `{"method":"mtp","num_speculative_tokens":3}` en vLLM; se recomienda `num_speculative_tokens=1` como valor estable.
- Compatibilidad con `transformers` y con backends que aceptan pesos AutoRound/GPTQ: vLLM, SGLang y AutoGPTQ.
- Capacidades multilingues: no disponible (la model card no las documenta).
- Tool calling, function calling, modo thinking o vision: no disponible en la informacion proporcionada; deben consultarse en la pagina del modelo base.

## Casos de uso

- Servicio de chat en GPU consumer: con pesos de 4 bits y unos 2,7 GB de repositorio, el modelo cabe en GPUs de 8 GB de VRAM, lo que permite desplegar un asistente conversacional en hardware de gama media.
- Inferencia de alto throughput con vLLM: la combinacion de W4A16 y decodificacion especulativa MTP reduce el coste por token en entornos de serving con muchas peticiones concurrentes.
- Prototipado rapido de aplicaciones LLM: al ser compatible con `transformers` y AutoGPTQ, se integra en notebooks y scripts sin infraestructura dedicada.
- Clasificacion y extraccion de informacion en pipelines por lotes: el bajo coste de memoria permite ejecutar multiples instancias en una sola GPU para procesar volumenes altos de texto.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia practica de AutoRound W4A16 frente a otras configuraciones sobre el mismo base.
- Despliegue en entornos con presupuesto de VRAM ajustado o en instancias cloud economicas (por ejemplo, pods con GPU de gama media), donde un modelo de 2B en FP16 no dejaria margen para el contexto.
- Base para fine-tuning ligero o experimentacion con adaptadores, dado que el formato y la licencia Apache 2.0 lo permiten.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de perplejidad, MMLU, HumanEval ni comparaciones de calidad frente al modelo base en FP16.

## Requisitos de hardware

- VRAM estimada: en torno a 1,5-2 GB solo para pesos en INT4; con overhead de activaciones FP16, KV cache y runtime, el consumo realista se situa en 3-5 GB para contextos moderados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para despliegue local; A100, H100 o L40S para serving con concurrencia.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB de VRAM o superiores, siempre que se ajuste el contexto.
- Opciones de despliegue: vLLM (con `--speculative_config` para MTP), SGLang, AutoGPTQ y `transformers`. No se documenta soporte GGUF ni llama.cpp en la informacion proporcionada.
- Latencia y throughput: no disponibles. La model card solo indica que MTP mejora el throughput mediante decodificacion especulativa, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-W4A16-AutoRound-GPTQ (este) | 2,21 B | no disponible | W4A16 AutoRound, grupo 32 | Apache 2.0 | Hugging Face, 68 descargas |
| Qwen/Qwen3.5-2B (base) | 2,21 B | no disponible | FP16/BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 2,21 B | no disponible | 4 bits u 8 bits | Apache 2.0 | segun autor; no verificado en la informacion disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede introducir degradacion en tareas sensibles a la precision numerica (matematicas, codigo, razonamiento de varios pasos); no se aportan mediciones de esa perdida.
- Riesgo de alucinacion inherente a los modelos de 2B, especialmente en dominios especializados y con contextos largos.
- La model card no documenta sesgos, idiomas soportados ni comportamiento en contextos multilingues.
- El autor del repositorio (Vishva007) no es el desarrollador del modelo base; conviene verificar la integridad de los pesos y la trazabilidad del proceso de cuantizacion antes de usarlo en produccion.
- La model card incluye enlaces de afiliado a RunPod y plantillas de despliegue ajenas al contenido tecnico; no deben interpretarse como recomendacion del modelo.
- El soporte de MTP depende del backend; en `transformers` puro no se aprovecha la decodificacion especulativa.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base y de las dependencias (AutoRound, AutoGPTQ) antes de distribuirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vishva007/Qwen3.5-2B-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- AutoRound (Intel): https://github.com/intel/auto-round
