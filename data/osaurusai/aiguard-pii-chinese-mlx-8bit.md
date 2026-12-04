# OsaurusAI/aiguard-pii-chinese-mlx-8bit

## Resumen

AIguard-0.6B-PII-Chinese (MLX 8-bit) es una conversion cuantizada del modelo ZJUICSR/AIguard-pii-detection-fast, un clasificador de tokens construido sobre Qwen3-0.6B y especializado en la deteccion de informacion personal identificable (PII) en texto chino. Lo desarrolla el usuario OsaurusAI y esta pensado para ejecutarse en hardware Apple Silicon mediante el framework MLX, lo que permite desplegar un detector de PII local sin depender de servicios en la nube.

El modelo resuelve un problema concreto: identificar y etiquetar 21 tipos de entidades sensibles (documentos de identidad, telefonos, direcciones, tarjetas bancarias, numeros de seguimiento de paqueteria, etc.) en textos en chino, con el objetivo de anonimizar o filtrar datos antes de que se procesen en pipelines de IA o se almacenen. Es relevante porque reduce el modelo original de 2,38 GB en FP32 a 633,5 MB en 8 bits sin perdida medible de precision segun el autor.

La arquitectura subyacente es un transformer decoder de Qwen3 con 596 millones de parametros, reutilizado como cabecera de clasificacion de tokens. La ventana de contexto y los detalles de entrenamiento no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-0.6B) con cabecera de clasificacion de tokens |
| Parametros totales | 596.115.520 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine MLX (group_size=64, bits=8, escalas y normas en bfloat16) |
| Idiomas soportados | chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint ZJUICSR/AIguard-pii-detection-fast, que a su vez parte de Qwen3-0.6B y anade una capa de clasificacion de tokens para etiquetado de entidades (NER). La conversion a MLX se realizo sin remapeo de claves, con cuantizacion affine de 8 bits y group_size=64, manteniendo escalas y normas en bfloat16. El resultado ocupa 633,5 MB frente a los 2.384,5 MB del original en FP32.

El autor declara una paridad total frente al modelo PyTorch de referencia: coincidencia de argmax por token de 817/817 (100%), coincidencia de spans de entidad de 25/25 (100%) y cero falsos positivos en 10 muestras de prosa china limpia. No se especifican en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion y clasificacion de 21 tipos de entidades PII en texto chino: `name`, `id_card`, `mobile`, `address`, `email`, `passport`, `hkmtp_pass`, `social_security`, `drivers_license`, `plate_number`, `bank_card`, `credit_card`, `bank_password`, `birth_date`, `insurance_policy`, `taobao_order`, `jd_order`, `pdd_order`, `ems_tracking`, `sf_tracking`, `yto_tracking`.
- Etiquetado a nivel de token con salida de spans de entidad.
- Procesamiento de texto UTF-8 mixto (chino con caracteres no chinos intercalados).
- Baja tasa de falsos positivos en prosa china limpia segun la validacion del autor.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador de tokens.

## Casos de uso

- Anonimizacion previa a inferencia: detectar y enmascarar PII en prompts de usuario antes de enviarlos a un LLM, reduciendo el riesgo de filtracion de datos personales en logs o trazas.
- Cumplimiento normativo en pipelines de datos: identificar documentos de identidad, tarjetas bancarias o numeros de telefono en corpus chinos para aplicar politicas de retencion o borrado.
- Redaccion de expedientes y registros: sustituir nombres, direcciones y numeros de documento en bases de datos de atencion al cliente antes de compartirlas con terceros.
- Filtrado en plataformas de comercio electronico: detectar numeros de pedido de Taobao, JD o PDD y numeros de seguimiento de EMS, SF y YTO en mensajes de soporte.
- Procesamiento local en Mac: al estar en formato MLX 8-bit (633,5 MB), permite ejecutar la deteccion en un portatil Apple Silicon sin GPU dedicada ni conexion a internet.
- Preprocesado en sistemas de moderacion de contenido: marcar mensajes que contienen datos sensibles (contrasenas bancarias, fechas de nacimiento, polizas de seguro) antes de su publicacion o almacenamiento.
- Etiquetado asistido para anotacion de datasets: generar preanotaciones de entidades PII en corpus chinos que luego se revisan manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, F1 por entidad, etc.) en la informacion disponible. El autor unicamente reporta metricas de paridad frente al modelo original:

| Metrica | Resultado |
|---|---|
| Paridad de argmax por token | 817/817 (100,00%) |
| Paridad de spans de entidad | 25/25 (100,00%) |
| Falsos positivos en prosa china limpia | 0/10 |
| Tamano del modelo | 633,5 MB (frente a 2.384,5 MB en FP32) |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,7-1 GB para cargar los pesos en 8 bits, mas el overhead del runtime MLX.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con memoria unificada; el modelo esta disenado para MLX y no para CUDA.
- Cabe en cualquier Mac con Apple Silicon; tambien puede ejecutarse en CPU mediante MLX, aunque con mayor latencia.
- Opciones de despliegue: framework MLX (libreria `mlx` de Apple). No se distribuyen pesos en GGUF ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| OsaurusAI/aiguard-pii-chinese-mlx-8bit | 596 M | no disponible | MLX safetensors 8-bit | Apache 2.0 | NER de PII en chino, Apple Silicon |
| ZJUICSR/AIguard-pii-detection-fast | 596 M | no disponible | PyTorch FP32 | Apache 2.0 | NER de PII en chino, referencia original |
| Qwen/Qwen3-0.6B | 596 M | no disponible | safetensors | Apache 2.0 | LLM generativo base, sin cabecera NER |

No se dispone de datos de rendimiento comparado (F1, precision, recall) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo procesa chino; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Es un clasificador de tokens, no un generador: no puede responder preguntas ni producir texto.
- Solo funciona de forma nativa con el framework MLX; requiere conversion adicional para usarse en entornos CUDA o de servidor tradicionales.
- La validacion de paridad se realizo sobre 25 prompts y 10 muestras de prosa limpia, un conjunto reducido que no garantiza el comportamiento en dominios muy distintos.
- Riesgo de falsos negativos en PII ofuscada, formatos no vistos durante el entrenamiento o texto con errores ortograficos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda mantener la atribucion al modelo original y al modelo base Qwen3.
- Para produccion en entornos regulados conviene complementar con reglas deterministas (regex de documentos, validacion de checksums) y revision humana.
- No se han publicado evaluaciones independientes de sesgo ni de robustez adversarial.

## Enlaces

- Hugging Face: https://huggingface.co/OsaurusAI/aiguard-pii-chinese-mlx-8bit
- Modelo original: https://huggingface.co/ZJUICSR/AIguard-pii-detection-fast
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
