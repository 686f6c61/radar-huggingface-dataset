# perelman020306/Inkling-Jev-GGUF

## Resumen

Inkling-Jev-GGUF es la distribucion en formato GGUF del modelo perelman020306/Inkling-Jev, un ajuste fino de tipo LoRA sobre thinkingmachines/Inkling-2-Mini. El autor lo presenta como un modelo de decision probabilistica calibrada de un solo pase: en lugar de generar cadenas de razonamiento, produce directamente una distribucion de probabilidad sobre la siguiente eleccion con max_tokens=1 y temperatura 1.0. El ajuste cubre todas las proyecciones de atencion, los 128 expertos MoE y la cabeza de unembedding del modelo base.

El modelo base Inkling-2-Mini es un transformer MoE con arquitectura "looped" (reutilizacion de capas) y una ventana de contexto declarada de 1 millon de tokens. El repositorio GGUF contiene unicamente una cuantizacion Q4_K_M de 16,66 GiB, pensada para ejecucion local en una sola GPU de 24 GB o en Apple Silicon con 24-32 GB de memoria unificada.

La relevancia de esta ficha es acotada: se trata de un modelo derivado de un autor individual, con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados en la informacion disponible y con una unica cuantizacion. Resulta util como ejemplo de flujo de merge de LoRA MoE en FP32 y de cuantizacion GGUF, pero no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas "looped" (loop transformer), segun tags del autor |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible (el autor indica 128 expertos MoE, sin detallar cuantos se activan por token) |
| Longitud de contexto | 1.000.000 de tokens declarados en la model card del modelo base; el ejemplo de llama.cpp usa -c 4096 |
| Tipos de cuantizacion | Q4_K_M (5,36 BPW) unicamente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, descrito por el autor como un transformer MoE con arquitectura de capas reutilizadas ("looped-transformer") y 128 expertos. Sobre esa base se entrena un adaptador LoRA que afecta a todas las proyecciones de atencion, a los 128 expertos MoE y a la cabeza de unembedding, es decir, un ajuste de cobertura amplia orientado a recalibrar la distribucion de salida.

El punto tecnico destacable es el procedimiento de publicacion: los 434 tensores LoRA completos (217 pares de modulos) se fusionan matematicamente en FP32 con los pesos base desquantizados antes de aplicar la cuantizacion GGUF. El autor aporta una verificacion de calibracion en llama-server sobre Apple M4 Metal comparando el GGUF Q4_K_M con la referencia FP32/BF16: en el problema de la urna 7 rojas / 3 azules la probabilidad verdadera es 0,7000, el GGUF devuelve 0,6972 y la referencia completa 0,7125, con una masa de opciones del 99,73 %. No se detalla el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Decision probabilistica calibrada de un solo pase: devuelve log-probabilidades de la primera eleccion con n_predict=1 y n_probs=20.
- Clasificacion entre opciones multiples con probabilidades explicitas (el ejemplo de la model card identifica SSRF con 99,79 % entre cuatro opciones).
- Puntuacion en rubricas: el ejemplo de la model card asigna 4/5 con esperanza 3,907 en una incidencia de OAuth en produccion.
- Razonamiento sin cadena de pensamiento (0 CoT): el diseno evita la generacion de pasos intermedios.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el enfoque es explicitamente de un solo pase.

## Casos de uso

- Clasificacion binaria o multietiqueta con umbral calibrado: usar la log-probabilidad de la primera eleccion como score continuo en lugar de parsear texto generado, lo que simplifica el pipeline y elimina la varianza de muestreo.
- Moderacion de contenido con decision probabilistica: el modelo devuelve una probabilidad por categoria, lo que permite fijar umbrales de bloqueo auditables en lugar de depender de la salida textual.
- Enrutamiento de consultas en un sistema mayor: dado un prompt con opciones predefinidas, el modelo elige la ruta con una distribucion explicita que se puede registrar para trazabilidad.
- Evaluacion automatica de respuestas con rubrica: el ejemplo de puntuacion 1-5 de la model card encaja con tareas de scoring donde se necesita una esperanza numerica, no un texto libre.
- Deteccion de vulnerabilidades en revision de codigo: el caso SSRF documentado sugiere su uso como clasificador de hallazgos de seguridad sobre fragmentos de codigo o descripciones de cambios.
- Experimentacion local en Apple Silicon: con 16,66 GiB en Q4_K_M y llama.cpp u Ollama, permite probar el flujo de decision calibrada en un portatil M4 sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica tabla de la model card es una verificacion de calibracion, no una comparativa de rendimiento:

