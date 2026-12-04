# tensorhydra/gemma-4-developer-agent-adapters

## Resumen

Gemma 4 Developer Agent — LoRA adapters es un repositorio de adaptadores PEFT de tipo LoRA publicados por el usuario tensorhydra sobre el modelo base `google/gemma-4-31b-it-qat-w4a16-ct`. No se trata de un modelo completo, sino de dos conjuntos de pesos de adaptacion (variantes `v7-verra` y `v9-edit`) entrenados para la competicion de Kaggle "Google – The Gemma 4 Developer Agent" (2026), ya cerrada. El objetivo declarado es el ajuste fino orientado a tareas de ingenieria de software y agentes de programacion.

El modelo base es una variante de Gemma 4 de 31 mil millones de parametros, ajustada por instrucciones y cuantizada con QAT en formato w4a16 (pesos de 4 bits, activaciones de 16 bits). Los adaptadores anaden capacidad especifica para tareas de agente desarrollador, con un rango LoRA de 16 y alpha de 32 sobre los modulos de atencion y MLP. El repositorio ocupa 1,0 GB y contiene unicamente los pesos de adaptacion, no el modelo base.

La relevancia es principalmente documental y de investigacion: el autor publica los pesos como archivo de investigacion tras el cierre de la competicion, junto con codigo, prompts y documentacion bajo Apache-2.0 en un repositorio separado. Los resultados publicos son modestos (0,18 y 0,13 en el leaderboard publico) y el propio autor advierte de que la senal del leaderboard es ruidosa, por lo que las cifras no deben interpretarse como una medida fiable de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 4) con adaptadores PEFT LoRA |
| Parametros totales | No disponible para los adaptadores; el modelo base es de 31B (segun el identificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base: QAT w4a16 (pesos 4 bits, activaciones 16 bits); adaptadores en safetensors (precision no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (adaptadores como Model Derivatives de Gemma 4); codigo fuente Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

Detalles del adaptador LoRA:

| Parametro | Valor |
|---|---|
| Rank (r) | 16 |
| Alpha | 32 |
| Dropout | 0,0 |
| Modulos objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Task type | Causal language modelling |
| Tamano por variante | ~489,8 MB (489.840.784 y 489.840.816 bytes) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre un transformer decoder-only de la familia Gemma 4, en su variante de 31B ajustada por instrucciones y cuantizada con QAT en w4a16. El ajuste se realiza mediante LoRA de rango 16 y alpha 32 sobre los siete modulos lineales habituales (proyecciones de atencion y MLP), lo que permite modificar el comportamiento del modelo sin alterar los pesos base congelados.

El entrenamiento se enmarco en la competicion de Kaggle sobre agentes desarrolladores. La variante `v7-verra` se describe como un LoRA "compaction-aware" (consciente de compactacion de contexto) y obtuvo la mejor puntuacion publica del autor (0,18). La variante `v9-edit` continua el entrenamiento de v7 con una funcion de perdida NLL sobre tokens modificados (changed-token NLL), reduciendo la NLL de 1,254 a 1,066 en ocho issues reservados, con mejora en 7 de 8. Solo se modificaron 54 de 820 tensores respecto a v7. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible en la model card.

## Capacidades

- Generacion de texto y modelado de lenguaje causal (pipeline `text-generation`).
- Ajuste orientado a tareas de ingenieria de software y agentes de programacion, segun los tags del repositorio (`software-engineering`, `coding-agent`).
- Capacidad de continuacion y edicion de codigo dentro de flujos de agente desarrollador (inferida del proposito declarado; no se documentan capacidades especificas adicionales).
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre ajuste fino de agentes de codigo: el repositorio sirve como referencia reproducible para estudiar como un LoRA de rango 16 modifica el comportamiento de un modelo de 31B en tareas de reparacion de issues; el codigo y la documentacion de entrenamiento estan publicados bajo Apache-2.0.
- Reproduccion de experimentos de la competicion: permite replicar las variantes v7 y v9 con los checksums SHA-256 publicados y comparar con los resultados del leaderboard, util para validar metodologias de evaluacion ruidosas.
- Analisis de compactacion de contexto: la variante v7 se diseno como "compaction-aware", por lo que puede emplearse para estudiar como un agente gestiona la compactacion de historiales largos en tareas de desarrollo.
- Estudio de funciones de perdida sobre tokens modificados: la variante v9 aplica changed-token NLL, util para investigar tecnicas de entrenamiento que priorizan los tokens efectivamente cambiados en parches de codigo.
- Base para ajustes posteriores: al ser adaptadores PEFT sobre un modelo base gated, pueden servir como punto de partida para nuevos LoRA en dominios de ingenieria de software.
- Evaluacion comparativa de adaptadores: permite medir el impacto de cambios minimos (54 de 820 tensores) en el rendimiento de un agente, con la advertencia de que el efecto de reparacion quedo sin medir.

## Benchmarks y rendimiento

| Variante | Ref. Kaggle | Puntuacion publica | Descripcion |
|---|---|---:|---|
| `v7-verra` | 59099835 | 0,18 | LoRA r16 compaction-aware; mejor resultado publico |
| `v9-edit` | 59245737 | 0,13 | Continuacion de v7 con changed-token NLL; 54/820 tensores modificados |
| v8 | 59193994 | 0,13 | Reutiliza el adaptador v7; no duplicado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte de que el leaderboard publico es una muestra ruidosa: un bundle de 31B sin cambios puntuo entre 7 y 12 de 58 tareas publicas en 11 repeticiones, y repeticiones identicas byte a byte discreparon en el 8,7% de las comparaciones emparejadas. La NLL de tokens modificados paso de 1,254 a 1,066 en ocho issues reservados (7/8 mejoraron), pero la comparacion de reparacion emparejada no se completo por agotamiento de cuota de GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base de 31B en w4a16; los adaptadores anaden ~490 MB por variante. No se proporciona una cifra concreta en la informacion disponible.
- GPU recomendadas: no disponible en la model card; por el tamano del base (31B) se requiere hardware de clase profesional (A100, H100) o configuraciones multi-GPU, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: no confirmado; el modelo base de 31B cuantizado a 4 bits es exigente y no se documenta su encaje en GPUs de consumo.
- Opciones de despliegue: carga via `transformers` + `peft` (ejemplo oficial con `AutoModelForCausalLM` y `PeftModel`). No se documentan vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA para agentes de codigo sobre Gemma 4) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Los resultados publicos (0,18 y 0,13) proceden de un leaderboard ruidoso; el propio autor advierte de que las cifras no son evidencia fiable de calidad y que repeticiones identicas discrepan.
- El efecto de reparacion de la variante v9 no se midio: la comparacion emparejada planificada no se completo por falta de cuota de GPU.
- El modelo base esta gated en Hugging Face y requiere aceptar los Gemma Terms; los adaptadores son Model Derivatives y estan sujetos a la Gemma Prohibited Use Policy.
- Restricciones de licencia: uso comercial condicionado a los Gemma Terms of Use; el codigo fuente es Apache-2.0, pero los pesos no.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico, limitaciones de contexto o idioma; esa informacion no esta disponible.
- No se incluyen textos de tareas, snapshots de repositorios, parches gold, tests ocultos ni transcripciones por tarea, lo que limita la evaluacion independiente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario nulos.

## Enlaces

- Hugging Face: https://huggingface.co/tensorhydra/gemma-4-developer-agent-adapters
- Modelo base: https://huggingface.co/google/gemma-4-31b-it-qat-w4a16-ct
- Repositorio fuente: https://github.com/kelvinweijun/gemma-4-developer-agent
- Hallazgos de investigacion: https://github.com/kelvinweijun/gemma-4-developer-agent/blob/main/docs/research-findings.md
- Historial de envios: https://github.com/kelvinweijun/gemma-4-developer-agent/blob/main/docs/submission-history.md
- Reproducibilidad: https://github.com/kelvinweijun/gemma-4-developer-agent/blob/main/docs/reproducibility.md
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
