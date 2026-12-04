# PTTREP/bfcl-v4-qwen3-32b-code-implementation-lora

## Resumen

El repositorio `PTTREP/bfcl-v4-qwen3-32b-code-implementation-lora` contiene un adaptador LoRA de PEFT (no los pesos completos) para el modelo base Qwen3-32B, publicado por el usuario PTTREP. El adaptador se ha entrenado para una tarea muy concreta: generar una llamada a herramienta en formato JSON (nombre de la función y argumentos) a partir de una petición de un solo turno del benchmark BFCL V4 y de la documentación de las herramientas candidatas. No es un modelo de propósito general, sino un artefacto de experimentación sobre tool calling.

La relevancia del artefacto es acotada y de carácter metodológico: el autor compara el adaptador contra el modelo base sin adaptar sobre un conjunto de test propio de 800 preguntas y reporta que el adaptador selecciona el nombre de herramienta correcto en 794/800 casos, pero que el modelo base sin adaptar supera al adaptador en la comprobación de llamada completa (714/800 frente a 703/800). Es decir, el adaptador mejora la selección de herramienta pero no la calidad global de la llamada en ese split.

Arquitectura, tamaño y contexto corresponden al modelo base Qwen3-32B (transformer denso de 32 mil millones de parámetros); el adaptador añade únicamente matrices LoRA de bajo rango sobre las proyecciones lineales. El repositorio ocupa 0,5 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-32B |
| Parametros totales | 32B en el modelo base; el adaptador LoRA es de rango 16 (tamaño del repo: 0,5 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-32B) |
| Tipos de cuantizacion | el entrenamiento uso carga 4-bit NF4 del base; el adaptador se distribuye en safetensors (bf16/fp32 segun PEFT) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el base Qwen/Qwen3-32B) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32, dropout 0,05, aplicado a todas las proyecciones lineales del modelo base Qwen3-32B (revision `9216db5781bf21249d130ec9da846c4624c16137`). El entrenamiento se realizo con el base cargado en 4-bit NF4, learning rate 1e-4, 3 epocas y semilla 42, sobre 400 ejemplos personalizados de BFCL de un solo turno repartidos entre las categorias `simple_python`, `multiple`, `live_simple` y `live_multiple`, con 549 definiciones de herramienta unicas. El autor indica explicitamente que no se trata del split oficial del leaderboard de BFCL.

La innovacion metodologica del experimento es la forma de la documentacion de entrenamiento: el autor denomina "Implementation-hypothesis CODE" a una de cuatro variantes de reescritura de la documentacion de las herramientas, cuyos prompts exactos estan en el pipeline de GitHub enlazado. El protocolo de salida es una unica llamada JSON canonica dentro de etiquetas `tool_call`, con el modo de razonamiento (thinking) desactivado. El fichero de pesos del adaptador es identico byte a byte al checkpoint de entrenamiento (SHA-256 `353050816503adb180a913c75e568c78c9fbf0e514ef9ec95839f34e76e8c986`).

## Capacidades

