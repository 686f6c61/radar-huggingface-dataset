# tuneforge/qwen2.5-coder-0.5b-openai-agents-python

## Resumen
`tuneforge/qwen2.5-coder-0.5b-openai-agents-python` es un adaptador LoRA (PEFT) sobre el modelo base Qwen2.5-Coder-0.5B, desarrollado por TuneForge y especializado en autocompletado de codigo Python en el contexto del repositorio `openai/openai-agents-python` (commit `f0a2af8585`). No es un modelo conversacional: su tarea es la completacion de codigo en editor, incluyendo relleno de huecos (*fill-in-the-middle*, FIM) mediante las etiquetas especificas `fim_prefix`, `fim_suffix` y `fim_middle`.

El entrenamiento consistio en 1.800 ejemplos extraidos del repositorio (huecos a rellenar y cuerpos de funciones documentadas), aplicando LoRA de rango 16 sobre todas las capas lineales con un unico pase de 225 pasos. El modelo base tiene 0.5 mil millones de parametros, lo que lo sitúa en el rango de modelos ejecutables en portatil y con integracion directa en plugins de editor como `llama.vscode` y `llama.vim` via `llama-server`.

Su relevancia es practica y acotada: demuestra el flujo de ajuste fino ligero sobre un modelo pequeno para asistentes de codigo, aunque la mejora frente al modelo base es modesta (76,8% frente a 75,2% de tokens exactos en el conjunto de prueba del propio autor). La licencia Apache 2.0 y la disponibilidad de pesos en formato GGUF para direccionar LoRA facilitan su despliegue reproducido en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-0.5B); adaptador LoRA de rango 16 sobre todas las capas lineales |
| Parametros totales | 0.5B en el modelo base (el adaptador LoRA acompana, no sustituye) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; se menciona una copia 8-bit del modelo base (`Qwen2.5-Coder-0.5B-Q8_0-GGUF`) para uso con llama.cpp |
| Idiomas soportados | no disponibles en la metadata; por especializacion, Python |
| Licencia | Apache 2.0 (adaptador y modelo base). El codigo de entrenamiento procede de openai/openai-agents-python bajo licencia MIT, Copyright (c) 2025 OpenAI |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF (`adapter.gguf`) |

## Arquitectura y entrenamiento
El plano base es Qwen2.5-Coder-0.5B, un transformer decoder-only autoregresivo de 0.5B parametros. Sobre el se aplica un adaptador LoRA de rango 16 en todas las capas lineales, entrenado con un learning rate de 0.0002 y un unico pase (una epoca) de 225 pasos, con lotes de hasta 8 ejemplos y una longitud maxima de 768 tokens por ejemplo. El entrenamiento se ejecuto en CPU en media precision.

El conjunto de datos consta de 1.800 ejemplos extraidos del repositorio `openai/openai-agents-python` en el commit `f0a2af8585`, combinando huecos a rellenar (formato FIM) y cuerpos de funciones documentadas. Los ejemplos provienen de como maximo 300 archivos del repositorio. No se mencionan etapas de RLHF, DPO ni instruccion conversacional. En la evaluacion, el autor reserva 27 archivos como conjunto de prueba (96 fragmentos, 3.810 tokens en total), excluye archivos que son copias de codigo de entrenamiento y entrega el primer token de cada respuesta.

## Capacidades
- Completado de codigo Python en editor mediante relleno de huecos (fill-in-the-middle) con las etiquetas `fim_prefix`, `fim_suffix` y `fim_middle`.
- Prediccion autoregresiva de codigo restringida al dominio del repositorio `openai/openai-agents-python`.
- Compatible con `llama.cpp` (`llama-server --lora`), `llama.vscode` y `llama.vim`, que localizan automaticamente el servidor en el puerto 8012.
- Compatible con `peft` y `transformers` en Python para cargar el adaptador sobre el modelo base.
- No es un modelo conversacional: no esta disenado para chat ni dialogos multi-turno.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- Soporte multilingue: no disponible (la especializacion es Python; no consta en la model card).

