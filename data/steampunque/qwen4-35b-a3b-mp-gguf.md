# steampunque/Qwen4-35B-A3B-MP-GGUF

## Resumen

Qwen4-35B-A3B-MP-GGUF es una cuantizacion GGUF de precision mixta por capas del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario steampunque. No es un modelo nuevo, sino un empaquetado optimizado del modelo base pensado para reducir el peso en disco y en VRAM manteniendo la calidad de razonamiento del original. El autor aplica niveles de cuantizacion distintos a cada capa (desde Q4_K hasta Q6_K) con el objetivo declarado de cargar el modelo completamente en una GPU de 24 GB de VRAM dejando margen para la torre de vision y el contexto.

El modelo base es un modelo MoE (mixture of experts) con capacidades de vision, aproximadamente 35B de parametros totales y 3B activos por token, segun los tags y la descripcion del autor. Incluye una capa MTP (multi-token prediction) de unos 0,5B de parametros y un tensor de embeddings por capa de unos 20B de parametros y aproximadamente 10 GB de tamano, lo que condiciona fuertemente los requisitos de memoria del sistema. La licencia es Apache 2.0 y el repo acumula 11.204 descargas desde su creacion el 5 de diciembre de 2026.

Su relevancia practica esta en ser una de las primeras emisiones GGUF cuantizadas de esta familia, con una definicion de capas extendida (E quant Q4_E_H) y con la capa MTP ya incorporada, lo que permite inferencia especulativa con el servidor adecuado. La informacion disponible proviene exclusivamente de la model card y de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer con capa MTP y torre de vision; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 de pesos completos (metadatos Hub); el autor describe el modelo base como "35B A3B", con ~20B en embeddings por capa y ~0,5B en la capa MTP |
| Parametros activos | 3B (según el nombre "A3B" del modelo base) |
| Longitud de contexto | No especificada por el autor; las pruebas reportan ventanas de 32k a 600k+ dependiendo de configuracion y cuantizacion de KV |
| Tipos de cuantizacion | Mixed precision por capas: Q4_K, Q5_K, Q6_K; embeddings por capa en Q4_0 (Q4_E_H) o Q8_0 (Q8_E_H); token embedding Q5_K; output tensor Q6_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj para la torre de vision) |

Variantes publicadas:

| Cuantizacion | Tamano | PPL | Comentario |
|---|---|---|---|
| Q4_K_M | 32,9e9 | no disponible | Cuantizacion de ggml.org |
| Q4_E_H | 33,6e9 | 7,5 | MP por capas con embedding por capa Q4_0, embedding Q5_K y output Q6_K; incluye MTP de ~0,5B |
| Q8_E_H | 43,9e9 | 7,5 | Igual que Q4_E_H pero con embedding por capa en Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo MoE con 3B de parametros activos y capacidades de vision, descrito por el autor como un "vision capable moe RL model". El repo cuantizado mantiene la estructura original: capa MTP de ~0,5B de parametros, torre de vision con su proyector multimedia (mmproj) y un tensor de embeddings por capa ("per_layer_token_embd.weight") de envergadura inusual, en torno a 20B de parametros y cerca de 10 GB de peso. Sobre la arquitectura interna del modelo base (atencion lineal, SSM u otras innovaciones) la informacion disponible no da detalle numerico; el autor menciones un "attention scheme" que requiere contexto con capacidad de rollback para especulacion eficiente.

El repo no reentrena el modelo, solo lo cuantiza. La innovacion del empaquetado es la definicion de capas extendida Q4_E_H/Q8_E_H: los niveles de cuantizacion se asignan capa por capa (el autor detalla 41 entradas de capa con combinaciones de Q4_K, Q5_K y Q6_K, con un minimo de Q4_K por capa) y se ajustan para alcanzar aproximadamente un 100 % de exito en un conjunto curado de prompts de razonamiento con muestreo greedy determinista. El proceso se refresco el 12/12/2026 para incorporar la actualizacion de la capa MTP del modelo base. El autor advierte de un SEGV al intentar fusionar qkv en la conversion, corregido mediante un PR a llama.cpp.

