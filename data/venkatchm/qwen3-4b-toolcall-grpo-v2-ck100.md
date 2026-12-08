# venkatchm/qwen3-4b-toolcall-grpo-v2-ck100

## Resumen

qwen3-4b-toolcall-grpo-v2-ck100 es un modelo de 4.022 millones de parametros derivado de Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario venkatchm para la competicion White Circle Halo (diciembre de 2026), en la categoria `ft-hf`. El modelo ha sido post-entrenado especificamente para function calling y tool use mediante un pipeline de LoRA SFT seguido de dos rondas de GRPO (Group Relative Policy Optimization) contra una recompensa verificable de llamadas a herramientas al estilo BFCL.

El problema que aborda es el de la fiabilidad en la invocacion de herramientas: no solo generar llamadas correctas cuando procede, sino tambien abstenerse de llamar a una herramienta cuando ninguna encaja con la peticion. Para ello se uso un pool de entrenamiento con enfasis en irrelevancia (`grpo_hard2`) y penalizaciones explicitas de -0.5 para falsas llamadas y falsas abstenciones.

Se distribuye como modelo completo fusionado en bf16, con licencia Apache-2.0 heredada del modelo base. Es relevante para desarrolladores que necesitan un modelo pequeno (4B) desplegable en hardware modesto con comportamiento de tool calling medido con la suite oficial BFCL, aunque su alcance se limita a function calling de un solo turno: el autor no lo evaluo en agentes multi-turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros. Sobre el se aplico un pipeline de post-entrenamiento en tres fases: primero un LoRA SFT con 12.077 filas (13,8% de ejemplos sin llamada y un 9% de datos generales auto-destilados), despues una primera ronda de GRPO de 150 pasos sobre un pool filtrado por dificultad (checkpoint 100) y finalmente una segunda ronda de GRPO de 100 pasos sobre el pool `grpo_hard2`, con enfasis en irrelevancia.

La innovacion tecnica principal es el uso de GRPO en linea contra una recompensa verificable de llamadas a herramientas al estilo BFCL, con perdida DAPO, coeficiente beta de 0.03, penalizaciones de -0.5 para `false_call` y `false_abstain`, y enmascaramiento de grupos degenerados. El resultado es el checkpoint 100 de la segunda ronda, descrito por el autor como el punto equilibrado: recupera buena parte de la regresion en irrelevancia de la primera ronda manteniendo el AST oficial de BFCL por encima del modelo base. Los datos de entrenamiento combinan ToolACE, Hermes function-calling v1, Glaive function-calling v2, xLAM-irrelevance 7.5k y prompts de UltraChat-200k.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-4B-Instruct-2507.
- Function calling de un solo turno con salida JSON en formato Hermes dentro de etiquetas `tool_call`, recibiendo las herramientas por el argumento `tools` de la plantilla de chat.
- Abstencion de llamada cuando ninguna herramienta encaja con la peticion (capacidad entrenada explicitamente con el pool de irrelevancia y penalizaciones de falsas llamadas).
- Razonamiento matematico basico: 92,4 en GSM8K 5-shot flexible (500 ejemplos).
- Conocimiento general: 70,53 en subconjunto zero-shot de MMLU (570 ejemplos).
- Seguimiento de instrucciones: 81,33 en IFEval prompt strict.
- No evaluado en agentes multi-turno ni en razonamiento de multiples pasos con herramientas encadenadas, segun el autor.
- Soporte multilingue: no disponible en la informacion.

## Casos de uso

- Asistente de atencion al cliente con herramientas internas: el modelo recibe el catalogo de funciones (consulta de pedidos, devoluciones, estado de envio) y genera la llamada JSON correcta o se abstiene si la consulta es puramente informativa, gracias al entrenamiento explicito en irrelevancia.
- Enrutamiento de peticiones en backend: dado un conjunto de funciones disponibles, clasificar la intencion del usuario y emitir la llamada adecuada en un unico turno, con un coste de inferencia bajo al ser un modelo de 4B.
- Extraccion estructurada de datos: usar el formato JSON de `tool_call` como mecanismo de salida estructurada fiable para poblar formularios o bases de datos desde texto libre.
- Automatizacion de operaciones con APIs REST: mapear instrucciones en lenguaje natural a llamadas parametrizadas sobre endpoints documentados, integrándolo en un orquestador que ejecute la llamada y devuelva el resultado al usuario.
- Despliegue en el borde o en hardware de consumo: al ser un modelo de 4B en bf16 (8,1 GB de repo), puede servirse en una unica GPU consumer para prototipos de asistentes con herramientas sin depender de APIs externas.
- Filtro de seguridad de llamadas: como segunda capa que decide si una peticion debe o no disparar una herramienta sensible (pagos, borrados), aprovechando su calibracion de abstencion medida en BFCL irrelevance.
- Base para fine-tuning especifico de dominio: al estar bajo Apache-2.0 y disponible como modelo completo fusionado, sirve como punto de partida para adaptar el tool calling a un catalogo de funciones propio.

