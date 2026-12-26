# tahadhiab/llama-3.2-3b-sft-function-calling-qlora

## Resumen

`tahadhiab/llama-3.2-3b-sft-function-calling-qlora` es un adaptador LoRA (PEFT) que especializa el modelo base `unsloth/Llama-3.2-3B-bnb-4bit` (Llama 3.2 3B cuantizado en 4 bits) en la generacion de llamadas a funciones en formato JSON de un solo turno. El autor es `tahadhiab` y el trabajo se presenta como un proyecto final ("SFT Capstone") de ajuste supervisado.

El problema que resuelve es concreto: el modelo base, sin ajuste, rara vez produce llamadas a funciones bien formadas y casi nunca acierta los argumentos (0 % de coincidencia exacta en argumentos antes del SFT). Tras el ajuste con QLoRA sobre 3.000 ejemplos de `glaiveai/glaive-function-calling-v2`, el adaptador alcanza un 100 % de JSON valido, un 100 % de acierto en el nombre de la funcion y un 97 % de coincidencia exacta de argumentos en un conjunto de test de 300 ejemplos con decodificacion greedy.

Es relevante porque demuestra un flujo completo de ajuste reproducible en una unica GPU consumer (Tesla T4 de 14,5 GiB) con pico de 8,77 GiB de VRAM y 24,27 minutos de entrenamiento, y porque expone de forma transparente las metricas antes y despues del ajuste y una ablacion controlada de rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) con adaptador LoRA aplicado sobre el modelo base cuantizado |
| Parametros totales | Aproximadamente 3,2 mil millones en el modelo base; adaptador LoRA de rango 16 (tamano del repo 0,1 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No especificada en la model card; hereda la del modelo base Llama 3.2 3B (no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | El base se distribuye en 4 bits NF4 con doble cuantizacion (`bnb-4bit`); el adaptador se mantiene en precision de entrenamiento |
| Idiomas soportados | Ingles (`language: en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adaptador PEFT) sobre el base `unsloth/Llama-3.2-3B-bnb-4bit` |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA de rango `r=16` y `alpha=32` sobre el modelo base `unsloth/Llama-3.2-3B-bnb-4bit`, cargado con `BitsAndBytesConfig` en 4 bits NF4 y doble cuantizacion, con tipo de computo `float16`. El entrenamiento se realiza con las librerias Unsloth y TRL y aplica *loss masking* de solo completacion (es decir, la perdida se calcula unicamente sobre la parte de la respuesta "Function Call" y no sobre los segmentos de esquema de herramientas y pregunta del usuario). La ejecucion se hizo en una NVIDIA Tesla T4 con 14,562 GiB de VRAM y semilla fija 42.

El dataset es `glaiveai/glaive-function-calling-v2` (commit `e7f4b6456019f5d8bcb991ef0dd67d8ff23221ac`), dividido en 3.000 ejemplos de entrenamiento, 300 de validacion y 300 de test, con huellas SHA-256 disjuntas y 0 solapamiento de prompts. Se utiliza una plantilla propia de modelo base, no los tokens nativos de tool calling de Llama 3 Instruct, compuesta por secciones `### Tools:`, `### User:` y `### Function Call:` seguida de un objeto JSON con las claves `name` y `arguments` y terminada con el token `<|end_of_text|>` (ID 128001).

No se menciona RLHF, DPO ni datos adicionales de alineacion en la informacion disponible.

## Capacidades

- Generacion de llamadas a funciones en JSON de un solo turno (`{"name": ..., "arguments": {...}}`) a partir de un esquema de herramientas y una pregunta del usuario.
- Cumplimiento de formato JSON valido (100 % en test con decodificacion determinista).
- Seleccion correcta de la funcion y de sus argumentos: 100 % de acierto de nombre y 97 % de coincidencia exacta de argumentos en 300 ejemplos.
- Finalizacion limpia con token EOS (100 % en test) gracias al ajuste con token `<|end_of_text|>`.
- Capacidad multilingue: limitada al ingles segun la model card.
- No dispone de soporte nativo de tool calling de Llama 3 Instruct, ni de modo de razonamiento, vision, audio ni agentes multi-paso; es un adaptador de un solo turno.
- Reproducibilidad de evaluacion: el autor fija `do_sample=False`, `max_new_tokens=256` y `eos_token_id=128001`.

## Casos de uso

- Despacho de llamadas a APIs en flujos de automatizacion: dado un esquema de herramientas y una peticion del usuario, el modelo emite la llamada JSON lista para validar contra el esquema y ejecutar en un backend. Adecuado por su 100 % de JSON valido y 100 % de nombre correcto en test.
- Asistentes de chat con integracion de acciones simples: un chatbot de soporte que decide una accion concreta (consultar pedido, crear ticket) en un turno. Encaja porque el adaptador esta entrenado para un solo turno con esquema explicito.
- Prototipado de pipelines de function calling en entornos con VRAM limitada: con el base en 4 bits y el adaptador de 0,1 GB cabe en una T4 o incluso en GPUs consumer, lo que permite iterar sin clústeres.
- Material docente y de investigacion: como ejemplo reproducible de SFT con QLoRA, loss masking de completacion y evaluacion por metricas exactas, con notebook de Kaggle y repositorio de codigo asociados.
- Generacion de datos sinteticos de llamadas a funciones: usar el modelo para etiquetar pares (esquema, peticion) -> llamada JSON valida en pipelines de aumento de datos, filtrando por validacion contra el esquema.
- Pruebas de integracion y CI de funciones: genera llamadas plausibles para esquemas de herramientas definidos en tests y comprobar que los argumentos cumplen los tipos esperados, aprovechando la alta tasa de coincidencia exacta de argumentos.
- Base para un ajuste posterior: el adaptador puede servir de punto de partida para ampliar a nombres de funciones propios con un conjunto reducido de ejemplos.

## Benchmarks y rendimiento

Resultados en el conjunto de test held-out (`n=300`, decodificacion greedy, `do_sample=False`, `max_new_tokens=256`, `eos_token_id=128001`):

| Metrica | Antes del SFT (modelo base) | Despues del SFT (`r=16, alpha=32`) | Cambio |
|---|---:|---:|---:|
| JSON valido | 246/300 (82,0 %) | 300/300 (100,0 %) | +18,0 puntos |
| Acierto de nombre de funcion | 169/300 (56,3 %) | 300/300 (100,0 %) | +43,7 puntos |
| Coincidencia exacta de argumentos | 0/300 (0,0 %) | 291/300 (97,0 %) | +97,0 puntos |
| Parada limpia con EOS | 209/300 (69,7 %) | 300/300 (100,0 %) | +30,3 puntos |

Ablacion controlada en validacion (`n=300`):

| Ejecucion | Variable cambiada | VRAM pico | Tiempo de entrenamiento | JSON valido | Nombre de funcion | Argumentos |
|---|---|---:|---:|---:|---:|---:|
| Run 1 (`r=8`) | `r=8, alpha=16` | 10,280 GiB | 20,50 min (1.229,9 s) | 300/300 (100,0 %) | 300/300 (100,0 %) | 291/300 (97,0 %) |
| Run 2 (`r=16`, seleccionado) | `r=16, alpha=32` | 8,767 GiB | 24,27 min (1.456,2 s) | 300/300 (100,0 %) | 300/300 (100,0 %) | 292/300 (97,3 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM de entrenamiento: pico de 8,767 GiB para la configuracion seleccionada (`r=16`) y 10,280 GiB para `r=8`, medidos en una NVIDIA Tesla T4 de 14,562 GiB.
- VRAM de inferencia: no se reporta cifra; el modelo base en 4 bits NF4 con doble cuantizacion suele requerir del orden de 2-3 GB de pesos, mas el overhead de activaciones y el adaptador, lo que lo hace viable en GPUs consumer (no hay medicion explicitada en la informacion proporcionada).
- GPU recomendadas: Tesla T4 para entrenamiento; para inferencia, el autor solo referencia el base `unsloth/Llama-3.2-3B-bnb-4bit` en 4 bits; no se listan A100, H100 ni RTX 4090 de forma explicita.
- Opciones de despliegue: el codigo de uso emplea `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`), `BitsAndBytesConfig` y `peft` (`PeftModel`). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste en llamadas a funciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahadhiab/llama-3.2-3b-sft-function-calling-qlora` | ~3,2B (base) + LoRA r=16 | Heredado de Llama 3.2 3B (no disponible en la ficha) | JSON valido 100 %, nombre 100 %, argumentos 97 % (test n=300) | Apache 2.0 | Hugging Face, repo de 0,1 GB |
| `unsloth/Llama-3.2-3B-bnb-4bit` (modelo base) | ~3,2B | Heredado de Llama 3.2 3B | JSON valido 82,0 %, nombre 56,3 %, argumentos 0,0 % | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct (tool calling nativo) | ~3,2B | Heredado de Llama 3.2 3B | No evaluado en la informacion disponible | Llama 3.2 Community License | Hugging Face |
| Llama 3.2 1B / 3B en otras librerias de tool calling | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de terceros de la misma tarea no se puede cuantificar: la informacion solo incluye la evaluacion del adaptador frente a su propio modelo base.

## Limitaciones y advertencias

- Ambito restringido a llamadas de un solo turno: no esta entrenado para cadenas de herramientas, llamadas paralelas, agentes multi-paso ni conversaciones multi-turno con estado.
- Plantilla propietaria: no usa los tokens nativos de tool calling de Llama 3 Instruct, por lo que no es intercambiable con pipelines que esperan ese formato ni con procesadores de chat estandar sin ajuste.
- Idioma: la model card declara solo ingles; el comportamiento en castellano no esta evaluado.
- Dependencia del modelo base cuantizado: el adaptador se entreno sobre `unsloth/Llama-3.2-3B-bnb-4bit` (commit `cd129a0e0b128fe4fb01e1bdca5e9af6a0c9a5d6`); cargarlo sobre otro checkpoint del base puede degradar los resultados.
- No es un modelo completo: el repositorio solo contiene el adaptador PEFT; cargarlo sin el base falla.
- Trazabilidad y adopcion baja: 0 descargas y creado el 23 de diciembre de 2026, sin resultados generales de benchmarks (MMLU, HumanEval) que permitan valorar capacidades fuera del function calling.
- Riesgo de alucinacion en llamadas: aunque el JSON es valido y los argumentos coinciden en el 97 % de los casos, el modelo puede emitir funciones o argumentos plausibles pero no presentes en el esquema; se recomienda validar siempre contra el esquema antes de ejecutar.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial efectivo requiere revisar tambien la licencia y condiciones del modelo base distribuido por Meta.
- Sin datos de latencia, throughput ni consumo en produccion; no se han publicado mediciones en GPUs distintas de la T4.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/llama-3.2-3b-sft-function-calling-qlora
- Repositorio GitHub del proyecto: https://github.com/tahadeab-ai/sft-function-calling-capstone
- Notebook de Kaggle (v5): https://www.kaggle.com/code/tahadhiab/sft-function-calling-capstone
- Dataset: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-bnb-4bit
