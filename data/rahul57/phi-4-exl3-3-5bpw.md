# Rahul57/Phi-4-EXL3-3.5bpw

## Resumen

Phi-4-EXL3-3.5bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo microsoft/phi-4, publicada por el usuario Rahul57. El checkpoint aplica una asignacion de bits no uniforme (3 bits en embeddings/cabeza, 4 bits en el cuerpo) para alcanzar una tasa efectiva de 3,499089 bpw, almacenando 6.411.865.188 bytes de tensores en 1.207 tensores (6,4 GB de repositorio). El objetivo es reducir el peso del modelo para que quepa y opere con holgura en GPU de consumo, en concreto una RTX 3060 de 12 GB a 8K de contexto.

La relevancia de esta publicacion es practica: la model card documenta comparativas medidas frente a GGUF Q4_K_M, con tiempos de turno completo, VRAM maxima del proceso, precision MCQA, tareas de codigo (HumanEval y MBPP+) y divergencia KL respecto a FP16. Es una ficha orientada a desarrolladores que necesitan decidir entre EXL3 y GGUF para despliegue local con ExLlamaV3 o TabbyAPI.

El modelo base, Phi-4, es un transformer decoder-only de Microsoft con 3.205.932.032 parametros en los metadatos del Hub, licencia MIT, especializado en generacion de texto, conversacion, razonamiento y codigo. Esta cuantizacion conserva la misma arquitectura y tokenizador del original; solo cambia la representacion de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4, tag phi3) |
| Parametros totales | 3.205.932.032 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens configurados en el ejemplo de TabbyAPI (la model card no declara una longitud maxima distinta) |
| Tipos de cuantizacion | EXL3 con asignacion 3 bits en embeddings/cabeza y 4 bits en el cuerpo; tasa efectiva 3,499089 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, libreria exllamav3 |

## Arquitectura y entrenamiento

El checkpoint es una conversion cuantizada de microsoft/phi-4 (revision 2db69c1c3e91a05d2c64a3185acfbaf36f744e25), un transformer decoder-only de la familia Phi. La cuantizacion se realizo con la herramienta exl3-budget junto a ExLlamaV3 1.7.4-1.7.6 y PyTorch con CUDA compatible; la contabilidad de bytes se verifico en 1.7.4 y 1.7.6 y la conversion fisica se audito en 1.7.4.

La innovacion de esta ficha es la asignacion de bits por tipo de tensor: frente a la exportacion estandar de EXL3 (16 bits en embeddings y cabeza, 6 bits de cabeza, cuerpo a 2,9284 bpw, 6.411.936.868 bytes), esta version usa 3 bits en embeddings/cabeza y 4 bits en el cuerpo, con un cuerpo a 3,4913 bpw y 6.411.865.188 bytes. El limite de 3,4991281934 bpw iguala el recuento de bytes de la exportacion estandar; con un limite de 3,500 bpw la misma division 3/4 daria 3,4923 bpw de cuerpo y 6.413.503.588 bytes. La model card no aporta datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO); esa informacion corresponde a la documentacion de microsoft/phi-4 y no esta disponible aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte de plantilla de chat del tokenizador.
- Razonamiento y respuesta a preguntas de opcion multiple: la model card reporta un 80,92 % de acierto en un conjunto de 1.452 preguntas ARC y MMLU.
- Generacion de codigo: 372/542 tareas superadas en un conjunto que combina 164 tareas de HumanEval y 378 de MBPP+.
- Completado de codigo y tareas de programacion evaluadas como finalizaciones brutas, sin plantilla de chat.
- Capacidades multilingues: no disponibles en la informacion de esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion de esta ficha.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion de esta ficha.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion de esta ficha.

## Casos de uso

- Asistencia de codigo en local con GPU de consumo: con 7,72 GiB de VRAM maxima del proceso y un turno completo de 9,11 s a 8K en una RTX 3060 de 12 GB, el checkpoint sirve para autocompletado y revision de codigo en estaciones de trabajo sin GPU de datacenter. Su tasa de acierto en codigo (372/542 en HumanEval + MBPP+) es ligeramente superior a la de Q4_K_M en la misma medicion.
- Servidor de chat personal con TabbyAPI: la model card incluye una configuracion lista (max_seq_len 8192, cache_size 8192, cache_mode "8,8", chunk_size 2048 y EXL3_QC_STAGING=2) para exponer el modelo como API compatible con el tokenizador de Phi-4, lo que permite integrarlo en clientes tipo OpenAI.
- Evaluacion comparativa de cuantizaciones: el repositorio documenta el procedimiento reproducible con exl3-budget (--) y su verificacion (--verify), por lo que es util como referencia para medir el equilibrio entre bpw, KL y VRAM antes de decidir un formato de despliegue.
- Preguntas y respuestas sobre documentacion tecnica: el conjunto MCQA de 1.452 preguntas ARC/MMLU con 80,92 % de acierto indica una competencia razonable para respuestas cortas y factuales en ese formato, adecuada para asistentes de consulta en local.
- Pipelines offline de generacion de texto por lotes: al ser un modelo de 3,2B parametros cuantizado a ~3,5 bpw y con 6,4 GB de pesos, se puede ejecutar en una sola GPU de 8-12 GB para tareas de resumen, extraccion y clasificacion sin coste de API.
- Prototipado de aplicaciones de razonamiento sin conexion: la combinacion de contexto de 8K y baja huella de memoria permite iterar sobre prompts y plantillas de chat en entornos aislados o con requisitos de privacidad de datos.

## Benchmarks y rendimiento

