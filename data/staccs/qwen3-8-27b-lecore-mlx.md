# staccs/Qwen3.8-27B-lecore-mlx

## Resumen

Qwen3.8-27B-lecore-mlx es una cuantizacion en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por el usuario staccs bajo licencia Apache 2.0. El modelo base lo desarrolla el equipo Qwen y emplea una arquitectura hibrida que combina capas transformer con capas Gated-DeltaNet, orientada a generacion de texto y conversacion. Este repositorio concreto no introduce reentrenamiento: solo aplica cuantizacion de pesos para reducir el espacio en disco y permitir la inferencia en Apple Silicon.

El interes practico del modelo reside en su tamano: 26.895.993.856 parametros (unos 26,9 mil millones) comprimidos en aproximadamente 15,45 GB de pesos, lo que lo hace viable en equipos Mac con 32-36 GB de memoria unificada. El autor aplico un proceso de seleccion de bits por tensor (denominado leCore Unicron requantize) basado en la medicion de dano KL, aunque el resultado final, segun reconoce la propia model card, es una cuantizacion uniforme de 4 bits con grupo de 64, embeddings de 4 bits y lm_head de 6 bits.

La relevancia actual es doble: por un lado, ofrece una via para ejecutar un modelo de casi 27B en hardware de consumo Apple; por otro, la model card incluye mediciones de perplejidad y benchmarks parciales (MMLU y GSM8K) sobre los pesos efectivamente publicados, lo que permite evaluar la perdida de calidad frente a bf16 y frente a una cuantizacion estandar de 3 bits. El repositorio es de texto unicamente: no incluye la torre de vision ni la cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer con capas Gated-DeltaNet (segun model card del export) |
| Parametros totales | 26.895.993.856 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, grupo 64; 4 bits uniforme en lineales, 4 bits en embeddings, 6 bits en lm_head |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards; existe variante GGUF en otro repo |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que intercala capas de atencion con capas Gated-DeltaNet, una variante de las arquitecturas de espacio de estados lineales. Este repositorio no entrena ni afina el modelo: parte de los pesos de Qwen/Qwen3.8-27B y aplica unicamente cuantizacion. El autor describe un procedimiento de seleccion de bits por tensor: cada tensor lineal del decodificador se cuantizo de forma aislada a 2, 3 y 4 bits con MLX affine (grupo 64) y se midio el dano como divergencia KL entre la distribucion fp16 y la cuantizada, sobre una mezcla de calibracion de 3066 tokens de WikiText-2 train, 1022 tokens de codigo Python y una sonda estructurada (prosa, codigo, SQL, markdown).

La asignacion de bits fue codiciosa: partir de 4 bits en todos los tensores e ir aplicando la degradacion con menor dano medido por byte ahorrado hasta ajustar el presupuesto de tamano. El resultado, reconocido explicitamente en la model card, es que el asignador mantuvo todos los tensores lineales en 4 bits, por lo que el export es en la practica una cuantizacion uniforme de 4 bits (grupo 64), con embeddings de 4 bits y lm_head de 6 bits. No es, por tanto, una mezcla de precisiones real, y la comparacion justa es contra MLX 4 bits estandar, no contra 3 bits. La conversion se realizo con `mlx_lm.convert` y un `quant_predicate` por capa. No se aplico RLHF ni DPO en este repositorio; cualquier alineacion proviene del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno, en formato texto unicamente.
- Razonamiento y matematicas: los benchmarks reportados incluyen GSM8K, lo que indica capacidad de resolucion de problemas aritmeticos de varios pasos.
- Conocimiento general y preguntas de opcion multiple: se reporta MMLU 5-shot.
- Generacion de codigo: se mide perplejidad sobre codigo Python y la calibracion incluye SQL y codigo, aunque no se reportan benchmarks especificos de codigo.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no incluida en este export (la torre de vision no forma parte del repositorio).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con ~15,45 GB de pesos, el modelo puede ejecutarse en un Mac de 32-36 GB mediante `mlx-lm`, ofreciendo un asistente privado sin dependencia de la nube. Es adecuado por su tamano manejable y su licencia permisiva.
- Generacion de codigo en el editor: el modelo mantiene una perplejidad baja en codigo Python (2,7038 frente a 2,5651 en bf16), por lo que puede integrarse en flujos de autocompletado o generacion de funciones en local.
- Resolucion de problemas matematicos: con un 91,0% en GSM8K strict sobre el subconjunto evaluado, es util para tutoria o verificacion de calculos paso a paso en entornos educativos.
- Prototipado de aplicaciones de IA en Apple Silicon: permite validar pipelines de generacion de texto con MLX antes de desplegar en infraestructura mayor, gracias a su integracion con `mlx_lm.generate`.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica perplejidad y benchmarks sobre los pesos efectivamente distribuidos, lo que lo convierte en un banco de pruebas para comparar cuantizacion uniforme de 4 bits frente a 3 bits.
- Procesamiento de documentacion tecnica en ingles: al estar orientado a texto y entrenado principalmente en ingles, puede emplearse para resumir, reescribir o extraer informacion de documentacion y articulos tecnicos.
- Despliegue con API compatible OpenAI: la model card menciona `vllm serve` sobre los safetensors, lo que permite exponer el modelo como endpoint `/v1` en servidores con suficiente VRAM.