## Capacidades

- Generacion de texto y razonamiento, en el marco de un modelo MoE de 3B activos con RL.
- Capacidad multimodal de vision: el repo incluye el archivo mmproj para procesar imagenes y texto y generar texto.
- Codigo y matematicas: el autor usa prompts de HumanEval y goldcoin como referencia de evaluacion.
- Tool calling y function calling: el tag `endpoints_compatible` del Hub sugiere compatibilidad con endpoints de chat; la model card no detalla la funcion de llamada a herramientas.
- Capa MTP (multi-token prediction) integrada (~0,5B de parametros) para decodificacion especulativa con servidor MTP compatible.
- Razonamiento multi-turno con contexto muy largo (hasta 600k+ tokens con KV en Q8_0, segun las mediciones del autor).
- Multilingue: no hay informacion especifica en la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno con ventanas de 360k o 600k tokens segun configuracion de KV, lo que permite conservar el historial completo de sesiones largas sin resumen previo.
- Analisis de documentos extensos: con 3B activos y contexto de cientos de miles de tokens, es adecuado para resumen, extraccion y preguntas sobre contratos, informes o expedientes largos en una GPU de 24 GB.
- Revision de codigo en pipelines CI/CD: la evaluacion del autor sobre HumanEval y su soporte de formato chat permiten integrarlo en revisiones automatizadas de parches y generacion de pruebas unitarias.
- Asistente con vision: al incluir mmproj, puede procesar capturas de pantalla, diagramas o fotografias y responder preguntas asociadas, un caso util en soporte tecnico y documentacion.
- Despliegue en estacion single-GPU: la cuantizacion Q4_E_H cabe en 24 GB de VRAM y el resto de las capas puede ir a CPU con offload de expertos (`-ot exps=CPU -ngl 99`), lo que facilita entornos de desarrollo con 4070 o 4090.
- Generacion especulativa con MTP: la capa MTP integrada permite un servidor de especulacion con bloques de borrador fijos, reduciendo latencia en pipelines interactivos frente a especulacion clasica con un draft separado.
- Evaluacion comparativa de cuantizaciones: los archivos Q4_E_H y Q8_E_H con PPL identica (7,5) permiten medir la perdida de calidad frente a Q4_K_M en tareas de razonamiento greedy.

## Benchmarks y rendimiento

No hay resultados estandar de benchmarks (MMLU, HumanEval, GSM8K) publicados en la informacion disponible. La model card solo reporta PPL de las cuantizaciones y tasas de generacion en hardware concreto.

| Cuantizacion | Tamano (parametros) | PPL |
|---|---|---|
| Q4_K_M (ggml.org) | 32,9e9 | no disponible |
| Q4_E_H | 33,6e9 | 7,5 |
| Q8_E_H | 43,9e9 | 7,5 |

Rendimiento de generacion medido por el autor (sin MTP):

| Configuracion | Cuantizacion | QKV | Contexto | Gen tps |
|---|---|---|---|---|
| 4070 (12 GB) + 9900K, offload de expertos a CPU | Q4_E_H | F16 | 360k+ | 30 |
| 4070 + 9900K, offload a CPU | Q4_E_H | Q8_0 | 600k+ | 29 |
| 4070 + 9900K, offload a CPU | Q8_E_H | F16 | 360k+ | 28 |
| 2x4070 (RPC) | Q4_E_H | F16 | 32k+ | 45 |
| 2x4070 (RPC) | Q8_0 | 64k+ | 44 | |