| Medida | Este checkpoint | Q4_K_M |
|---|---:|---:|
| Tareas de codigo superadas | 372/542 | 368/542 |
| Precision MCQA | 80,92 % | 81,20 % |
| KL medio respecto a FP16 (sin posicion 0) | 0,0186 | 0,0120 |
| Turno completo mediano, RTX 3060 12 GB a 8K | 9,11 s | 13,02 s |
| VRAM maxima del proceso (Local) | 7,72 GiB | 10,37 GiB |

Notas de las mediciones segun la model card: el conjunto de codigo combina 164 tareas de HumanEval y 378 de MBPP+; el MCQA cubre 1.452 preguntas de ARC y MMLU; el KL usa 2.460 posiciones en 164 prompts; todo se evaluo con finalizaciones brutas sin plantilla de chat. En la prueba de RTX 3060 a 8K se uso una secuencia, 8.048 tokens de prompt, 127 pasos de decodificacion greedy, K8/V8, mediana de 12 turnos calentados, chunk de 2.048 tokens y staging completo para EXL3; el preset de llama.cpp para Q4_K_M uso n_batch=2048, n_ubatch=2048 y LLAMA_ATTN_ROT_DISABLE=1. La precision a 8K no se probo.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,72 GiB de pico de proceso medidos en una RTX 3060 de 12 GB con 8K de contexto y cache K8/V8; el repositorio ocupa 6,4 GB en disco.
- GPU recomendadas: RTX 3060 12 GB (medida de referencia de la model card) y, por encima, cualquier GPU con 8-12 GB o mas; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en una RTX 3060 12 GB a 8K de contexto segun las mediciones del autor; en tarjetas de 8 GB no hay medicion publicada.
- Opciones de despliegue: ExLlamaV3 1.7.4-1.7.6 (medicion directa), TabbyAPI con la configuracion documentada; el checkpoint es EXL3 y no es GGUF, por lo que no se puede cargar directamente en llama.cpp u Ollama (las comparaciones usan una conversion Q4_K_M independiente).
- Latencia y throughput estimados: 9,11 s de mediana por turno completo con 8.048 tokens de prompt y 127 pasos de decodificacion greedy en RTX 3060 12 GB; la model card no publica tokens por segundo ni latencia de primer token.
- Requisito adicional: la conversion necesita mas VRAM que la inferencia; para reproducirla se indica ejecutar --verify en el directorio de conversion propio.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / bpw | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phi-4-EXL3-3.5bpw (este) | 3,2B | EXL3, 3,499 bpw | 8K en config de ejemplo | Codigo 372/542; MCQA 80,92 %; KL 0,0186; 9,11 s/turno a 8K en RTX 3060 | MIT | Hugging Face (Rahul57), libreria exllamav3 |
| Phi-4 Q4_K_M (referencia de la model card) | 3,2B | GGUF Q4_K_M | 8K probado | Codigo 368/542; MCQA 81,20 %; KL 0,0120; 13,02 s/turno y 10,37 GiB en RTX 3060 | MIT (modelo base) | Conversion GGUF de llama.cpp; no enlazada en esta informacion |
| microsoft/phi-4 (FP16, base) | 3,2B | Sin cuantizar | no disponible en esta ficha | Referencia FP16 para el calculo de KL | MIT | Hugging Face |
| Modelos EXL3 de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de otros modelos comparables (por ejemplo, otras cuantizaciones EXL3 o GGUF de Phi-4 de terceros); los unicos datos numericos disponibles son los de la tabla anterior.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion disponible; son los del modelo base microsoft/phi-4, cuya documentacion no esta incluida en esta ficha.
- Riesgo de alulcinacion: la cuantizacion introduce una divergencia de KL de 0,0186 respecto a FP16 (frente a 0,0120 en Q4_K_M), es decir, mayor perdida de fidelidad que la variante GGUF comparada, aunque con un punto mas de codigo superado.
- Precision a contexto largo: la model card indica explicitamente que la precision a 8K no se probo; las pruebas de calidad (MCQA, KL) usan finalizaciones brutas sin plantilla de chat.
- Deficiencia frente a Q4_K_M: peor KL medio y ligeramente peor MCQA (80,92 % frente a 81,20 %), por lo que la eleccion depende de si prima el menor consumo de VRAM y latencia o la fidelidad numerica.
- Compatibilidad de formato: al ser EXL3, no es utilizable en llama.cpp, Ollama ni TGI sin reconversion; requiere ExLlamaV3 1.7.4-1.7.6 (y TabbyAPI con EXL3_QC_STAGING=2). Los archivos de auditoria y hash locales no se incluyen en el Hub.
- Compatibilidad de version: la contabilidad de bytes se verifico en 1.7.4, 1.7.5 y 1.7.6, pero la conversion fisica solo se audito en 1.7.4; versiones distintas pueden producir resultados no verificados.
- Restricciones de licencia: MIT, sin restriccion explicita de uso comercial en la informacion disponible; se recomienda revisar los terminos del modelo base microsoft/phi-4.
- Adopcion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion de la comunidad.
- Idiomas: no disponibles, lo que impide confirmar cobertura multilingue en esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Rahul57/Phi-4-EXL3-3.5bpw
- Modelo base: https://huggingface.co/microsoft/phi-4 (revision 2db69c1c3e91a05d2c64a3185acfbaf36f744e25)
- Herramienta de asignacion: https://github.com/RahulGo123/exl3-budget
- Paquete PyPI: https://pypi.org/project/exl3-budget/
- Detalles de medicion: https://github.com/RahulGo123/exl3-budget/blob/v1.2.0/BENCHMARKS.md