## Benchmarks y rendimiento

Perplejidad medida sobre los pesos publicados (secuencia 512, tensores desquantizados a bf16 en GPU):

| Modelo | Tamano (GB) | bpw | WikiText-2 ppl | Python-code ppl |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 7,8880 | 2,5651 |
| Este repo (4 bits, grupo 64) | 15,45 | 4,595 | 8,1249 | 2,7038 |
| MLX 3 bits estandar, grupo 64 | 11,77 | 3,500 | 9,2464 | 3,5006 |

Benchmarks con lm-eval-harness 0.4.9 sobre los pesos publicados desquantizados a bf16 (subconjuntos: MMLU 5-shot con las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot con los 100 primeros problemas de test, greedy, 320 tokens nuevos, sin plantilla de chat):

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| Este repo (4 bits) | 84,9% | 91,0% | 89,0% |
| 3 bits affine simulado, grupo 64 | 81,4% | 60,0% | 62,0% |

El autor advierte que, al tratarse de subconjuntos, cabe esperar un ruido de muestreo de aproximadamente ±2-4 puntos.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 15,45 GB de pesos; el autor indica un minimo de 21 GB de RAM/VRAM para servir los safetensors.
- En Apple Silicon: viable en Mac de 32-36 GB de memoria unificada; en un Mac de 36 GB puede ser necesario elevar el limite de memoria cableada de la GPU con `sudo sysctl iogpu.wired_limit_mb=30000`.
- GPU dedicadas: no se especifican modelos concretos en la informacion disponible; los safetensors pueden servirse con vLLM o SGLang en GPUs con VRAM suficiente (21 GB o mas).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM al servir los safetensors; en Apple Silicon mediante MLX.
- Opciones de despliegue: `mlx-lm` (nativo Apple Silicon), vLLM, SGLang, Transformers; existe una variante GGUF para llama.cpp en otro repositorio del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-lecore-mlx (este) | ~26,9B | no disponible | safetensors MLX 4 bits | apache-2.0 | Texto unicamente, sin vision ni MTP |
| Qwen/Qwen3.8-27B (base) | ~26,9B | no disponible | safetensors bf16 | apache-2.0 | Referencia de calidad completa |
| Qwen3.8-27B-lecore-GGUF | ~26,9B | no disponible | GGUF (llama.cpp) | apache-2.0 | 32,02 GB, para llama.cpp |
| MLX 3 bits estandar (simulado) | ~26,9B | no disponible | MLX 3 bits | apache-2.0 | Peor perplejidad y GSM8K en las mediciones del autor |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El export es texto unicamente: no incluye la torre de vision ni la cabeza MTP del modelo base.
- Idiomas: solo ingles segun la model card; el rendimiento en castellano no esta medido.
- La seleccion de bits por tensor no produjo una mezcla real: es cuantizacion uniforme de 4 bits, por lo que no debe presentarse como mixed-precision.
- Ruido de evaluacion: los benchmarks se calcularon sobre subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K), con ±2-4 puntos de variacion esperada.
- La perplejidad de contexto corto no garantiza calidad en usos largos o especializados; el autor recomienda verificar salidas en el caso de uso propio.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en este repositorio.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; los hereda del modelo base.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen3.8-27B.
- La model card incluye contenido promocional (Qwencoin, Leanify) ajeno a la cuantizacion; no debe interpretarse como una garantia tecnica del modelo.
- El repositorio tiene un numero muy bajo de descargas (42) y cero likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante GGUF: https://huggingface.co/staccs/Qwen3.8-27B-lecore-GGUF
- Demo en navegador: https://aichat.fyi/?model=staccs/Qwen3.8-27B-lecore-mlx
- Plugin de un clic: https://aichat.fyi/buzz?model=staccs/Qwen3.8-27B-lecore-mlx
- Script de ejecucion: https://aichat.fyi/run.sh
