# SourceHat-Labs/Cyber-Frost-35B-EXL3-7.76bpw

## Resumen

Cyber-Frost-35B-EXL3-7.76bpw es una cuantizacion EXL3 del checkpoint post-entrenado Cyber-Frost-35B, publicado por SourceHat-Labs. El modelo base lo desarrolla Blackfrost-AI y esta orientado a ciberseguridad, con una arquitectura de mezcla de expertos (MoE) de tipo Qwen4 y una ventana de contexto nativa de 1.048.576 tokens. Esta release concreta solo modifica la precision de los pesos: no anade entrenamiento, ajuste de seguridad ni cambios de comportamiento respecto al checkpoint original.

La relevancia de esta publicacion esta en el empaquetado EXL3 de los expertos enrutados a 7,0 bpw (7,039 bpw almacenados), manteniendo en BF16 los tensores densos, de atencion, la cabeza de salida, el modulo MTP y la vision. El resultado es un paquete de 64 archivos safetensors con 77,58 GB de pesos y 7,762 bpw efectivos, pensado para ejecutarse en runtimes EXL3 que soporten MoE condicional de Qwen4 y el layout de shards de expertos enrutados.

El modelo declara 38.782.511.763 parametros reales en safetensors y se distribuye bajo licencia Apache 2.0. No es un checkpoint Transformers, GGUF, AWQ ni GPTQ: requiere un runtime EXL3 compatible, lo que condiciona su despliegue a infraestructura con soporte especifico para esta familia de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 conditional MoE) |
| Parametros totales | 38.782.511.763 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | EXL3 7,762 bpw efectivos (expertos enrutados a 7,0 bpw, 7,039 bpw almacenados; resto en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 64 archivos, 77,58 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con enrutamiento condicional de tipo Qwen4, segun los tags del repositorio. Esta release no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card indica explicitamente que la cuantizacion solo cambia la precision de los pesos y no anade entrenamiento ni ajuste de comportamiento. Se desconoce tambien el numero de parametros activos por token.

La innovacion tecnica de este paquete es el esquema de cuantizacion EXL3 aplicado selectivamente: los expertos enrutados se cuantizan a 7,0 bpw antes del overhead de escalas (7,039 bpw almacenados), mientras que los tensores densos, de atencion, la cabeza de salida, el modulo MTP y la vision se conservan en BF16 original. El paquete mantiene sin cambios la configuracion, el RoPE, el tokenizer y el ajuste nativo de 1.048.576 tokens. La variante K7 requiere ademas soporte de grouped-MoE para sus tiles Mul1 de 112 palabras.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y tareas de recuperacion de informacion en contextos largos (la model card reporta pruebas de retrieval en casos de 95K-120K tokens).
- Generacion de codigo, incluida decodificacion restringida (constrained decode) segun las pruebas locales del autor.
- Soporte de tool calling y validacion de forma de herramientas (tool-shape), con senales de fallo registradas en la suite de pruebas.
- Orientacion a ciberseguridad por herencia del modelo base (tag `cybersecurity`).
- Capacidades multimodales de vision: el paquete conserva los tensores de vision en BF16, aunque no se detalla el alcance funcional.
- Modulo MTP (multi-token prediction) con profundidad dos, usado en las mediciones del autor.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de codigo y deteccion de vulnerabilidades: el modelo puede procesar repositorios completos en una sola ventana gracias a su contexto de 1.048.576 tokens, lo que permite revisiones de seguridad sobre grandes bases de codigo sin trocear.
- Asistencia en respuesta a incidentes: con contexto largo puede ingerir logs, trazas y transcripciones de un incidente y correlacionar eventos en una unica sesion.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y decodificacion restringida permite integrarlo en flujos automatizados que requieren salidas estructuradas.
- Auditoria de configuraciones y politicas de seguridad: el contexto extendido facilita comparar ficheros de configuracion y politicas dispersas dentro de una misma conversacion.
- Investigacion sobre cuantizacion: como variante de referencia de mayor precision (frente a K6 y K8), sirve para estudiar el impacto de la precision de pesos en tareas de recuperacion y decodificacion restringida.
- Despliegue en entornos con GPU de memoria alta: las mediciones del autor con KV Q8 muestran capacidad para 2.313.216 tokens compartidos y 4 slots simultaneos con 64 GiB de KV, adecuado para servir varios usuarios concurrentes.
- Documentacion tecnica asistida: la ventana de 1M tokens permite mantener manuales y referencias extensas en contexto para respuestas fundamentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta mediciones internas de capacidad y comportamiento:

| Metrica | Valor |
|---|---|
| Capacidad con 48 GiB KV Q8 | 949.504 tokens / 2 slots |
| Capacidad con 64 GiB KV Q8 | 2.313.216 tokens / 4 slots |
| Suite agregada estandar | 22 peticiones por ejecucion valida, cero fallos de peticion |
| Seguimiento 95K-120K tokens | retrieval y codigo superados; caso multi-hop aritmetico fallido; constrained decode alcanzo el limite de 1.024 tokens sin final visible |

Estas cifras son mediciones locales acotadas del autor y no una afirmacion de equivalencia de calidad general entre cuantizaciones.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 77,58 GB en disco; en inferencia hay que sumar el KV cache. Con KV Q8 y 64 GiB de cache el autor reporta 2.313.216 tokens compartidos y 4 slots.
- GPU recomendadas: las mediciones se realizaron en tarjetas CMP 170HX con AmpWeave; por tamano de pesos se requiere hardware de 80 GB o superior (A100 80GB, H100) o configuraciones multi-GPU.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB ni de 48 GB con los pesos completos; se necesita un runtime EXL3 con soporte de Qwen4 conditional MoE y del layout de shards de expertos.
- Opciones de despliegue: exclusivamente runtimes EXL3 compatibles (libreria `exllamav3`). No es compatible con Transformers, llama.cpp, Ollama, vLLM, TGI, GGUF, AWQ ni GPTQ.
- Latencia y throughput: no disponibles; el autor solo publica cifras de capacidad y slots concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|
| Cyber-Frost-35B-EXL3-7.76bpw (K7) | 38,78 B | 1.048.576 | EXL3 7,76 bpw efectivos | Apache 2.0 |
| Cyber-Frost-35B-EXL3 K6 | no disponible | 1.048.576 | EXL3 6,84 bpw efectivos | Apache 2.0 |
| Cyber-Frost-35B-EXL3 K8 | no disponible | 1.048.576 | EXL3 8,68 bpw efectivos | Apache 2.0 |
| Cyber-Frost-35B (base) | no disponible | 1.048.576 | BF16 | Apache 2.0 |

Las variantes K6 y K8 pertenecen a la misma familia de cuantizaciones del autor y solo difieren en precision y capacidad de KV. No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con modelos de otros desarrolladores.

## Limitaciones y advertencias

- La cuantizacion no incluye ajuste de seguridad ni edicion de comportamiento; los sesgos y riesgos del modelo base se heredan sin cambios.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; en el seguimiento de contexto largo, todas las variantes fallaron el mismo caso aritmetico multi-hop deliberadamente dificil.
- En la prueba de constrained decode, K7 alcanzo el limite de 1.024 tokens sin un final visible, lo que puede afectar a tareas que requieren salidas estructuradas largas.
- El contexto maximo practico depende del KV cache disponible: con 48 GiB Q8 se reduce a 949.504 tokens y 2 slots.
- Compatibilidad muy restringida: solo funciona en runtimes EXL3 con soporte de Qwen4 conditional MoE y grouped-MoE (necesario para los tiles Mul1 de 112 palabras de K7).
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Aunque la licencia es Apache 2.0, conviene revisar la model card del repositorio upstream Cyber-Frost para condiciones de atribucion y uso previsto.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Cyber-Frost-35B-EXL3-7.76bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Revision fijada del modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B/tree/b29059d794f1d1f6f91ee501f881e16b54a4abd3
- Licencia Apache 2.0: https://huggingface.co/SourceHat-Labs/Cyber-Frost-35B-EXL3-7.76bpw/blob/main/LICENSE
