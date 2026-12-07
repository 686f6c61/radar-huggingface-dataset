# SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.68bpw

## Resumen

Qwen4-35B-A3B-EXL3-8.68bpw es una cuantizacion calibrada en formato EXL3 del checkpoint post-entrenado Qwen4-35B-A3B, un modelo de lenguaje de arquitectura mixture-of-experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). La conversion la firma SourceHat-Labs y su proposito es ofrecer los pesos del modelo original en una precision reducida (8,68 bits efectivos por peso) que permita desplegarlo con ExLlamaV3 sobre GPUs de consumo o servidores de gama media, manteniendo intactos el comportamiento y la configuracion del modelo base.

El checkpoint original declara una ventana de contexto nativa de 1.048.576 tokens, aunque esta release limita la peticion de texto a 262.144 tokens totales con una cache entera Q8. El modelo es de tipo MoE con atencion transformer clasica y un componente adicional denominado Engram que se mantiene en BF16 original y puede leerse bajo demanda desde NVMe mediante un loader compatible.

La relevancia de esta ficha es doble: por un lado documenta una de las primeras conversiones EXL3 publicas de la familia Qwen4, y por otro advierte de que el autor no ha publicado benchmarks de memoria, longitud de contexto ni calidad para esta release concreta, por lo que cualquier evaluacion en produccion debe hacerse por cuenta del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con atencion clasica, componentes Engram y MTP, y vision |
| Parametros totales | 40.795.777.683 (~40,8 B) segun safetensors |
| Parametros activos | no disponible (el nombre comercial sugiere ~3 B activos, sin confirmar en la informacion) |
| Longitud de contexto | 1.048.576 tokens nativos en configuracion; 262.144 tokens por peticion de texto en esta release |
| Tipos de cuantizacion | EXL3 a 8,681 bpw efectivos (expertos enrutados a 8,0 bpw antes de escalas, 8,039 bpw almacenados); resto de tensores de texto en precision original; Engram, vision y MTP en BF16 original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 archivos, 81.607.947.944 bytes), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 40 capas objetivo que contienen 256 expertos enrutados cada una. La release EXL3 cuantiza exclusivamente las matrices de los expertos enrutados a 8,0 bpw antes de escalas (8,039 bpw almacenados), mientras que el resto de tensores de texto (atencion, output head y demas) conservan la precision del checkpoint fuente. Los tensores del componente Engram se mantienen en BF16 original y estan pensados para leerse desde NVMe bajo demanda con un loader compatible; vision y MTP tambien conservan los pesos originales. La configuracion nativa de 1.048.576 tokens y el esquema RoPE no se han modificado.