## Casos de uso
- Autocompletado en editor para desarrolladores del repositorio `openai/openai-agents-python`: el adaptador genera continuaciones coherentes con el estilo del codigo del repositorio (por ejemplo, construir un `Agent` con `name`, `tools`, `model` y `model_settings`) usando el formato FIM que consumen `llama.vscode` y `llama.vim`.
- Integracion local en IDE en portatil: el modelo base (0.5B) y el adaptador GGUF pueden ejecutarse en CPU o GPU de consumo mediante `llama-server`, sin dependencia de servicios en la nube y con la latencia asociada a un modelo pequeno.
- Relleno de huecos en funciones documentadas: el adaptador aprende a completar el cuerpo de funciones a partir de su docstring, util en tareas de mantenimiento y generacion de plantillas.
- Automatizacion de ediciones guiadas en repositorios afines: servir como modelo de asistencia en pipelines de revision de codigo donde se requiera completar fragmentos concretos en el dominio de agentes de OpenAI.
- Reproduccion de experimentos de LoRA en PEFT: el modelo sirve como caso de estudio reproducible (hiperparametros publicados, conjunto de prueba reservado y `score.json` con conteos por archivo) sobre el que evaluar tecnicas de ajuste fino ligero.
- Ejemplo didactico de integracion `llama.cpp` + LoRA: el flujo con `llama-server --lora adapter.gguf` y el puerto 8012 puede reutilizarse como plantilla para desplegar otros adaptadores FIM en editores.

## Benchmarks y rendimiento
El autor publica una evaluacion propia (no benchmarks estandar) basada en prediccion token a token de codigo de 27 archivos reservados (96 fragmentos, 3.810 tokens en total), comparando con el modelo base:

| Modelo | Tokens exactos |
|---|---|
| Qwen2.5-Coder-0.5B | 75,2% |
| Este adaptador | 76,8% |

La mejora supone un 6% menos de errores segun el autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 0.5B parametros, por lo que cabe en GPU de consumo y en CPU, pero el autor no proporciona cifras de VRAM.
- GPU recomendadas: no especificadas; el entrenamiento se realizo en CPU en media precision, lo que indica que la inferencia es viable sin GPU dedicada.
- Cabe en GPU de consumo: si, en principio cualquier GPU con suficiente memoria para un modelo de 0.5B (no se dan cifras concretas).
- Opciones de despliegue: `llama-server` de llama.cpp con `--lora adapter.gguf` (base `Qwen2.5-Coder-0.5B-Q8_0-GGUF`), `llama.vscode`, `llama.vim`, y via PEFT/Transformers (`PeftModel.from_pretrained`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-Coder-0.5B) | 0.5B (base) + LoRA rango 16 | no disponible | 76,8% tokens exactos en test propio | Apache 2.0 | HF, PEFT, GGUF |
| Qwen2.5-Coder-0.5B (base) | 0.5B | no disponible en la info | 75,2% tokens exactos en el mismo test | Apache 2.0 | HF, GGUF (`Qwen2.5-Coder-0.5B-Q8_0-GGUF`) |
| Otros modelos de codigo de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Conocimiento acotado: el adaptador solo conoce el repositorio en el commit `f0a2af8585` y de forma parcial, dado que los ejemplos provienen de como maximo 300 archivos.
- Tamano reducido: con 0.5B parametros la calidad del codigo generado es limitada; el autor recomienda revisar cada sugerencia antes de aceptarla.
- Evaluacion superficial: la metrica del autor cuenta tokens exactos y no ejecuta el codigo, por lo que no garantiza correccion funcional.
- No conversacional: no debe usarse para chat, agentes ni razonamiento multi-paso; su ambito es la completacion FIM.
- Riesgo de alucinacion: el modelo puede generar llamadas a APIs o nombres inexistentes y, dado su dominio estrecho, reproducir patrones del repositorio de entrenamiento fuera de contexto.
- Licencias: el adaptador y el modelo base son Apache 2.0; el codigo usado para el ajuste es MIT (Copyright (c) 2025 OpenAI). El modelo no esta hecho ni respaldado por OpenAI.
- Desalineacion de cuantizacion: la copia GGUF usada con llama.cpp es 8-bit, por lo que las salidas pueden diferir ligeramente de las obtenidas en Python con el modelo completo.
- Idiomas y contexto: no disponibles en la metadata; no se recomienda su uso para tareas fuera del dominio Python.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tuneforge/qwen2.5-coder-0.5b-openai-agents-python
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Repositorio de entrenamiento: https://github.com/openai/openai-agents-python/tree/f0a2af8585223d350a2d730e19042a24aac8c94c
- Copia GGUF del modelo base: https://huggingface.co/ggml-org/Qwen2.5-Coder-0.5B-Q8_0-GGUF
- Adaptador GGUF: https://huggingface.co/tuneforge/qwen2.5-coder-0.5b-openai-agents-python/resolve/main/adapter.gguf
- Plataforma del autor: https://tuneforge.me
