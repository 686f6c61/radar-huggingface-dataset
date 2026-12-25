# tao565/Basetao-215M

## Resumen

Basetao-215M es un modelo de lenguaje decoder-only de 215.127.040 parametros entrenado desde cero por el usuario tao565, orientado a generacion de texto en chino y con una variante Instruct para conversacion de un turno. Se caracteriza por emplear un tokenizador Byte-level BPE propio de solo 6.144 tokens, compartido entre las fases de preentrenamiento y ajuste por instrucciones, lo que reduce el coste de entrenamiento pero limita la eficiencia de compresion del texto.

El modelo tiene 18 capas, dimension oculta de 1024, atencion con GQA (16 cabezas de query y 8 de key/value), RoPE y SwiGLU, con una ventana de contexto de apenas 512 tokens. Su relevancia es principalmente didactica o de investigacion: es un proyecto pequeno, autocontenido y reproducible con codigo publico, util para estudiar el ciclo completo de entrenamiento de un LLM en chino, pero no compite con modelos de escala similar en rendimiento ni en ecosistema de despliegue.

No se ha publicado licencia en el repositorio, lo que bloquea cualquier uso comercial o redistribucion sin aclaracion previa del autor. Los pesos son state_dict de PyTorch personalizados y exigen cargar el codigo de inferencia del repositorio de GitHub; no son compatibles con Ollama, AutoModel ni, presumiblemente, con vLLM o llama.cpp sin conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (18 capas, hidden 1024, GQA 16/8, RoPE, SwiGLU) |
| Parametros totales | 215.127.040 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (solo pesos PyTorch en precision original) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | State_dict de PyTorch (.pth) con codigo propio; no safetensors ni GGUF |
| Tokenizador | Byte-level BPE propio, 6.144 tokens |
| Tamano del repo | 1,7 GB |
| Variantes publicadas | Base (pretrain_1024_18_6144.pth) e Instruct (sft_best.pth) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estandar con 18 capas, dimension oculta de 1024, 16 cabezas de query y 8 de key/value en esquema GQA, activaciones SwiGLU y codificacion posicional rotatoria RoPE. El tokenizador se entrena desde cero sobre el corpus chino Seq-Monkey, con un vocabulario de 6.144 tokens y formato de conversacion estilo ChatML con los marcadores `|im_start|` e `|im_end|` y roles system, user y assistant.

El preentrenamiento usa el corpus Seq-Monkey, con una ultima fase de continuacion sobre 458.416 registros barajados aleatoriamente. El ajuste Instruct consiste en dos rondas de microajuste completo (full fine-tuning) sobre 46.695 muestras del dataset Alpaca GPT-4 en chino. No se documentan RLHF, DPO ni tecnicas avanzadas como decodificacion especulativa o atencion lineal. Las metricas publicadas son cross-entropy y perplejidad: el modelo Base alcanza 2,6494 / 14,15 en una muestra de 512 registros de Seq-Monkey y 2,5938 / 13,38 en el conjunto de validacion Alpaca chino de 953 muestras; el Instruct baja a 2,7230 / 15,23 en Seq-Monkey y 2,0784 / 7,99 en Alpaca.

## Capacidades

- Generacion de texto en chino (continuacion y conversacion).
- Instrucciones de un solo turno en la variante Instruct.
- Formato de chat con roles system, user y assistant (ChatML simplificado).
- Razonamiento basico y respuesta a preguntas conversacionales de un turno.
- Sin tool calling ni function calling documentado.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin vision, audio ni modo de pensamiento explicito.
- Monolingue: no hay soporte declarado fuera del chino.
- Ventana de contexto muy limitada (512 tokens), que restringe el multiturno real.

## Casos de uso

