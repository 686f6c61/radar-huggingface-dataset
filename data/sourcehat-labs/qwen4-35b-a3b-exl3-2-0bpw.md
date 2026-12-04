# SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.0bpw es una cuantizacion EXL3 calibrada del checkpoint post-entrenado Qwen4-35B-A3B, publicado por SourceHat-Labs. El modelo base es un Mixture-of-Experts (MoE) de la familia Qwen4 con 27.959.512.211 parametros reales almacenados en safetensors y una configuracion nativa de contexto de 1.048.576 tokens. La conversion no aplica entrenamiento adicional ni ediciones de comportamiento: solo modifica la precision de determinados pesos.

La relevancia de esta publicacion esta en el objetivo de despliegue: el autor declara que el release apunta a un envelope de 16 GiB de memoria, con 262.144 tokens totales en una unica peticion de texto y cache entero Q6. Para lograrlo, los 256 expertos enrutados de cada una de las 40 capas objetivo se almacenan a 2.0 bpw antes de escalas (2.039 bpw almacenados), mientras que el resto de tensores de texto mantiene la precision de origen salvo excepciones concretas.

El resultado es un peso total de 64 archivos safetensors que suman 55.935.321.092 bytes (55,94 GB), lo que exige un loader EXL3 con soporte de Qwen4 MoE y streaming desde disco de la tabla Engram nativa. El autor advierte explicitamente de que el ajuste de memoria, la longitud de contexto y la calidad no fueron evaluados en benchmark para este release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer con capas de atencion lineal; tag `qwen4_moe` |
| Parametros totales | 27.959.512.211 (pesos safetensors reales); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 1.048.576 tokens de configuracion nativa; release orientado a 262.144 tokens totales en una peticion de texto |
| Tipos de cuantizacion | EXL3: expertos enrutados a 2.0 bpw (2.039 bpw almacenados); pesos de texto a 2.819 bpw efectivos; cabecera de salida K8; resto de tensores no experto en precision de origen; Engram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 archivos, 55,94 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas objetivo que contienen 256 expertos enrutados cada una, combinado con 30 capas de atencion lineal cuyas proyecciones QKV, Z y de salida se conservan en K8 dentro de esta cuantizacion. La configuracion incluye una tabla Engram nativa en BF16 (128 tensores) y componentes de vision y MTP (multi-token prediction) que mantienen los pesos originales a precision de origen. La configuracion de RoPE y la ventana nativa de 1.048.576 tokens no se modifican respecto al checkpoint original.

Esta publicacion no entrena ni ajusta el modelo: es una conversion EXL3 calibrada que cambia selectivamente la precision de los pesos. No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esa informacion corresponderia a la model card del checkpoint Qwen/Qwen4-35B-A3B, que no se ha proporcionado. La innovacion tecnica del release es la estrategia de cuantizacion mixta: expertos a ~2 bpw, texto a 2.819 bpw efectivos, cabecera K8 y Engram en BF16 con carga bajo demanda desde NVMe.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: capacidades heredadas del checkpoint base, no verificadas en esta cuantizacion.
- Procesamiento de vision: el release conserva los pesos de vision a precision de origen, por lo que el componente multimodal del modelo base permanece intacto.
- Multi-token prediction (MTP): los pesos MTP se mantienen a precision de origen.
- Memoria Engram: tabla BF16 de 128 tensores con soporte de lectura bajo demanda desde disco por parte de un loader compatible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Despliegue en una unica GPU de 16 GiB: el release esta disenado para un envelope de 16 GiB con cache Q6, lo que permite servir un MoE de ~28B parametros reales en hardware de gama consumer alta o profesional de entrada, usando streaming de Engram desde NVMe.
- Procesamiento de documentos largos: la configuracion nativa de 1.048.576 tokens y el objetivo de 262.144 tokens por peticion permiten analizar libros tecnicos, expedientes o bases de codigo completas en una sola pasada, sin troceado.
- Inferencia local con presupuesto de VRAM ajustado: para equipos con 16 GiB, esta cuantizacion reduce el peso de 55,94 GB en disco a un envelope de memoria manejable, a costa de depender de un loader EXL3 especializado.
- Pipelines de generacion de texto por lotes: al mantener la cabecera de salida en K8 y los tensores no experto en su precision, es adecuado para tareas de generacion donde la fidelidad de la capa de salida importa mas que la de los expertos.
- Experimentacion en investigacion sobre cuantizacion extrema: sirve como referencia para estudiar el impacto de 2.0 bpw en expertos enrutados frente a 2.819 bpw en texto, comparando contra el checkpoint BF16 original.
- Evaluacion de cargas hibridas disco-VRAM: el diseno con Engram en BF16 leida desde NVMe permite probar arquitecturas de serving que combinan memoria de GPU y almacenamiento, util para prototipos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el ajuste de memoria, la longitud de contexto y la calidad no fueron evaluados para este release.

## Requisitos de hardware

- VRAM estimada: el release apunta a un envelope de 16 GiB de memoria, con cache entero Q6 y 262.144 tokens totales por peticion de texto.
- Almacenamiento: 55,94 GB de pesos en 64 safetensors, mas la tabla Engram BF16 que un loader compatible puede leer desde NVMe bajo demanda.
- GPU recomendadas: no disponible de forma explicita; por el envelope de 16 GiB encaja en tarjetas consumer de gama alta (RTX 4080/4090 de 16-24 GB) y en profesionales tipo A100/H100 si se busca mayor margen, aunque el autor no las cita.
- Cabe en GPU consumer: si, segun el objetivo declarado de 16 GiB, siempre que el loader soporte Qwen4 MoE y streaming de Engram.
- Opciones de despliegue: exclusivamente un loader EXL3 que soporte Qwen4 MoE y streaming de disco de la tabla Engram nativa; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.0bpw (este) | 27.959.512.211 reales | 1.048.576 nativo; 262.144 objetivo | EXL3 mixta (~2 bpw expertos) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | 1.048.576 | BF16 (presumiblemente) | no disponible | Hugging Face |
| Alternativas de 2-3 bits para MoE de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2.0 bpw en los expertos enrutados puede degradar la calidad de forma no medida: el autor no publica evaluaciones de calidad.
- El objetivo de 16 GiB y de 262.144 tokens no esta verificado en benchmark; son afirmaciones de diseno del release.
- Requiere un loader EXL3 especifico con soporte de Qwen4 MoE y streaming de Engram desde disco; no funciona con runtimes convencionales como llama.cpp, Ollama o vLLM.
- La tabla Engram en BF16 debe leerse bajo demanda desde NVMe, lo que introduce dependencia de almacenamiento rapido y puede afectar a la latencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay validacion de la comunidad ni informes independientes de funcionamiento.
- Riesgo de alucinacion y sesgos: no documentados para esta cuantizacion; se heredan del checkpoint base, cuya model card no se ha proporcionado.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la atribucion y los terminos del repositorio upstream Qwen/Qwen4-35B-A3B.
- El nombre comercial (35B-A3B) no coincide con los parametros reales almacenados (27.959.512.211); conviene usar la cifra de safetensors para planificar memoria.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision concreta del checkpoint base citada en la model card: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