- Generacion de llamadas a herramienta en JSON: produce nombre de funcion y argumentos a partir de una peticion y de la documentacion de herramientas candidatas.
- Seleccion de herramienta entre un conjunto de candidatas (549 definiciones distintas en entrenamiento).
- Tool calling en formato estructurado dentro de etiquetas `tool_call`.
- Razonamiento desactivado: el protocolo de entrenamiento y evaluacion usa thinking desactivado.
- Capacidades generales de generacion de texto y conversacion heredadas del base Qwen3-32B (no evaluadas en este repositorio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio, agentes multi-paso: no disponibles en la informacion proporcionada (el experimento es de un solo turno).

## Casos de uso

- Investigacion sobre formatos de documentacion de herramientas: comparar como distintas reescrituras de la documentacion de una API afectan a la tasa de acierto en la seleccion de herramienta, usando este adaptador como una de las variantes.
- Reproduccion de experimentos de tool calling sobre BFCL V4: cargar el adaptador sobre el base fijado y ejecutar el script de evaluacion del autor para replicar las cifras de seleccion de herramienta y de llamada completa.
- Prototipado de asistentes con function calling en un solo turno: el adaptador puede servir para generar llamadas JSON estructuradas en flujos donde la documentacion de herramientas se proporciona en el prompt.
- Analisis de degradacion frente al base: el resultado (mejor seleccion de nombre, peor tasa de llamada completa que el base) es util para estudiar el trade-off entre especializacion en el nombre de la funcion y fidelidad de los argumentos.
- Base para ablaciones de hiperparametros LoRA: el repositorio documenta rango, alpha, dropout, epocas y semilla, lo que facilita reentrenar variantes y comparar.
- Docencia y formacion en PEFT: ejemplo compacto (0,5 GB) de adaptador LoRA sobre un modelo de 32B con protocolo de evaluacion reproducible.

## Benchmarks y rendimiento

Evaluacion del autor sobre 800 preguntas propias de un solo turno (documentos de herramienta en JSON original de BFCL, no reescritos):

| Metrica | Adaptador LoRA | Base Qwen3-32B sin adaptar |
|---|---|---|
| Nombre de herramienta correcto | 794/800 | no disponible |
| Llamada completa valida (checker BFCL) | 703/800 | 714/800 |

El autor advierte que estas cifras provienen de un unico split y una unica semilla de entrenamiento, y que no establecen una mejora general ni la fidelidad semantica de las reescrituras. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el base Qwen3-32B en bf16 requiere aproximadamente 64 GB; en 4-bit NF4, alrededor de 18-20 GB mas el overhead del adaptador (0,5 GB) y del contexto.
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB, L40S o RTX 6000 Ada para cuantizacion 4-bit.
- GPU de consumo: en 4-bit puede caber en una RTX 4090 (24 GB) con contexto moderado; en 8-bit o bf16 no cabe en GPUs de consumo.
- Despliegue: transformers + peft (ruta documentada por el autor); vLLM y TGI admiten adaptadores LoRA sobre el base; llama.cpp/Ollama requeririan fusionar el adaptador en el base antes de convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3-32B) | 32B + LoRA r16 | no disponible | Tool calling BFCL V4, un turno | apache-2.0 | Hugging Face (25 descargas) |
| Qwen/Qwen3-32B (base) | 32B | no disponible | Proposito general | apache-2.0 | Hugging Face |
| Otros adaptadores BFCL de la comunidad | no disponible | no disponible | Tool calling | variable | no disponible |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No contiene los pesos del base: es solo un adaptador; requiere descargar Qwen3-32B en la revision fijada.
- El resultado principal es negativo en la metrica de llamada completa: el adaptador (703/800) queda por debajo del base (714/800), por lo que no debe presentarse como una mejora general de tool calling.
- Entrenado con 400 ejemplos y una sola semilla; el autor reconoce que no se puede extrapolar a mejora general ni a fidelidad semantica.
- El conjunto de evaluacion es propio y no es el split oficial de BFCL; las cifras no son comparables con el leaderboard.
- Entrenado solo para peticiones de un solo turno; no hay evidencia de comportamiento en conversaciones multi-turno ni en razonamiento multi-paso.
- Thinking desactivado por protocolo; el comportamiento con thinking activado no esta documentado.
- Riesgo de alucinacion en nombres de herramienta o argumentos fuera de la distribucion de entrenamiento.
- Sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; la evaluacion no reporta cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el base Qwen3-32B tiene sus propios terminos que deben respetarse.
- Repositorio con muy poca traccion (25 descargas, 0 likes) y sin mantenimiento documentado; el autor lo presenta como experimento, no como artefacto de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/PTTREP/bfcl-v4-qwen3-32b-code-implementation-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Pipeline de reescritura (GitHub): https://github.com/zhenwu0831/PTTREP/tree/bfcl-v4-rewrite-pipeline/bfcl_v4_rewrite
- Script de evaluacion: https://github.com/zhenwu0831/PTTREP/blob/bfcl-v4-rewrite-pipeline/bfcl_v4_rewrite/scripts/eval_tool_selection_struct.py