## Benchmarks y rendimiento

Resultados oficiales con bfcl-eval 2026.3.23, V4 `single_turn`, handler `Qwen/Qwen3-4B-Instruct-2507-FC`, una sola semilla por celda. El ruido entre ejecuciones de BFCL es de aproximadamente ±0,7 puntos en las divisiones grandes de AST.

| Metrica | Base | SFT v2 | GRPO v1 ck100 | GRPO v2 ck50 | Este modelo (v2 ck100) |
|---|---|---|---|---|---|
| BFCL non-live AST | 87,90 | 87,17 | 88,60 | 87,29 | 88,56 |
| BFCL live AST | 76,61 | 75,94 | 78,76 | 75,72 | 77,72 |
| Irrelevancia (non-live) | 89,58 | 90,83 | 87,08 | 93,75 | 89,58 |
| Irrelevancia live | 81,22 | 76,47 | 73,19 | 84,50 | 79,52 |
| IFEval prompt strict | 83,18 | 81,70 | 81,15 | 81,70 | 81,33 |
| GSM8K 5-shot flexible (500) | 90,8 | 92,2 | 93,0 | 92,6 | 92,4 |
| MMLU zero-shot subset (570) | 71,58 | 70,88 | 70,70 | 70,35 | 70,53 |
| Held-out (264) exact / partial | 0,697 / 0,857 | 0,780 / 0,900 | 0,758 / 0,884 | 0,769 / 0,896 | 0,758 / 0,887 |

El checkpoint v2 ck50 fue descartado como candidato por sobre-abstencion (AST oficial por debajo del base). Donde este modelo queda por debajo del base: irrelevancia live (79,52 frente a 81,22), relevancia live (81,25 frente a 87,50, un solo item de 16), IFEval prompt strict (81,33 frente a 83,18) y el subconjunto de MMLU (70,53 frente a 71,58).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8-9 GB solo para los pesos, mas overhead de activaciones y cache KV; presupuesto practico de 10-12 GB.
- GPU recomendadas: A100 o H100 para despliegue de produccion con concurrencia; RTX 4090, RTX 3090 o L40S para servicio de baja latencia en una sola GPU.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090); en tarjetas de 8 GB requeriria cuantizacion, que no esta publicada en el repositorio.
- Opciones de despliegue: transformers (referencia del autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo); vLLM, llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling (BFCL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-toolcall-grpo-v2-ck100 | 4,02B | no disponible | non-live AST 88,56; live AST 77,72 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | non-live AST 87,90; live AST 76,61 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 + SFT v2 (mismo autor) | 4,02B | no disponible | non-live AST 87,17; live AST 75,94 | Apache-2.0 | Hugging Face (mismo pipeline) |
| Alternativas de tool calling de 4B de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas informativa es contra el modelo base y contra las etapas intermedias del mismo pipeline, que son los unicos datos publicados. No se dispone de resultados de modelos de terceros medidos con la misma configuracion de bfcl-eval en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente para function calling de un solo turno; el autor advierte explicitamente que no lo evaluo en agentes multi-turno.
- Regresion respecto al base en irrelevancia live (79,52 frente a 81,22) y en relevancia live (81,25 frente a 87,50), esta ultima sobre un unico item de 16, por lo que la medida es muy ruidosa.
- Ligera perdida en capacidades generales: IFEval prompt strict y subconjunto de MMLU quedan por debajo del base.
- Benchmarks con una sola semilla por celda; el ruido de BFCL es de ±0,7 puntos en las divisiones grandes de AST, por lo que diferencias menores no son concluyentes.
- Riesgo de alucinacion en los argumentos de las llamadas: no se documentan tasas de error por argumento, solo AST agregado.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingue en tool calling.
- Longitud de contexto no confirmada en la informacion; conviene verificar la del modelo base antes de usarlo con prompts largos.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen xLAM-irrelevance bajo CC-BY-4.0, lo que exige mantener la atribucion correspondiente.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, publicado para una competicion; no hay evidencia de uso en produccion.
- No hay versiones cuantizadas publicadas en el repositorio, lo que limita el despliegue en GPUs de 8 GB o menos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/venkatchm/qwen3-4b-toolcall-grpo-v2-ck100
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Writeup del proyecto: https://huggingface.co/spaces/venkatchm/halo-toolrl-writeup
- Codigo y recetas (rama `work`, carpeta `toolrl-project/`): https://github.com/venkatchm/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/venkatchm/halo-toolrl-data
- Framework Halo 1.3.0: https://github.com/whitecircle/halo