| Configuracion | Prompt | Cuantizacion | QKV | Contexto | ND | Gen tps |
|---|---|---|---|---|---|---|
| 4070 + 9900K, offload a CPU | goldcoin | Q4_E_H | F16 | 360k+ | 0 | 30 |
| 4070 + 9900K, offload a CPU | goldcoin | Q4_E_H | F16 | 330k+ | 1 | 32 |

El autor indica que la velocidad con 2x4070 es aproximadamente la mitad que en Qwen3.6 35B A3B debido a las lecturas de RAM del tensor de embeddings por capa.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor disena Q4_E_H para cargarse completamente en GPU de 24 GB con margen para la torre de vision y contexto; con contexto a 360k o 600k se ve obligado a usar offload de expertos a CPU.
- GPU recomendadas: una RTX 4070 de 12 GB o 2x4070 en configuracion RPC; cualquier GPU de 24 GB para carga completa; el autor no cita A100 ni H100.
- CPU y RAM del sistema: se recomienda 48 GB de RAM para mapear el modelo con mmap sin estresar el sistema; el tensor de embeddings de ~20B (~10 GB) debe residir en RAM para buen rendimiento, lo que requiere `--lazy-mode off`.
- Opciones de despliegue: llama.cpp, servidor de chat compatible con endpoints y servidor MTP downstream; el autor no menciona vLLM, Ollama ni TGI.
- Rendimiento medido: 28 a 45 tokens/s segun configuracion, contexto y cuantizacion (ver tabla de benchmarks). Con MTP y bloque de borrador 1 pasa de 30 a 32 tps en la configuracion 4070 + 9900K a 330k de contexto; con bloque 2 cae a 28 tps.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MP-GGUF (Q4_E_H) | ~56,4e9 segun Hub (base "35B A3B") | 3B | hasta 600k+ con KV Q8_0 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | no disponible | 3B | no disponible | no disponible en la informacion | Hugging Face, modelo original |
| Qwen3.6 35B A3B | no disponible | 3B | no disponible | no disponible | citado por el autor como comparable en velocidad |

El autor menciona que su cuantizacion rinde a la mitad de velocidad que Qwen3.6 35B A3B por las lecturas de RAM, pero no publica tabla comparativa de calidad frente a modelos de terceros. La alternativa Q4_K_M de ggml.org (32,9e9) es el punto de referencia de tamano minimo, sin PPL publicado.

## Limitaciones y advertencias

- El modelo no esta reentrenado; hereda los sesgos y limitaciones del base Qwen4-35B-A3B, que no se detallan en la informacion disponible.
- La cuantizacion Q4_E_H puede introducir artefactos respecto al modelo original; el autor solo garantiza "aproximadamente 100 % de exito" en un conjunto curado de prompts de razonamiento, no en uso general.
- Riesgo de alucinacion no cuantificado; no hay benchmark de veracidad publicado.
- Requiere 48 GB de RAM recomendados y ~10 GB para el tensor de embeddings por capa si se quiere un rendimiento aceptable; en 32 GB de RAM el autor advierte que puede no funcionar y no lo ha probado.
- La especulacion eficiente exige contexto con rollback, lo que aumenta el requisito de VRAM.
- Se ha observado un fallo SEGV al fusionar qkv en la conversion; requiere la version de llama.cpp con el parche correspondiente.
- La licencia Apache 2.0 permite uso comercial, pero se aplican las condiciones de la licencia Apache (atribucion y aviso de cambios). Las licencias del modelo base y de la torre de vision deben verificarse en el repo original.
- No hay informacion de idiomas soportados para validar calidad multilingue.
- La informacion de la model card proviene del autor, un usuario individual, no del equipo de Qwen; conviene verificar los datos en el repo base.

## Enlaces

- Repo cuantizado: https://huggingface.co/steampunque/Qwen4-35B-A3B-MP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de llama.cpp con el parche para la fusion qkv: https://github.com/ggml-org/llama.cpp/pull/33853
- Prompt de prueba goldcoin: https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Prompt de prueba HumanEval: https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