- Experimentacion academica con tokenizadores propios: sirve para analizar el efecto de un vocabulario de 6.144 tokens en tareas de generacion en chino y comparar curvas de perplejidad con modelos de la misma escala.
- Ensenanza de entrenamiento de LLM desde cero: el repositorio incluye codigo de entrenamiento del tokenizador, preentrenamiento y SFT, por lo que se puede reproducir el pipeline completo en un entorno docente.
- Asistente conversacional de un turno en aplicaciones de demostracion: el modelo Instruct responde a una pregunta en chino con 512 tokens de contexto, suficiente para FAQ cortas o prototipos.
- Generacion de continuaciones en tareas de texto corto en chino: con el modelo Base se pueden crear snippets, titulares o completados de la primera mitad de un parrafo.
- Estudio de sobreajuste y seguridad en modelos pequenos: el autor advierte que no ha realizado evaluacion sistematica de seguridad, lo que convierte al modelo en un caso de estudio de sesgos y alucinaciones en modelos de 215M.
- Pipeline de investigacion comparativa: usado como linea base (baseline) para medir mejoras de tokenizacion o de datos en modelos muy pequenos antes de escalar.
- Evaluacion del tokenizador Byte-level BPE en tareas de segmentacion o analisis morfologico chino: el vocabulario y las reglas de merge estan publicados en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, C-Eval u otros) en la informacion disponible. Solo se ofrecen metricas de perdida y perplejidad internas:

| Evaluacion | Base Loss / PPL | Instruct Loss / PPL |
|---|---|---|
| Seq-Monkey (512 muestras) | 2,6494 / 14,15 | 2,7230 / 15,23 |
| Alpaca chino validacion (953 muestras) | 2,5938 / 13,38 | 2,0784 / 7,99 |

El propio autor aclara que el conjunto Alpaca chino puede solaparse con el de entrenamiento y se uso para seleccion de modelo, por lo que la reduccion de perplejidad no equivale a una mejora generalizable.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original (fp16/bf16): aproximadamente 0,5 a 0,8 GB para los pesos del modelo mas overhead de activaciones; el repositorio de 1,7 GB contiene varias variantes.
- Cabe sin problema en GPU de consumo: RTX 3060, RTX 4060, RTX 4070, RTX 4080 y RTX 4090; tambien puede ejecutarse en CPU, aunque con latencia mayor.
- GPU recomendadas para pruebas: RTX 4090 o A100/H100 son innecesarias; cualquier GPU con al menos 4 GB de VRAM es suficiente.
- Opciones de despliegue: solo el codigo de inferencia del repositorio de GitHub (Python 3.12, PyTorch 2.8, transformers 5.27.0 segun el autor). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y el autor indica explicitamente que Ollama y AutoModel no cargan los pesos tal cual.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Basetao-215M | 215M | 512 | zh | No disponible | State_dict PyTorch propio |
| Modelos tipo Qwen2-0.5B no disponibles en esta ficha | - | - | - | - | - |
| Otros modelos chinos pequenos de ~200M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas publicadas con modelos equivalentes en la informacion proporcionada. La ausencia de benchmarks estandar y de licencia impide una comparativa rigurosa frente a alternativas de ~200M parametros.

## Limitaciones y advertencias

- Ausencia de licencia publicada: no se puede asumir permiso de uso comercial ni redistribucion; hay que contactar con el autor.
- Contexto de solo 512 tokens, muy reducido frente a los 2K-32K habituales en modelos comparables; invalida casos de multiturno y documentos largos.
- Vocabulario de 6.144 tokens, muy inferior al rango habitual (32K-128K), lo que reduce la eficiencia de codificacion y la cobertura lingueistica.
- Monolingue en chino; se espera un mal rendimiento en castellano u otros idiomas.
- Alto riesgo de alucinacion y de bucles de repeticion reconocido por el autor.
- Entrenamiento con Alpaca GPT-4 chino, con posible contaminacion y sesgos heredados.
- Sin evaluacion sistematica de seguridad ni de sesgos.
- No es compatible con el ecosistema estandar de despliegue (Ollama, AutoModel, vLLM, llama.cpp) sin conversion manual de pesos y tokenizador.
- SFT limitado a un solo turno; el instruct no esta disenado para conversaciones largas ni para seguimiento fiable de instrucciones complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tao565/Basetao-215M
- Repositorio de codigo fuente: https://github.com/tao565/Basetao
- Script de entrenamiento del tokenizador: https://github.com/tao565/Basetao/blob/main/code/train_tokenizer.py
- Tokenizador (vocabulario y merges): https://huggingface.co/tao565/Basetao-215M/blob/main/tokenizer.json
- Configuracion de plantilla de chat: https://huggingface.co/tao565/Basetao-215M/blob/main/tokenizer_config.json