| Comprobacion de calibracion (1 pase, 0 CoT, T = 1.0) | GGUF Q4_K_M | Referencia FP32/BF16 | Masa de opciones |
|---|---|---|---|
| Urna 7 rojas / 3 azules (prob. real 0,7000) | 0,6972 | 0,7125 | 99,73 % |
| Eleccion: vulnerabilidad /fetch (4 opciones) | SSRF (99,79 %) | SSRF (99,71 %) | 99,98 % |
| Puntuacion: caida de OAuth en produccion (1-5) | 4/5 (E[s] = 3,907) | 4/5 (E[s] = 3,969) | 99,98 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 17-18 GB para el unico archivo Q4_K_M de 16,66 GiB, mas overhead de contexto KV.
- GPU recomendadas por el autor: RTX 4090, RTX 5090 o L40S con 24 GB o mas.
- Apple Silicon: Mac con 24-32 GB de memoria unificada o superior; la verificacion se hizo en un Apple M4.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con la cuantizacion Q4_K_M.
- Despliegue: Ollama (v0.40.17+ con soporte inkling2_loop), llama.cpp / llama-server, LM Studio y vLLM con el repositorio LoRA nativo y --enable-lora --max-lora-rank 16.
- Latencia y throughput: no disponible. El contexto declarado de 1M tokens no es viable en 24 GB con esta cuantizacion; el ejemplo del autor limita a -c 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-Jev-GGUF | 26,07 mil millones (MoE) | 1M declarado | GGUF Q4_K_M | Apache 2.0 | Decision calibrada de un pase; 0 descargas |
| thinkingmachines/Inkling-2-Mini | no disponible | 1M declarado | pesos originales + LoRA | no disponible | Modelo base sin el ajuste de calibracion; asigna >0,99 en la prueba de la urna |
| perelman020306/Inkling-Jev | 26,07 mil millones | 1M declarado | LoRA sobre el base | Apache 2.0 | Version sin fusionar, pensada para vLLM |
| Alternativas generalistas de ~24-30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo derivado de un autor individual, sin descargas ni validacion de la comunidad en el momento de la consulta; tratar como experimental.
- Unica cuantizacion disponible (Q4_K_M); no hay versiones de mayor o menor precision para comparar degradacion.
- No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados, solo comprobaciones de calibracion internas del autor.
- El contexto de 1M tokens es una declaracion del modelo base; no hay evidencia de que se mantenga tras el merge y la cuantizacion, y el ejemplo practico del autor usa 4096 tokens.
- El diseno de un solo pase con 0 CoT limita tareas que requieran razonamiento multi-paso o generacion larga; no es un modelo generalista de chat.
- Idiomas soportados no documentados; no se puede asumir calidad en castellano.
- Riesgo de alucinacion inherente a la generacion de texto, agravado por la ausencia de evaluacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia y los terminos del modelo base thinkingmachines/Inkling-2-Mini no se detallan en la informacion disponible; conviene verificarlos antes de produccion.
- Requiere Ollama v0.40.17 o superior con soporte inkling2_loop; versiones anteriores no cargaran el modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/perelman020306/Inkling-Jev-GGUF
- Modelo base del ajuste: https://huggingface.co/perelman020306/Inkling-Jev
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground: https://huggingface.co/spaces/perelman020306/Inkling-Jev-Playground
