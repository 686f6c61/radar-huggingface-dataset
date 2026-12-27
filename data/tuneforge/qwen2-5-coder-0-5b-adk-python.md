# tuneforge/qwen2.5-coder-0.5b-adk-python

## Resumen

`tuneforge/qwen2.5-coder-0.5b-adk-python` es un adaptador LoRA publicado por tuneforge sobre el modelo base `Qwen/Qwen2.5-Coder-0.5B`, afinado para autocompletar codigo Python del repositorio `google/adk-python` (Agent Development Kit de Google) en el commit `229e79b64a`. No es un modelo de chat: su proposito es la finalizacion de codigo en editor, incluyendo relleno de huecos (fill-in-the-middle, FIM) mediante los tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle`.

El adaptador se distribuye en formato PEFT (safetensors) para su uso con `transformers` y tambien como GGUF para cargarlo con `llama-server` sobre una copia cuantizada Q8_0 del modelo base. La evaluacion declarada por el autor es modesta pero medible: 85,0% de tokens exactos frente al 84,2% del modelo base, es decir, un 5% menos de errores sobre un conjunto de 96 fragmentos de 16 archivos (7.972 tokens).

Su relevancia es acotada y practica: demuestra un flujo de especializacion de bajo coste (entrenamiento en CPU, una pasada, 224 pasos) para asistentes de codigo locales que corren en un portatil, con la advertencia de que el repo tiene 0 descargas y 0 likes en el momento de la consulta y que el autor no publica datos de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder 0.5B; rango 16 en todas las capas lineales |
| Parametros totales | No disponible (el recuento del hub no esta verificado; el modelo base tiene 0,5B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 del modelo base para uso con llama.cpp; el adaptador se distribuye como `adapter.gguf` y como safetensors PEFT |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 sobre todas las capas lineales del modelo base Qwen2.5-Coder 0.5B, un transformer decoder-only de 0,5B de parametros. El entrenamiento uso 1.792 ejemplos extraidos del repositorio `google/adk-python` en el commit `229e79b64a`: huecos a rellenar (FIM) y cuerpos de funciones documentadas. La configuracion fue learning rate 0,0002, una sola pasada, 224 pasos de hasta 8 ejemplos con un maximo de 768 tokens por ejemplo, ejecutada en CPU y en precision media. No se menciona uso de RLHF ni DPO.

La evaluacion se realizo sobre 96 fragmentos de codigo de 16 archivos excluidos del entrenamiento (7.972 tokens en total), prediciendo token a token con el primer token de cada respuesta dado como prefijo y descartando archivos que son copias de codigo de entrenamiento. La metrica es la proporcion de tokens exactos, no la ejecucion del codigo. El autor indica que la mejora sobre el base es pequena pero superior al azar cuando cada archivo cuenta una vez, y remite a `score.json` para el desglose por archivo.

## Capacidades

- Autocompletado de codigo Python en editor, orientado al dominio del repositorio `google/adk-python`.
- Relleno de huecos (fill-in-the-middle) con los tokens `fim_prefix`, `fim_suffix` y `fim_middle`.
- Generacion de texto condicionada a un prefijo y un sufijo de codigo.
- Integracion con los plugins `llama.vscode` y `llama.vim` a traves de `llama-server` en el puerto 8012.
- No esta disenado para conversacion: el autor indica explicitamente que "no chatea".
- Tool calling, agentes, razonamiento multietapa, vision y audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Autocompletado en Visual Studio Code: el adaptador se sirve con `llama-server --lora adapter.gguf` y el plugin `llama.vscode` lo detecta en el puerto 8012, ofreciendo sugerencias de codigo Python dentro de archivos del estilo de `adk-python`.
- Autocompletado en Vim/Neovim: el mismo servidor es consumido por `llama.vim`, lo que permita completar codigo en terminales y entornos sin GUI.
- Relleno de huecos en refactorizaciones: usando la plantilla FIM se puede insertar el cuerpo de una funcion entre su firma y su cierre, como en el ejemplo del model card con `get_weather` y `LlmAgent`.
- Prototipado local sin GPU: el adaptador se entreno en CPU y corre en portatil con el base en Q8_0, lo que lo hace adecuado para entornos de desarrollo con recursos limitados.
- Generacion de esqueletos de agentes ADK: el ejemplo del model card muestra la produccion de campos como `name`, `model` y `tools` al completar la instanciacion de `LlmAgent`, lo que puede servir de plantilla para agentes basicos.
- Estudio de flujos de especializacion con LoRA: por su coste de entrenamiento (224 pasos, una pasada, CPU) sirve como referencia reproducible para experimentar con adaptadores sobre un repositorio concreto antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Unica medicion publicada por el autor: proporcion de tokens exactos en 96 fragmentos de 16 archivos excluidos del entrenamiento (7.972 tokens), con el primer token de cada respuesta dado como prefijo.

| Modelo | Tokens exactos |
|---|---|
| Qwen2.5-Coder-0.5B (base) | 84,2% |
| Adaptador LoRA (`tuneforge/qwen2.5-coder-0.5b-adk-python`) | 85,0% |

El autor senala que la mejora equivale a un 5% menos de errores y que el test mide tokens, no ejecuta el codigo. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. El modelo base tiene 0,5B de parametros (dato del nombre, no verificado) y el adaptador LoRA es de rango 16, por lo que la huella es pequena y se ejecuta en CPU segun el propio autor.
- GPU recomendadas: no disponibles. El autor indica que corre en un portatil y que el entrenamiento se hizo en CPU.
- Cabe en GPU consumer: si, segun el autor el modelo corre en portatil; no se especifican modelos de GPU concretos (RTX 4090, etc.: no disponible).
- Opciones de despliegue: `llama-server` con `--lora adapter.gguf` y base `ggml-org/Qwen2.5-Coder-0.5B-Q8_0-GGUF` en el puerto 8012; `transformers` + `peft` + `torch` en Python con `PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tuneforge/qwen2.5-coder-0.5b-adk-python` | adaptador LoRA sobre 0,5B (no verificado) | no disponible | 85,0% tokens exactos en su test interno | Apache 2.0 | Hub HF, 0 descargas |
| `Qwen/Qwen2.5-Coder-0.5B` (base) | 0,5B segun nombre | no disponible | 84,2% en el mismo test del adaptador | Apache 2.0 | Hub HF |
| `ggml-org/Qwen2.5-Coder-0.5B-Q8_0-GGUF` | copia Q8_0 del base | no disponible | no disponible | Apache 2.0 | Hub HF (cuantizacion oficial comunitaria) |
| Otros modelos de ~0,5B para autocompletado Python | no disponible | no disponible | no disponible | no disponible | no disponible |

El adaptador es comparable al base y a su cuantizacion Q8_0; no se dispone de datos para compararlo con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Conocimiento acotado al repositorio en el commit `229e79b64a` y solo a una parte: los ejemplos provienen de un maximo de 300 archivos.
- Modelo pequeno: el autor indica que "un modelo mas grande escribe mejor codigo" y recomienda revisar las sugerencias antes de aceptarlas.
- La evaluacion mide tokens exactos y no ejecuta el codigo, por lo que no valida correccion funcional ni sintactica.
- El test tiene un tamano reducido (96 fragmentos, 16 archivos, 7.972 tokens) y el autor admite que "un ejemplo no prueba nada".
- No es un modelo de chat: no conviene usarlo para conversacion ni tareas generales de razonamiento.
- Riesgo de alucinacion en APIs y campos no vistos en el repositorio de entrenamiento; el ejemplo del model card muestra a la base generando campos como `llm="gpt-3.5-turbo"` o `temperature=0.7` que no corresponden a la API de ADK, y el adaptador tiende a repetir lineas de comentario en el ejemplo mostrado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el foco declarado es codigo Python.
- Licencia: Apache 2.0 en adaptador y base; el codigo de entrenamiento es Apache 2.0 (Copyright Google LLC) con copia en `SOURCE_LICENSE`. El autor declara explicitamente que el modelo no esta hecho ni respaldado por Google.
- El repo figura con 0 descargas y 0 likes, y el tamano del repo es 0.0 GB en los metadatos del hub, por lo que conviene verificar la integridad de los artefactos antes de usarlos en produccion.
- El recuento de parametros del hub no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de ese dato.

## Enlaces

- Hugging Face: https://huggingface.co/tuneforge/qwen2.5-coder-0.5b-adk-python
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Cuantizacion Q8_0 usada con llama-server: https://huggingface.co/ggml-org/Qwen2.5-Coder-0.5B-Q8_0-GGUF
- Repositorio de entrenamiento: https://github.com/google/adk-python
- Commit concreto: https://github.com/google/adk-python/tree/229e79b64a74cfabbec5672c37380e4289f97979
- Adaptador GGUF: https://huggingface.co/tuneforge/qwen2.5-coder-0.5b-adk-python/resolve/main/adapter.gguf
- TuneForge: https://tuneforge.me