No se aplico entrenamiento adicional ni edicion de comportamiento durante la conversion: es una cuantizacion calibrada pura del checkpoint post-entrenado Qwen4-35B-A3B. La informacion disponible no detalla el numero de tokens de preentrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO; esos datos pertenecen a la model card upstream, que no se ha incluido en la informacion proporcionada. El autor tampoco publica detalles sobre el conjunto de calibracion empleado para derivar las escalas EXL3.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato text-generation.
- Razonamiento y soporte de modo thinking, segun la nomenclatura habitual de la familia Qwen4 (no confirmado explicitamente en la informacion disponible).
- Capacidades de vision: la release conserva los pesos de vision a precision original, por lo que el modelo puede procesar imagenes si el loader lo expone.
- Componente MTP (multi-token prediction) preservado en pesos originales, util para decodificacion especulativa si el runtime lo soporta.
- Componente Engram con tabla BF16 accesible desde disco, orientado a memoria externa o recuperacion de conocimiento.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Despliegue en servidores con una o dos GPUs de 48 GB: la cuantizacion a 8,68 bpw reduce el payload a 81,6 GB, lo que permite servir el modelo con ExLlamaV3 en configuraciones de 2x A6000, 2x L40S o 2x RTX 6000 Ada, algo inviable con el checkpoint BF16 original.
- Razonamiento sobre documentos muy largos: la ventana de 262.144 tokens por peticion permite ingerir contratos, expedientes o bases de codigo completas en una sola pasada, manteniendo la configuracion RoPE nativa del modelo base.
- Asistentes con memoria externa: el componente Engram en BF16 permite, con un loader que soporte streaming desde NVMe, mantener una tabla de conocimiento persistente fuera de la VRAM y consultarla bajo demanda.
- Procesamiento de imagenes y documentos escaneados: al conservar los pesos de vision a precision original, el modelo puede integrarse en pipelines de OCR semantico, extraccion de tablas o analisis de capturas sin degradacion adicional por cuantizacion.
- Decodificacion especulativa acelerada: el modulo MTP preservado en precision original permite a runtimes compatibles aplicar multi-token prediction para reducir la latencia por token en generacion larga.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la perdida de calidad de EXL3 a 8,68 bpw frente al BF16 en tareas de razonamiento, codigo o matematicas antes de fijar una configuracion de produccion.
- Prototipado local en estaciones de trabajo: con GPUs consumer de 24 GB no cabe entero, pero combinaciones de RTX 4090 con offload parcial o streaming de Engram permiten experimentar con el modelo sin acceso a un cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se evaluaron memoria, longitud de contexto ni calidad para esta release. Tampoco se incluyen datos del modelo base Qwen4-35B-A3B en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload de pesos es de 81,61 GB; a 8,68 bpw efectivos el modelo completo no cabe en una GPU de 80 GB con cache Q8 y contexto largo, por lo que se recomienda un minimo de 96-128 GB de VRAM agregada.
- GPU recomendadas: 2x A100 80 GB, 2x H100 80 GB, 2x L40S 48 GB, 2x RTX 6000 Ada 48 GB o 4x RTX 4090 24 GB con offload parcial.
- GPU consumer: no cabe en una sola RTX 4090 (24 GB) ni en una RTX 5090; requiere configuraciones multi-GPU o streaming del componente Engram desde NVMe.
- Opciones de despliegue: ExLlamaV3 es el runtime de referencia (libreria declarada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles; el formato EXL3 no es portable a esos motores sin reconversion.
- Almacenamiento: al menos 82 GB libres para los safetensors, mas espacio adicional si se sirve la tabla Engram desde NVMe.
- Latencia y throughput: no disponibles; el autor no publico mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-8.68bpw (este) | ~40,8 B totales | 262.144 por peticion (1.048.576 nativo) | EXL3 8,68 bpw | Apache 2.0 | Hugging Face, runtime ExLlamaV3 |
| Qwen4-35B-A3B (base) | ~40,8 B totales | 1.048.576 nativo | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones EXL3 de la familia Qwen4 | no disponible | no disponible | EXL3 a otros bpw | Apache 2.0 | no disponible en la informacion |
| Alternativas MoE de tamano similar (p. ej. familia Qwen3-30B-A3B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye resultados de benchmarks del modelo base ni de alternativas, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El autor no ha publicado evaluaciones de calidad, memoria ni longitud de contexto para esta release; la fidelidad respecto al BF16 original no esta verificada de forma independiente.
- La cuantizacion EXL3 modifica la precision de los expertos enrutados; es esperable una degradacion, no medida, en tareas sensibles a precision numerica como matematicas o generacion de codigo largo.
- El contexto efectivo por peticion se reduce de 1.048.576 a 262.144 tokens en esta configuracion, lo que puede romper flujos disenados para el modelo base.
- El componente Engram requiere un loader con soporte de streaming desde NVMe; sin el, partes del modelo pueden no cargarse o hacerlo de forma incompleta.
- El formato EXL3 solo es compatible con ExLlamaV3; no se puede usar directamente en vLLM, TGI, llama.cpp u Ollama, lo que limita las opciones de despliegue en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan del modelo base Qwen4-35B-A3B, cuya model card no se ha incluido.
- Idiomas soportados no declarados: no hay garantia explicita de calidad en castellano ni en otros idiomas distintos del ingles.
- La licencia Apache 2.0 permite uso comercial, pero el integrador debe verificar la atribucion al repositorio upstream y las condiciones de los pesos originales.
- El modelo tiene solo 236 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.68bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream fijado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia Apache 2.0: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.68bpw/blob/main/LICENSE
- Runtime ExLlamaV3: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
